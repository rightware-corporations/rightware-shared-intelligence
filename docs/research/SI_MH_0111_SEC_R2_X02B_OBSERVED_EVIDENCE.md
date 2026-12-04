# SI-MH-0111 — X02B observed evidence

2026-12-04 Africa/Maputo. Executed commit 4a90774ee54cd249aa0a4fe2a62b600e8e906bd2, [CI 47308731246](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/47308731246) [A2 job 144958295508](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/47308731246/job/144958295508). PostgreSQL 16.16, guarded disposable instance. 38 tests in 8.940s; diagnostic suite SUCCESS. Classification: verified partial experiment, full security gate NOT ACHIEVED.

## Findings
- New C2-B restrictive policy permits ordinary authorized READ COMMITTED; rejects REPEATABLE READ, SERIALIZABLE and READ UNCOMMITTED in tested scope. Existing READ COMMITTED transaction's new statement after committed R0 denies; unrelated positive and R1 pass. This is not proof that all old cursors, in-flight statements, sessions or delivery paths are contained at R0.
- Separate omitted-policy mutant reproduces one row in each of three blocked isolation modes, detected by same oracle. One selected mutation, not comprehensive mutation adequacy.
- Independent control connections and threads, deterministic ADMITTED barrier: new admission denied after R0, premature R1 denied, admitted bounded release before R1 allowed, after R1 same permit replay denied. One local sink release, 18 synthetic bytes; no external transport.
- Real lock timeout denies reservation, no permit; actual closed connection denies reserve and fails completion without false positive acknowledgement; control connection recovery and containment pass. Not process-death recovery or cluster-wide outage.
- Individual timings 50.459 ms containment, 6.925 ms release scenario and 1001.368 ms lock timeout; not latency distributions, production SLA or comparable throughput. Full X02 remains partial: additional concurrency orderings, stale cursors/streaming, actual process death and uncertain delivery reconciliation, selective grant containment, wider mutation suite, performance and independent review NOT_RUN.

## Sanitized markers
```
2026-12-04T09:40:59.2036239Z G04_A2_GUARD_PASS postgres_version_num=160016
2026-12-04T09:41:06.4151134Z SEC_R2_X02B_SETUP label=x02b_iso restrictive=true
2026-12-04T09:41:06.5382767Z SEC_R2_X02B_ISOLATION rc_positive=PASS rc_old_after_r0=DENY rr=DENY serializable=DENY ru=DENY unrelated=PASS r1=PASS elapsed_ms=50.459
2026-12-04T09:41:06.6591144Z SEC_R2_X02B_SETUP label=x02b_mutant restrictive=false
2026-12-04T09:41:06.7645884Z SEC_R2_X02B_MUTATION isolation_policy_omitted=DETECTED rr_rows=1 serializable_rows=1 ru_rows=1 integrity=PASS
2026-12-04T09:41:06.9201635Z SEC_R2_X02B_SETUP label=x02b_race restrictive=true
2026-12-04T09:41:06.9646036Z SEC_R2_X02B_RACE independent_connections=true barrier=ADMITTED r0_new_admission=DENY premature_r1=DENY admitted_release=ALLOW post_r1_replay=DENY sink_releases=1 sink_bytes=18 elapsed_ms=6.925
2026-12-04T09:41:07.0864364Z SEC_R2_X02B_SETUP label=x02b_failure restrictive=true
2026-12-04T09:41:08.1341801Z SEC_R2_X02B_FAILURE lock_timeout=DENY no_permit=PASS closed_connection=DENY no_false_ack=PASS recovery=PASS elapsed_ms=1001.368
2026-12-04T09:41:08.1345516Z Ran 38 tests in 8.940s
2026-12-04T09:41:08.1346202Z OK
```
Other workflow jobs at evidence publication: real-mcp-mem0 144958294927 in_progress/PENDING; e1-04-offline-browser-smoke 144958295360 completed/success; synthetic-signed-credentials 144958295490 completed/success; g04-a2-real-postgres-isolation 144958295508 completed/success.
No changes to C0, X01, original C1/C2 enforcement, existing migrations, runtime, workflow, MCP, LEARN, main. Evidence documentation only; earlier SI-MH-0109 evidence now preserved. Original 28 G04 oracles unchanged; E1_DATA_READY REVIEW_REQUIRED. No winner, no release. Next X02C controlled worker termination/recovery and uncertain delivery reconciliation; define exact sink ownership and durable outcome before proceeding. Own CI pending.
