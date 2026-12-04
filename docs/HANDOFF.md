# RIGHTWARE Shared Intelligence — CURRENT HANDOFF

**Refreshed:** 2026-11-24 (Africa/Maputo); checkpoint SI-MH-0116 · **Source of historical truth:** [HANDOFF_MASTER.md](HANDOFF_MASTER.md) · **Policy:** [HANDOFF_POLICY.md](HANDOFF_POLICY.md)

## SIC document registry (SI-MH-0072)
- [Dossier SIC](SIC_SHARED_INTELLIGENCE_CORE/README.md): cronologia, recovery, 40 ficheiros Git existentes verificados, 10 referências externas por SHA, scorecards e custódia. **Não** é nova autoridade além de CURRENT/MASTER. A chave privada, os ZIPs Kaggle brutos e o gold plaintext continuam fora do Git público.

## Immediate recovery
- Repository: https://github.com/rightware-corporations/rightware-shared-intelligence
- Active development branch: **develop**. Created from verified WORK-02D code+docs commit **6345fb4f6238ecea2d376e82b659238d4684f30f**; current branch head must always be fetched at the start of a new task.
- Stable release branch: **main**, SHA **87c3351055aaf58d37f233dbc96eaa8f0b749c5c** (only initial README). main is NOT a tested deployment/release of the shared intelligence service.
- All new work directly in develop; main only receives an explicitly approved release. Historical feat/docs branches and six Draft PRs are retained as forensic anchors until safely reconciled. **Do not delete them or merge automatically.**
- MASTER entry SI-MH-0001 reconstructs WORK-00 -> WORK-02D. SI-MH-0002 records the operator's two-branch + per-output handoff decisions.

## Current implemented scope
- Python package em `backend/rightware_si/` (import `rightware_si`): PostgreSQL task/handoff lifecycle, project grants, bearer auth FastAPI, MCP stdio, Mem0 contextual e integração de laboratório.
- Database em `database/migrations/`: SQL 0001 tarefas/grants, 0002 API credentials, 0003 limpeza de lease tokens (bytes preservados nesta mudança).
- Memory engine: Mem0 OSS pinned submodule vendor/mem0 SHA f1791daa86d469249c9b002f62644d58a1eb96a0, Ollama local all-minilm embeddings + pgvector in test.
- NO frontend application or deployment infrastructure ready yet. NO Jarvis/PULSE production integration. NO model training, no global approved-decision engine.

## Last verified tests and status
- WORK-02D code base SHA 6345fb4f6238ecea2d376e82b659238d4684f30f: Actions https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43109095085 **SUCCESS**.
- 48/48 unit+PostgreSQL/REST/MCP tests PASS; separate real MCP subprocess -> REST auth -> PostgreSQL task/grants -> real Mem0 OSS -> Ollama local embeddings -> pgvector E2E PASS. Synthetic data only.
- Corrected fail runs: 43107788463 and 43108113909. Preserve these failures and fixes in evidence, not delete history.
- Primeira execução de DEVELOP para a política e base WORK-02D: [Actions run 43119271001](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43119271001) **SUCCESS**: HANDOFF_POLICY_PASS (ambos os docs editados no commit), **51/51 testes PASS** e E2E real MCP/REST/PostgreSQL/Mem0/Ollama PASS. Código+docs verificados em commit fb59750191a50c605ef828c1d726f4bad29c811c.

## Official operator decisions (2026-11-12)
1. Only develop (building/testing) and main (approved stable release) as ongoing working branches.
2. Every technical output/checkpoint must be durable: append MASTER, refresh CURRENT HANDOFF and commit alongside output. Research conclusions, blocked work and test failures count as outputs.
3. Preserving future work in docs is mandatory to survive loss of the chat. Use history and SHA, not chat session as the source of truth.

## Unresolved risks
- Repository is public; no private memories, keys, tokens, personal data or CI secrets may be committed.
- Lease-token idempotency secrecy improved in WORK-02D, but a lost response still requires recovery/reassignment policy.
- Workload identity/OIDC, TLS for remote clients, rate limits, resource-level grants, memory retention/deletion, event outbox and independent security review remain unimplemented.
- Embedding model tag not immutable; vendor MCP hosts and actual Jarvis staging require separate test; no production readiness claim.
- Existing six Draft PRs + historical branches need careful inventory/archival before deletion. GitHub branch protections and separate backup/restore remain unconfigured.

## WORK-03A R1 — Reestruturação validada em laboratório
- Parent HEAD actual de `develop`: `6c257ff70b5ac961b455cc23fb96a6676e575939`. A pesquisa SI-RD-01 e SI-MH-0004 estão preservados.
- 11 blobs Python movidos para `backend/rightware_si/`, 3 SQL para `database/migrations/`, 3 requisitos para `backend/requirements/`, **17/17 hashes de blob iguais**.
- `pyproject.toml` ajustado; `.github/workflows/ci.yml` único workflow actual; testes de layout novos. `frontend/` e `infrastructure/` contêm documentação, **não** aplicações/deployments.
- `docs/ARCHITECTURE.md`, `README.md` e `docs/work03a/RESTRUCTURE_MANIFEST.md` descrevem o estado actual. **CI 43121657190 SUCCESS (55/55 testes + E2E real)** para o código reorganizado; evidência completa em `docs/work03a/EVIDENCE.md`.
- `main`, vendor Mem0, Jarvis, PULSE e seis Draft PRs não alterados. Continuar a investigação SI-RD-02 sem transformar hipóteses em decisões oficiais.

## Investigation checkpoint SI-RD-01 (documentation only)
- [Research dossier](research/SI_RD_01_TECH_LANDSCAPE_2026-11-12.md): review of Mem0, Hindsight, Graphiti/Zep, Letta, LangGraph, Temporal, A2A, simple PostgreSQL/FTS baseline; verified issue statuses vs vendor claims; community success/failure patterns; proposed differential hypotheses.
- No new benchmarks run, no runtime/DB/Jarvis changes, no commercial advantage validated. Source URLs and experimental method in dossier.
- Baseline used for this research checkpoint: develop@521961dd681d55b86cadef823f61243e176b15da; CI run 43119637429 SUCCESS (pre-existing runtime), new documentation CI PENDING after commit.
- Proposed next research task: **SI-RD-02**, inspect source/license/versions per technology, then build synthetic memory+continuity benchmark with identical conditions.

## SI-RD-02 — Pesquisa de engenharia concluída documentalmente (sem benchmark executado)
- Dossier [SOURCE_CODE_MATRIX](research/SI_RD_02_SOURCE_CODE_MATRIX_2026-11-12.md), [BENCHMARK_CONTRACT](research/SI_RD_02_BENCHMARK_CONTRACT.md) e [18 fixtures sintéticas](research/fixtures/SI_RD_02_cases_v1.jsonl). Checkpoint SI-MH-0007.
- Código/documentação de sete fornecedores lidos com SHA e licença principal identificados; classificação REUSE/EVALUATE/LEARN. Matriz não constitui aprovação de licenças transitivas ou desempenho.
- A investigação indica que Hindsight já possui memory defense/validação, Graphiti temporal edges, Letta Git-backed memory; Mem0 pinned é ADD-only/hybrid e não inclui graph OSS. Diferença comercial ainda HIPÓTESE.
- Fixture validada estruturalmente: 18 JSONL objectos (6 memory, 6 continuity, 6 security), IDs únicos, oracles. Nenhum benchmark foi executado, nenhuma integração mudou.
- CI do commit SI-RD-02: PENDENTE, deve ser consultado e registado em checkpoint posterior; último CI consolidado verificado foi WORK-03A 43121657190 SUCCESS (55 testes + E2E).
- Próximo gate recomendado: SI-RD-03 isolated benchmark harness (baseline PostgreSQL vs Mem0/Hindsight, Graphiti temporal depois), sem alterar o runtime/ produção.

## SI-FG-01 — Auditoria de fecho funcional (documental)
- Relatório: [SI_FG_01_FUNCTIONAL_GAP_AUDIT_2026-11-12.md](product/SI_FG_01_FUNCTIONAL_GAP_AUDIT_2026-11-12.md). Base de auditoria `develop@5787579f3b2b936e049d386488bb9671778bae52`; não houve alteração de runtime.
- Prova actual de laboratório: PostgreSQL/REST/MCP/Mem0/Ollama sintéticos PASS; **não é o produto integral da visão**.
- Lacunas prioritárias: observação e memória autorizadas, context snapshot, `resume` após crash/restart, handoffs com artefactos, verificação/decisão/approval, memory lifecycle, outbox, Jarvis staging.
- **RECOMENDAÇÃO:** WORK-03B R0 Functional Contract Closure **antes** do deployment; R1 jornada real de continuidade, R2 trust/lifecycle e só depois staging/infra. A aprovação formal desse roadmap ainda cabe ao operador.
- A pesquisa SI-RD-02 continua documental (18 oracles sintéticos; nenhum benchmark concluído); SI-RD-03 permanece avaliação de fornecedores separada.
- **SI-FG-01 commit `12ea7c3b299b5a84b0d1a96d59a4c78401cbe40b` validado:** [Actions 43151016529](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43151016529) SUCCESS: HANDOFF_POLICY_PASS, **55/55 testes PASS e E2E sintético real PASS**. A documentação evidencia as lacunas; não entrega funcionalidades ausentes.

## SI-RD-02E — Triagem da investigação externa Perplexity (PDF, 11 páginas)
- [Dossier da triagem](research/SI_RD_02_EXTERNAL_PERPLEXITY_TRIAGE_2026-11-12.md): fonte externa PARCIAL, sem acesso ao repo RIGHTWARE; fact-check GitHub/arxiv, confronto SI-RD-02/SI-FG-01, 3 erros de aritmética no top-10, Kuzu arquivado, SoMem/DBOS e caminhos experimentais.
- **Nenhuma tecnologia adoptada, dependência alterada ou benchmark executado.** Documento é investigação, não decisão oficial de produto.
- Hipótese principal permanece UC-CORE-01 (transferência entre dois agentes com contexto autorizado, evidência independente e recuperação sem efeitos externos duplicados); manter WORK-03B R0 antes de produção, SI-RD-03 como laboratório isolado.
- Parent anterior `develop@7b719f7411cc7da042faae70c3f5198c4d8a0fc3` tem CI SUCCESS run 43151308140; CI deste novo commit documental PENDENTE. MASTER checkpoint SI-MH-0010.

## WORK-03B R0 — Functional Contract Closure (DRAFT / CI PENDENTE)
- [Functional contract](work03b/WORK03B_R0_FUNCTIONAL_CONTRACT.md), [machine-readable contract](work03b/UC_CORE_01_CONTRACT.json), [M01-M18 acceptance crosswalk](work03b/UC_CORE_01_ACCEPTANCE.md), `tests/test_work03b_contract.py`.
- UC-CORE-01: Agent A context-write/checkpoint -> release/handoff -> Agent B independent new-process `resume` -> `IN_REVIEW` evidence -> external verifier + authorized reviewer DONE; separated permissions and revoked-scope checks.
- Inventariados **10 endpoints protegidos existentes** e **7 endpoints propostos**, sem reivindicar novas APIs funcionais. **14 passos de cenário** e **18 critérios originais**, todos PENDING_FULL_E2E, sem produto completo.
- Os 5 testes estáticos novos verificam inventário API real por AST, IDs e oráculos, distinção de rotas não implementadas, sequenciamento, protecções/semântica 409 de segredo. Não demonstram execução da jornada.
- Base `develop@4c6f90feccccb30fa7a6aadb83512f18f50dfdac`: CI 43152798777 SUCCESS para código existente. CI novo após o commit **PENDENTE**.
- Sem mudanças de backend, DB, Mem0/vendor, model inference, Jarvis/PULSE, `main`, PRs ou deployment.
- Ratificação do operador para schema, direitos, MCP-write e política de recuperação de leases continua ABERTA antes do R1.

## WORK-03B R0 — CI REAL VALIDADO
- [Evidence](work03b/EVIDENCE_R0.md) para `develop@c32ab1e7f4b72a27da6c005d04e6825bed62f76e`: Actions [43154026213](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43154026213) SUCCESS; **60/60 testes PASS**, cinco novos testes estáticos do contrato e E2E real **existente** MCP/REST/PostgreSQL/Mem0/Ollama PASS com dados sintéticos.
- R0 contract/schema, M01–M18, 14 passos continuam DRAFT/propósitos, não implementações completas; R1/R2 e ratificação OPEN. Entrada MASTER SI-MH-0012; novo commit de evidência tem CI PENDENTE.

## WORK-03B R0B — Princípio operacional da visão (PROPOSTA)
- Dossier [Blueprint produto](product/work03b/README.md): 7 documentos sobre funcionamento, bounded contexts, autoridade PostgreSQL, Mem0 substituível, Observations/Checkpoint/ContinuationPackage, handoff, resume, verificação, privacidade, risco e research reuse.
- **O contrato canónico continua em `docs/work03b/UC_CORE_01_CONTRACT.json`** (10 APIs actuais, 7 candidatas, 14 passos, 18 aceitação M01–M18); os restantes endpoints e passos UX do blueprint são backlog, não duas especificações concorrentes.
- Referência em `docs/ARCHITECTURE.md`; nenhum novo backend/migration/teste de produto foi implementado. Estado: R0B conceptual, não aprovado para produção.
- **WORK-03B R0B commit `387d489b26a1363ec017b9b8eadb3b572008aa2d` validado:** [Actions 43154792920](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43154792920) SUCCESS — handoff gate, 3 migrations, 60/60 testes e E2E real sintético MCP/REST/PostgreSQL/Mem0/Ollama PASS. O blueprint é só arquitetura, não novo código de produto. Esta adenda documental precisará do próprio CI.
- Próximo trabalho proposto: rever/ratificar ownership e permissões; iniciar WORK-03B R1A autorizado (Observation/AgentRun/SourceRef); depois checkpoint/resume em dois processos. Não tocar no Jarvis em produção.

## WORK-03B R1A — Operational Continuity Foundation (IMPLEMENTADO; CI PENDENTE)
- Base de código: `develop@ad1bc5dcf604bf3fed58846a5fed29ca8fa39917` validada anteriormente em [Actions 43155153394](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43155153394): 60/60 testes e real Mem0/MCP smoke PASS (dados sintéticos).
- **Neste novo commit:** SQL 0004; backend `continuity.py`; 4 rotas REST autenticadas para run/source/observation/list; 8 testes reais novos + 1 gate de contrato; CI migra 0004. O task.version continua inalterado nos asserts; si_continuity_events guarda referências e sequência independente.
- **Novo contrato:** 14 rotas implementadas, 6 propostas, M02 R1A_LAB_PARTIAL; M01–M18 todos PENDING_FULL_E2E. Ver [R1A_IMPLEMENTATION.md](work03b/R1A_IMPLEMENTATION.md).
- **R1A validado em laboratório:** `develop@538eb1b67628e8a0905b6511da9fddf9f0d1313c`, [Actions 43157921966](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43157921966) **SUCCESS** — SQL 0001–0004 MIGRATION_PASS, **69/69 testes PASS**, E2E anterior real MCP/REST/PostgreSQL/Mem0/Ollama PASS (synthetic). Documento detalhado [R1A_EVIDENCE.md](work03b/R1A_EVIDENCE.md). Este commit documental requer validação CI própria.
- Sem alterações a `main`, Jarvis/PULSE, vendor Mem0, produção, deployment ou MCP write tools. Não foram implementados checkpoint/resume, memória persistente por outbox, verificador, decisão DONE ou consentimento/retention.
- Segurança: 30-min task lease, grant scoped e idempotência; falhas 409 em stale/lease ou replay secreto, 403 em permissões; observações são ASSERTED, nunca verificadas.
- Próximo: validar CI desta mudança; se falhar, corrigir e registar. Depois **WORK-03B R1B — TaskCheckpoint + scoped read-only Resume em novo processo** e controlos de revogação.
## WORK-03B R1B — Checkpoint & Resume Engine (CÓDIGO PRONTO / CI PENDENTE)
- Base original validada `develop@9080bbe1d73b91fe752159354000e39e20eb2234`: [CI 43158313613](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43158313613) SUCCESS, 69/69 + E2E real Mem0/MCP/Ollama em laboratório.
- **R1B neste commit:** `0005_work03b_r1b_checkpoints.sql` com checkpoints imutáveis (DB triggers), CAS por seq, FKs mesmo task, eventos auditáveis; métodos `ContinuityCore.record_checkpoint` e `resume_task` (PostgreSQL repeatable read, read-only e project grants).
- REST POST checkpoint + GET resume e MCP `resume_task` apenas de leitura. **16 rotas implementadas / 4 rotas futuras** em `docs/work03b/UC_CORE_01_CONTRACT.json`.
- **R1B CI validado:** [Actions 43160672177](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43160672177) SUCCESS para `develop@5c98e9f42a481709762550d9d451cb64f7d65b31`: cinco migrations, **81/81 testes PASS**, E2E A/B processos independentes com Mem0 offline, e E2E Mem0/Ollama/MCP real PASS. Provas em [R1B_EVIDENCE.md](work03b/R1B_EVIDENCE.md). A adenda documental necessita CI própria.
- `docs/work03b/R1B_IMPLEMENTATION.md` explica a mecânica, limitações e os riscos. Snapshot de observações **ASSERTED**, não VERIFIED. Não emite lease nem executa next_actions; apresenta `checkpoint_binding=NOT_IMPLEMENTED_R1B`.
- `main`, Jarvis/PULSE, pinned vendor Mem0 inalterados. Nenhum release, deploy, dado privado ou inferência de modelo neste trabalho.
- Progresso UC-CORE-01 **PARCIAL**. Sem checkpoint-bound handoff (R1C), lease lost-response recovery, outbox/ingest, per-source consent, independent reviewer e DONE.
- Próximo passo: R1C handoff vinculado ao checkpoint, fencing e recuperação segura de lease; sem declarar o UC-CORE-01 concluído.

## SI-RD-03C — Investigação de evidências importada para futuro R2
- [Dossier técnico](research/SI_RD_03C_EVIDENCE_RESEARCH_2026-11-12.md) e [16 casos sintéticos](research/fixtures/SI_RD_03C_EVIDENCE_CASES_v1.jsonl) documentados e versionados em `develop`. Não são implementações, benchmarks ou decisões aprovadas; todos os 16 oracles foram validados estruturalmente mas **NÃO EXECUTADOS**.
- Áreas: in-toto/Test Result, SLSA, Sigstore/GitHub attestations, W3C PROV, OpenTelemetry e autorização de verificador/revisor. Preservar `ASSERTED` vs `CHECKED_PASS` vs `REVIEW_ACCEPTED`, e não atribuir DONE por CI simples.
- A importação SI-MH-0019 foi verificada no HEAD `9233f8afefa5877e2eec27a5f90ca0a4a00322ad`: [CI 43161674536](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43161674536) SUCCESS, 81/81 testes + E2E R1B e regressão Mem0 PASS. Nenhum dos 16 oráculos EV foi executado. Nenhum runtime/DB/JARVIS/MAIN alterado; **R1C mantém prioridade**.

## SI-RD-03C → WORK-03B R2 — Integração e gates (RECOMENDAÇÃO, NÃO CÓDIGO)
- **Checkpoint SI-MH-0020:** documento [R2_SI_RD_03C_INTEGRATION_REVIEW.md](work03b/R2_SI_RD_03C_INTEGRATION_REVIEW.md). Referências oficiais preservadas: [dossier SI-RD-03C](research/SI_RD_03C_EVIDENCE_RESEARCH_2026-11-12.md) e [fixture EV-01..EV-16](research/fixtures/SI_RD_03C_EVIDENCE_CASES_v1.jsonl), sem edições.
- **Verificação estática de ingestão:** 16 JSONL válidos, IDs EV-01..EV-16 únicos, todas entradas `synthetic=true`, `executed=false`; oráculos NÃO executados. CI do HEAD de origem `9233f8afefa5877e2eec27a5f90ca0a4a00322ad` SUCCESS [43161674536](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43161674536) com **81/81 testes anteriores**, não um teste de verificador R2.
- **Reuse antes de Build:** R1A/R1B PostgreSQL grants, `si_evidence_refs`, `si_source_records`, `si_observations ASSERTED`, `si_continuity_events`, task `IN_REVIEW`, MCP REST auth; in-toto/Test Result + W3C PROV vocabulário; SLSA/GitHub Attestations/Sigstore opcionais em builds, OTel como correlação sem prompts. OPA e novas dependências adiados.
- **Trust invariants:** `ASSERTED != CHECKED_PASS != REVIEW_ACCEPTED`; CI verde, URL, assinatura ou LLM não autorizam `DONE`. Executor, verificador e reviewer devem ser distintos sob grants atuais. R2 contratual e a fixture exigem gates pós-R1C.
- **CI verificado para a integração:** `develop@2db9cd40e1701639434dc0c00cca8cf5282adead` [Actions 43182746837](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43182746837) SUCCESS: handoff gate, cinco migrations, **81/81 testes**, R1B A/B E2E com Mem0 desligado e regressão MCP/REST/Mem0/Ollama PASS. **Nenhum EV-01..EV-16 foi executado**. SI-MH-0021 adiciona evidência; o seu commit é apenas documental e precisará de CI própria.
- **Prioridade inalterada:** WORK-03B R1C (checkpoint-bound handoff, fencing, lease recovery) → avaliação/ratificação R2 → EV-01..EV-16 tests reais com logs/SHAs.

## WORK-03B R1C — Checkpoint Bound Handoff & Lease Fencing (VALIDADO EM LABORATÓRIO, 94/94)
- Base `develop@5fa303487fb4df92d5938c1c84ae2384fd3f882e` e CI [43183197724](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43183197724) SUCCESS (81/81, R1B A→B e Mem0/Ollama real E2E).
- **Novo código:** migration `0006_work03b_r1c_handoff_fencing.sql`; `si_handoffs` checkpoint id/seq/task.version com FK/trigger; `si_lease_fences` garante geração persistente monotónica. Oferta ligada a checkpoint *exato e do writer* quando tarefa já tem checkpoint; nenhuma auto-substituição de estado. Sem checkpoint, modo histórico `LEGACY_UNBOUND`, não é handoff verificável.
- **Leases:** aceitação revê checkpoint/grants, fencing generation crescente; holder autenticado e com `task:recover` consulta nonsecret generation e roda token one-time por `expected_generation`. Replays 409; sem usurpação de outro holder nem armazenamento de segredo bruto no audit/idempotency.
- **API:** 2 rotas novas GET `lease-status` / POST `lease-recovery`; resume inclui id do checkpoint bound/historical sem emitir lease. Contrato canónico 18 rotas atuais de laboratório + 3 R2 futuras.
- **CI R1C comprovado:** [Actions 43196082372](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43196082372) SUCCESS no `develop@0eb985a02d34a55db2cafe721978bd96abbbeac2`: 0001–0006 MIGRATION_PASS, **94/94 testes PASS**, R1C B recovered lease in separate subprocess/without Mem0, replay denied, R1B e Mem0/Ollama E2E regressão PASS. Evidência [R1C_EVIDENCE.md](work03b/R1C_EVIDENCE.md). O commit documental desta adenda requer nova validação CI.
- [R1C_IMPLEMENTATION.md](work03b/R1C_IMPLEMENTATION.md) documenta contratos e limites. Nenhum R2 verifier implementado; EV-01..EV-16 `executed=false`, decisões `ASSERTED` não `CHECKED_PASS` nem `REVIEW_ACCEPTED`.
- Não mexer `main`, JARVIS/PULSE, Mem0 pinned, deploy, frontend. Riscos: modo LEGACY_UNBOUND, token recovery de holder com bearer privilegiado, nenhum fencing sobre efeitos externos, sem consent/retention/verified DONE. **R1C CI e adenda documental já validados em 43196082372 / 43196692278 (94/94)**.
- Próximo: decidir política R1C LEGACY_UNBOUND, grant holder-only recovery/step-up e fencing de side-effects externos; depois **R2 design/contrato**, usando SI-RD-03C sem executar os 16 EV até ao gate aprovado.

## SEC-R1C + WORK-03B R2 R0 — DECISIONS/CONTRACT (NÃO IMPLEMENTAÇÃO)

- **Checkpoint SI-MH-0024:** [R1C_SECURITY_POLICY_GATE_R0.md](work03b/R1C_SECURITY_POLICY_GATE_R0.md) apresenta SEC-R1C-01..04 como **RECOMENDAÇÕES, NÃO DECISÕES OFICIAIS**: migração de LEGACY_UNBOUND, ausência de titular/takeover, efeitos externos e recovery grant/step-up. O código R1C lab não foi alterado.
- **R2 R0 desenhado apenas:** [R2_TRUST_CONTRACT_R0.md](work03b/R2_TRUST_CONTRACT_R0.md) e [R2_TRUST_CONTRACT_R0.json](work03b/R2_TRUST_CONTRACT_R0.json). R2-00..R2-05 gates; `si_observations ASSERTED` continua separado de futuro `VerificationAttempt CHECKED_*`, e `ReviewDecision` requer revisor autorizado e policy/version CAS. Não há aprovação DONE por CI.
- **CI de contrato R2 R0 VERIFICADO:** `develop@22d71632caa6f7e442af5964561b42b1b4ea8693` [Actions 43201981635](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43201981635) SUCCESS: seis migrations, **100/100 testes PASS** (94 anteriores + seis estáticos), R1B/R1C A→B + rekey com Mem0 OFF, MCP/REST/Mem0/Ollama real PASS. Isto é somente **CONTRACT-LINT**, não EV-01..EV-16 execução; `executed=false` e `observed_decision=null` em todos. Evidência [R2_R0_CONTRACT_EVIDENCE.md](work03b/R2_R0_CONTRACT_EVIDENCE.md). A adenda documental exige CI própria.
- Contrato original UC-CORE-01 preservado com 18 rotas laboratório / 3 futuras, M01–M18 `PENDING_FULL_E2E`. Não instaladas dependências nem alterados backend/SQL/workflow/vendor, `main`, JARVIS/PULSE.
- **Próximo gate:** ratificar/rever SEC-R1C-01..04 e definir provider GitHub Actions/critério exacto para um futuro verificador R2 R1. Não há R2 verifier, review endpoint ou decisão DONE implementados.

## WORK-03B R2 R1A — GitHub Evidence Verifier (VALIDADO EM LABORATÓRIO, 115/115)

- Baseline validada `develop@0c63b2f2d3d4cf00926752ab2c58d42ccbd64901`, [Actions 43202560651](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43202560651) SUCCESS, 100/100 testes PostgreSQL/R1C e Mem0/Ollama real.
- **Novo** `backend/rightware_si/evidence_github.py`: check limitadíssimo da API de GitHub Workflow Run, vínculo exacto de repo ID/nome, workflow ID, SHA 40 hex, run ID, attempt, event e conclusão; falhas `CHECKED_FAIL/INCONCLUSIVE` sem aprovação de tarefa. Sem endpoints, DB, credenciais persistidas ou chamadas arbitrárias.
- **Testes:** `tests/test_r2_r1a_github_lab.py` = 15 testes reais da lógica com respostas MOCK, incluindo EV-01..07 como casos de laboratório; `scripts/work03b_r2_r1a_github_live.py` usa provider API GitHub real com pinned historical CI 43202560651 e EV-01..04; workflow read-only `actions:read`. **115 testes ESPERADOS; live smoke ainda PENDENTE até run comprovar**.
- [R2_R1A_GITHUB_VERIFIER_LAB.md](work03b/R2_R1A_GITHUB_VERIFIER_LAB.md) lista identidade exacta, boundaries, benefícios e limites. 16 oráculos da pesquisa preservados com `executed=false`, pois o input continua uma especificação; se EV-01..04 forem executados, provas reais devem ser registadas **separadamente** no CI. EV-08..16 NÃO EXECUTADOS.
- **NÃO implementado:** API `evidence:verify`, tables VerificationAttempt, produtor confiável/reviewer separado, `task:review`, DONE, attestation/signature, per-resource privacy/consent, tool effect outbox, frontend, Jarvis. R2 R0 JSON continua 0 rotas R2 operacionais e UC-CORE-01 conserva 18/3 e M01–M18 PENDING_FULL_E2E.
- **Governança:** SEC-R1C-01..04 mantidos **PENDENTES DE RATIFICAÇÃO**; protótipo não altera essas políticas nem concede poderes. `main`, vendor Mem0, JARVIS/PULSE e produção inalterados.
- **Próxima ação:** ler CI real e acrescentar SI-MH-0027 com 115-test e os 4 live outcomes se verificados; investigar falhas sem ocultá-las, depois pedir ratificação das políticas de identidade/evidência para a fase R2 R1B.

## R2 R1A verified evidence — SI-MH-0027

- **CI real:** [Actions 43214573166](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43214573166) SUCCESS para `develop@1aa40c0d54c96d7c59bb7118326700a974cbb46e`: **115/115 testes PASS**, migrations 0001–0006, independent R1B/R1C A→B and lease-recovery E2E PASS, full MCP/REST/Postgres/Mem0 OSS/Ollama PASS. `HANDOFF_POLICY_PASS` confirmado.
- **GitHub live provider checks:** EV-01 `CHECKED_PASS` para ID/commit/workflow/run corretos; EV-02/03/04 `CHECKED_FAIL` nos mismatches esperados. **EV-05/06/07 só MOCK HTTP/inputs simulados** em testes do código. EV-08..16 NÃO EXECUTADOS. Todos `task_approved=false`; nenhum SQL/evento de verificação, review ou DONE.
- [R2_R1A_EVIDENCE.md](work03b/R2_R1A_EVIDENCE.md) conserva logs, fonte LIVE vs MOCK, identidade exata do run e limites. Original fixture SI-RD-03C `executed=false` inalterado (spec, não journal de testes).
- **Contratos de segurança ainda abertos:** SEC-R1C-01..04 sem ratificação; R2 R0 DRAFT, sem VerificationAttempt, `evidence:verify` service principal, resource grants/retention, endpoint ou reviewer; M01–M18 pendentes.
- **Este commit documental:** apenas reporte + dois handoffs; CI separada deve ser observada. Próximo: ratificar políticas de GitHub provider e R1C release; depois R2 R1B persistência/autorização controladas, sem alterar Jarvis, main ou vendor Mem0.

## WORK-03B R2 R1B — Internal VerificationAttempt Ledger (VALIDADO EM LABORATÓRIO, 131/131)

- Baseline develop@7e38f617c851d8c70911e15001aec945eac5ebda, [Actions 43215546691](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43215546691) 115/115 SUCCESS, GitHub API EV-01..04 live e R1C/Mem0/Ollama E2E reais.
- **Migration 0007:** si_evidence_verification_policies e si_verification_attempts scoped por project/task/evidence, imutáveis/append-only e geração de evento EVIDENCE_CHECKED. Campo observation_channel LIVE_HTTPS vs SIMULATED_TRANSPORT diferencia prova real de mock.
- **Serviço interno:** verification_ledger.EvidenceLedger exige actor SERVICE autenticado, evidence:verify+task:read, separação do criador/submeter/policy owner; policy exact GitHub URL+repo/workflow/run SHA, estado IN_REVIEW e expected_version; chamada de rede fora de lock, revalidação de grants/versão antes do commit. Leitura apenas com evidence:read + task:read. Replays idempotentes. NENHUM endpoint público R2 ou decisão DONE.
- **CI R2 R1B REAL VERIFICADO:** [Actions 43237504677](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43237504677) **SUCCESS**, migrações 0001–0007, **131/131 testes PASS** (115+16 PG), R2 R1B **GitHub LIVE API → SERVICE bearer autorizado → PostgreSQL append-only CHECKED_PASS**; idempotência e read revocation, task IN_REVIEW e evidence REFERENCED, no DONE. Regressões R1C e Mem0/Ollama PASS. Evidência [R2_R1B_EVIDENCE.md](work03b/R2_R1B_EVIDENCE.md). Esta adenda documental requer CI própria.
- [R2_R1B_VERIFICATION_LEDGER.md](work03b/R2_R1B_VERIFICATION_LEDGER.md) contém schema, boundary de autoridade, lista de testes e limitações. Original SI-RD-03C fixture ainda investigação; R2 R0 JSON mantém 0 REST rotas R2 operacionais; UC-CORE-01 18 lab/3 futuras, M01–M18 PENDING_FULL_E2E.
- **Gates pendentes:** SEC-R1C-01..04 sem ratificação, critérios/provider por cliente, consent/privacy/source ACL, OIDC, rate limits, policy lifecycle, REST/MCP verify e revisor independente. Sem main/JARVIS/PULSE/vendor changes, sem paid services/deploy.
- Próximo: ratificar/rever SEC-R1C-01..04, política de GitHub/provider/criteria por cliente, perfis de SERVICE/consent/retention antes de API operacional. CHECKED_PASS do run não constitui revisão ou DONE.

## SI-RD-03A A0 v0.6 — Kaggle PostgreSQL-WASM (INVESTIGAÇÃO, NÃO SELECÇÃO DE MOTOR)

- **Checkpoint SI-MH-0046:** [Relatório Kaggle v0.6](research/SI_RD_03A_A0_V06_KAGGLE_DIAGNOSTIC_2026-11-13.md) e [scorecard auditado](research/fixtures/SI_RD_03A_A0_V06_AUDITED_SCORECARD.json). ZIP sintético recebido, CRC/hash verificados, 144 registos e 8 métricas recontadas; PGlite 0.5.8/PostgreSQL 18.3 reportado pelo ambiente Kaggle, não reexecutado localmente.
- Strict AND: **0/15** hit@1 e hit@2. OR **pós-hoc**: simple **7/15** hit@1 / **13/15** hit@2; portuguese **9/15** hit@1 / **13/15** hit@2. 3 consultas de abstention fora do denominador. MEM-04 pode recuperar claim não verificada antes do registo PostgreSQL.
- **Bloqueio metodológico:** SQL filtra por `q.base_case_id` conhecido do oráculo, restringindo a 1–3 docs/caso: Top 2 13/15 **NÃO é benchmark comparável**. Próximo trabalho independente: remover oracle leak, pré-registar protocolo, ampliar distractores e executar fornecedores reais em ambiente isolado. PostgreSQL Server/Mem0/Hindsight NOT_RUN; nenhuma decisão de seleccionar motor.

## SI-RD-03A A0 v0.7 — global-corpus experiment ready (NOT_RUN ON PGLITE)

- **Checkpoint SI-MH-0047:** [Frozen global-corpus protocol](research/SI_RD_03A_A0_V07_PROTOCOL_2026-11-13.md), [self-contained Kaggle notebook](research/notebooks/RIGHTWARE_A0_GLOBAL_KAGGLE_V07.ipynb) e [hashes/manifesto](research/fixtures/SI_RD_03A_A0_V07_PREEXECUTION_MANIFEST.json).
- **Local protocol validation:** 15/15 testes PASS; Node JS syntax PASS; notebook bootstrap verified. 49 docs (29 autorizados/20 fora de escopo), 40 perguntas, 320 pesquisas PGlite + 160 candidate counts **A EXECUTAR**. O runner NÃO usa oracle `case_id`/gold; score separado depois das consultas.
- **Não executado ainda:** PGlite real nesta versão; PostgreSQL Server, Mem0 e Hindsight. Nenhuma comparação de fornecedores, aprovação de produto ou evidência de temporalidade/autoridade. A0 v0.6 OR 13/15 era **post-hoc e case-filtered**, não comparável com este corpus global.
- **Próxima acção SI-RD-03A:** importar o notebook directamente no Kaggle (não requer dataset), executar Run All, devolver ZIP `RIGHTWARE_SI_RD_03A_A0_V07_EVIDENCE.zip`, recalcular métricas antes de qualquer conclusão.

## SI-MH-0048 — CI A0 v0.7 CONFIRMADO (não benchmark executado)
- `develop@f4841283bdee4ec849fc8bc1f9ccc1cf67254a52` [GitHub Actions 43486158396](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43486158396) **SUCCESS**: política de handoff, migrações e testes da engenharia, GitHub live verification, R1C agent resume, MCP/REST/PostgreSQL/Mem0/Ollama regressões; prova de regressão do repo e validação documental, **NÃO** execução do PGlite global 0.7.
- [Notebook Kaggle A0 v0.7](research/notebooks/RIGHTWARE_A0_GLOBAL_KAGGLE_V07.ipynb) está pronto: 49 documentos, 40 queries, 320 ranking SELECT + 160 candidate counts esperados, oracle separado. **PGlite v0.7 ainda não executado**; aguardam-se as evidências `RIGHTWARE_SI_RD_03A_A0_V07_EVIDENCE.zip` e auditoria independente.
- Nenhuma selecção Mem0/Hindsight/PostgreSQL Server. Nenhuma alteração a código WorkCore, R2, `main`, JARVIS/PULSE. SI-RD-03A independente da ratificação G01 do R2.

## SI-MH-0053 — Kaggle A0 v0.7: resultados independentes verificados (apenas research)
- **Evidência:** [auditoria detalhada](research/SI_RD_03A_A0_V07_KAGGLE_EVIDENCE_AUDIT_2026-11-14.md) e [JSON scorecard](research/fixtures/SI_RD_03A_A0_V07_INDEPENDENT_AUDIT.json), ZIP original SHA256 `064c4ce8ec24c257ee9b34adb973fa832df725fcaffd5a8bb095b870c0eab4f9` mantido fora do repo. 14 hashes OK e 8 scores recontados de 320 outputs PGlite; não reexecutado em local.
- **Melhor resultado experimental:** `portuguese + OR` **14/31 hit@1, 19/31 hit@2**, PT 14/18 vs EN 5/13 hit@2. `simple + OR` 14/31 hit@2; `portuguese + AND` 5/31 hit@2; `simple + AND` 0/31. OR derivado do diagnóstico pós-hoc v0.6; 6 históricos ambíguos.
- **Limitações decisivas:** 0 respostas cross-scope no laboratório com `scope_id` fixo, mas 4/4 ACL probes e 5/5 unknown queries retornam candidatos irrelevantes sob OR. `MEM-04` pode ranquear afirmação não verificada acima do PostgreSQL autoritativo. Não avaliar accuracy, abstention, temporalidade, segurança de produção ou DONE. PostgreSQL Server/Mem0/Hindsight NOT_RUN.
- **Próximo trabalho independente:** congelar A0 v0.7 como baseline; criar corpus cego, recuperação exact-ID/FTS e gates PT/EN, depois executar motores reais e manter separação entre memória/retrieval e autoridade/approval. Nenhuma alteração de código/runtime do Core, Jarvis/PULSE ou main. CI do presente commit precisa validação separada.

## SI-MH-0060 — SI-RD-03A A0-GLOBAL-02 sealed challenge v0.8 (PREPARED, NO PROVIDER RUN)
- Pesquisa independente: [protocolo](research/SI_RD_03A_A0_GLOBAL_02_PREREG_2026-11-14.md), [pacote público](research/bundles/RIGHTWARE_SI_RD03A_A0_GLOBAL02_PUBLIC_v08.zip), [manifesto](research/fixtures/SI_RD_03A_A0_G02_PUBLIC_REGISTER.json). 82 docs/56 queries, 44 com fonte, 12 negativas, AES-256-GCM oracle selado; chave retida **fora do GitHub**. 10 testes públicos + 18 avaliador-privados PASS locais. Nenhuma query real PostgreSQL Server/Mem0/Hindsight.
- Métricas e camadas pré-fixadas: hit@1/2/5 R raw, 0 foreign sources, alcance multilingue; autoridade/temporalidade/abstention só no gateway G ou revisão E. Baseline A0 v0.7 PGlite Portuguese+OR 19/31 Top2 é histórico e não comparável numericamente. Sem decisão de fornecedor/produção; escopo sintético ≠ segurança G04.
- **NEXT SI-RD-03A:** verificar CI do presente commit, construir adaptadores isolados com pins e env attestation; recolher outputs imutáveis 56 queries antes de abrir a chave e pontuar. Não modificar WorkCore R2, G01/G04, main, JARVIS/PULSE.

## Next exact work
**Parallel provisional E1-X01:** execute [notebook](research/notebooks/RIGHTWARE_SIC_E1_X01_KAGGLE.ipynb) on Kaggle CPU, Internet Off; audit returned evidence ZIP. Local prototype underperforms fixed baseline; no promotion. [Report](research/SI_MH_0084_E1_X01_EXPERIMENT.md). **Formal ENG-E1-04:** still requires human reviewers/adjudication and reserved curator holdout; E1_DATA_READY=REVIEW_REQUIRED. Official E1.2–E1.5 not closed/advanced; browser smoke SI-MH-0083 failure to resolve separately. G04 separate; A0 comparison NOT_RUN; never auto-DONE or release main.

## Recovery protocol
1. Read develop HEAD and docs/HANDOFF_MASTER.md last entry.
2. Read docs/HANDOFF_POLICY.md and matching checkpoint.
3. Review last GitHub Actions result + diff and any open blockers.
4. Execute limited work; commit output and both handoffs atomically; review actual CI and append follow-up if outcome arrives later.


## SI-MH-0030 — Estado para novo chat / gate R2 R1C (DOCUMENTAL)

- **Baseline remoto confirmado:** `develop@e43a653b3c5999028abe4571fb9730b7f9b25dea`; `main` continua com README inicial. [SI-MH-0029](HANDOFF_MASTER.md) e [R2 R1B evidence](work03b/R2_R1B_EVIDENCE.md) são a última implementação comprovada.
- **Última suite efectiva:** 131/131 PASS [43237504677](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43237504677), GitHub LIVE API → SERVICE → PostgreSQL append-only; regressão R1C e Mem0/Ollama. CI documental [43238519552](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43238519552) job success observado. CI deste SI-MH-0030 **PENDENTE DE VERIFICAÇÃO**.
- **Recuperação:** [R2 R1C DECISION AND API GATE R0](work03b/R2_R1C_DECISION_AND_API_GATE_R0.md) consolida progressos, recomendações SEC-R1C-01..04, provider GitHub por tenant, identity, criteria, privacy, autorização SERVICE e matriz de testes a exigir antes do endpoint R2 R1C. **Documento apenas; nada ratificado nem implementado.**
- **Próximo passo operacional:** ratificar/rever SEC-R1C-01..04 e política de fornecedor/critério/consentimento; consultar CI deste commit; só então autorizar API REST de `evidence:verify` (sem reviewer/DONE). Manter `ASSERTED != CHECKED_PASS != REVIEW_ACCEPTED != DONE`.
- **Preservado:** zero alterações a backend/migrations/workflows/runtime, `main`, JARVIS, PULSE e vendor Mem0. Não repetir commits nem aplicar PRs históricos destrutivamente.

## SI-MH-0031 — R2 R1C contract lint / evidence path safety (NÃO API)

- HEAD inicial conferido: `develop@0eb4e662490ffb22a18cdb5e21ac4c85c14066d4`. Novo [REST contract R0](work03b/R2_R1C_REST_VERIFY_CONTRACT_R0.md) e [JSON](work03b/R2_R1C_REST_VERIFY_CONTRACT_R0.json), 16 oráculos negativos API-NEG-01..16 **NÃO EXECUTADOS**.
- **Gap de código encontrado:** o path futuro usa `evidence_id`, mas `EvidenceLedger.verify_and_record` só usa `policy_id`. Exigir `expected_evidence_id` e binding/recheck transacional ANTES de implementação REST; não passar adiante um path ignorado.
- `tests/test_r2_r1c_contract.py` adiciona **11 static lint tests** sem PostgreSQL ou API E2E. Suite estimada 142 (131 baseline +11); **CI do novo commit pendente**, não declarar 142 PASS sem observação.
- SEC-R1C-01..04, R2-PROVIDER, R2-IDENTITY, R2-PRIVACY aguardam ratificação; nenhuma rota R2, review ou DONE disponível. `main`, JARVIS, PULSE e pinned Mem0 preservados.
- **Next:** verificar CI do SI-MH-0031; ratificar políticas; só depois autorizar endpoint SERVICE-only e executar API negative integration, revocation, concurrency e live provider tests.

## SI-MH-0032 — SEC-R1C conservador ratificado (PRINCÍPIOS) / REST R2 R1C LAB (CI PENDENTE)

- HEAD de origem `develop@3567c99dfa620f3bf23eaf8fa0b1b030c42f131c`, commit atómico de backend+testes+docs+ambos handoffs. [Registo oficial de princípios](work03b/SEC_R1C_POLICY_RATIFICATION_R1.md): SEC-R1C-01..04 aprovadas como DIREÇÃO DE SEGURANÇA; mecanismos de execução não implementados em produção. R2-PROVIDER/IDENTITY/PRIVACY para tenants reais **pendentes de ratificação**.
- [R2 R1C LAB](work03b/R2_R1C_LAB_IMPLEMENTATION_R0.md): nova rota FastAPI **apenas se** `RW_SI_ENABLE_R2_R1C_LAB_API=1`, `RW_SI_ENVIRONMENT=lab` e PostgreSQL loopback `/rw_test`; de resto desativada. `expected_evidence_id` validado antes e depois do provider. SERVICE-only com bearer e evidence:verify + task:read. Nenhuma rota de review/DONE.
- `tests/test_r2_r1c_api_lab.py`: 16 testes HTTP/DB sintéticos adicionados; contrato estático 11 atualizado; suíte estimada **158 = 131+11+16**, **CI pendente**. Não confundir simulados com LIVE; novo artefacto não comprovado até execução. Última baseline verificada: 131/131 [43237504677](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43237504677).
- Pendentes: CI deste checkpoint, mapping API-NEG por caso, identity OIDC, gestão da policy/pin/expiry/disable, privacidade por fonte, rate-limit, outbox, reviewer, DONE, M01–M18. Sem alterações a `main`, JARVIS/PULSE, Mem0 pinned.
- NEXT: confirmar CI real e corrigir falhas se existirem; depois checkpoint de evidência com SHA/logs, sem promover para produção.

## SI-MH-0033 — R2 R1C contract route inventory corrected (CI pendente)

- Parent `develop@2cec2c26bdbf63f0ae4b33986ad087c8a70c30b9`; canonical `UC_CORE_01_CONTRACT.json` now separates 18 original regular routes, 1 `LAB_FLAGGED_OFF_BY_DEFAULT` verify decorator and 2 future unimplemented routes; M01–M18 unchanged.
- Tests `test_work03b_contract.py` + `test_r2_r0_contract.py` synchronized to preserve historical draft and avoid false negatives on code-added opt-in route. No runtime/backend/migration changes in this checkpoint.
- CI deste commit e do SI-MH-0032 não confirmado pelo conector disponível; **158 testes esperados, NÃO COMPROVADOS**. Legacy 131/131 verificado anteriormente. No main/JARVIS/PULSE/production changes.
- NEXT: observar CI com run+SHA, corrigir erros de teste/implementação, adicionar checkpoint SI-MH-0034 com resultados reais.

## SI-MH-0034 — CI real do SI-MH-0033 comprovado; teste duplicado corrigido

- HEAD de origem: `develop@9de64471980ad3826b31c92160072fc8a457bb17`. CI anterior do SI-MH-0033: [Actions 43249997206](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43249997206) **SUCCESS**, 174 execuções/OK, 7 migrações, live GitHub R1A/R1B + R1C A/B + MCP/REST/Mem0/Ollama E2E PASS.
- Falha histórica SI-MH-0032: [Actions 43249446536](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43249446536) **FAILURE 2 testes estáticos antigos**; corrigidos SI-MH-0033. SI-MH-0031: [Actions 43247901257](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43247901257) SUCCESS 142.
- **Atenção:** 174/174 inclui 16 testes R1B coletados duas vezes devido a import de TestCase no módulo R2 R1C. SI-MH-0034 corrige apenas o import; nova contagem prevista **158 casos distintos**, **CI pendente**. Não declarar 158 PASS antes de confirmação.
- Evidência [R2_R1C_SI_MH_0034_CI_EVIDENCE.md](work03b/R2_R1C_SI_MH_0034_CI_EVIDENCE.md), com graus LIVE vs MOCK, limitações, run IDs e próximo gate. R2 R1C HTTP testado com MockTransport; sem live provider via endpoint, OIDC/prod, policy lifecycle, consent ou DONE.
- Próximo: ler CI do novo HEAD, registar SI-MH-0035 com run+SHA e 158 teste PASS ou falhas reais, preservar `main`, Jarvis/PULSE e Mem0.

## SI-MH-0035 — R2 R1C laboratório: 158/158 testes e E2E validados

- Último código validado `develop@f4732da8de086c9f869b3833a66f168a35e82a40`: [Actions 43251091244](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43251091244) **SUCCESS**, `Ran 158 tests / OK`, sete migrations e smokes GitHub R1A/R1B live, R1C A/B sem Mem0 e E2E real MCP/REST/PostgreSQL/Mem0/Ollama. Correção de import SI-MH-0034 eliminou 16 execuções duplicadas.
- R2 R1C HTTP: **LAB ONLY FLAGGED OFF BY DEFAULT**; testes HTTP+PostgreSQL usam `SIMULATED_TRANSPORT`, não há prova LIVE GitHub chamada através da nova rota. Sem reviewer/DONE; a prova LIVE GitHub→ledger continua R1B.
- [Evidência e matriz API-NEG](work03b/R2_R1C_SI_MH_0035_VERIFIED_EVIDENCE.md): API-NEG parcialmente cobertos; expiração/revogação de policy por tenant, provider identity/OIDC/consent/retention e 503/secret-redaction ainda não fechados. Evitar marcação de aceitação integral.
- Este SI-MH-0035 altera apenas docs+handoffs; **seu próprio CI pendente**. `main`, JARVIS, PULSE, vendor Mem0 preservados.
- NEXT: R2 R1D-R0 — contratos policy/provider/identity/privacy, ampliar negativos, ensaio LIVE GitHub-through-REST isolado; sem produção.

## SI-MH-0036 — CI da adenda 0035 confirmado; R2 R1D-R0 apenas PROPOSTO

- **Develop before SI-MH-0036:** `5adb8165eddf54c5145c5aba983882a72dca4b43`, [Actions 43252042999](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43252042999) **SUCCESS** `Ran 158 tests / OK`; handoff policy, migrations 0001..0007, GitHub R1A/R1B LIVE, R1C A/B e Mem0/Ollama E2E PASS. Code checkpoint SI-MH-0034 também validado em 43251091244.
- **Plano R2 R1D-R0:** [R2_R1D_SECURITY_GATES_R0.md](work03b/R2_R1D_SECURITY_GATES_R0.md): Policy lifecycle/tenant ownership, completar negativos API-NEG, ensaio LIVE GitHub-through-REST em CI isolado, identity/OIDC/privacy/consent, release gates; **RECOMENDAÇÃO não ratificada, nada implementado em R1D**.
- Este checkpoint apenas documentos; CI dele **PENDENTE**. Endpoint R2 R1C continua opt-in só laboratório, nunca DONE, main/JARVIS/PULSE/vendor Mem0 preservados.
- NEXT: ratificação dos contratos de provider/identity/privacy por tenant; depois testes R1D negativos e LIVE REST em laboratório sem deploy.

## SI-MH-0037 — R2 R1D-G02 laboratory negative tests (CI pendente)

- Baseline `develop@1cc93652669e1ff8d7377bd5f1474229a971980e`. SI-MH-0036 [Actions 43252805427](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43252805427) **SUCCESS**. Último total certo 158/158 em [43252042999](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43252042999).
- `tests/test_r2_r1c_api_lab.py` recebeu +16 testes (17..32) em HTTP/PG testando gaps API-NEG-02/03/06/07/09/10/12/13/16, autorizacao de policy creator e validação de Idempotency-Key; `http_api.py` agora sanitiza falhas `psycopg.OperationalError` também em bearer dependency.
- Esperados **174 testes** (158+16), **NÃO VALIDADOS ATÉ CI**. Provider destes HTTP tests = MOCK, nunca LIVE. R2 R1D-G01 lifecycle e G03 LIVE REST continuam por implementar/ratificar, R1D-G04/G05 release bloqueados.
- Documento [R2_R1D_G02_NEGATIVE_TESTS_R0.md](work03b/R2_R1D_G02_NEGATIVE_TESTS_R0.md), MASTER append-only. Sem mudanças a SQL migrations, main, JARVIS, PULSE, vendor Mem0 ou produção.
- Próximo: CI real deste SHA e correções, depois G03 live REST smoke em laboratório.

## SI-MH-0038 — R2 R1D-G03 GitHub LIVE REST pipeline (CI PENDING)

- Baseline `develop@a3a29dfba16b2bcfca1c523ac7c1229b46c10735` [Actions 43256900860](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43256900860) **SUCCESS 174/174**, seven migrations and GitHub R1A/R1B live + R1C A/B + Mem0/Ollama PASS.
- [G03 live HTTP lab](work03b/R2_R1D_G03_LIVE_HTTP_R0.md): `http_api.py` now sources optional provider token only from SERVER env; new guarded `scripts/work03b_r2_r1d_live_http.py` exercises SERVICE REST → actual GitHub API → PostgreSQL append-only + replay/revocation/no-DONE. CI workflow adds a separate step with GitHub Actions token not visible to caller.
- **CI desse commit PENDENTE:** expected 174 tests plus unique G03 marker; do NOT claim G03 LIVE success without observing logs. LAB-only feature flag remains OFF by default, no prod.
- SEC-R1C principles ratified, policy lifecycle G01, identity/consent G04, release G05 and 16 original EV oracles not fully closed. No changes main/JARVIS/PULSE/vendor Mem0.
- NEXT: inspect G03 GitHub Actions logs, preserve evidence, rectify failure if needed, checkpoint SI-MH-0039.

## SI-MH-0039 — R2 R1D-G03 LIVE HTTP verified, 174/174 tests

- **Último código verificado** `develop@4086e9b62fa06c8c28b9af48c47fe56354e73b2d` — [Actions 43257931058](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43257931058) **SUCCESS**, `Ran 174 tests / OK`, 7 migrations e markers R1A/R1B/G03 GitHub LIVE, R1C A/B e Mem0/Ollama PASS.
- **G03 comprovado:** HTTP TestClient via SERVIÇO independente autenticado, provider GitHub HTTPS REAL com token só de servidor, PostgreSQL append-only `LIVE_HTTPS`, idempotência e revoked verify grant negado, IN_REVIEW/REFERENCED/no-DONE. Não é servidor público implantado. [Evidência do job](work03b/R2_R1D_G03_SI_MH_0039_VERIFIED.md).
- G02 negativos 174/174 incluídos, mas G01 policy lifecycle/tenant expiry/revocation ainda sem ratificação nem código; G04 identity/OIDC/privacy/consent/retention/rate limits e G05 release/M01..M18 bloqueados. Nenhum reviewer/DONE, prod, JARVIS/PULSE/main/vendor Mem0.
- Este checkpoint **só documentação**, CI próprio ainda PENDENTE. Próximo gate: G01 contract/decisões de autoridade para policy por tenant, depois migration/tests sob aprovação.

## SI-MH-0040 — G01 lifecycle decision packet prepared; G03 documentary CI confirmed

- **Baseline `b101aa8f64970524aab496e62e3032862fcf4b6c`**, [Actions 43258863694](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43258863694) **SUCCESS, 174/174 tests**, 7 migrations and LIVE GitHub via R1D SERVICE REST TestClient + existing R1A/R1B/R1C/Mem0/Ollama regressions PASS. No reviewer/DONE.
- **G01 proposal:** [R2_R1D_G01_POLICY_LIFECYCLE_DECISION_R0.md](work03b/R2_R1D_G01_POLICY_LIFECYCLE_DECISION_R0.md). Append-only activation/disable/supersede, DB-clock expiry, shared task row lock, 14 future negative cases **NOT EXECUTED**. Proposed ONLY; no ratification/SQL implementation.
- Pending explicit choices: activation authority/quorum, first internal tenant, expiry, disable/revocation, named legacy lab exceptions, source ACL/consent/retention; G04/G05 production still blocked.
- Docs+two handoffs only in SI-MH-0040, own CI pending; no code/new privileges/main/JARVIS/PULSE/vendor Mem0 changes. R2 R1C lab flag remains OFF by default.
- NEXT: ratify G01 then implement lifecycle transactionally with tests; do not advance production/DONE.

## SI-MH-0041 — Safety of disposable synthetic PostgreSQL DB (CI PENDING)

- Prior `develop@099b5e9d405bb16660a2b565bf221db33e689638` [Actions 43259970366](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43259970366) PASS 174/174 + R2 R1D G03 LIVE + Mem0/Ollama.
- `urlsplit` hostname-only check missed libpq `hostaddr` URI/env redirection; dangerous in synthetic scripts calling TRUNCATE. New `lab_boundary.py` validates query/env/host resolution, explicit user and /rw_test port 5432. R2 experimental API + four destructive CI scripts now call it.
- New `test_lab_db_boundary.py` 16 pure tests; 190 expected, **CI PENDING**. [Report](work03b/R2_R1D_LAB_DB_BOUNDARY_SI_MH_0041.md).
- G01 approval/expiry/tenant/consent NOT RATIFIED, G04/G05 blocked. No migrations/new production endpoints, main/JARVIS/PULSE/vendor Mem0 unchanged. Next observe run SI-MH-0041 and append actual results SI-MH-0042.

## SI-MH-0042 — Lab DB connection boundary VERIFIED 190/190

- Code baseline `d2c06290ec5593324b8c1b84ad96ef3bd335a05e`: [GitHub Actions 43401900930](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43401900930) SUCCESS, `Ran 190 tests / OK`, migrations 0001..0007, GitHub R1A/R1B/G03 LIVE, R1C independent agents and MCP/REST/PostgreSQL/Mem0/Ollama regressions PASS.
- New 16 `lab_boundary` tests validated rejection of DSN query hostaddr, env PGHOSTADDR/PGSERVICE/PGSERVICEFILE, unsafe hosts/database/port and injected redirects before database connection. Lab safety only, not production isolation guarantee.
- [Verified evidence report](work03b/R2_R1D_SI_MH_0042_CI_EVIDENCE.md). This checkpoint is docs-only, **new CI PENDING**, preserve previous proof run.
- G01 lifecycle/tenant authority expiry/disable/retention NOT RATIFIED; no policy schema changes, review/DONE or production route, main/JARVIS/PULSE/vendor Mem0 untouched.
- NEXT: obtain explicit G01 authority/quorum/expiry/tenant/consent decisions; then implement lifecycle with migrations and 14 tests and full regressions.

## SI-MH-0043 — CI SI-MH-0042 verified, 190/190

- `develop@bea6dd3ed4cc27ed841e3fc3d3c8fd6a469c5d27`: [Actions 43402401931](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43402401931) SUCCESS; 190 tests OK, migrations 0001..0007 PASS, GitHub LIVE R1B/G03 and R1C two-agent/MCP/Mem0/Ollama E2Es PASS. Implementation SI-MH-0041 also SUCCESS [43401900930](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43401900930).
- [Verified CI report](work03b/R2_R1D_SI_MH_0043_CI_EVIDENCE.md) appended; SI-MH-0043 itself docs-only; its CI separate.
- G01 activation/expiry/disable/supersession, actor authority, tenant consent and retention still DRAFT NOT RATIFIED; no code/migrations for G01, no reviewer/DONE or production access. Continue only after explicit operator decision.

## SI-MH-0044 — Seven destructive PostgreSQL test fixtures secured (CI pending)

- Last HEAD `develop@bbd731d6e30640df5f35da95bf9db979456287db`, [Actions 43402943623](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43402943623) SUCCESS by GitHub metadata; last exact test log 190 PASS [43402401931](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43402401931).
- Found 7 PostgreSQL unittest modules using stale URI-only `_SAFE` checks before `TRUNCATE`, including the R1B fixture reused in R1C REST tests. Replaced all with `lab_boundary.is_disposable_postgres` and use-time `require_disposable_postgres` before any DB connection. Four pure tests added to guard behavior and fixture source completeness.
- [Implementation audit](work03b/R2_R1D_LAB_TEST_FIXTURES_SI_MH_0044.md). **194 tests expected, CI pending**; no G01 ratification, G04/G05 approval, new SQL migrations or production route, reviewer/DONE, main/JARVIS/PULSE/vendor Mem0 changes.
- NEXT: inspect SI-MH-0044 Actions and append exact evidence in SI-MH-0045. G01 requires approval of tenant authority/quorum/expiry/retention first.

## SI-MH-0045 — CI PostgreSQL test fixtures 194/194 VERIFIED

- `develop@bc50bf4652301ad0770c5463c3efcdc629cae433`: [Actions 43478925313](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43478925313) **SUCCESS**, `Ran 194 tests / OK`, seven migrations, R1A/R1B/G03 GitHub LIVE REST, R1C independent agents and MCP/REST/PostgreSQL/Mem0/Ollama E2Es all PASS.
- Seven destructive test fixtures now share `lab_boundary` guards at unittest collection and each `setUp`. Four new tests pass. [Verified report](work03b/R2_R1D_SI_MH_0045_VERIFIED.md).
- Only documentation and both handoffs changed in this checkpoint, its own CI **PENDING**. G01 not ratified, 14 lifecycle tests NOT_EXECUTED; no G04/G05 release/OIDC/privacy or DONE/review, main/JARVIS/PULSE/vendor Mem0 preserved.
- NEXT: explicit G01 operator decisions (authority/quorum/expiry/scope/legacy source consent/retention), then design approved SQL and integration tests.

## SI-MH-0049 — G01 INTERNAL LAB policy lifecycle foundation (CI pending)

- Parent `dc2daaff69df6357454473d2e7fc7ecdce9903e7` [Actions 43601430844](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43601430844) SUCCESS. SI-MH-0046/47/48 research and CI retained.
- Opt-in LAB-only G01 event journal migration 0008, internal token-authenticated HUMAN proposal and independent HUMAN activation for 7 days, append-only DISABLED/SUPERSEDED, per-project grants, task lock and idempotency/generation. **Not a public admin API or release**.
- Eight PostgreSQL synthetic tests added; 202 expected count; CI PENDING. [Implementation notes](work03b/R2_R1D_G01_SI_MH_0049_FOUNDATION.md).
- G01 not yet enforced in EvidenceLedger pre/post-GitHub; no claim of G01 verified chain yet. Next link verifier and test revocation/replay/midflight LIVE under new pilot flag. Customer tenant/consent/retention/OIDC and G04/G05 remain blocked. No main/JARVIS/PULSE/vendor Mem0 changes.

## SI-MH-0050 — Corrected G01 first CI failures; rerun pending

- SI-MH-0049 [CI 43602331541](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43602331541) FAILED: migration 0008 PASS but 202 tests had one dict_row KeyError after disabled-event count and one static migration allowlist mismatch. No provider LIVE regression reached in failed run.
- Fixed `fetchone()["n"]` on named count column and added legitimate migration 0008 to static layout test. [Failure report](work03b/R2_R1D_G01_SI_MH_0050_FAILURE_FIX.md). Two handoffs updated.
- New CI PENDING; still no G01 enforce-before/after-GitHub code or approval/DONE, no G04/G05 production. Research commits SI-MH-0046/47/48 preserved.

## SI-MH-0051 — G01 policy enforcement before and after provider; CI PENDING

- G01 event schema+two HUMAN tokens [Actions 43602557496](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43602557496) SUCCESS, 202/202 and 8 migrations. New G01 checks in verifier G01 mode lock task during preflight and idempotent replay; revalidate active/DB expiry after GitHub under lock. HTTP opt-in gated.
- Six new PG tests (208 expected), dedicated CI G03 GitHub HTTPS real via REST with two HUMAN approval, SERVICE check, policy disable and old key replay HTTP409, then grant revoke HTTP403. New marker `WORK03B_R2_R1D_G01_LAB_POLICY_LIVE_PASS`. [Implementation details](work03b/R2_R1D_G01_SI_MH_0051_ENFORCEMENT.md).
- New CI PENDING. G01-12 restore and full independent G01 tenant consent/retention/OIDC authority remain OPEN, G04/G05 production blocked; no reviewer/DONE.
- SI-RD research and pinned vendor/main/JARVIS/PULSE unchanged; next check CI and fix using new handoff checkpoint.

## SI-MH-0052 — G01 internal policy lifecycle LIVE verified, 208/208

- `develop@ff39c4f5e8b964b01bbe410b2004bd95c38027ea` [Actions 43603129072](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43603129072) SUCCESS: 208 tests OK, 8 migrations, R2 G01 distinct HUMAN approvals + actual GitHub REST LIVE marker, old idempotency replay denied after DISABLED, R1A/R1B/R1C/Mem0/Ollama all PASS. [Detailed evidence and gate matrix](work03b/R2_R1D_G01_SI_MH_0052_VERIFIED.md).
- G01 pilot is LAB-only and OFF by default; no public policy admin API, review/DONE, private data, customer tenant/OIDC/consent/retention, G04/G05 release. Remaining real independent two-process race, expiry during GET, cross-tenant admin and actual backup/restore tests OPEN. SI-MH-0049 first FAIL retained and repaired SI-MH-0050.
- SI-MH-0052 docs + both handoffs only, its own CI PENDING. No changes main/JARVIS/PULSE/vendor Mem0, preserve SI-RD research. NEXT: G01 hardening and recovery acceptance before any product deployment.

## SI-MH-0054 — G01-HARDEN: process race / expiry / exact admin idempotency (CI PENDING)

- Baseline `develop@690100e46d10a4b9c6d80b609c4cbac860dba795`, [Actions 43605297383](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43605297383) SUCCESS, 208/208 + 8 migrations + G01 LIVE GitHub and Mem0/Ollama regression.
- `policy_lifecycle.py` replay payload now checks reason, successor, original predecessor generation and terminal state. Eight synthetic tests add two separately spawned processes for revoke-vs-verify, DB-clock expiry during mock provider response, cross-org admin scope, stale payload/generation and exact disable replay. **216 tests expected; new CI PENDING.** [Detailed notes](work03b/R2_R1D_G01_SI_MH_0054_HARDEN.md).
- G01 remains internal opt-in lab only. Real backup/restore (G01-12) and production tenant consent/OIDC/source ACL/retention, review/DONE, G04/G05 still OPEN/BLOCKED. No SQL/HTTP/CI workflow/main/JARVIS/PULSE/vendor Mem0 changes. Independent SI-RD research from SI-MH-0053 preserved.
- NEXT: inspect CI job/log evidence and append result under SI-MH-0055.

## SI-MH-0055 — G01-HARDEN 216/216 VERIFIED; logical DB restoration check introduced

- Source `develop@fc768ac8f99d4f4fc3a572c7eac26ae3c7e7493e` [Actions 43606091450](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43606091450) **SUCCESS**, `216 tests / OK`, 8 migrations, LIVE G01 GitHub REST, two spawned-process race + during-fetch expiry, MCP/Mem0/Ollama E2E PASS.
- New synthetic lab-only G01-12 native PostgreSQL custom-format dump/restore script and CI step: separate ephemeral DB, source vs restored lifecycle/attempt/task/evidence equality, revoked policy stays terminal, SQL append-only immutable, cleanup. [Engineering notes](work03b/R2_R1D_G01_SI_MH_0055_LOGICAL_RESTORE.md).
- **NEW CI PENDING**; expected marker `WORK03B_R2_R1D_G01_NATIVE_RESTORE_PASS` not yet confirmed. No new SQL migration, production/PITR, private data, tenant consent/retention/OIDC, reviewer/DONE, main/JARVIS/PULSE/vendor Mem0 changes.
- NEXT: check CI restore marker and 216 suite/G03/Mem0 regressions; repair if necessary, append evidence in SI-MH-0056.

## SI-MH-0056 — G01-HARDEN + native logical restore CI VERIFIED

- Code baseline `ecb3a45e4a0be6b55eba561a3519c19fd76ebfa2` [Actions 43606718445](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43606718445) **SUCCESS 216/216**, all eight migrations, R2 G01 policy LIVE GitHub REST, native `pg_dump` / `pg_restore` into separate random ephemeral DB, exact policy/events/attempts/tasks/evidence snapshot comparison, terminal disable still enforced, append-only trigger preserved, temporary DB/archive cleaned, R1C and MCP/Mem0/Ollama PASS. [Full matrix/report](work03b/R2_R1D_G01_SI_MH_0056_VERIFIED.md).
- G01-12 **LAB LOGICAL RESTORE PASS** but physical PITR/DR/RPO/RTO/OIDC/tenant consent/retention, private source ACL and production G04/G05 **OPEN**; no reviewer/DONE, no customer onboarding.
- This SI-MH-0056 is docs-only + both handoffs; its own CI PENDING. `develop` unprotected per GitHub metadata, no branch settings altered; main/JARVIS/PULSE/vendor Mem0 preserved.
- NEXT: G04 scoped identity/privacy threat model and approval gates; no production work until operator authorization.

## SI-MH-0057 — G04 Identity / Tenant / Privacy (DESIGN DRAFT; no implementation)

- Baseline `develop@072f7f4a5922eab105dc2d063a376c9a8a7c974c`, [Actions 43607079915](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43607079915) SUCCESS 216 tests, 8 migrations, G01 LIVE GitHub policy + native logical restore + Mem0/Ollama. GitHub `develop` is unprotected (confirmed metadata).
- Existing code has hashed opaque API tokens and project permissions; no enterprise OIDC, workload identity, tenant membership+resource ACL+RLS, private source consent, independent Mem0 authorization or approved retention/deletion. Public client/onboarding & production remain BLOCKED.
- Authored [G04 architecture](work03b/G04_00_IDENTITY_TENANCY_PRIVACY_ARCHITECTURE_R0.md), [18 threats](work03b/G04_01_THREAT_MODEL_AND_TRUST_BOUNDARIES_R0.md), [12 operator decisions](work03b/G04_02_DECISION_AND_ACCEPTANCE_MATRIX_R0.md), [28 proposed acceptance oracles](work03b/fixtures/G04_ACCEPTANCE_ORACLES_R0.jsonl), all NOT RATIFIED/NOT IMPLEMENTED. No runtime/schema/CI edits, no private data, no review/DONE, no main/JARVIS/PULSE/vendor Mem0 changes.
- CI for this docs-only SI-MH-0057 PENDING. NEXT: operator decision D01–D05 and D12 first, then separately approved synthetic G04 implementation and security tests; D09/D10 require jurisdiction-specific legal/privacy validation.

## SI-MH-0058 — G04 design CI VERIFIED, no security code authorized

- G04 R0 design base `aaee51f592d0746b5c25fde122909d1f4175f41c` [Actions 43608329040](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43608329040) SUCCESS: 216/216 existing lab tests, migrations 0001..0008, G01 GitHub REAL/REST and native restore, R1C and Mem0/Ollama PASS. [Verified report](work03b/G04_SI_MH_0058_DESIGN_CI_VERIFIED.md).
- G04 18 threat entries, D01–D12 OPEN decision matrix, 28 NOT_IMPLEMENTED future oracles; **zero G04 runtime tests implemented/executed**, no OIDC, RLS, customer data, private source consent, retention/deletion or G05 release.
- This SI-MH-0058 only appends evidence and updates both handoffs, own CI PENDING. main/JARVIS/PULSE/vendor Mem0 unchanged.
- NEXT: D01–D05 & D12 explicit operator ratification for synthetic internal prototype; legal/privacy D09–D10 separate; no customer staging/production before G04/G05 gates.

## SI-MH-0059 — G04 design docs CI verified, approvals remain open

- `develop@8df0d374dd7fcb83b2109ac7380c138935a02b23` [Actions 43608719030](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43608719030) SUCCESS 216/216 existing tests + eight migrations + G01 real LIVE provider/REST and native PG restore + Mem0/Ollama. [Verified source](work03b/G04_SI_MH_0059_CI_VERIFIED.md).
- G04 four design assets unchanged: 18 threats (not pen test findings), D01–D12 OPEN, 28 NOT_IMPLEMENTED future tests; zero G04 code/tests executed. No customer access, OIDC, RLS, private source consent, data deletion, production G04/G05 or review/DONE.
- SI-MH-0059 only docs and both handoffs, own CI PENDING. NEXT ratify D01–D05/D12 for scoped synthetic work; D09/D10 require legal/privacy decision. main/JARVIS/PULSE/vendor Mem0 untouched.

## SI-MH-0061 — D01–D05/D12 G04-A0 piloto sintético RATIFIED (CI PENDING)

- HEAD parent develop@61a5d18a17c5fddb60373bf4e664cc89a1dc8ac4, [CI 43610801921](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43610801921) SUCCESS 216/216. Concurrent SI-MH-0060 research unchanged.
- [Decision receipt](work03b/G04_A0_OPERATOR_DECISION_R1.md): internal RIGHTWARE + 2 fake orgs, OIDC/PKCE/MFA and short asymmetric workload ID as design principles (provider NOT CHOSEN), explicit membership, resource grants+RLS goal, required branch protection/CI/review (NOT CONFIGURED). D06–D11 OPEN.
- [Implementation](work03b/G04_A0_SI_MH_0061_IMPLEMENTATION.md): pure g04_a0_synthetic_policy.py, lab guard, 21 negative tests; 237 expected total, CI PENDING. Synthetic claims are forgeable, no real auth; no HTTP/MCP/Mem0 wiring. 28 G04 R0 oracles still NOT_IMPLEMENTED.
- No DB migration, clients/private data, production/staging, reviewer/DONE, main/JARVIS/PULSE/vendor Mem0 changes. NEXT validate CI; later choose IdP and approve distinct G04-A1/A2 implementation.

## SI-MH-0062 — G04-A0 synthetic authorization CI VERIFIED (237 tests)

- Code HEAD develop@c387217e75bb6fab836e62a4306f648debd9e213, [Actions 44113475872](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/44113475872) SUCCESS 237/237 (216+21), eight migrations, real GitHub/G01 native restore/R1C/Mem0-Ollama E2Es PASS. [Verified evidence](work03b/G04_A0_SI_MH_0062_VERIFIED.md).
- D01–D05/D12 RATIFIED principles restricted to internal synthetic pilot only; provider OIDC/workload vendor and branch ruleset implementation remain pending. 28 original G04 real DB/E2E oracles still NOT_IMPLEMENTED, not part of 237.
- No client identity, production tenant ACL/RLS, private-source access, data retention, reviewer/DONE, public deployment or main/JARVIS/PULSE/vendor Mem0 changes. SI-MH-0062 docs-only own CI PENDING.
- NEXT: G04-A1 identify real IDP/workload strategy; G04-A2 obtain DB resource ACL/RLS approval; D12 actual branch protection coordination.

## SI-MH-0063 — RIGHTWARE proprietary Intelligence Engine STRATEGY + experimental E0 (CI PENDING)

- Baseline develop@25ed1695b5daafc14c182aad288304398fda81e5, [Actions 44114227352](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/44114227352) SUCCESS 237 tests, 8 migrations, GitHub G01 LIVE/native restore and Mem0/Ollama. G04-A0 limited synthetic tests remain, G04-A1 real identity and A2 RLS not yet implemented.
- Operator explicit strategic mandate to create own RIGHTWARE intelligence/data science engine, not only reverse engineering or vendor wrappers. [Strategy R0](research/RIGHTWARE_INTELLIGENCE_ENGINE_STRATEGY_R0.md), [scientific protocol](research/RIGHTWARE_INTELLIGENCE_ENGINE_RESEARCH_PROTOCOL_R0.md). Trainable ranker/calibration and validated proprietary models are FUTURE HYPOTHESES; own LLM foundation training NOT APPROVED.
- New `experimental_engine_e0.py`: independent offline research BM25 baseline (public algorithm) + synthetic authority/scope/time/abstention, not production auth/fact verifier; 22 pure new tests, 259 expected CI PENDING. [Report](research/SI_MH_0063_RIGHTWARE_ENGINE_E0.md).
- Existing sealed SI-RD A0-GLOBAL-02 v0.8 corpus/key **not used for training/tuning**. 28 G04 oracles still NOT_IMPLEMENTED. No production/client/data, DB migrations, REST/MCP, Mem0, JARVIS/PULSE/main/vendor, reviewer/DONE changes. NEXT verify exact CI on new SHA; plan E1 data science independently of G04 IAM choice.

## SI-MH-0064 — RIGHTWARE Engine E0 independently verified in CI (259 tests)

- `develop@7aa7ae0749d6f0606eba65fa2d3dc0249a53ff87` [Actions 44313829879](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/44313829879) **SUCCESS** 259/259 (237 prior + 22 pure synthetic research E0), all 8 migrations, G01 LIVE/provider and native restore, R1C and real MCP/Mem0/Ollama PASS. [Evidence report](research/SI_MH_0064_RIGHTWARE_ENGINE_E0_VERIFIED.md).
- Official strategic direction: RIGHTWARE to develop proprietary intelligence/data science engine; E0 is research-only lexical BM25/authority/time/abstention reference, NOT proprietary trained ML/LLM or production identity/answer validator. Blind SI-RD A0-GLOBAL-02 v0.8 sealed evaluator untouched.
- New SI-MH-0064 only evidence docs + both handoffs; own CI PENDING. No new DB/API, client/private data, main/JARVIS/PULSE/vendor edits. G04-A1/A2 and 28 G04 real acceptance oracles still NOT IMPLEMENTED. NEXT E1 independently labelled training sets/model selection without test leakage and parallel G04 IAM.

## SI-MH-0065 — FOCUS: E1 FULL Learning & Evaluation, G04 independent security

- Source `develop@9461e8c8cc4ab506ad9441ea2910c058cd1b26b7`, [CI 44314535706](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/44314535706) SUCCESS 259/259; existing E0 scientific synthetic tests ≠ trainable E1 engine or benchmark superiority.
- User reaffirmed **E1 includes entire arc**: independently licensed/synthetic data + leak-free splits (E1.1/ENG-E1-01); BM25/dense/hybrid fair baselines (E1.2); **RW-R1 trainable** (E1.3); calibration/abstention (E1.4); held-out blinded scientific comparison PT/EN, temporal/authority, confidence intervals/cost (E1.5). Each gate NOT_IMPLEMENTED. [Frozen order](research/RIGHTWARE_ENGINE_E1_EXECUTION_ORDER_R1.md), [decision receipt](research/SI_MH_0065_E1_FOCUS_AND_SEQUENCE.md).
- G04 parallel but separate: OIDC/workload/DB-RLS/consent still NOT IMPLEMENTED; do not expose E1 to private/customer data until authorization. A0 sealed challenge remains untouched; BEIR/LongMemEval/RAGAS methodology only. No new code/API/DB, no main/JARVIS/PULSE/vendor Mem0 changes. Own docs CI PENDING.
- NEXT **only principal task** E1.1/ENG-E1-01; no trained ranker/prod claims before actual model and independent evaluation.

## SI-MH-0066 — E1 plan CI VERIFIED, full E1 learning/evaluation remains NEXT

- Parent `develop@5c618eb4080ed86500157d7a4275a5df54d07f7e`, [CI 44320181640](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/44320181640) SUCCESS 259/259 + migrations 0001–0008, G01 LIVE/native restore and MCP/Mem0/Ollama PASS. [Evidence](research/SI_MH_0066_E1_ORDER_CI_VERIFIED.md).
- [E1 full execution sequence](research/RIGHTWARE_ENGINE_E1_EXECUTION_ORDER_R1.md): E1.1 licensed/synthetic data and splits → E1.2 fair baselines → E1.3 learned RW-R1 → E1.4 calibration → E1.5 held-out scientific comparison. All E1 gates remain NOT_IMPLEMENTED; prior 259 tests are existing E0/G01/G04-A0, not E1 training.
- G04 identity/tenant/security separate parallel track, real OIDC and RLS NOT IMPLEMENTED; no private/client data, new code, main/JARVIS/PULSE/vendor edits. This docs-only SI-MH-0066 own CI PENDING. NEXT exclusive active mission ENG-E1-01/E1.1.

## SI-MH-0067 — E1.1 ENG-E1-01 implemented as a controlled synthetic data pipeline (CI PENDING)

- Source develop@134739d4ae7a89ce01931a365d9ae045e21c49f6 SI-MH-0066, [CI 44320181640](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/44320181640) SUCCESS 259/259; SI-MH-0066 own run 44320844769 observed SUCCESS before changes.
- New [data foundation](research/ENG_E1_01_DATA_FOUNDATION.md): 84 original synthetic documents, 60 PT/EN queries, family-disjoint train/dev/test, graded source mappings and negatives, [SHA256 manifest](research/e1_01/manifest.json); independent from sealed SI-RD-03A benchmark. New offline SHA/scope/temporal leakage audit + E0 BM25 hit@k/MRR/nDCG/negative diagnostic, 24 unit tests and CI pipeline step; 283 suite tests expected, CI PENDING.
- IMPORTANT rule-authored gold, public test labels and shared template structure mean E1_DATA_READY remains REVIEW_REQUIRED, not scientific gate PASS. E1.2 baseline comparison, E1.3 trained own ranker, E1.4 calibration and E1.5 blinded science NOT STARTED. G04 real OIDC/RLS and 28 actual oracles still OPEN.
- No prod/client/private sources, new SQL/API, main/JARVIS/PULSE/vendor Mem0 modifications. NEXT check CI, then improve independent human labels/semantic split audit before E1.2.

## SI-MH-0068 — ENG-E1-01 initial CI failure preserved, synthetic project guard repaired

- `develop@f027a1fdde4d6cda7cb4a8fc186d6d7b96931531` [Actions 44322381727](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/44322381727) **FAILED**: `E101DatasetTests.setUpClass` raised `DataIntegrityError: non-synthetic document identifier` before 24 new tests executed; initial CI did NOT prove 283 PASS. [Exact diagnosis](research/SI_MH_0068_E1_01_CI_REPAIR.md).
- Cause: legitimate `other-project` decoy `syn-other-project-*` denied by overly strict generic ID prefix. Repair validates synthetic `syn-` globally and maintains exact role-aware foreign/project isolation later. JSONL/hashes/labels unchanged. 283 expected CI PENDING.
- E1.1 review REQUIRED; no E1_DATA_READY/human gold/real model, no G04 private auth/tenant, no E1.2+ or main/JARVIS/PULSE/vendor/production changes. NEXT: inspect new CI.

## SI-MH-0069 — E1.1 software pass 283/283, negative-control E0 warning

- HEAD parent `develop@c1ea2f947033cc7f05cbf207df7ef7203d64c6c3`, [Actions 44323032454](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/44323032454) **SUCCESS 283/283** (259 + 24 E1.1), all eight migrations, E1_01_DATA_INTEGRITY_PASS, G01 real GitHub/native restore and MCP/Mem0/Ollama PASS. Previous E1.1 CI 44322381727 failure (synthetic decoy ID guard) preserved. [Evidence & limitations](research/SI_MH_0069_E1_01_CI_VERIFIED.md).
- On simple rule-authored synthetic fixture: 36 positive queries E0 lexical hit@1 and nDCG@5 = 1.0, **NOT MODEL SCIENCE**; **24/24 negative cases still yielded EVIDENCE_CANDIDATE**, no forbidden source ID. Distinguish candidate output from actual generated hallucinations; no output text/answer model.
- Engineering dataset/versioned hashes/splits/runner pass, but `E1_DATA_READY` scientific **REVIEW_REQUIRED**, due template similarity, simplistic per-family project isolation, open synthetic rule labels and no independent annotation/true hidden holdout. E1.2/E1.3/E1.4/E1.5 NOT_STARTED, G04 real IAM/RLS unresolved. No prod/client data or vendor modifications.
- SI-MH-0069 doc-only + both handoffs, own CI PENDING. NEXT **ENG-E1-02 / E1.1B** harder independent corpus, human rubric and blind held-out tests; do not tune sealed SI-RD oracle.

## SI-MH-0070 — ENG-E1-02 dataset quality hardening in progress (CI PENDING)

- Base `develop@0ccfa21b8650a95d9cff0ac6cdd918556f5542cb` [Actions 44323888002](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/44323888002) SUCCESS 283/283, eight migrations, E1_01 integrity + G01 GitHub/native restore and Mem0/Ollama.
- [E1.1B new independent engineering fixture](research/SI_MH_0070_E1_02_QUALITY.md) 56 multi-domain original synthetic source records, 32 PT/EN queries; authorized projects shared across groups within split to avoid trivial per-family selection, cross-tenant and cross-project controls. 24 provisional rule labels on train/dev, 8 evaluation queries **NO GOLD**; [SHA256 manifest](research/e1_02/manifest.json), code near-duplicate and integrity audit, 20 new tests. 303 expected CI PENDING.
- [Human annotation protocol](research/e1_02/ANNOTATION_RUBRIC_R0.md) drafted, NO annotators or adjudication yet. E1_DATA_READY remains REVIEW_REQUIRED; public unlabelled eval questions ≠ true blinded independent held-out benchmark. E1.1 original corpus/hashes and sealed SI-RD A0 GLOBAL 02 evaluator unchanged. E1.2/3/4/5 and real G04 IAM/RLS not implemented; no private/customer/production/new SQL/API/main/JARVIS/PULSE/vendor Mem0 changes.
- NEXT: inspect CI, record findings accurately, then independent human review and real evaluator holdout; no trained RW-R1 or scientific superiority claim.

## SI-MH-0071 — E1.1B quality audit CI PASS 303/303, scientific review STILL REQUIRED

- Source `develop@6260fc220b7112382de80608cc1593c756b6af52`, [GitHub Actions 44327416091](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/44327416091) **SUCCESS 303/303** (283+20), eight migrations, E1_01 and E1_02 audit PASS, R2 G01 GitHub LIVE/native PostgreSQL restore and real MCP/Mem0/Ollama PASS. [Exact evidence](research/SI_MH_0071_E1_02_CI_VERIFIED.md).
- On **rule-authored synthetic** E1.1B: E0 train 7/8 hit@1 and 8/8 negative candidate emissions, dev 3/4 hit@1 and 3/4 negative candidate emissions; 0 out-of-scope source IDs. **No eval scores (8 query labels absent)**. No real independent review or trained ranker, so NOT science superiority.
- E1_DATA_READY scientific remains REVIEW_REQUIRED: 2 independent human annotation rounds, evidence spans/adjudication/agreement, genuine evaluator-held-out gold and human semantic leakage review absent. E1.2 baselines, E1.3 trained RW-R1, E1.4 calibration, E1.5 blind comparison not started; G04 OIDC/RLS still open.
- SI-MH-0071 docs-only + both handoffs, own CI PENDING; main/JARVIS/PULSE/vendor Mem0 unchanged. NEXT ENG-E1-03/E1.1C independent human review and secure gold custody without fabricated reviewers.

## SI-MH-0072 — SIC folder, artifact register and current recovery map (docs only)
- Baseline `develop@9ce74749bbb62d8ed17e915e94bbf9d303446005` CI [44328297491](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/44328297491) `completed/success`. Criada a pasta [SIC_SHARED_INTELLIGENCE_CORE](SIC_SHARED_INTELLIGENCE_CORE/README.md) com 7 documentos e 1 JSON; README raiz actualizado. 40 caminhos existentes confirmados; 10 nomes/hashes externos registados, sem importar segredos. Reconciliado próximo gate E1.1C. CI deste commit PENDING; sem alterações de Core/SQL/runtime/main/JARVIS/PULSE.

## SI-MH-0073 — ENG-E1-03 E1.1C independent review *infrastructure* (CI PENDING)

- Base `develop@8417dd163e0e55f3de0a80d6847f912449bfada2` SI-MH-0072 SIC dossier [Actions 44335025606](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/44335025606) **SUCCESS** 303 tests existing. SIC files/docs preserved.
- [Implementation report](research/SI_MH_0073_E1_03_REVIEW_WORKFLOW.md) / [reviewer custody protocol](research/e1_03/REVIEW_CUSTODY_AND_GATE_R0.md): new offline packet 42 synthetic train/dev sources, 24 queries **without gold, eval or author labels**; two BLANK local reviewer forms; strict validator and agreement, `.runtime/` untracked private inputs and exclusive output, no HTTP integration. +25 security/quality tests, **328 expected**, new CI step self-check pending.
- Human reviewers=0, real adjudication=0, evaluator gold=none; self-attestation/2 pseudonyms never proof of real independent persons. `E1_DATA_READY=REVIEW_REQUIRED`, E1.2–E1.5 and G04 real OIDC/RLS still open. No evaluator eval/scoring, no product deployment, SQL/API, main/JARVIS/PULSE/vendor Mem0 changes. NEXT inspect CI, then external independent review and holdout under privacy-controlled custody.

## SI-MH-0074 — ENG-E1-03 initial CI FAIL preserved; scratch folder and label metadata repaired

- Parent `develop@249f82d0c70003e71e9d6bae298907e8a8eeefb9` [Actions 45344586199](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/45344586199) **FAILED**: 328 tests ran, 1 error in reviewer private-temp test because `.runtime/` absent. CI E1_03 self-check not reached. [Exact failure and repair](research/SI_MH_0074_E1_03_CI_REPAIR.md).
- Fix creates .runtime in isolated test and removes provisional-label SHA key from exported review packet; underlying labels/hashes still fully validated by `read_data`; assert no provisional metadata in packet. Still 25 new tests / 328 total expected, new CI PENDING.
- **No real human reviewer submissions, no adjudication, no gold test labels**. `E1_DATA_READY=REVIEW_REQUIRED`, E1.2–E1.5 and G04 real IAM/RLS untouched. No SQL/API, production, main/JARVIS/PULSE/vendor changes. NEXT new CI results, then actual independent reviewer coordination.

## SI-MH-0075 — ENG-E1-03 E1.1C review-infrastructure CI VERIFIED (328/328)

- Source develop@d160ad7aa3c5cd8554c10bc26d2a6caacdd72b40, [Actions 45344939725](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/45344939725) **SUCCESS 328/328**, eight migrations, E1_01/E1_02 integrity and `E1_03_REVIEW_CONTRACT_PASS` train/dev 42 sources + 24 queries, no provisional gold/eval, real G01 GitHub native restore, agents/Mem0/Ollama PASS. [Exact report](research/SI_MH_0075_E1_03_CI_VERIFIED.md).
- Prior 45344586199 FAILED one test from missing ignored `.runtime/`; SI-MH-0074 fixes validated in new run. `E1_REVIEW_INFRA_READY` as **engineering gate only**; 2 blank independent reviewer templates, pseudo-ID/quote/scope schema, kappa computation and private local storage implemented. **NO actual human reviews, no third adjudicator, no evaluator gold**. No trained RW-R1, E1_DATA_READY SCIENTIFIC REVIEW_REQUIRED.
- E1.2–E1.5 and real G04 identity/tenant RLS still not implemented. SI-RD sealed test and all E1.1B data hashes unchanged; no private/customer/production/SQL/API/main/JARVIS/PULSE/vendor Mem0 changes.
- SI-MH-0075 documents+both handoffs only, own CI PENDING. NEXT **ENG-E1-04** actual independent human review and adjudication, evaluator-only blinded holdout; operator must arrange reviewers without fake test submissions.

## SI-MH-0076 — P0 reviewer packet ordinal ID leakage; patch gate before human review
- [Detailed read-only audit](research/SI_MH_0076_E1_03_BLIND_ID_AUDIT.md): CI 45344939725 SUCCESS 328/328 remains engineering-VALID. Reviu 24 provisional E1.1B labels: **24/24 dedutíveis pelos IDs q1/d1, q2/d2, q3/q4**, ainda exportados pelo `make_packet`; dois formulários idênticos A/B sem gold ficheiro não equivale a blind review. NUNCA marcar E1_DATA_READY como PASS por estes pacotes.
- Próximo ENG-E1-03B: IDs aliases opacos independentes por revisor, mapa privado e embaralhamento, testes de leakage e revisão do AUTHORITY_CONFLICT; só depois convidar dois revisores humanos e adjudicar. 0 reviewers, 0 gold cego; E1.2–E1.5 pendentes. Sem código alterado; CI deste commit PENDING.

## SI-MH-0077 — Reviewer IDs opacos A/B; pacotes antigos proibidos (CI PENDING)

- Base develop@e06c1e6e497ad716e604a6e7a5bd7322fab22704, SI-MH-0076 P0 de IDs q1/d1 que permitem deduzir 24/24 gold provisório. [Fix documentado](research/SI_MH_0077_E1_03B_OPAQUE.md): aliases DOC/QUE aleatórios e separados por revisor; pastas A/B e CUSTODY_ONLY/.runtime; mapping protegido fora do Git, comparação segura com reconciliação.
- 13 testes novos; suite 341 esperada, CI PENDING. Dados originais, hashes, 8 eval unlabeled e SI-RD sealed benchmark intactos. **NÃO É verdadeira avaliação cega** por corpus/rótulos públicos; 0 humanos, 0 adjudicação/gold, E1_DATA_READY REVIEW_REQUIRED. P1 AUTHORITY_CONFLICT permanece aberto.
- G04 OIDC/RLS, E1.2–E1.5 não realizados. Sem dados privados, public API, SQL, main/JARVIS/PULSE/vendor Mem0. Próximo: CI, revisão humana genuína com corpus independente e custódia.

## SI-MH-0078 — ENG-E1-03C conflict annotation v2 (CI PENDING)
- [Contract and implementation](research/SI_MH_0078_E1_03C_CONFLICT_CONTRACT.md): separates authority support grade from explicitly cited contradiction; unverified claim stays grade 0. New opaque v2 packets/custody, private A/B pair reconciliation; +15 mock tests, 356 expected (341+15). Local execution NOT_RUN; new CI PENDING. Previous SI-MH-0077 CI at read completed/success. No actual humans/gold; E1_DATA_READY REVIEW_REQUIRED. No Core/API/SQL/production/main/JARVIS/PULSE/vendor change. NEXT check CI and recruit independent humans + external curator.

## SI-MH-0079 — Reviewer alias+conflict v2 CI VERIFIED 356/356

- Parent `develop@65c2e8b0315af898e5b0771beed123001665775b`, [Actions 45346784374](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/45346784374) **SUCCESS 356/356**, 8 migrations, E1_03B alias/no-eval/no-gold marker, G01 GitHub LIVE/native PostgreSQL restore, full Mem0/Ollama E2E PASS. P0 patch [Actions 45346421772](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/45346421772) SUCCESS 341/341. [Detailed verifiable CI](research/SI_MH_0079_E1_03_REVIEW_CI_VERIFIED.md).
- New v2 HUMAN REVIEW *protocol software* separates textual contradiction evidence (`conflict_claims`) from authority-grade relevance; opaque A/B alias maps stay in private `.runtime/CUSTODY_ONLY`. **0 human reviewers, 0 adjudication, 0 evaluator-only independent gold**, underlying public texts/labels searchable; E1_DATA_READY REVIEW_REQUIRED. No RW-R1 training, no E1.2–E1.5 implementation or real G04 IAM/RLS.
- NEXT ENG-E1-04 actual independent human reviews, expert adjudication and private evaluator-controlled blind corpus; do not distribute old v1 packets. SI-MH-0079 docs-only own CI pending; main/JARVIS/PULSE/vendor Mem0 unchanged.

## SI-MH-0080 — ENG-E1-04 ready for real human execution (AWAITING REVIEWERS)
- SI-MH-0079 docs CI 45347242669 SUCCESS; engineering v2 356/356 verified at 45346784374. [Runbook](research/e1_04/OPERATOR_RUNBOOK.md), [guide](research/e1_04/REVIEWER_GUIDE_PT_EN.md), [offline reviewer form](research/e1_04/REVIEWER_OFFLINE.html), [receipt template](research/e1_04/ADJUDICATION_AND_HOLDOUT_RECEIPT_TEMPLATE.json), [curator protocol](research/e1_04/INDEPENDENT_HOLDOUT_PROTOCOL.md). 8 mock helper checks passed; browser smoke NOT_RUN; local export/dispatch NOT_RUN; new CI PENDING. 0 humans, 0 submissions, 0 adjudication, no reserved gold. E1_DATA_READY REVIEW_REQUIRED. NEXT select actual independent reviewers, perform local browser smoke + export, collect submissions. No model/production/G04/Core/API/SQL/main/JARVIS/PULSE/vendor edits.

## SI-MH-0081 — Continuidade por output: decisão oficial e recuperação CI SI-MH-0080

**Data:** 2026-11-24 Africa/Maputo (UTC+02:00). **Classificação:** DECISÃO OFICIAL DO OPERADOR / CI ANTERIOR VERIFIED. **Base:** `develop@d30395071eed1fbaa94055f986d4fb10a4b8b2a0`.

**Contexto:** a conversa de desenvolvimento anterior atingiu o limite. A recuperação por Git identificou SI-MH-0080, um commit depois do SI-MH-0079, sem perda dos handoffs versionados. O operador determinou que cada output relevante seja registado no GitHub, com histórico detalhado suficiente para retomar sem a conversa.

**Decisão e implementação documental:** reforço de [HANDOFF_POLICY.md](HANDOFF_POLICY.md), com checkpoints por output, registo de trabalho parcial, decisões, erros e evidências, verificação remota antes de declarar conclusão, recuperação após interrupção, e bloqueio REGISTO PENDENTE quando indisponível. Ambos os handoffs actualizados atomicamente no mesmo commit. Política aplica-se a agentes e ferramentas no SIC; não equivale a nova protecção técnica nem à publicação integral de conversas privadas.

**Evidência anterior confirmada directamente:** [Actions 45348458409](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/45348458409), job 138288701428, HEAD d30395071eed1fbaa94055f986d4fb10a4b8b2a0, completed/success; logs `Ran 356 tests in 36.416s / OK`, HANDOFF_POLICY_PASS, E1_03B_OPAQUE_IDS_PASS (actual_reviewers=0), G01_NATIVE_RESTORE_PASS e WORK02D_FULL_MCP_REAL_MEM0_E2E_PASS. 8 migrações e passos CI de verificação GitHub aprovados. A adenda preserva o estado PENDING original do SI-MH-0080; não altera retroactivamente o histórico.

**Limites:** CI próprio deste novo commit PENDING até observação; não houve novos testes locais, runtime, SQL/API, alteração de corpus, G04, vendor, JARVIS/PULSE, main ou produção. Browser smoke e exportação real NÃO EXECUTADOS, revisores=0, submissões=0, adjudicação=0, holdout independente ausente; E1_DATA_READY=REVIEW_REQUIRED. Não divulgar pacotes privados ou gold.

**Próximo passo:** verificar CI deste checkpoint; continuar ENG-E1-04 com browser smoke local, exportação V2, custódia e revisores humanos reais segundo [runbook](research/e1_04/OPERATOR_RUNBOOK.md). E1.2–E1.5 permanecem pendentes. Se não houver revisores, registar BLOCKED_HUMAN_REVIEW, não simular resultados.


## SI-MH-0082 — Local packaging helper; human input required (CI PENDING)
- SI-MH-0081 policy retained. [Report](research/SI_MH_0082_E1_04_PACKAGING_GATE.md). Five mock packaging checks PASS; browser E2E NOT_RUN, real operator export and dispatch NOT_RUN. Human submissions 0; E1_DATA_READY REVIEW_REQUIRED. No Core/SQL/API/G04/main changes.

## SI-MH-0083 — ENG-E1-04A actual ZIP browser smoke prepared; CI PENDING
- Base `develop@afadeb936772a90c94f7ce7b357712d9a059463c`; concurrent advance reconciled without overwrite. SI-MH-0081 [CI 45353879662](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/45353879662) SUCCESS 356/356 (34.495s) with handoff, review contract and real MCP/Mem0/Ollama E2E. SI-MH-0082 CI 45354167631 observed in_progress/PENDING.
- [Report](research/SI_MH_0083_E1_04_BROWSER_SMOKE.md). Added real Chromium smoke script and isolated test-only job to existing CI; actual exporter and SI-MH-0082 archive reused; A/B ZIPs, 24 questions/560 ratings each, mismatched pair and incomplete submission rejection, draft roundtrip, offline context. No completed submissions or human attestations; no uploaded artifacts. Local exact checkout DNS blocked, browser NOT_RUN; own CI PENDING.
- E1_DATA_READY REVIEW_REQUIRED; actual operator export/dispatch NOT_RUN, humans/submissions/adjudication=0, independent holdout absent. No model/Core/SQL/G04/main/JARVIS/PULSE/vendor changes. NEXT verify both CI jobs; local packaging and real human gate, not more infrastructure without concrete issue.


## SI-MH-0084 — E1-X01 provisional ranking notebook (LOCAL EXECUTED; KAGGLE NOT_RUN)

**2026-11-24 Africa/Maputo. Base:** develop@91da42178ceabe9ea73e464d7c71792b2bd71b6e, CI 45354460769 completed/failure. Operator authorized remote experimental notebook without local clone. [Protocol/results](research/SI_MH_0084_E1_X01_EXPERIMENT.md), [notebook](research/notebooks/RIGHTWARE_SIC_E1_X01_KAGGLE.ipynb). Exact notebook blob bd8475a477d38b12256917da8c1518cdaa44f91c, SHA256 069cf9e71fb66c51be6e781bc29f3a7356ec81e6e6c56406c21b217e34af678b. 288 synthetic documents,192 queries, 48 disjoint groups 28/10/10, 15,680 training pairs (56 positives), 7 methods incl 2 real fitted logistic models, 1,344 rankings. Local execution complete, 10 manifest entries verified. Diagnostic 20 answerable queries BM25 nDCG@5 .496, hard authority hybrid .758, learned text .222, learned meta .385; prototypes underperform. Dev threshold 1.01 yields zero acceptance in both dev and diagnostic; risk undefined. No provider decision, no science gate advancement. SI-MH-0083 browser dependency setup failure remains separate; real Core CI job success. Kaggle execution NOT_RUN; actual human reviewers=0. Official E1_DATA_READY REVIEW_REQUIRED and E1.2–E1.5 pending; no A0 sealed data, API/SQL/runtime/G04/main or product changes. Next operator Kaggle Run All and evidence ZIP audit. Both handoffs and registry updated; own CI PENDING.

## SI-MH-0085 — Parallel engineering allocation + ENG-E1-04B runner compatibility repair (CI PENDING)

**2026-11-24 Africa/Maputo. Base:** develop@2b4159b08423ac3ae4f9a66520d1b74f8724035c. **DECISÃO OFICIAL DO OPERADOR:** ambos os agentes desenvolvem em paralelo em áreas distintas, sem duplicar missões. [Registo de coordenação e ownership](SIC_SHARED_INTELLIGENCE_CORE/06_PARALLEL_ENGINEERING.md) atribui TRUST/ENG-E1-04B à conversa de recuperação e LEARN/E1-X01 à conversa original; preserva dois ramos oficiais, publicação atómica com HEAD esperado, handoffs por output, gates e reconciliação sem overwrite. G04/Core future scope requires scoped mission and existing ratifications. No actual distributed lock implemented.

**Evidência:** SI-MH-0084 [CI 45359421948](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/45359421948) completed/failure: core job 138325363680 SUCCESS (logs 356 tests in 36.216s, HANDOFF_POLICY_PASS, real MCP/Mem0/Ollama E2E PASS); browser job 138325361282 FAILED at Playwright installation, exact error "Playwright does not support chromium on ubuntu26.04-x64", same cause as 45354460769. Browser test not reached. **Repair:** pin ONLY e1-04-offline-browser-smoke runner from ubuntu-latest to ubuntu-24.04; core job, pinned Playwright version, notebook and model code unchanged. New CI PENDING; no browser PASS claimed.

**LEARN reconciliation:** E1-X01 reported local fit, 288 docs/192 queries/15680 training pairs, two prototypes underperform, threshold accepts zero, Kaggle NOT_RUN; [frozen report](research/SI_MH_0084_E1_X01_EXPERIMENT.md) unchanged. Operator to return Kaggle ZIP in other conversation. TRUST does not tune or alter X01. Real humans=0, adjudication/holdout absent, E1_DATA_READY REVIEW_REQUIRED. No formal E1.2–E1.5, runtime/SQL/API/G04/main/JARVIS/PULSE/vendor changes. NEXT TRUST verify browser CI, address concrete failure, then local packaging and human review; LEARN reproduce X01 and audit returned ZIP. Both handoffs updated.


## SI-MH-0086 — LEARN: X01 Kaggle reproduction audit
- [Audit](research/SI_MH_0086_E1_X01_KAGGLE_AUDIT.md), [scorecard](research/fixtures/E1_X01_KAGGLE_AUDITED_SCORECARD.json). 10 manifest entries/1344 ranking rows/63 metrics/102 thresholds verified; same metrics as local. Learned text/meta underperform B4; zero coverage abstention, risk undefined. Next proposed LEARN E1-X02 with common candidate eligibility, exact-ID/property and pairwise training, fresh templates. TRUST action remains independent; E1_DATA_READY REVIEW_REQUIRED. Own CI PENDING.

## SI-MH-0087 — TRUST / ENG-E1-04B: CSP-compatible browser test repair (CI PENDING)

**2026-11-24 Africa/Maputo. Base:** develop@8c372187a578dd86d7a8a4c080539713f5b474b5. **Owner:** TRUST. Scoped repair only to existing e1_04 browser test, coordination status and both handoffs; LEARN owns E1-X02 and its artifacts.

**Verified failures:** [SI-MH-0085 CI 45361352225](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/45361352225) and [SI-MH-0086 CI 45362876461](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/45362876461) completed/failure. Ubuntu 24.04 resolved browser installation (Chromium 143.0.7499.4); exporter printed E1_03B_EXPORT_READY. Browser jobs 138331921347 and 138337073002 then failed at smoke line 67, Page.wait_for_function EvalError: string evaluation violates CSP because unsafe-eval is not allowed by script-src 'unsafe-inline'. Latest core job 138337073534 SUCCESS, logs 356 tests in 32.024s, HANDOFF_POLICY_PASS, E1_03B_OPAQUE_IDS_PASS actual_reviewers=0, real MCP/Mem0/Ollama E2E PASS. Full workflows NOT green.

**Repair:** replace all 3 string wait_for_function calls with Playwright locator assertions (error prefix via regex, correct slot success status and visible review panel). Explicit bypass_csp=False; retain offline context, HTTP(S) request detection and abort, existing HTML CSP, actual exporter and ZIP archive checks. No unsafe-eval, no bypass, no product HTML changes. Static replacement checked (no remaining wait_for_function calls); actual new browser run NOT_RUN until CI. New CI PENDING. If failure persists, inspect exact failing step, do not weaken CSP.

**LEARN reconciliation:** [SI-MH-0086 audit](research/SI_MH_0086_E1_X01_KAGGLE_AUDIT.md) records reproduced metrics and 1344 rankings, 10 manifest files verified, two prototypes underperform baseline, zero abstention coverage and risk undefined. This conversation did not receive/re-audit raw ZIP, tune or train X02. LEARN next E1-X02 comparative ranking experiment.

**Next TRUST:** verify browser A/B PASS and core CI, then stop browser infrastructure work absent concrete defects. Real operator export/dispatch, two independent human reviews, adjudication and reserved holdout remain pending. If people not available record BLOCKED_HUMAN_REVIEW; propose separately scoped G04 work within existing approvals instead of blocking all engineering. E1_DATA_READY REVIEW_REQUIRED; formal E1.2–E1.5 unchanged. No G04 implementation, model, corpus, sealed A0, runtime/API/SQL, main/JARVIS/PULSE/vendor changes.


## SI-MH-0088 — LEARN E1-X02 local executed, Kaggle pending
- [Report](research/SI_MH_0088_E1_X02_EXPERIMENT.md), [notebook](research/notebooks/RIGHTWARE_SIC_E1_X02_KAGGLE.ipynb). 4320 rankings; 90 metric rows independently verified. Full pairwise .9052 nDCG vs explicit .9341 and pointwise .9385, no-ID .5714. Dev threshold abstains all, no science gate change. Next LEARN Kaggle reproduction evidence. TRUST independently continues its assigned scope. Own CI PENDING.

## SI-MH-0089 — TRUST: ENG-E1-04B verified; G04-A1-LAB-01 proposed

**2026-11-24 Africa/Maputo. Base:** develop@c4e46021afef8c55b7deda2e60e4af2c3f205470. [Detailed evidence and next decision packet](research/SI_MH_0089_TRUST_BROWSER_CLOSE_G04_A1_SCOPE.md). CI 45364884789 and 45365605458 SUCCESS both jobs, exact logs 356/356 and real Chromium A/B PASS (24 questions/560 ratings each, wrong pair/blank/partial rejected, draft roundtrip, external HTTP(S) requests=0). Prior failures preserved; engineering ENG-E1-04B CLOSED. Operator dispatch and real human reviews=0 documented; adjudication and reserved holdout absent. AWAITING_HUMAN_INPUT / BLOCKED_HUMAN_REVIEW for science, E1_DATA_READY REVIEW_REQUIRED. Do not add review infrastructure without concrete defect.

**Next TRUST:** proposed G04-A1-LAB-01 isolated signed synthetic credential verification, no real IdP or runtime integration. Re-read G04-A0 ratification: only synthetic in-memory evaluator approved; A1/A2 need explicit authorization. Detailed allowed paths, negative test families, identity-vs-authorization boundaries and exit criteria in report. 28 original G04 oracles unchanged NOT_IMPLEMENTED; no new G04 code or tests run. Operator approval requested before implementation.

**LEARN:** SI-MH-0088 X02 local experiment completed, Kaggle evidence pending as recorded, no model promotion. LEARN owns reproduction/audit. No notebook/model/corpus changes. Documentation-only checkpoint, both handoffs and coordination updated; own CI PENDING. No runtime, SQL/API, dependencies, G04, main, JARVIS/PULSE/vendor changes.


## SI-MH-0090 — LEARN: X02 reproduction and evidence support gap
- [Audit](research/SI_MH_0090_E1_X02_KAGGLE_AUDIT.md), [scorecard](research/fixtures/E1_X02_KAGGLE_AUDITED_SCORECARD.json). Kaggle reproduction verified: 4320 rankings, 90 metrics, 102 threshold outcomes; no learned superiority, zero coverage. Dev 9 wrong out of 19 positive-confidence candidates. Proposed X03 assertion-aware support/answerability separate from retrieval, no X03 executed. Formal E1_DATA_READY REVIEW_REQUIRED; TRUST independent. Own CI PENDING.

## SI-MH-0091 — TRUST G04-A1-LAB-01 approved and implemented (CI PENDING)
- Base `develop@17dbc2523b09cec494c7a72d96e5eebed34ba9b1`; operator explicitly approved SI-MH-0089 synthetic-only scope. SI-MH-0090 CI 45367338050 and SI-MH-0089 CI 45367296242 SUCCESS. LEARN retains X03; no algorithm changes.
- [Implementation/decision report](work03b/G04_A1_LAB_01_IMPLEMENTATION.md): isolated RS256 verifier with strict profiles/schema, synthetic clock, snapshot freshness, revocation/generation, fail-closed handling and atomic single-instance one-time exchange receipt. PyJWT 2.15.1 / cryptography 50.0.2 lab-only pinned; 26 real RSA unit tests authored; new isolated workflow, existing CI unchanged. Local exact pinned execution NOT_RUN (checkout DNS unavailable); new CI pending, no PASS claimed.
- No real IdP, real authentication/authorization, provider, DB/ACL/RLS, runtime, API, customer data, main/JARVIS/PULSE/vendor, sealed A0 or LEARN changes. 28 G04 oracles remain NOT_IMPLEMENTED, E1_DATA_READY REVIEW_REQUIRED. NEXT inspect actual CI and record evidence/repairs; human gate remains separate.

## SI-MH-0092 — TRUST G04-A1 fixture error and retired-key continuity repair (CI PENDING)
- Base `develop@b0cba7b78f362932373342ad6f0ada0b615f6133`. Dedicated [CI 45368151669](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/45368151669) FAILED 25/26 passed, 1 fixture ERROR: pinned PyJWT 2.15.1 rejects non-string iss during encode. cryptography 50.0.2 installed successfully. [Repair report](work03b/G04_A1_LAB_01_SI_MH_0092_CI_REPAIR.md).
- Fix synthetic malformed-issuer fixture using library-backed RSA signing; audit gap in prior snapshot history repaired with bounded retired-key/fingerprint continuity and 3 new negative tests (29 expected). New CI pending, no PASS claimed. No runtime, API/SQL, provider, LEARN, main or model changes; 28 original G04 oracles unchanged. Next verify actual lab/core/browser jobs.

## SI-MH-0093 — TRUST: preserve single-workflow CI invariant (CI PENDING)
- Base `develop@8fc5b199d7727bb53a1a91b156d144bcad059ab4`. SI-MH-0091 core/browser [CI 45368151387](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/45368151387) FAILED: browser job 138355169941 SUCCESS (E1_04_BROWSER_SMOKE_PASS); core job 138355170314 ran 356 tests, 1 failure in test_repository_layout.test_single_current_workflow_and_pinned_vendor: expected only ci.yml, got ci.yml plus g04-a1-lab.yml. 355 other tests passed; downstream core steps not reached. This is a real repository-layout regression, not a cryptographic defect.
- CI 45368411599 observed completed/success. Job 138356043979 success: [36;1mpython -c "import jwt, cryptography; print('G04_A1_VERSIONS', jwt.__version__, cryptography.__version__)"[0m; G04_A1_VERSIONS 2.15.1 50.0.2; Ran 29 tests in 0.384s; OK. SI-MH-0092 cryptographic changes preserved unchanged.
- Repair: move identical isolated synthetic-signed-credentials job into existing ci.yml, explicit read-only permission; remove standalone YAML, retain existing Core/browser jobs verbatim and existing layout test unchanged. No dependency change for other jobs, no production runtime changes. New combined CI pending; 356 core + 29 isolated tests expected, browser separate. Both handoffs and coordination updated, no LEARN/model/API/SQL/G04-A0/main changes. Next verify all three jobs, record evidence. Original 28 G04 acceptance oracles remain NOT_IMPLEMENTED; E1_DATA_READY REVIEW_REQUIRED.


## SI-MH-0094 — LEARN X03 local executed; Kaggle pending
- [Notebook](research/notebooks/RIGHTWARE_SIC_E1_X03_KAGGLE.ipynb), [report](research/SI_MH_0094_E1_X03_EXPERIMENT.md). 4536 rankings, 204 metric rows and 306 dev threshold rows independently reconciled. SupportVerifier synthetic diagnostic nDCG 1.0, but final learned/rule policies both 24 correct / 11 wrong accepts, 7 exact conflicts, 102 abstentions; risk 31.43%. No promotion. Next LEARN Kaggle reproduction; TRUST independent, formal E1_DATA_READY REVIEW_REQUIRED. Own CI PENDING.

## SI-MH-0095 — TRUST: SIC vision and actual-client interoperability review
- Base `develop@e737f8d1687b0268365bc7fadbfe6f12426c51bd`. [Review and proposed pilot](research/SI_MH_0095_SIC_VISION_CLIENT_INTEROPERABILITY_REVIEW.md). Verified SI-MH-0093 CI 45368557908 all three jobs SUCCESS: 356 core + 29 isolated RSA tests, browser smoke, real synthetic MCP/REST/Mem0 and independent-agent bound handoff/fence recovery PASS. No product or science approval.
- Actual MCP stdio tool surface has 4 read-only tools; REST experimental task/checkpoint/handoff writes exist. No verified ChatGPT/Claude live client connection, remote MCP service or automatic cross-account execution. Interactive connectors require user initiation unless supported trigger exists; autonomous dispatch requires supported runtime/API adapters and an orchestrator. Separate account auth, scopes and billing. No native account/memory merging.
- Proposed SIC-PILOT-01 synthetic real-client vertical slice (read-only first, separately approved narrow writes and remote authorization); human review, G04 and formal E1 gates preserved. No deployment or implementation in this review. TRUST principal binding remains candidate; LEARN X03 independent. Both handoffs updated; own CI PENDING. Next operator chooses pilot prioritization and authorized scope.

## SI-MH-0096 — TRUST G04-A1-LAB-02 synthetic principal binding (CI PENDING)
- Base `develop@c434031e32333351738cfa8509bdd22aa873db6b`. SI-MH-0095 CI 45369616977 SUCCESS all 3 jobs: 356 core, 29 RSA lab tests, browser and real synthetic MCP/REST/Mem0 plus bound handoff/fence recovery PASS. Operator resumed existing engineering after vision review; no deployment or new real-identity approval inferred.
- [Implementation and limits](work03b/G04_A1_LAB_02_PRINCIPAL_BINDING.md). Extend existing isolated lab with SyntheticPrincipalResolver: fresh raw-token verification, exact issuer+subject binding, separate principal kinds, unique IDs, active/expiry checks, version/freshness and bounded history; no caller-supplied identity objects or authority. 21 new tests authored, 50 expected lab tests; actual new test execution PENDING CI. Existing workflow, 29 tests and dependencies unchanged.
- No real account linking, IdP, tenancy/ACL/RLS, SQL/API/MCP, remote deployment, LEARN, main or production changes. Original 28 G04 oracles unchanged, E1_DATA_READY REVIEW_REQUIRED. Next inspect exact CI, record PASS/FAIL and decide next bounded integration scope. Both handoffs updated.

## SI-MH-0097 — TRUST G04-A1-LAB-03 explicit synthetic scope binding (CI PENDING)
- Base `develop@3414cb35e4039f13feda90830e6a816b226ce3ab`. CI 45371435583 observed completed/success; lab job 138366401968 success (50 tests in 0.897s), browser job 138366402674 success. Core job 138366402894 success: 2026-11-24T10:06:12.1054236Z HANDOFF_POLICY_PASS audited_commits=1 both_files_updated=true; 2026-11-24T10:06:58.0026916Z Ran 356 tests in 30.752s; 2026-11-24T10:07:05.1772835Z WORK03B_R1C_BOUND_LEASE_RECOVERY_E2E_PASS bound_checkpoint=true independent_agents=true fencing_rekey=true secret_replay_denied=true memory_offline=true synthetic_only=true; 2026-11-24T10:08:03.4565873Z WORK02D_FULL_MCP_REAL_MEM0_E2E_PASS mcp_stdio=true rest_auth=true postgres=true mem0_oss=true ollama_embed=true project_denied=true revocation=true intruder_denied=true synthetic_only=true. [Implementation report](work03b/G04_A1_LAB_03_SCOPE_BINDING.md).
- Existing lab extended with fresh signed identity -> principal -> explicit active organization AND project memberships, topology checks, version/freshness/retired-row safeguards, no resource grants. Three fictitious organizations. LAB-02 key-snapshot lifetime and post-directory recheck reinforced. 23 new tests, 73 expected lab tests; new CI PENDING. No DB/runtime/API/MCP, real tenancy, deployment, LEARN, main or production changes. Original oracles unchanged, E1_DATA_READY REVIEW_REQUIRED. NEXT verify all jobs and record result before further scope. Both handoffs updated.

## SI-MH-0098 — TRUST G04-A1-LAB-04 synthetic resource authorization (CI PENDING)
- Base `develop@daab717b743f347e8c51f168b6038bf20d80b2ea`. CI 45372048743 completed/success: core job 138368509061 356 tests in 21.771s, HANDOFF_POLICY_PASS, WORK03B_R1C_BOUND_LEASE_RECOVERY_E2E_PASS, WORK02D_FULL_MCP_REAL_MEM0_E2E_PASS; lab job 138368509482 73 tests in 0.767s; browser job 138368509478 E1_04_BROWSER_SMOKE_PASS. Prior publication transient updateRefs error recovered by verifying commit and retrying expected parent without force.
- [Implementation and limits](work03b/G04_A1_LAB_04_RESOURCE_AUTHORIZATION.md). Existing lab extends verified credential -> principal -> org/project -> resource/action/purpose decision, exact allowlist, deny default, freshness, revoked grant and lineage checks, revalidation and non-capability result. 25 new tests, 98 expected lab; CI PENDING. No real execution, DB/runtime/API/MCP, provider, deployment, LEARN/main, approval or DONE changes. Original 28 oracles unchanged; E1_DATA_READY REVIEW_REQUIRED. Next verify CI and delimit vertical integration, no endless isolated lab extensions. Both handoffs updated.

## SI-MH-0099 — TRUST G04-A1 verified closure; G04-A2-LAB-01 decision packet
- Base `develop@fd7903da5af80fbefebbdcdd0592e2cadcd4540b`. CI 45374656422 SUCCESS all 3 jobs: 356 core (27.066s), 98 A1 (0.926s), browser, handoff and real synthetic MCP/REST/Mem0 and bound handoff recovery PASS. Close isolated A1 sequence; no G04 production or formal science promotion.
- Static audit all eight SQL migrations and actual project/bearer authorization: no RLS/policies/role creation in migrations; existing project grants and composite task FKs preserved. [G04-A2-LAB-01 decision packet](work03b/G04_A2_LAB_01_DECISION_PACKET.md) freezes disposable PostgreSQL 16 separate database, restricted direct-login roles, explicit persisted membership/resource/purpose grants, FORCE RLS and 16 DB_REAL_LAB test families. Existing schema/migrations/CI unchanged. No SQL run, tables, provider, deployment, LEARN/model/main changes. Prior approvals exclude new DB tables; explicit bounded approval requested. Original 28 G04 oracles unchanged, E1_DATA_READY REVIEW_REQUIRED. Next after authorization implement and verify isolated DB proof. Both handoffs updated; own CI pending.

## SI-MH-0100 — TRUST G04-A2-LAB-01 approved and implemented (CI PENDING)
- Base `develop@15f510418bfc788cc7c37d814d43ca2cb51f82b9`; operator explicitly approved SI-MH-0099 disposable synthetic PostgreSQL scope. CI 45375432132 SUCCESS. [Implementation](work03b/G04_A2_LAB_01_IMPLEMENTATION.md).
- New lab-only SQL, disposable PostgreSQL 16 runner, generated credentials, guard/marker, protected session_user binding, composite FKs, explicit resource grants, FORCE RLS, direct restricted login tests, 16 test families. Fourth isolated job appended to existing ci.yml; previous jobs and migrations unchanged. Actual DB execution NOT_RUN locally (tools unavailable); CI PENDING. No production, real accounts, DB migrations, runtime/API/MCP, LEARN/main or original oracle changes. E1_DATA_READY REVIEW_REQUIRED. NEXT inspect four jobs, fix failures, record exact evidence. Both handoffs updated.

## SI-MH-0101 — TRUST G04-A2-LAB-01 verified real PostgreSQL evidence
- Base `develop@958c486d59a9524250eade6856a6840bcd22d840`. [Evidence](work03b/G04_A2_LAB_01_VERIFIED_EVIDENCE.md): CI 45377653608, A2 job 138388097032 SUCCESS, PostgreSQL 16.16, guard PASS, 16/16 real DB test families (0.707s); A1 98/98 and browser PASS. Core job 138388097049: in_progress/PENDING at evidence publication; deterministic/real PostgreSQL suite step success.
- Verified prior jobs preserved, no existing migration/runtime changes. A2 lab DB proof only; original 28 G04 oracles unchanged, E1_DATA_READY REVIEW_REQUIRED. No real identity integration/deployment/LEARN changes. Next verify any pending Core result and delimit signed-identity-to-DB integration separately. Both handoffs updated; documentation-only commit CI pending.

## SI-MH-0102 — TRUST G04-A2-LAB-02 signed identity-to-DB integration (CI PENDING)
- Base `develop@ea242e2f73b508431e1f0a95b5ade5e9165a3481`. SI-MH-0100 CI 45377653608 SUCCESS all four jobs: 356 Core, 98 A1, 16 A2, browser and real synthetic integration PASS. [Integration contract](work03b/G04_A2_LAB_02_IDENTITY_DB_INTEGRATION.md).
- Existing disposable A2 lab only: signed RSA -> A1 principal resolver -> trusted provisioned DB login -> exact persisted identity recheck in RLS query. Read-only fresh connection, uniform deny, reverify and re-read; 13 new tests, 29 expected A2, CI PENDING. Fourth job installs existing pinned A1 deps; prior jobs, migrations, backend runtime and LEARN unchanged. No real account linking, external service, provider, production, original G04 oracle or E1 gate promotion. Next verify exact CI. Both handoffs updated.

## SI-MH-0103 — TRUST SEC-R security research and adversarial engineering proposal
- Base `develop@a476db6cef4fe5314f4aaf437e98a0c549a6f47d`. CI 45378895388 all four jobs SUCCESS: Core 356 (21.139s), A1 98 (0.777s), A2 29 (2.992s PostgreSQL 16.16), browser plus integration markers PASS; 483 total named tests, no production or formal oracle promotion. develop API protected=false, rulesets not audited.
- Operator requested deeper security research before further feature growth. [Research register and proposed gates](research/SI_MH_0103_TRUST_SECURITY_RESEARCH_ADVERSARIAL_PROGRAM.md): NIST, OWASP ASVS/Agentic, IETF OAuth, MCP, PostgreSQL, Zanzibar/Cedar/OpenFGA/SpiceDB/SPIFFE; eight preliminary risk hypotheses, especially direct DB login after external identity deletion and final-query revocation race; no exploit reproduced. Compare architectures using independent oracles, mutation/property/fuzz/race tests and AI-specific abuse tests. Recommend pausing MCP expansion for SEC-R0/R1 then isolated negative-first experiment; no real attacks, code, CI changes, deployment, production or LEARN edits. Original 28 G04 oracles unchanged, E1_DATA_READY REVIEW_REQUIRED. Own CI pending. Both handoffs updated.

## SI-MH-0104 — TRUST independent research A intake and source audit
- Base `develop@6fdefe5dff3e825db7b518c920835ecaaeec53a4`; SI-MH-0103 CI 45412560422 completed SUCCESS. Operator uploaded ten-page PDF (SHA-256 5b7c73f3492b9bfc00eb9c17b6fac6c80d429689394fe43b82a2d92adab2250b). [Audit and experiment proposal](research/SI_MH_0104_SEC_R_INDEPENDENT_RESEARCH_A_AUDIT.md).
- Reviewed all pages; selected primary sources verified, not all 45 refs or full methods. NIST 207A final replaces draft; RFC 9700 supplements older OAuth; PG16 docs pinned; distinguish Cedar/OpenFGA/SpiceDB consistency, AgentDojo, MPBench and MCP studies; ref 22 unavailable, ref 18 ACM denied but author abstract corroborated. No technology selection or independent pentest claim. No original PDF republished.
- Propose SEC-R2-X01 negative-first SR-F01/F02 in existing disposable lab with pre-registered revocation semantics, independent session/barriers and baseline evidence; NOT_RUN, no code/CI/runtime/LEARN/main changes or deployment. Original 28 G04 oracles unchanged, E1_DATA_READY REVIEW_REQUIRED. Next bounded operator approval; both handoffs updated, own CI pending.

## SI-MH-0105 — TRUST SEC-R2-X01 authorized baseline diagnostics (CI PENDING)
- Base `develop@0038c177f42b568d8b197dc2f33a25bb7155fc21`. Operator approved SI-MH-0104 SR-F01/F02 disposable laboratory only; no fixes or MCP. [Frozen protocol](research/SI_MH_0105_SEC_R2_X01_EXPERIMENT_PROTOCOL.md). SI-MH-0104 CI 45438968050 in_progress/PENDING; previous research CI success.
- Three diagnostic test methods appended to existing 29-test A2 suite; test-only helper observes real DB reads, independent committed revocation and deterministic barriers. F01 3 trials, F02 3 each at two barriers. Positive/unrelated controls, restoration, no payload mutation. Original enforcement and workflow unchanged, 32 expected A2 tests. CI pending; no observations claimed. No production, runtime, migration, MCP, LEARN or original oracle changes. Next record actual results before any mitigation. Both handoffs updated.

## SI-MH-0106 — TRUST SEC-R2-X01 observed evidence; stop for operator analysis
- Executed base `develop@054869d0fe134a6f25cdd45d97b9f60c612c8a9b`, CI 45439599363, A2 job 138606696905 SUCCESS, PostgreSQL 16.16, 32/32 in 5.789s; nine trials. [Evidence](research/SI_MH_0106_SEC_R2_X01_OBSERVED_EVIDENCE.md). SR-F01 REPRODUCED 3/3 signed DENY but existing/fresh restricted DB ALLOW after external identity deletion. SR-F02 early recheck DENY 3/3; late in-flight delivery ALLOW 3/3; all six new post-revocation reads DENY. Stronger delivery cutoff not adopted; mutation race NOT_RUN. No production exploit, credential theft or cross-tenant breach claimed.
- synthetic-signed-credentials (138606696798): completed/success; g04-a2-real-postgres-isolation (138606696905): completed/success; real-mcp-mem0 (138606697064): in_progress/PENDING; e1-04-offline-browser-smoke (138606697235): completed/success. Diagnostic CI PASS is not security PASS. Baseline enforcement/workflow verified unchanged, fixture restored, no corrective code, MCP, operational migrations, runtime, LEARN or main changes. Original 28 G04 oracles unchanged; E1_DATA_READY REVIEW_REQUIRED. NEXT operator evaluates F01 revocation and F02 in-flight semantics before remediation. Both handoffs updated; own docs-only CI pending.

## SI-MH-0107 — TRUST SEC-R1 revocation consistency decision packet
- Base `develop@306b03097c3934c9a1a02b5756c65b45fc851ffd`. CI 45439599363 and 45439918495 all four jobs SUCCESS; 356 Core + 98 A1 + 32 A2 each, integration/browser PASS. 18 diagnostic trials across two runs reproduce F01 and late F02, no new post-revoke reads allowed. No independent reviewer or SLA claim.
- [Research and proposed X02 contract](research/SI_MH_0107_SEC_R_REVOCATION_CONSISTENCY_DECISION_PACKET.md): RFC 7009/7662, PG16 RLS/isolation/locking/role management, Zanzibar/SpiceDB/OpenFGA primary sources; C0–C4 qualitative candidates. Proposed persistent principal lifecycle + version/fencing, R0 durable admission block and R1 verified containment completion; explicitly distinguish in-flight release, external receipt and future mutation commit. X02 candidate lab comparisons and eight test families NOT_RUN; explicit approval requested. No correction, runtime/DB/workflow/MCP/deployment/main/LEARN change. Original 28 G04 oracles unchanged, E1_DATA_READY REVIEW_REQUIRED. Own CI pending. Both handoffs updated.

## SI-MH-0108 — TRUST SEC-R2-X02 authorized initial candidate comparison (CI PENDING)
- Base `develop@de755f631dcdb0943befa26386d57a4b892faaf0`, operator approved SI-MH-0107. [Implementation and limits](research/SI_MH_0108_SEC_R2_X02_CANDIDATE_IMPLEMENTATION.md). Separate disposable C1/C2 schemas and restricted roles, persistent lifecycle/generation/NOLOGIN/session containment; C2 persistent release permits and controlled local byte sink. C0 preserved, two added test methods, 34 A2 expected. No operational changes.
- Partial X02 coverage: positive, revocation, selective scope, old MVCC session observation, replay/regrant, uncertain-delivery simulation, integrity. Actual process death/outage, exhaustive barriers, mutation and performance benchmark NOT_RUN. Trusted bootstrap only; no production broker or full gate claim. CI PENDING; inspect exact results. LEARN, main, MCP, runtime/migrations/workflow and original G04/E1 gates unchanged. Both handoffs updated.

## SI-MH-0109 — TRUST SEC-R2-X02 observed evidence (PARTIAL)
- Recorded 2026-12-04; execution 2026-11-24, `develop@3617e85b19ea530b532805ec912ec44c679d1024`, CI 45443794055 all four jobs SUCCESS: 356 Core, 98 A1, 34 A2 (7.383s), browser and integration PASS. [Evidence](research/SI_MH_0109_SEC_R2_X02_INITIAL_OBSERVED_EVIDENCE.md). Prior evidence publication blocked by call limit, now reconciled.
- Both candidates deny new signed/fresh login/existing fresh transaction, but old REPEATABLE READ snapshot ALLOW. C1 buffered release; C2 reserved cancellation/containment, R1 blocked on uncertain release, replay denied. 253.100ms single sample, not SLA. Full X02 gate NOT ACHIEVED. Docs only; C0/X01, Core, migrations, MCP, LEARN/main unchanged. Next X02B isolation/containment; no production. Both handoffs updated.

## SI-MH-0110 — TRUST X02B isolation/containment candidate (CI PENDING)
- Base `develop@429b1825102d3492a9aad0198eb681d2bdaa7894`. Operator requested continuation within approved X02. [Protocol](research/SI_MH_0110_SEC_R2_X02B_ISOLATION_CONTAINMENT_PROTOCOL.md). Four independent disposable candidate schemas: restrictive READ COMMITTED-only RLS, separate omitted-policy mutant, independent-connection release barrier and real lock timeout/closed connection. 4 new tests, 38 A2 expected; actual results pending. No C0/X01/C1/C2 enforcement changes, no workflow, runtime, migrations, MCP, main or LEARN edits.
- Partial experiment only; process death/cluster outage/cursor and exhaustive tests remain NOT_RUN; no full security gate or SLA. Original G04/E1 gates unchanged. Next verify exact CI and record actual evidence. Both handoffs updated.

## SI-MH-0111 — TRUST X02B observed evidence (PARTIAL)
- Executed `develop@4a90774ee54cd249aa0a4fe2a62b600e8e906bd2`, CI 47308731246, A2 job 144958295508 SUCCESS, PostgreSQL 16.16, 38/38 in 8.940s. [Evidence](research/SI_MH_0111_SEC_R2_X02B_OBSERVED_EVIDENCE.md). Restrictive isolation predicate blocks three non-RC modes; old RC transaction's new statement after R0 denied; omitted-policy mutant detected. Independent-connection admitted-release barrier, no premature R1/replay; actual lock timeout and closed connection fail closed. Individual timings only. Full security gate NOT ACHIEVED.
- real-mcp-mem0 144958294927 in_progress/PENDING; e1-04-offline-browser-smoke 144958295360 completed/success; synthetic-signed-credentials 144958295490 completed/success; g04-a2-real-postgres-isolation 144958295508 completed/success. C0/X01/C1/C2 preserved, no operational runtime/migration/MCP/workflow/LEARN/main changes. Pending actual process death/uncertain reconciliation, cursor and wider races, broader mutation/benchmark. No production approval; original G04/E1 gates unchanged. Both handoffs updated.

## SI-MH-0112 — TRUST X02C durable local delivery recovery (CI PENDING)
- Base `develop@54ef5a06203f2bc17af318962811916f8e663261`. Prior CI 47308731246/47309009216 all four jobs SUCCESS (356 Core/98 A1/38 A2 each, browser/integration). [Protocol](research/SI_MH_0112_SEC_R2_X02C_CRASH_RECOVERY_PROTOCOL.md). Four separate disposable schemas; actual spawned worker with durable claim, separate exclusive SQLite receipt, confirmed child exit, reconciliation/cancellation seal, idempotent retry and fail-closed missing sink. Three real kill checkpoints plus normal exit control, 42 expected A2 tests. Actual execution pending.
- Trusted supervisor/local synthetic sink only, no distributed exactly-once or actual supervisor crash recovery. No C0/X01/X02/X02B changes, workflow/runtime/migrations/MCP/LEARN/main unchanged. Full X02 gate open; original G04/E1 unchanged. Both handoffs updated.

## SI-MH-0113 — TRUST X02C observed evidence (PARTIAL)
- Executed `develop@12f161e1e5abc21cdb44e87509a947e64697d55c`, CI 47310085388, A2 job 144962908018 SUCCESS, PostgreSQL 16.16, 42/42 in 14.158s. [Evidence](research/SI_MH_0113_SEC_R2_X02C_OBSERVED_EVIDENCE.md). Three actual worker kills (-9), one normal exit; cancellation before/uncommitted sink (0 bytes), delivered after commit/normal (18 bytes each), one receipt each. New admission, premature R1 and replay denied, missing sink blocked, retry idempotent, unrelated/integrity PASS. Local trusted supervisor/SQLite sink only; injected cross-store interruption not actual supervisor crash. Full X02 gate NOT ACHIEVED.
- g04-a2-real-postgres-isolation 144962908018 completed/success; real-mcp-mem0 144962908303 in_progress/PENDING; synthetic-signed-credentials 144962908354 completed/success; e1-04-offline-browser-smoke 144962908488 completed/success. No operational changes, MCP/LEARN/main unchanged; original G04/E1 gates unchanged. Next buffered cursor/scope-level containment and remaining acceptance gaps; no production. Both handoffs updated.

## SI-MH-0114 — TRUST X02D scope and buffered data (CI PENDING)
- Base `develop@71e2d4903e67a93d730f1bc47df83c7dae44106f`. CI 47310085388/47310375953 all jobs SUCCESS, 356 Core/98 A1/42 A2 each; X02C replicated. [Protocol](research/SI_MH_0114_SEC_R2_X02D_SCOPE_BUFFER_PROTOCOL.md). Four isolated candidate tests: holdable cursor/client buffer observation, exact resource epoch/cancellation, independent release barrier, uncertain scope containment. 46 expected A2, actual CI pending.
- Conservative scope R1 waits for all principal DB sessions plus target permits; unrelated grant remains active, no automatic session kill. No durable X02C integration or full scope guarantee. C0/X01/X02/B/C, Core/migrations/workflow/MCP/LEARN/main unchanged; original gates unchanged. Both handoffs updated.

## SI-MH-0115 — TRUST X02D observed evidence (PARTIAL)
- Executed `develop@0c4b052c7442b2fe269ed5aeeeb8e9e7a62f62d6`, CI 47311675814, A2 job 144968355123 SUCCESS, PostgreSQL 16.16, 46/46 in 10.678s. [Evidence](research/SI_MH_0115_SEC_R2_X02D_OBSERVED_EVIDENCE.md). Holdable cursor/client buffer retained old data after scope R0, fresh target denied and unrelated memory allowed. R1 waits for direct session closure; exact scope cancellation, regrant epoch, independent release ordering and uncertain-scope fail-closed verified. 7.445 ms single sample, not SLA. Full X02 gate NOT ACHIEVED.
- real-mcp-mem0 144968354859 in_progress/PENDING; synthetic-signed-credentials 144968354997 completed/success; e1-04-offline-browser-smoke 144968355021 completed/success; g04-a2-real-postgres-isolation 144968355123 completed/success. Scope fixture uses volatile sink and conservatively waits for all principal DB sessions; no integrated X02C durable scope recovery or auth-in-progress race proof. No operational changes, MCP/LEARN/main unchanged. Next consolidate acceptance matrix and test bounded integrated candidate; no production. Both handoffs updated.

## SI-MH-0116 — TRUST X02E integrated scope and durable recovery (CI PENDING)
- Base `develop@2f031e1b860f639a710e68c0c785dc85c0a1122e`, prior CI 47311675814 all four jobs SUCCESS (356 Core,98 A1,46 A2, browser/integration). [Protocol and acceptance matrix](research/SI_MH_0116_SEC_R2_X02E_INTEGRATED_CANDIDATE.md). Four new tests: actual target worker kills before/after durable receipt while unrelated memory completes; exact bound receipt/retry/regrant; stale epoch independent oracle and separate stale authority view injection. 50 expected A2, CI pending.
- Fixed synthetic fixture, trusted local supervisor, no distributed recovery or generalized full-principal proof; conservative direct-session R1 and remaining finite gate blockers documented. Original variants, runtime/migrations/workflow/MCP/LEARN/main unchanged, G04/E1 gates unchanged. Both handoffs updated.

