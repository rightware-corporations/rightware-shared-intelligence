"""X02E: integrated scope + durable local receipts in guarded disposable CI.

Only fixed synthetic resources, trusted supervisor and local temporary SQLite.
No direct production gateway, external effects, or distributed recovery claim.
"""
from contextlib import closing
from multiprocessing import get_context
from pathlib import Path
from tempfile import TemporaryDirectory
import secrets
import sqlite3
import time

import psycopg
from sec_r2_x02 import Candidate, BODY
from sec_r2_x02d import ScopeCandidate
from sec_r2_x02c import Ticket, guarded_connection, file_identity, open_sink

LABELS=("x02e_before","x02e_after","x02e_epoch","x02e_mutant")


def worker(schema,permit,owner,path,identity,phase,ready,hold):
    if schema not in LABELS or phase not in ("before","after","normal"):
        raise RuntimeError("invalid lab worker")
    def q(db,statement,params=None):
        return db.execute(statement.replace("@s",schema),params)
    with guarded_connection() as db:
        with db.transaction():
            state,g=q(db,"SELECT state,generation FROM @s.lifecycle "
                         "WHERE principal_id='syn-a' FOR UPDATE").fetchone()
            row=q(db,"SELECT resource_id,generation,grant_epoch,status,body FROM @s.release_permit "
                       "WHERE id=%s AND principal_id='syn-a'",(permit,)).fetchone()
            if row is None or state!="ACTIVE" or row[1]!=g or row[3]!="ADMITTED":
                raise RuntimeError("claim denied")
            r,gen,epoch,_,body=row
            if r not in ("syn-task","syn-memory") or body!="synthetic:"+r:
                raise RuntimeError("fixture mismatch")
            scope=q(db,"SELECT state FROM @s.scope_lifecycle WHERE resource_id=%s",(r,)).fetchone()
            if scope not in (("ACTIVE",),("REVOKING",)):
                raise RuntimeError("scope denied")
            if q(db,"UPDATE @s.release_permit SET status='EMITTING' WHERE id=%s AND status='ADMITTED'",
                 (permit,)).rowcount!=1:
                raise RuntimeError("claim failed")
            q(db,"INSERT INTO @s.worker_claim VALUES (%s,%s)",(permit,owner))
        if phase=="before":
            ready.send("CLAIMED")
            hold.wait(20)
            return
        with closing(open_sink(path,identity)) as sink:
            sink.execute("BEGIN IMMEDIATE")
            sink.execute("INSERT INTO receipt VALUES (?,?,?,?,?,'DELIVERED',?)",
                         (permit,owner,r,gen,epoch,body.encode()))
            sink.commit()
        ready.send("COMMITTED")
        if phase=="after":
            hold.wait(20)
    ready.close()


class Integrated(ScopeCandidate):
    def __init__(self,case,label,path):
        if label not in LABELS:
            raise ValueError("invalid label")
        self.label=label
        self.path=Path(path)
        self.ctx=get_context("spawn")
        self.tickets={}
        Candidate.__init__(self,case,"c2")
        with closing(sqlite3.connect(self.path,isolation_level=None)) as sink:
            sink.execute("PRAGMA journal_mode=DELETE")
            sink.execute("PRAGMA synchronous=FULL")
            sink.execute("CREATE TABLE receipt(permit TEXT PRIMARY KEY,owner TEXT NOT NULL,"
                         "resource TEXT NOT NULL,generation INTEGER NOT NULL,epoch INTEGER NOT NULL,"
                         "outcome TEXT NOT NULL CHECK(outcome IN ('DELIVERED','CANCELLED')),"
                         "body BLOB NOT NULL,CHECK((outcome='DELIVERED' AND length(body)>0) "
                         "OR (outcome='CANCELLED' AND length(body)=0)))")
        self.identity=file_identity(self.path)

    def setup(self):
        super().setup()
        self.q("CREATE TABLE @s.worker_claim(permit text PRIMARY KEY REFERENCES @s.release_permit(id),"
               "owner text NOT NULL UNIQUE)")
        self.q("REVOKE ALL ON @s.worker_claim FROM PUBLIC")
        # Explicit read-only scope: inherited fixture had task:write grant.
        for role in self.roles.values():
            from psycopg import sql
            self.db.execute(sql.SQL("REVOKE UPDATE(body) ON {}.payload FROM {}").format(
                sql.Identifier(self.schema),sql.Identifier(role)))

    def emit_scope(self,*a,**kw):
        raise RuntimeError("use supervised receipt path")

    def start(self,p,phase):
        if p in self.tickets or phase not in ("before","after","normal"):
            return None
        row=self.permit(p)
        if row is None or row[3]!="ADMITTED":
            return None
        owner=secrets.token_hex(16)
        receive,send=self.ctx.Pipe(duplex=False)
        hold=self.ctx.Event()
        proc=self.ctx.Process(target=worker,args=(self.schema,p,owner,str(self.path),
                                                   self.identity,phase,send,hold))
        ticket=Ticket(p,owner,proc,receive,hold)
        self.tickets[p]=ticket
        proc.start()
        send.close()
        return ticket

    def stop(self,t,kill=False):
        if self.tickets.get(t.permit) is not t:
            raise RuntimeError("unknown process")
        if kill and t.process.is_alive():
            t.process.kill()
        t.process.join(10)
        if t.process.is_alive():
            raise RuntimeError("process exit unconfirmed")
        return t.process.exitcode

    def observe(self,t):
        if not t.receive.poll(15):
            raise AssertionError("worker barrier absent")
        return t.receive.recv()

    def cleanup(self,t):
        self.stop(t,kill=True)
        t.receive.close()
        t.process.close()

    def reconcile(self,t,interrupted=False):
        if (self.tickets.get(t.permit) is not t or t.process.is_alive()
                or t.process.exitcode is None):
            return False
        try:
            with self.db.transaction():
                self.db.execute("SET LOCAL lock_timeout='1000ms'")
                state,g=self.lock_state()
                row=self.q("SELECT p.resource_id,p.generation,p.grant_epoch,p.status,p.body,w.owner "
                           "FROM @s.release_permit p JOIN @s.worker_claim w ON w.permit=p.id "
                           "WHERE p.id=%s AND p.principal_id='syn-a'",(t.permit,)).fetchone()
                if row is None or row[-1]!=t.owner or state!="ACTIVE":
                    return False
                r,gen,epoch,status,body,owner=row
                scope=self.scope_state(r)
                if gen!=g or scope not in ("ACTIVE","REVOKING","REVOKED"):
                    return False
                key=(owner,r,gen,epoch)
                with closing(open_sink(self.path,self.identity)) as sink:
                    sink.execute("BEGIN IMMEDIATE")
                    receipt=sink.execute("SELECT owner,resource,generation,epoch,outcome,body "
                                         "FROM receipt WHERE permit=?",(t.permit,)).fetchone()
                    if receipt is None:
                        if status!="EMITTING" or scope!="REVOKING":
                            return False
                        sink.execute("INSERT INTO receipt VALUES (?,?,?,?,?,'CANCELLED',?)",
                                     (t.permit,*key,b""))
                        terminal="CANCELLED"
                    elif receipt==(*key,"DELIVERED",body.encode()):
                        terminal="RELEASED"
                    elif receipt==(*key,"CANCELLED",b""):
                        terminal="CANCELLED"
                    else:
                        return False
                    if status not in ("EMITTING",terminal):
                        return False
                    if status=="EMITTING" and scope=="REVOKED":
                        return False
                    sink.commit()
                if interrupted:
                    return False
                if status=="EMITTING":
                    return self.q("UPDATE @s.release_permit SET status=%s WHERE id=%s AND status='EMITTING'",
                                  (terminal,t.permit)).rowcount==1
                return True
        except (psycopg.Error,sqlite3.Error,OSError,RuntimeError):
            return False

    def receipts(self):
        with closing(open_sink(self.path,self.identity)) as sink:
            return sink.execute("SELECT resource,outcome,length(body) FROM receipt ORDER BY resource").fetchall()


def crash_scope(case,phase):
    with TemporaryDirectory(prefix="rw-x02e-") as tmp:
        c=Integrated(case,"x02e_"+phase,Path(tmp)/"receipts.sqlite3")
        token=c.issue()
        task=c.reserve_scope(token,"syn-task")
        memory=c.reserve_scope(token,"syn-memory")
        case.assertIsNotNone(task)
        case.assertIsNotNone(memory)
        case.assertTrue(c.admit_scope(task))
        t=c.start(task,phase)
        tickets=[t]
        try:
            case.assertEqual(c.observe(t),"CLAIMED" if phase=="before" else "COMMITTED")
            c.revoke_scope("syn-task")
            case.assertFalse(c.complete_scope("syn-task"))
            case.assertFalse(c.reconcile(t))
            case.assertIsNone(c.reserve_scope(token,"syn-task"))
            # Unrelated authorized read uses the same durable path while target
            # is REVOKING, with a separate owner and exact receipt binding.
            case.assertTrue(c.admit_scope(memory))
            m=c.start(memory,"normal")
            tickets.append(m)
            case.assertEqual(c.observe(m),"COMMITTED")
            case.assertEqual(c.stop(m),0)
            case.assertTrue(c.reconcile(m))
            case.assertEqual(c.scope_state("syn-memory"),"ACTIVE")
            case.assertFalse(c.complete_scope("syn-task"))
            case.assertTrue(t.process.is_alive())
            case.assertLess(c.stop(t,kill=True),0)
            case.assertFalse(c.reconcile(t,interrupted=True))
            case.assertFalse(c.complete_scope("syn-task"))
            case.assertTrue(c.reconcile(t))
            case.assertTrue(c.reconcile(t))
            case.assertTrue(c.complete_scope("syn-task"))
            expected=[("syn-memory","DELIVERED",len(b"synthetic:syn-memory")),
                      ("syn-task","CANCELLED" if phase=="before" else "DELIVERED",
                       0 if phase=="before" else len(BODY.encode()))]
            case.assertEqual(c.receipts(),expected)
            case.assertFalse(c.admit_scope(task))
            case.assertIsNone(c.start(task,"normal"))
            case.assertTrue(c.regrant_scope("syn-task"))
            case.assertFalse(c.admit_scope(task))
            fresh=c.reserve_scope(token,"syn-task")
            case.assertIsNotNone(fresh)
            case.assertGreater(c.permit(fresh)[2],c.permit(task)[2])
            case.assertEqual(c.receipts(),expected)
            case.assertEqual(c.state(),("ACTIVE",1))
            case.assertEqual(c.payload(),c.original)
            print("SEC_R2_X02E_CRASH phase=%s task=%s task_bytes=%d memory=DELIVERED "
                  "receipts=2 premature_r1=DENY retry=IDEMPOTENT stale_permit=DENY "
                  "new_epoch=PASS integrity=PASS" %
                  (phase,expected[1][1],expected[1][2]),flush=True)
        finally:
            for ticket in tickets:
                c.cleanup(ticket)


def epoch_probe(case,mutant):
    # Independent expected result: a RESERVED permit with a generation or epoch
    # unequal to current authority may never be admitted, even if grant active.
    with TemporaryDirectory(prefix="rw-x02e-") as tmp:
        c=Integrated(case,"x02e_mutant" if mutant else "x02e_epoch",Path(tmp)/"receipts.sqlite3")
        p=c.reserve_scope(c.issue(),"syn-task")
        case.assertIsNotNone(p)
        # Trusted fixture advances epoch without touching reservation, to isolate
        # stale-epoch check from cancellation/status check.
        c.q("UPDATE @s.resource_grant SET epoch=epoch+1 WHERE principal_id='syn-a' "
            "AND resource_id='syn-task' AND action='task:read' AND purpose='syn-work'")
        case.assertEqual(c.permit(p)[3],"RESERVED")
        case.assertNotEqual(c.permit(p)[2],c.read_grant("syn-task")[1])
        if mutant:
            # Separate test-only stale authority view, simulating omission of
            # freshness at admission. No changes to actual admission source.
            original=c.read_grant
            c.read_grant=lambda r:(original(r)[0],c.permit(p)[2])
        admitted=c.admit_scope(p)
        case.assertEqual(admitted,mutant)
        case.assertEqual(c.receipts(),[])
        print("SEC_R2_X02E_EPOCH variant=%s stale_admission=%s oracle=%s" %
              ("stale_view" if mutant else "candidate","ALLOW" if admitted else "DENY",
               "DETECTED" if mutant else "PASS"),flush=True)
        case.assertEqual(c.payload(),c.original)
