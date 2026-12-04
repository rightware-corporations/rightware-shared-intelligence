# SI-MH-0115 — X02D selective revocation and buffered data evidence

2026-12-04 Africa/Maputo. Executed commit 0c4b052c7442b2fe269ed5aeeeb8e9e7a62f62d6. [CI 47311675814](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/47311675814) / [A2 job 144968355123](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/47311675814/job/144968355123). PostgreSQL 16.16, marked disposable instance, A2 46 tests in 10.678s SUCCESS. Four additional experiments. Classification PARTIAL; full X02 security gate NOT ACHIEVED.

## Findings
- X02D-01: actual holdable cursor and previously fetched client-side result remained available after scope R0; fresh target query denied, unrelated memory allowed. This is a counterexample to retroactive revocation, not evidence of a new SQL authorization after R0. R1 blocked while direct session open even after cursor close; after session close R1 passed. Fresh connection still denies target and allows unrelated memory. Already disclosed copies cannot be recalled.
- X02D-02: exact target reserved permit cancelled, memory permit preserved and released, identity stayed active. Scope R1 passed and regrant advanced grant epoch; stale permit denied. New explicit authorization successfully released target. Only fixed synthetic read grants tested.
- X02D-03: deterministic independent-connection ordering confirmed scope R0 denies new target admission, premature R1 denied, memory release allowed, earlier admitted target release allowed before R1 and replay denied afterwards. Individual elapsed sample 7.445 ms, not SLA.
- X02D-04: simulated uncertain local target delivery leaves scope REVOKING; R1, regrant and replay denied, unrelated memory continues. Integrity preserved. Not actual durable scope reconciliation; X02C's receipt mechanism is not integrated here.

## Raw sanitized evidence
```
2026-12-04T10:00:03.5724818Z G04_A2_GUARD_PASS postgres_version_num=160016
2026-12-04T10:00:13.6377644Z SEC_R2_X02D_CURSOR holdable_after_r0=ALLOW client_buffer_after_r0=AVAILABLE fresh_target=DENY memory=ALLOW r1_open_session=BLOCKED r1_closed_session=PASS integrity=PASS
2026-12-04T10:00:13.8444293Z SEC_R2_X02D_SCOPE target_cancelled=PASS memory_release=PASS identity_active=PASS scope_r1=PASS stale_permit=DENY new_epoch=PASS integrity=PASS
2026-12-04T10:00:14.0087846Z SEC_R2_X02D_RACE independent_connections=true scope_r0=PASS premature_r1=DENY unrelated_memory=ALLOW admitted_release=ALLOW post_r1_replay=DENY elapsed_ms=7.445
2026-12-04T10:00:14.2413433Z SEC_R2_X02D_UNKNOWN scope_r1=BLOCKED regrant=DENY replay=DENY unrelated_memory=ALLOW integrity=PASS
2026-12-04T10:00:14.2427586Z Ran 46 tests in 10.678s
2026-12-04T10:00:14.2428845Z OK
```
Other jobs at recording: real-mcp-mem0 144968354859 in_progress/PENDING; synthetic-signed-credentials 144968354997 completed/success; e1-04-offline-browser-smoke 144968355021 completed/success; g04-a2-real-postgres-isolation 144968355123 completed/success.

## Limitations and next gate
All four tests are executed in separate synthetic schemas with trusted bootstrap; no production or external clients. Scope R1 conservatively requires all direct sessions of the affected principal to close, even if unrelated scope only. This may delay completion and is not a general proof of concurrent authentication containment. Existing admitted releases are intentionally allowed before R1 under approved bounded policy; no guarantee of recall of prior buffers. Registry is a fixed two-resource read fixture with volatile sink, not a generalized authorization engine. No actual writes, cluster outage, lost supervisor recovery, arbitrary cursor lifecycle, integrated durable scope release, representative performance or independent review. No source changes in evidence commit. C0 and prior variants, workflow, existing migrations, Core, LEARN, MCP and main remain intact. Original G04/E1 gates unchanged.

Recommendation: consolidate X02 into a finite acceptance matrix before extending further. Next bounded X02E compare an integrated candidate combining scope lifecycle and durable receipt recovery; add independent negative oracle and selected mutation checks for admission/epoch/completion; report any outstanding gaps as explicit blockers rather than claiming full gate. No MCP or production release. Both handoffs updated.