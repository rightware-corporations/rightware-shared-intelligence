"""X02B: guarded disposable PostgreSQL only, independent candidate schemas.
Existing C0/C1/C2 enforcement and experiments remain byte-identical.
"""
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager
from copy import copy
from threading import Event
import os
import time

import psycopg
from psycopg import sql

from sec_r2_x02 import Candidate, BODY


class IsolationCandidate(Candidate):
    def __init__(self,case,label,restrict=True):
        if label not in ("x02b_iso","x02b_mutant","x02b_race","x02b_failure"):
            raise ValueError("invalid fixed lab label")
        self.label=label
        self.restrict=restrict
        super().__init__(case,"c2")

    def setup(self):
        self.schema=self.label
        self.roles={p:self.schema+"_"+r for p,r in
                    (("syn-a","alpha"),("syn-b","beta"),("syn-s","service"))}
        super().setup()
        if self.restrict:
            # Additional AND gate; all existing membership/resource predicates
            # still apply. This tests fresh-statement isolation, not atomic
            # response delivery or every possible cursor/streaming behavior.
            self.q("CREATE POLICY fresh_statement_only ON @s.payload AS RESTRICTIVE "
                   "FOR ALL USING (current_setting('transaction_isolation')='read committed') "
                   "WITH CHECK (current_setting('transaction_isolation')='read committed')")
        print("SEC_R2_X02B_SETUP label=%s restrictive=%s" %
              (self.label,str(self.restrict).lower()),flush=True)

    def select_task(self,conn):
        return conn.execute(sql.SQL("SELECT body FROM {}.payload WHERE resource_id='syn-task'").format(
            sql.Identifier(self.schema))).fetchall()

    @contextmanager
    def independent_controller(self):
        # Candidate constructor already validated the disposable marker.
        # Recheck it in each independent control connection.
        with psycopg.connect(os.environ["RW_G04_A2_DSN"],autocommit=True,
                              sslmode="disable",connect_timeout=5) as db:
            if (db.execute("SELECT current_database(),session_user").fetchone()
                    !=("rw_g04_a2_lab","g04_bootstrap")
                    or db.execute("SELECT marker FROM public.g04_ephemeral_marker").fetchall()
                    !=[(os.environ["RW_G04_A2_MARKER"],)]):
                raise RuntimeError("independent lab guard refused")
            db.execute("SET statement_timeout='5000ms'")
            worker=copy(self)
            worker.db=db
            yield worker


def isolation_oracle(case,c):
    with c.login() as a,a.transaction():
        a.execute("SET TRANSACTION ISOLATION LEVEL READ COMMITTED")
        case.scope(a)
        case.assertEqual(c.select_task(a),[(BODY,)])
    results={}
    for level in ("REPEATABLE READ","SERIALIZABLE","READ UNCOMMITTED"):
        with c.login() as a,a.transaction():
            a.execute("SET TRANSACTION ISOLATION LEVEL "+level)
            case.scope(a)
            rows=c.select_task(a)
            case.assertIn(rows,([],[(BODY,)]))
            results[level]=len(rows)
    return results


def isolation_experiment(case):
    c=IsolationCandidate(case,"x02b_iso")
    case.assertEqual(c.q("SELECT permissive FROM pg_policies WHERE schemaname=%s "
                        "AND policyname='fresh_statement_only'",(c.schema,)).fetchone(),("RESTRICTIVE",))
    observed=isolation_oracle(case,c)
    case.assertEqual(observed,{"REPEATABLE READ":0,"SERIALIZABLE":0,"READ UNCOMMITTED":0})
    # A transaction begun before R0, with READ COMMITTED, sees new state
    # on subsequent statements. A cursor retaining old rows is outside scope.
    with c.login() as old,old.transaction():
        old.execute("SET TRANSACTION ISOLATION LEVEL READ COMMITTED")
        case.scope(old)
        case.assertEqual(c.select_task(old),[(BODY,)])
        r0=c.revoke()
        case.assertEqual(c.select_task(old),[])
        case.assertFalse(c.complete())
        with c.login("syn-b") as beta:
            case.assertEqual(c.read(beta,"syn-beta-task","syn-b"),[("synthetic:syn-beta-task",)])
    case.assertTrue(c.contain())
    case.assertTrue(c.complete())
    case.assertEqual(c.payload(),c.original)
    print("SEC_R2_X02B_ISOLATION rc_positive=PASS rc_old_after_r0=DENY rr=DENY "
          "serializable=DENY ru=DENY unrelated=PASS r1=PASS elapsed_ms=%.3f" %
          ((time.monotonic_ns()-r0)/1e6),flush=True)


def mutation_experiment(case):
    # Separate schema and roles, policy intentionally omitted only in this
    # disposable counterfactual. The same oracle must distinguish the variants.
    c=IsolationCandidate(case,"x02b_mutant",restrict=False)
    observed=isolation_oracle(case,c)
    case.assertEqual(observed["REPEATABLE READ"],1)
    case.assertNotEqual(observed,{"REPEATABLE READ":0,"SERIALIZABLE":0,"READ UNCOMMITTED":0})
    case.assertEqual(c.payload(),c.original)
    print("SEC_R2_X02B_MUTATION isolation_policy_omitted=DETECTED rr_rows=%d "
          "serializable_rows=%d ru_rows=%d integrity=PASS" %
          (observed["REPEATABLE READ"],observed["SERIALIZABLE"],observed["READ UNCOMMITTED"]),flush=True)


def race_experiment(case):
    c=IsolationCandidate(case,"x02b_race")
    permit=c.reserve(c.issue())
    case.assertIsNotNone(permit)
    admitted,release=Event(),Event()
    def worker():
        with c.independent_controller() as w:
            if not w.admit(permit):
                raise AssertionError("positive admission failed")
            admitted.set()
            if not release.wait(10):
                raise TimeoutError("test barrier")
            return w.emit(permit)
    with ThreadPoolExecutor(max_workers=1) as pool:
        pending=pool.submit(worker)
        try:
            case.assertTrue(admitted.wait(10),"admission barrier missing")
            r0=c.revoke()
            case.assertIsNone(c.reserve(c.issue()))
            case.assertFalse(c.complete())
            case.assertEqual(c.sink,[])
            release.set()
            case.assertTrue(pending.result(timeout=10))
        finally:
            release.set()
        case.assertTrue(c.contain())
        case.assertTrue(c.complete())
        case.assertEqual(c.state(),("REVOKED",2))
        case.assertFalse(c.emit(permit))
        case.assertEqual(c.sink,[BODY.encode()])
    case.assertEqual(c.payload(),c.original)
    print("SEC_R2_X02B_RACE independent_connections=true barrier=ADMITTED "
          "r0_new_admission=DENY premature_r1=DENY admitted_release=ALLOW "
          "post_r1_replay=DENY sink_releases=1 sink_bytes=%d elapsed_ms=%.3f" %
          (len(BODY.encode()),(time.monotonic_ns()-r0)/1e6),flush=True)


def failure_experiment(case):
    c=IsolationCandidate(case,"x02b_failure")
    token=c.issue()
    locked,release=Event(),Event()
    def worker():
        with c.independent_controller() as w,w.db.transaction():
            w.lock_state()
            locked.set()
            if not release.wait(10):
                raise TimeoutError("test lock barrier")
    with ThreadPoolExecutor(max_workers=1) as pool:
        pending=pool.submit(worker)
        try:
            case.assertTrue(locked.wait(10),"lock barrier missing")
            start=time.monotonic_ns()
            case.assertIsNone(c.reserve(token))
            elapsed=(time.monotonic_ns()-start)/1e6
            case.assertEqual(c.q("SELECT count(*) FROM @s.release_permit").fetchone()[0],0)
        finally:
            release.set()
        pending.result(timeout=10)
    case.assertIsNotNone(c.reserve(token))
    # Actual closed database connection (not cluster-wide outage).
    with c.independent_controller() as w:
        w.db.close()
        case.assertIsNone(w.reserve(token))
        with case.assertRaises(psycopg.Error):
            w.complete()
    c.revoke()
    case.assertTrue(c.contain())
    case.assertTrue(c.complete())
    case.assertEqual(c.payload(),c.original)
    print("SEC_R2_X02B_FAILURE lock_timeout=DENY no_permit=PASS "
          "closed_connection=DENY no_false_ack=PASS recovery=PASS elapsed_ms=%.3f" % elapsed,flush=True)
