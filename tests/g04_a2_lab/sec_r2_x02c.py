"""SEC-R2-X02C: actual local worker death and durable synthetic sink recovery.

Only existing marked disposable CI PostgreSQL plus an exclusive temporary SQLite
file. Trusted local supervisor/control plane; no network sink or external effect.
"""
from contextlib import closing
from dataclasses import dataclass
from multiprocessing import get_context
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import urlsplit
import os
import re
import secrets
import sqlite3
import time

import psycopg

from sec_r2_x02 import Candidate, BODY

LABELS = {"before":"x02c_before","during":"x02c_during",
          "after":"x02c_after","normal":"x02c_normal"}


def guarded_connection():
    if (os.getenv("GITHUB_ACTIONS")!="true"
            or os.getenv("RUNNER_ENVIRONMENT")!="github-hosted"
            or os.getenv("RW_SI_ENABLE_G04_A2_LAB")!="1"
            or any(k.startswith("PG") for k in os.environ)):
        raise RuntimeError("X02C guard refused")
    u=urlsplit(os.environ["RW_G04_A2_DSN"])
    marker=os.environ["RW_G04_A2_MARKER"]
    if (u.scheme!="postgresql" or u.hostname!="127.0.0.1" or u.port!=55432
            or u.username!="g04_bootstrap" or u.path!="/rw_g04_a2_lab"
            or u.query or u.fragment or not re.fullmatch(r"[0-9a-f]{64}",u.password or "")
            or not re.fullmatch(r"[0-9a-f]{64}",marker)):
        raise RuntimeError("X02C target refused")
    db=psycopg.connect(host="127.0.0.1",port=55432,dbname="rw_g04_a2_lab",
                       user="g04_bootstrap",password=u.password,autocommit=True,
                       sslmode="disable",connect_timeout=5)
    try:
        if (db.execute("SELECT current_database(),session_user").fetchone()
                !=("rw_g04_a2_lab","g04_bootstrap")
                or db.execute("SELECT marker FROM public.g04_ephemeral_marker").fetchall()
                !=[(marker,)]):
            raise RuntimeError("X02C marker refused")
        db.execute("SET statement_timeout='5000ms'")
        db.execute("SET lock_timeout='1000ms'")
        return db
    except Exception:
        db.close()
        raise


def file_identity(path):
    st=Path(path).stat()
    return (st.st_dev,st.st_ino)


def open_sink(path,identity):
    if file_identity(path)!=identity:
        raise RuntimeError("sink identity mismatch")
    db=sqlite3.connect(Path(path).resolve().as_uri()+"?mode=rw",uri=True,
                       timeout=2,isolation_level=None)
    try:
        db.execute("PRAGMA synchronous=FULL")
        return db
    except Exception:
        db.close()
        raise


def worker(schema,permit,owner,path,identity,phase,ready,hold):
    # Spawned process, independent PostgreSQL and SQLite connections. All
    # parameters originate from the trusted test supervisor, not an AI caller.
    if schema!=LABELS.get(phase):
        raise RuntimeError("invalid lab phase")
    def q(db,statement,params=None):
        return db.execute(statement.replace("@s",schema),params)
    with guarded_connection() as db:
        with db.transaction():
            state=q(db,"SELECT state FROM @s.lifecycle WHERE principal_id='syn-a' FOR UPDATE").fetchone()
            if state not in (("ACTIVE",),("REVOKING",)):
                raise RuntimeError("worker state denied")
            row=q(db,"UPDATE @s.release_permit SET status='EMITTING' "
                  "WHERE id=%s AND principal_id='syn-a' AND status='ADMITTED' RETURNING body",
                  (permit,)).fetchone()
            if row!=(BODY,):
                raise RuntimeError("worker claim denied")
            q(db,"INSERT INTO @s.worker_claim VALUES (%s,%s)",(permit,owner))
        # Both claim and EMITTING are durably committed before any sink action.
        if phase=="before":
            ready.send("CLAIMED")
            hold.wait(20)
            return
        with closing(open_sink(path,identity)) as sink:
            sink.execute("BEGIN IMMEDIATE")
            sink.execute("INSERT INTO receipt VALUES (?,?,'DELIVERED',?)",
                         (permit,owner,BODY.encode()))
            if phase=="during":
                ready.send("UNCOMMITTED")
                hold.wait(20)
                sink.rollback()
                return
            sink.commit()
            if phase=="after":
                ready.send("COMMITTED")
                hold.wait(20)
                return
            # Normal process exits after durable commit; parent still reconciles.
            ready.send("COMMITTED")
    ready.close()


@dataclass(frozen=True)
class Ticket:
    permit: str
    owner: str
    process: object
    receive: object
    hold: object


class CrashCandidate(Candidate):
    def __init__(self,case,phase,path):
        self.label=LABELS[phase]
        self.phase=phase
        self.path=Path(path)
        self.tickets={}
        self.ctx=get_context("spawn")
        super().__init__(case,"c2")
        with closing(sqlite3.connect(self.path,isolation_level=None)) as sink:
            sink.execute("PRAGMA journal_mode=DELETE")
            sink.execute("PRAGMA synchronous=FULL")
            sink.execute("CREATE TABLE receipt (permit TEXT PRIMARY KEY,owner TEXT NOT NULL,"
                         "outcome TEXT NOT NULL CHECK(outcome IN ('DELIVERED','CANCELLED')),"
                         "body BLOB NOT NULL,CHECK((outcome='DELIVERED' AND length(body)>0) "
                         "OR (outcome='CANCELLED' AND length(body)=0)))")
        self.identity=file_identity(self.path)

    def setup(self):
        self.schema=self.label
        self.roles={p:self.schema+"_"+r for p,r in
                    (("syn-a","alpha"),("syn-b","beta"),("syn-s","service"))}
        super().setup()
        self.q("CREATE POLICY fresh_statement_only ON @s.payload AS RESTRICTIVE FOR ALL "
               "USING (current_setting('transaction_isolation')='read committed') "
               "WITH CHECK (current_setting('transaction_isolation')='read committed')")
        self.q("CREATE TABLE @s.worker_claim (permit text PRIMARY KEY REFERENCES @s.release_permit(id),"
               "owner text NOT NULL UNIQUE)")
        self.q("REVOKE ALL ON @s.worker_claim FROM PUBLIC")

    def emit(self,*args,**kwargs):
        # Do not retain the original volatile sink as an alternate release path.
        raise RuntimeError("X02C only allows the supervised durable sink")

    def start(self,permit):
        if permit in self.tickets:
            return None
        owner=secrets.token_hex(16)
        receive,send=self.ctx.Pipe(duplex=False)
        hold=self.ctx.Event()
        process=self.ctx.Process(target=worker,args=(self.schema,permit,owner,
            str(self.path),self.identity,self.phase,send,hold))
        ticket=Ticket(permit,owner,process,receive,hold)
        self.tickets[permit]=ticket
        process.start()
        send.close()
        return ticket

    def observed(self,ticket):
        if not ticket.receive.poll(15):
            raise AssertionError("worker checkpoint not reached")
        return ticket.receive.recv()

    def stop(self,ticket,kill=True):
        # Only the actual child process created and supervised here is stopped;
        # no caller PID, no external process, no process-name matching.
        if self.tickets.get(ticket.permit) is not ticket:
            raise RuntimeError("unknown worker")
        if kill and ticket.process.is_alive():
            ticket.process.kill()
        ticket.process.join(10)
        if ticket.process.is_alive():
            raise RuntimeError("worker termination unconfirmed")
        return ticket.process.exitcode

    def reconcile(self,ticket,interrupt_after_sink=False):
        # Recovery cannot infer absence from a missing acknowledgement. Require
        # this supervisor's exact process handle, proven exit, persisted owner,
        # and the exclusive identified sink. Lost supervisor => fail closed.
        if (self.tickets.get(ticket.permit) is not ticket
                or ticket.process.is_alive() or ticket.process.exitcode is None):
            return False
        try:
            with self.db.transaction():
                self.db.execute("SET LOCAL lock_timeout='1000ms'")
                state,g=self.lock_state()
                if state not in ("REVOKING","REVOKED"):
                    return False
                row=self.q("SELECT p.status,p.body,w.owner FROM @s.release_permit p "
                           "JOIN @s.worker_claim w ON w.permit=p.id WHERE p.id=%s "
                           "AND p.principal_id='syn-a'",(ticket.permit,)).fetchone()
                if row is None or row[1:]!=(BODY,ticket.owner):
                    return False
                with closing(open_sink(self.path,self.identity)) as sink:
                    sink.execute("BEGIN IMMEDIATE")
                    receipt=sink.execute("SELECT owner,outcome,body FROM receipt WHERE permit=?",
                                         (ticket.permit,)).fetchone()
                    if receipt is None:
                        if row[0]!="EMITTING":
                            return False
                        # Seal the absent effect with the same unique key. No
                        # future replay can create a delivered receipt.
                        sink.execute("INSERT INTO receipt VALUES (?,?,'CANCELLED',?)",
                                     (ticket.permit,ticket.owner,b""))
                        outcome="CANCELLED"
                    elif receipt==(ticket.owner,"DELIVERED",BODY.encode()):
                        outcome="RELEASED"
                    elif receipt==(ticket.owner,"CANCELLED",b""):
                        outcome="CANCELLED"
                    else:
                        return False
                    if row[0] not in ("EMITTING",outcome):
                        return False
                    sink.commit()
                # Deliberate interruption at the cross-store boundary is a
                # diagnostic injection, not another claimed process crash.
                if interrupt_after_sink:
                    return False
                if row[0]=="EMITTING":
                    if state!="REVOKING":
                        return False
                    return self.q("UPDATE @s.release_permit SET status=%s WHERE id=%s "
                                  "AND status='EMITTING'",(outcome,ticket.permit)).rowcount==1
                return True
        except (psycopg.Error,sqlite3.Error,OSError,RuntimeError):
            return False

    def receipts(self):
        with closing(open_sink(self.path,self.identity)) as sink:
            return sink.execute("SELECT outcome,length(body) FROM receipt ORDER BY permit").fetchall()

    def cleanup(self,ticket):
        try:
            self.stop(ticket,kill=True)
        finally:
            ticket.receive.close()
            ticket.process.close()


def crash_experiment(case,phase):
    with TemporaryDirectory(prefix="rw-x02c-") as tmp:
        path=Path(tmp)/"receipt.sqlite3"
        c=CrashCandidate(case,phase,path)
        permit=c.reserve(c.issue())
        case.assertIsNotNone(permit)
        case.assertTrue(c.admit(permit))
        ticket=c.start(permit)
        case.assertIsNotNone(ticket)
        try:
            expected={"before":"CLAIMED","during":"UNCOMMITTED","after":"COMMITTED",
                      "normal":"COMMITTED"}[phase]
            case.assertEqual(c.observed(ticket),expected)
            r0=c.revoke()
            case.assertIsNone(c.reserve(c.issue()))
            case.assertFalse(c.complete())
            case.assertIsNone(c.start(permit))
            if phase!="normal":
                case.assertTrue(ticket.process.is_alive())
                case.assertFalse(c.reconcile(ticket))
                code=c.stop(ticket,kill=True)
                case.assertLess(code,0)
            else:
                code=c.stop(ticket,kill=False)
                case.assertEqual(code,0)
            case.assertFalse(c.complete())
            if phase=="after":
                # Genuine missing sink, not an invented "not delivered" result.
                saved=path.with_suffix(".held")
                path.rename(saved)
                try:
                    case.assertFalse(c.reconcile(ticket))
                    case.assertFalse(c.complete())
                finally:
                    saved.rename(path)
            # Receipt or cancellation seal persisted, then injected interruption
            # before PostgreSQL status update. Retry must reuse the same outcome.
            case.assertFalse(c.reconcile(ticket,interrupt_after_sink=True))
            case.assertFalse(c.complete())
            expected_receipt=("DELIVERED",len(BODY.encode())) if phase in ("after","normal") else ("CANCELLED",0)
            case.assertEqual(c.receipts(),[expected_receipt])
            case.assertTrue(c.reconcile(ticket))
            case.assertTrue(c.reconcile(ticket))
            case.assertTrue(c.contain())
            case.assertTrue(c.complete())
            case.assertEqual(c.state(),("REVOKED",2))
            case.assertTrue(c.reconcile(ticket))
            case.assertFalse(c.admit(permit))
            case.assertIsNone(c.start(permit))
            case.assertEqual(c.receipts(),[expected_receipt])
            with c.login("syn-b") as beta:
                case.assertEqual(c.read(beta,"syn-beta-task","syn-b"),[("synthetic:syn-beta-task",)])
            case.assertEqual(c.payload(),c.original)
            print("SEC_R2_X02C phase=%s exit=%d outcome=%s receipt_count=1 delivered_bytes=%d "
                  "r0_new_admission=DENY premature_r1=DENY retry=IDEMPOTENT "
                  "post_r1_replay=DENY unrelated=PASS integrity=PASS elapsed_ms=%.3f" %
                  (phase,code,*expected_receipt,(time.monotonic_ns()-r0)/1e6),flush=True)
            if phase=="after":
                print("SEC_R2_X02C_SINK_OUTAGE missing_sink=BLOCKED restored=PASS",flush=True)
        finally:
            c.cleanup(ticket)
