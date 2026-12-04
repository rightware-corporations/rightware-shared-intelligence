# SI-MH-0109 — SEC-R2-X02 initial observed evidence

Recorded 2026-12-04 Africa/Maputo. Executed 2026-11-24. Operator approved SI-MH-0107; executed SI-MH-0108 3617e85b19ea530b532805ec912ec44c679d1024. Previous evidence publication blocked by tool-call limit; now reconciled. [CI 45443794055](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/45443794055) completed SUCCESS all four jobs. Core 138621863379 356 tests (21.755s), HANDOFF_POLICY_PASS, WORK03B_R1C_BOUND_LEASE_RECOVERY_E2E_PASS and WORK02D_FULL_MCP_REAL_MEM0_E2E_PASS; A1 138621864354 98 tests (1.272s); A2 138621864176 34 tests (7.383s), PG16.16; browser 138621864162 PASS, science gate REVIEW_REQUIRED.

## Observed
- Both C1 and C1+C2: positive and privilege controls PASS, new signed request DENY, fresh direct login DENY, existing session fresh transaction DENY after R0; prior REPEATABLE READ snapshot ALLOW. This is a counterexample to broad R0 coverage across direct-login statements. Termination observed successful; no concurrent authentication-in-progress proof.
- C1 buffered release after R0: 1 release, 18 synthetic bytes. No R1 mechanism.
- C1+C2: reserved permit canceled, R1 blocked until old session contained, one measured R1-R0 interval 253.100ms. Previously admitted bounded release before R1 permitted under approved contract. Uncertain delivery EMITTING blocks R1, replay and new admission denied; 2 sink releases, 36 bytes across admitted and uncertain cases, not post-R1 releases.
- Both old credential generation denied, unrelated identity and integrity PASS. Same disposable cluster with distinct schemas/logins; trusted bootstrap is not production least-privilege broker.
- C0 and X01 remain reference; diagnostic PASS is not security PASS. X02-01 exercised; X02-02/03/04/05/06/08 partial; X02-07 NOT_RUN. Actual process termination/outage recovery, complete concurrent barriers, mutation and performance workload pending. No SLA or architecture winner.

## Sanitized markers
```
SEC_R2_X02_R0 variant=c1 new_signed=DENY fresh_login=DENY existing_fresh=DENY stale_snapshot=ALLOW
SEC_R2_X02_SUMMARY variant=c1 sink_releases=1 sink_bytes=18 old_generation=DENY unrelated=PASS integrity=PASS
SEC_R2_X02_R0 variant=c2 new_signed=DENY fresh_login=DENY existing_fresh=DENY stale_snapshot=ALLOW
SEC_R2_X02_R1 variant=c2 contained=true reserved_cancelled=true elapsed_ms=253.100
SEC_R2_X02_UNCERTAIN variant=c2 r1=BLOCKED replay=DENY new_admission=DENY
SEC_R2_X02_SUMMARY variant=c2 sink_releases=2 sink_bytes=36 old_generation=DENY unrelated=PASS integrity=PASS
Ran 34 tests in 7.383s
```

Status PARTIAL / SECURITY GATE NOT ACHIEVED. Docs-only record; no changes to Core, migrations, workflow, MCP, LEARN, main or original 28 G04 oracles. E1_DATA_READY REVIEW_REQUIRED. Next X02B investigate transaction isolation and containment in new separate candidate fixture. No operational release.