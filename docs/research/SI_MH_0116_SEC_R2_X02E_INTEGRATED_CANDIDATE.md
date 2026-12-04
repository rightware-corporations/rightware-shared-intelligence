# SI-MH-0116 — X02E integrated candidate and finite acceptance matrix

2026-12-04 Africa/Maputo. Base 2f031e1b860f639a710e68c0c785dc85c0a1122e. Continuation of approved X02 lab. CI 47311675814 all jobs SUCCESS, 356 Core (21.796s), 98 A1 (0.874s), 46 A2 (10.678s), browser and integration PASS. SI-MH-0115 documentation CI status not promoted here. New test-only integrated scope/recovery fixture; 50 expected A2 tests, CI PENDING. C0 and X01/X02/B/C/D enforcement untouched. No Core, migrations, workflow, main, MCP, LEARN or production changes.

## Candidate
Compose unchanged scope lifecycle/epoch and READ COMMITTED RLS from X02D with supervised process exit and unique durable local SQLite receipt pattern from X02C. Receipt binds permit, owner, exact resource, principal generation, grant epoch, outcome and payload. Actual independent spawned process, separate PostgreSQL and SQLite connections; trusted bootstrap only. Revoke target scope without disabling principal; another authorized scope can deliver durably while target REVOKING. Claim and EMITTING persisted before sink; proven child exit and exact identified sink required for reconciliation; cancellation seal or delivered receipt; no replay after terminal permit; regrant advances epoch. Normal memory path reconciles under ACTIVE, target cancellation only REVOKING. Inherited volatile emit disabled; column UPDATE revoked in candidate read-only fixture. No generalized principal-wide crash integration, lost supervisor recovery or network recipient semantics. No arbitrary SQL/role inputs. R1 retains conservative direct-session restriction; auth-in-progress race not proven. Cross-store recovery injection is not actual supervisor crash.

## Frozen new tests
47 kill target after claim before sink, unrelated memory durable delivery during target revocation, cancellation seal, no false R1, retry and epoch regrant. 48 kill target after sink commit, exact durable delivery once, same memory/regrant controls. 49 independent stale-epoch oracle with active grant and RESERVED permit, expect deny. 50 separate stale authority view injection makes same oracle observe unauthorized admission; no actual payload release, not source mutation coverage. Prior X02B omitted isolation policy mutation remains recorded. Exact receipts and payload integrity asserted, no performance claim.

## Finite acceptance matrix against SI-MH-0107 (before new execution)
| Family | Evidence | Remaining blocker / exit |
|---|---|---|
| X02-01 | positive controls C1/C2/B/C/D PASS | integrated positive pending |
| X02-02 | signed/fresh-session denial; old snapshots counterexample then restricted isolation | direct auth-in-progress race; broker-only authority not proven |
| X02-03 | selective scope/regrant and unrelated activity PASS | durable integration 47–48 pending |
| X02-04 | deterministic independent barriers B/D | broader ordering, cursor/transport confinement and multi-principal tests pending |
| X02-05 | lock timeout, closed connection, worker death, unavailable sink | lost supervisor, cluster outage and recovery remain NOT_RUN |
| X02-06 | stale generation/password/permit denial | independent stale epoch probe pending; multi-principal stress pending |
| X02-07 | omitted isolation policy detected | stale view oracle pending; actual admission/completion source mutants not yet run |
| X02-08 | payload integrity and restricted role tests | audit completeness, representative workload, independent review pending |

Gate NOT ACHIEVED. Do not silently redefine global R0/R1 or promote an isolated candidate to production. Next after actual CI: consolidate observed matrix and prioritize remaining blockers; avoid endless variant proliferation. Original 28 formal G04 oracles unchanged, E1_DATA_READY REVIEW_REQUIRED. Both handoffs updated.