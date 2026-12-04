"""X02D: scope containment and buffered synthetic data, disposable CI only."""
from contextlib import contextmanager
from threading import Event
from concurrent.futures import ThreadPoolExecutor
from copy import copy
import secrets
import time

import psycopg
from psycopg import sql
from rightware_si.g04_a1_lab import CredentialRejected
from sec_r2_x02 import Candidate, BODY
from sec_r2_x02c import guarded_connection

ACTIONS={"syn-task":"task:read","syn-memory":"memory:read"}
LABELS=("x02d_cursor","x02d_scope","x02d_race","x02d_unknown")


class ScopeCandidate(Candidate):
    """Exact two read scopes, fixed principal/purpose; trusted lab controller."""
    def __init__(self,case,label):
        if label not in LABELS:
            raise ValueError("invalid disposable fixture")
        self.label=label
        super().__init__(case,"c2")

    def setup(self):
        self.schema=self.label
        self.roles={p:self.schema+"_"+r for p,r in
                    (("syn-a","alpha"),("syn-b","beta"),("syn-s","service"))}
        super().setup()
        self.q("CREATE POLICY fresh_statement_only ON @s.payload AS RESTRICTIVE FOR ALL "
               "USING (current_setting('transaction_isolation')='read committed') "
               "WITH CHECK (current_setting('transaction_isolation')='read committed')")
        self.q("CREATE TABLE @s.scope_lifecycle (resource_id text PRIMARY KEY, "
               "state text NOT NULL CHECK(state IN ('ACTIVE','REVOKING','REVOKED')))")
        self.q("INSERT INTO @s.scope_lifecycle VALUES ('syn-task','ACTIVE'),('syn-memory','ACTIVE')")
        self.q("REVOKE ALL ON @s.scope_lifecycle FROM PUBLIC")

    @contextmanager
    def independent(self):
        with guarded_connection() as db:
            w=copy(self)
            w.db=db
            yield w

    def scope_state(self,resource):
        return self.q("SELECT state FROM @s.scope_lifecycle WHERE resource_id=%s",(resource,)).fetchone()[0]

    def read_grant(self,resource):
        return self.q("SELECT active AND expires_at>statement_timestamp(),epoch FROM @s.resource_grant "
                      "WHERE principal_id='syn-a' AND org_id='syn-rw' AND project_id='syn-alpha' "
                      "AND resource_id=%s AND action=%s AND purpose='syn-work'",
                      (resource,ACTIONS[resource])).fetchone()

    def reserve_scope(self,token,resource):
        if resource not in ACTIONS:
            return None
        try:
            candidate=self.verifier.verify(token,"AGENT")
            with self.db.transaction():
                self.db.execute("SET LOCAL lock_timeout='1000ms'")
                state,g=self.lock_state()
                binding=self.q("SELECT principal_id FROM @s.external_identity WHERE issuer=%s "
                               "AND subject=%s AND kind=%s",
                               (candidate.issuer,candidate.subject,candidate.kind)).fetchone()
                if state!="ACTIVE" or g!=candidate.generation or binding!=("syn-a",):
                    return None
                active,epoch=self.read_grant(resource)
                if not active or self.scope_state(resource)!="ACTIVE":
                    return None
                with self.login() as c:
                    rows=self.read(c,resource)
                if rows!=[("synthetic:"+resource,)]:
                    return None
                permit=secrets.token_hex(16)
                self.q("INSERT INTO @s.release_permit VALUES (%s,'syn-a',%s,%s,%s,'RESERVED',%s)",
                       (permit,g,resource,epoch,rows[0][0]))
                return permit
        except (CredentialRejected,psycopg.Error,RuntimeError):
            return None

    def permit(self,p):
        return self.q("SELECT resource_id,generation,grant_epoch,status,body FROM @s.release_permit "
                      "WHERE id=%s AND principal_id='syn-a'",(p,)).fetchone()

    def admit_scope(self,p):
        with self.db.transaction():
            state,g=self.lock_state()
            row=self.permit(p)
            if row is None or state!="ACTIVE":
                return False
            r,gen,epoch,status,_=row
            active,current_epoch=self.read_grant(r)
            if (status!="RESERVED" or gen!=g or not active or epoch!=current_epoch
                    or self.scope_state(r)!="ACTIVE"):
                return False
            return self.q("UPDATE @s.release_permit SET status='ADMITTED' WHERE id=%s AND status='RESERVED'",
                          (p,)).rowcount==1

    def emit_scope(self,p,uncertain=False):
        with self.db.transaction():
            state,g=self.lock_state()
            row=self.permit(p)
            if row is None or state!="ACTIVE":
                return False
            r,gen,epoch,status,body=row
            if gen!=g or status!="ADMITTED" or self.scope_state(r)=="REVOKED":
                return False
            if self.q("UPDATE @s.release_permit SET status='EMITTING' WHERE id=%s AND status='ADMITTED'",
                      (p,)).rowcount!=1:
                return False
        self.sink.append(body.encode())
        if uncertain:
            return False
        with self.db.transaction():
            self.lock_state()
            return self.q("UPDATE @s.release_permit SET status='RELEASED' WHERE id=%s AND status='EMITTING'",
                          (p,)).rowcount==1

    def revoke_scope(self,r):
        with self.db.transaction():
            self.lock_state()
            if self.scope_state(r)=="ACTIVE":
                self.q("UPDATE @s.scope_lifecycle SET state='REVOKING' WHERE resource_id=%s",(r,))
                self.q("UPDATE @s.resource_grant SET active=false,epoch=epoch+1 WHERE principal_id='syn-a' "
                       "AND org_id='syn-rw' AND project_id='syn-alpha' AND resource_id=%s "
                       "AND action=%s AND purpose='syn-work'",(r,ACTIONS[r]))
                self.q("UPDATE @s.release_permit SET status='CANCELLED' WHERE principal_id='syn-a' "
                       "AND resource_id=%s AND status='RESERVED'",(r,))
        return time.monotonic_ns()

    def complete_scope(self,r):
        with self.db.transaction():
            state,_=self.lock_state()
            if state!="ACTIVE" or self.scope_state(r)!="REVOKING":
                return False
            # Conservative direct-session boundary: any remaining principal
            # DB session may contain a holdable cursor. Do not falsely attest
            # containment. No automatic killing of unaffected sessions.
            if self.sessions():
                return False
            if self.q("SELECT count(*) FROM @s.release_permit WHERE principal_id='syn-a' "
                      "AND resource_id=%s AND status IN ('RESERVED','ADMITTED','EMITTING')",
                      (r,)).fetchone()[0]:
                return False
            self.q("UPDATE @s.scope_lifecycle SET state='REVOKED' WHERE resource_id=%s",(r,))
            return True

    def regrant_scope(self,r):
        with self.db.transaction():
            self.lock_state()
            if self.scope_state(r)!="REVOKED":
                return False
            self.q("UPDATE @s.resource_grant SET active=true,epoch=epoch+1 WHERE principal_id='syn-a' "
                   "AND org_id='syn-rw' AND project_id='syn-alpha' AND resource_id=%s "
                   "AND action=%s AND purpose='syn-work'",(r,ACTIONS[r]))
            self.q("UPDATE @s.scope_lifecycle SET state='ACTIVE' WHERE resource_id=%s",(r,))
            return True

    # Do not allow inherited single-resource API to bypass this test contract.
    def reserve(self,*a,**kw): raise RuntimeError("use exact scope API")
    def admit(self,*a,**kw): raise RuntimeError("use exact scope API")
    def emit(self,*a,**kw): raise RuntimeError("use exact scope API")
    def grant_revoke(self,*a,**kw): raise RuntimeError("use exact scope API")
    def grant_restore(self,*a,**kw): raise RuntimeError("use exact scope API")


def cursor_experiment(case):
    c=ScopeCandidate(case,"x02d_cursor")
    with c.login() as db:
        with db.transaction():
            case.scope(db)
            # Actual PostgreSQL holdable cursor, materialized at commit.
            db.execute(sql.SQL("DECLARE syn_hold NO SCROLL CURSOR WITH HOLD FOR SELECT body FROM {}.payload "
                               "WHERE resource_id='syn-task'").format(sql.Identifier(c.schema)))
            buffered=db.execute(sql.SQL("SELECT body FROM {}.payload WHERE resource_id='syn-task'").format(
                               sql.Identifier(c.schema)))
        c.revoke_scope("syn-task")
        case.assertEqual(c.read(db),[])
        case.assertEqual(c.read(db,"syn-memory"),[("synthetic:syn-memory",)])
        old=db.execute("FETCH ALL FROM syn_hold").fetchall()
        cached=buffered.fetchall()
        case.assertEqual(old,[(BODY,)])
        case.assertEqual(cached,[(BODY,)])
        case.assertFalse(c.complete_scope("syn-task"))
        db.execute("CLOSE syn_hold")
        case.assertFalse(c.complete_scope("syn-task")) # session still open
    case.assertTrue(c.complete_scope("syn-task"))
    with c.login() as fresh:
        case.assertEqual(c.read(fresh),[])
        case.assertEqual(c.read(fresh,"syn-memory"),[("synthetic:syn-memory",)])
    case.assertEqual(c.payload(),c.original)
    print("SEC_R2_X02D_CURSOR holdable_after_r0=ALLOW client_buffer_after_r0=AVAILABLE "
          "fresh_target=DENY memory=ALLOW r1_open_session=BLOCKED r1_closed_session=PASS "
          "integrity=PASS",flush=True)


def scope_experiment(case):
    c=ScopeCandidate(case,"x02d_scope")
    token=c.issue()
    target=c.reserve_scope(token,"syn-task")
    memory=c.reserve_scope(token,"syn-memory")
    case.assertIsNotNone(target)
    case.assertIsNotNone(memory)
    case.assertIsNone(c.reserve_scope(token,"syn-beta-task"))
    c.revoke_scope("syn-task")
    case.assertEqual(c.state(),("ACTIVE",1))
    case.assertEqual(c.scope_state("syn-memory"),"ACTIVE")
    case.assertIsNone(c.reserve_scope(token,"syn-task"))
    case.assertFalse(c.admit_scope(target))
    case.assertEqual(c.permit(target)[3],"CANCELLED")
    case.assertTrue(c.admit_scope(memory))
    case.assertTrue(c.emit_scope(memory))
    case.assertTrue(c.complete_scope("syn-task"))
    case.assertFalse(c.emit_scope(target))
    case.assertTrue(c.regrant_scope("syn-task"))
    case.assertFalse(c.admit_scope(target))
    fresh=c.reserve_scope(token,"syn-task")
    case.assertIsNotNone(fresh)
    case.assertGreater(c.permit(fresh)[2],c.permit(target)[2])
    case.assertTrue(c.admit_scope(fresh))
    case.assertTrue(c.emit_scope(fresh))
    case.assertEqual(c.sink,[b"synthetic:syn-memory",BODY.encode()])
    case.assertEqual(c.payload(),c.original)
    print("SEC_R2_X02D_SCOPE target_cancelled=PASS memory_release=PASS identity_active=PASS "
          "scope_r1=PASS stale_permit=DENY new_epoch=PASS integrity=PASS",flush=True)


def race_experiment(case):
    c=ScopeCandidate(case,"x02d_race")
    target=c.reserve_scope(c.issue(),"syn-task")
    memory=c.reserve_scope(c.issue(),"syn-memory")
    case.assertIsNotNone(target)
    case.assertIsNotNone(memory)
    admitted,release=Event(),Event()
    def worker():
        with c.independent() as w:
            if not w.admit_scope(target):
                raise AssertionError("admission failed")
            admitted.set()
            if not release.wait(10):
                raise RuntimeError("barrier timeout")
            return w.emit_scope(target)
    with ThreadPoolExecutor(max_workers=1) as pool:
        future=pool.submit(worker)
        try:
            case.assertTrue(admitted.wait(10))
            r0=c.revoke_scope("syn-task")
            case.assertFalse(c.complete_scope("syn-task"))
            case.assertIsNone(c.reserve_scope(c.issue(),"syn-task"))
            case.assertTrue(c.admit_scope(memory))
            case.assertTrue(c.emit_scope(memory))
            release.set()
            case.assertTrue(future.result(timeout=10))
        finally:
            release.set()
    case.assertTrue(c.complete_scope("syn-task"))
    case.assertFalse(c.emit_scope(target))
    case.assertEqual(c.sink,[b"synthetic:syn-memory",BODY.encode()])
    case.assertEqual(c.payload(),c.original)
    print("SEC_R2_X02D_RACE independent_connections=true scope_r0=PASS premature_r1=DENY "
          "unrelated_memory=ALLOW admitted_release=ALLOW post_r1_replay=DENY elapsed_ms=%.3f" %
          ((time.monotonic_ns()-r0)/1e6),flush=True)


def unknown_experiment(case):
    c=ScopeCandidate(case,"x02d_unknown")
    target=c.reserve_scope(c.issue(),"syn-task")
    case.assertIsNotNone(target)
    case.assertTrue(c.admit_scope(target))
    case.assertFalse(c.emit_scope(target,uncertain=True))
    c.revoke_scope("syn-task")
    case.assertFalse(c.complete_scope("syn-task"))
    case.assertFalse(c.regrant_scope("syn-task"))
    case.assertFalse(c.emit_scope(target))
    memory=c.reserve_scope(c.issue(),"syn-memory")
    case.assertIsNotNone(memory)
    case.assertTrue(c.admit_scope(memory))
    case.assertTrue(c.emit_scope(memory))
    case.assertEqual(c.state(),("ACTIVE",1))
    case.assertEqual(c.scope_state("syn-task"),"REVOKING")
    case.assertEqual(c.sink,[BODY.encode(),b"synthetic:syn-memory"])
    case.assertEqual(c.payload(),c.original)
    print("SEC_R2_X02D_UNKNOWN scope_r1=BLOCKED regrant=DENY replay=DENY "
          "unrelated_memory=ALLOW integrity=PASS",flush=True)
