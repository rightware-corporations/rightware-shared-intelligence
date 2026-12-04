# SI-MH-0113 — X02C observed worker crash and durable sink recovery evidence

2026-12-04 Africa/Maputo. Executed commit 12f161e1e5abc21cdb44e87509a947e64697d55c; [CI 47310085388](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/47310085388) [A2 job 144962908018](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/47310085388/job/144962908018). PostgreSQL 16.16, disposable guard PASS. 42 tests in 14.158s; A2 job SUCCESS. Four new scenarios, three actual supervised child processes terminated with exit -9 (SIGKILL), one normal exit 0. Classification: verified partial experiment, full X02 security gate NOT ACHIEVED.

## Observations
| Phase | Process exit | Durable outcome | Receipt count | Delivered bytes | R0-to-R1 scenario elapsed ms |
|---|---:|---|---:|---:|---:|
| before sink write | -9 | CANCELLED | 1 | 0 | 58.079 |
| uncommitted sink transaction | -9 | CANCELLED | 1 | 0 | 58.628 |
| after sink commit | -9 | DELIVERED | 1 | 18 | 59.524 |
| normal worker exit | 0 | DELIVERED | 1 | 18 | 87.100 |

All four deny new admission after R0 and premature R1, reconcile the same receipt idempotently, reject tested post-R1 permit replay, preserve unrelated tenant reads and payload baseline. After-commit case physically renames the exclusive SQLite file; missing sink blocks reconciliation and R1, restoration of the same file permits completion. Durable cancellation seal prevents later insertion with the same permit in the tested controlled path. The interruption after sink seal before PG terminal status is a deliberate injected return, not a fourth process kill. Local process supervision and persistent owner binding required; no claim of recovery after supervisor loss, independent distributed owner fencing or compromised bootstrap. SQLite receipt is local synthetic delivery, not external client receipt or arbitrary side effects. Exact one local receipt per tested operation, not distributed exactly-once. Four timings are individual scenarios, not distribution or SLA. Worker admission is fixed fixture, no production broker.

## Sanitized actual markers
```
2026-12-04T09:49:39.4045048Z G04_A2_GUARD_PASS postgres_version_num=160016
2026-12-04T09:49:52.0044108Z SEC_R2_X02C phase=before exit=-9 outcome=CANCELLED receipt_count=1 delivered_bytes=0 r0_new_admission=DENY premature_r1=DENY retry=IDEMPOTENT post_r1_replay=DENY unrelated=PASS integrity=PASS elapsed_ms=58.079
2026-12-04T09:49:52.5406173Z SEC_R2_X02C phase=during exit=-9 outcome=CANCELLED receipt_count=1 delivered_bytes=0 r0_new_admission=DENY premature_r1=DENY retry=IDEMPOTENT post_r1_replay=DENY unrelated=PASS integrity=PASS elapsed_ms=58.628
2026-12-04T09:49:53.0079094Z SEC_R2_X02C phase=after exit=-9 outcome=DELIVERED receipt_count=1 delivered_bytes=18 r0_new_admission=DENY premature_r1=DENY retry=IDEMPOTENT post_r1_replay=DENY unrelated=PASS integrity=PASS elapsed_ms=59.524
2026-12-04T09:49:53.0080421Z SEC_R2_X02C_SINK_OUTAGE missing_sink=BLOCKED restored=PASS
2026-12-04T09:49:53.5502359Z SEC_R2_X02C phase=normal exit=0 outcome=DELIVERED receipt_count=1 delivered_bytes=18 r0_new_admission=DENY premature_r1=DENY retry=IDEMPOTENT post_r1_replay=DENY unrelated=PASS integrity=PASS elapsed_ms=87.100
2026-12-04T09:49:53.5512014Z Ran 42 tests in 14.158s
2026-12-04T09:49:53.5512354Z OK
```
Other jobs at evidence publication: g04-a2-real-postgres-isolation 144962908018 completed/success; real-mcp-mem0 144962908303 in_progress/PENDING; synthetic-signed-credentials 144962908354 completed/success; e1-04-offline-browser-smoke 144962908488 completed/success.

## Remaining gaps
Actual supervisor/process-control-plane loss, cluster outage, concurrent authentication/session race, cursor/buffer boundary, selective grant R1, broader mutation adequacy, multi-principal concurrent workload and independent review remain open. No new production or write path, MCP, LEARN, original 28 G04 oracles or E1 gate changes. Evidence commit docs-only. Next bounded X02D evaluate buffered/cursor release and scope-level revocation, with explicit release boundary; consolidate acceptance gaps before new architecture or release. No deployment or full gate promotion.