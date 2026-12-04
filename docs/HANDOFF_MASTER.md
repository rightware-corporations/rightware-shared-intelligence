# RIGHTWARE Shared Intelligence — MASTER HANDOFF

> REGISTO CRONOLÓGICO CUMULATIVO. Não reescrever nem apagar entradas históricas. Correções e revisões entram como nova adenda identificada. O Git preserva versões; proteção contra force-push ainda precisa de configuração.

**Repositório:** https://github.com/rightware-corporations/rightware-shared-intelligence
**Política:** docs/HANDOFF_POLICY.md · **Estado atual:** docs/HANDOFF.md · **Recuperação histórica:** docs/handoffs/BASELINE_WORK00_WORK02D.md
**Confidencialidade:** este repositório é público. Registar resumos técnicos, referências verificáveis e hashes; nunca chats completos privados, tokens, dados pessoais ou segredos.

## Convenções vinculativas
- Cada entrega técnica, investigação que altere decisões, implementação, correção, teste, falha ou checkpoint deve incluir uma NOVA entrada nesta cronologia e atualizar o HANDOFF atual no MESMO commit.
- Cada entrada inclui: data, WORK, classificação (DECISÃO / PROPOSTA / IMPLEMENTADO / VALIDADO / FALHOU / BLOQUEADO), objetivo, alterações, ficheiros, evidência real, riscos, próximo passo e referência Git.
- Nunca transformar um resultado anunciado num resultado testado. Se ainda não houver CI, escrever PENDENTE e acrescentar adenda depois da execução.
- Nunca apagar uma falha histórica. Corrigir com uma nova entrada referenciando o incidente. Nunca expor segredos em diffs ou logs.
- O operador definiu apenas duas branches de trabalho futuro: develop (construção) e main (release aprovado). As antigas seis branches continuam temporariamente preservadas porque contêm PRs Draft e evidências; limpeza requer reconciliação cuidadosa.

---

## SI-MH-0001 — Recuperação histórica WORK-00 → WORK-02D
**Registado:** 2026-11-12 · **Tipo:** BACKFILL RETROSPECTIVO · **Autor institucional:** RIGHTWARE · **Base do código:** 6345fb4f6238ecea2d376e82b659238d4684f30f
**Objetivo:** recuperar num documento durável todo o progresso material comprovado anteriormente, sem declarar que trabalho histórico foi reexecutado neste checkpoint.

### WORK-00 — Fundação OSS Mem0
- Draft PR #1: https://github.com/rightware-corporations/rightware-shared-intelligence/pull/1
- Último commit WORK-00: ba59cecc67c3fb1c5340b5b9471f1b1d25d110ee.
- Mem0 original ligado em vendor/mem0 como submódulo, commit f1791daa86d469249c9b002f62644d58a1eb96a0 (Apache-2.0). Código upstream não se tornou propriedade exclusiva da RIGHTWARE.
- Criado adaptador Python inicial de memória por escopo, documentação de segurança/licenciamento e 8 testes determinísticos. CI com submódulo real verificado: runs 42803825893 e 42803815468 (SUCCESS).
- **Limite:** os testes iniciais usavam memória simulada; não provaram serviço Mem0 em execução.

### WORK-01 — Estratégia, domínio e arquitetura
- Draft PR #2: https://github.com/rightware-corporations/rightware-shared-intelligence/pull/2
- Último commit WORK-01: 3f54278d1f5c8d04138696813a847e9d7d91c682.
- Nove documentos: produto/MVP, entidades, tarefas e handoffs, arquitetura, REST/MCP, segurança e matriz de aceitação.
- **Classificação:** RECOMENDAÇÕES ARQUITETURAIS; criação de documentos não equivale a validação de implementação ou decisão oficial sobre todos os detalhes.

### WORK-02A — Núcleo transacional
- Draft PR #3: https://github.com/rightware-corporations/rightware-shared-intelligence/pull/3
- Último commit WORK-02A: 9310245559743ab9f51bf88fba91b22d64b36db9.
- Implementados PostgreSQL schema, organizações, projetos, principals, grants, tasks com optimistic versions, lease exclusivo, handoff e eventos.
- Integração real PostgreSQL 16, testes determinísticos e concorrência: CI run 43055391551 — **16/16 PASS**.
- **Limite:** nessa fase não havia autenticação HTTP nem aprovação de resultados como DONE.

### WORK-02B — REST autenticada e MCP de leitura
- Draft PR #4: https://github.com/rightware-corporations/rightware-shared-intelligence/pull/4
- Último commit WORK-02B: 4f721f4d10fccccd2f2fef495223e91e79a4ef49.
- Adicionados FastAPI, bearer keys com hash/expiração/revogação, issuer offline, MCP stdio read-only e testes de isolamento.
- CI run 43067218210 — **29/29 PASS**.
- **Limite:** MCP ainda era testado principalmente in-memory; sem integração Jarvis produtiva.

### WORK-02C — Contexto por projeto e Mem0/Ollama reais
- Draft PR #5: https://github.com/rightware-corporations/rightware-shared-intelligence/pull/5
- Último commit WORK-02C: f82147d49cfe65560462acff420974f56684e09a.
- ContextReader com verificação PostgreSQL, isolamento, Mem0 como memória contextual UNVERIFIED, graceful degradation quando motor está offline, ferramenta MCP de contexto e probe cliente somente leitura.
- CI de contrato PostgreSQL/FastAPI/MCP com Mem0 FAKE: run 43072256626 — **45 testes PASS**.
- Smoke real: Mem0 OSS pinned + PostgreSQL 17/pgvector + Ollama 0.40.15/all-minilm embeddings; CI final 43072249164 — **SUCCESS**. Escreveu/recuperou memória sintética Alpha sem devolver Beta.
- Falha inicial em run 43071128516 (empacotamento/import no script); corrigida. Credencial sintética efémera passou a ser mascarada nos logs.
- **Limite:** modelo Qwen não executado em inferência de texto; infer=false e embeddings locais. Não foi usada API paga obrigatória.

### WORK-02D — Segurança de leases + cadeia E2E real
- Draft PR #6: https://github.com/rightware-corporations/rightware-shared-intelligence/pull/6
- Último commit validado com documentação: 6345fb4f6238ecea2d376e82b659238d4684f30f.
- Migração 0003 remove credenciais lease_token de respostas antigas na tabela si_idempotency; novas gravações não persistem token recuperável. Duplicados claim/accept devolvem conflito explícito; recuperação de resposta perdida continua PENDENTE.
- Cliente MCP v2 executado como subprocesso externo -> REST FastAPI autenticada -> PostgreSQL grants/tasks -> Mem0 real -> Ollama local -> pgvector. Negativos: Beta negado, agente não autorizado negado, token revogado negado.
- Runs 43107788463 FAILED (fixture com configuração Mem0 herdada), 43108113909 FAILED (colisão de fixture sintética, embora 48 testes tivessem passado), corrigidos.
- Run FINAL 43109095085 — **SUCCESS: 48/48 testes PASS + WORK02D_FULL_MCP_REAL_MEM0_E2E_PASS**.
- **Limites:** dados sintéticos, sem PII, sem auditoria independente de segurança, sem deploy, sem alterações Jarvis ou PULSE, sem aprovação de produção.

### Estado transversal recuperado
- Arquitetura em código: pacote Python rightware_si, SQL migrations, Mem0 submódulo, SDK/MCP adapter, testes e workflows CI. FRONTEND ainda NÃO IMPLEMENTADO.
- Main contém só o README de inicialização (SHA 87c3351055aaf58d37f233dbc96eaa8f0b749c5c). Todo o desenvolvimento está na ancestralidade da branch WORK-02D.
- PRs #1-#6 continuam DRAFT, não mesclados. Nenhum deployment Shared Intelligence no Jarvis.
- Pendências: reposição segura de lease após resposta perdida, identidade de workloads, rate limits/TLS, direitos mínimos PostgreSQL, outbox, consentimento/retention/deletion, benchmark embeddings, staging Jarvis opt-in.

### Evidência e reconstrução
- PRs, Git history e Actions são a fonte de detalhes. Não copiar transcrições privadas para este repositório público.
- Documento retrospectivo: docs/handoffs/BASELINE_WORK00_WORK02D.md.
- **Próximo passo proposto:** consolidar a estrutura do repositório no WORK-03, mantendo a lógica existente e repetindo regressões. Não executar Jarvis staging antes de gate de segurança.

---

## SI-MH-0002 — Política de handoffs e adoção de develop/main
**Registado:** 2026-11-12 · **Classificação:** DECISÃO EXPLÍCITA DO OPERADOR + IMPLEMENTAÇÃO DE DOCUMENTAÇÃO.
**Decisão:** develop é a única branch de desenvolvimento futuro; main recebe apenas releases aprovados. Regra obrigatória de checkpoint em cada entrega técnica: atualizar docs/HANDOFF.md, anexar nova entrada neste MASTER, e preservar o output com commits e evidência.
**Execução factual neste checkpoint:** criado develop a partir do WORK-02D HEAD 6345fb4f6238ecea2d376e82b659238d4684f30f; os outros ramos ainda existem como arquivo histórico, sem limpeza ou merge. Documentação de governança criada em docs/HANDOFF_POLICY.md.
**Validação desta entrada:** a criação de develop foi confirmada no GitHub; CI de develop e proteção de branches ainda devem ser verificados após o commit.
**Próximo passo:** validar HEAD/CI de develop, registar o resultado em nova adenda; só então consolidar a árvore de pastas.

---

## SI-MH-0003 — DEVELOP baseline CI verified
**Registado:** 2026-11-12 · **Classificação:** VALIDADO · **Alteração validada:** commit fb59750191a50c605ef828c1d726f4bad29c811c.
**Contexto:** confirmação da política do MASTER e da branch develop após migração do HEAD WORK-02D, sem mudança na lógica existente.
**Evidência:** [GitHub Actions 43119271001](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43119271001) SUCCESS.
**Resultados observados nos logs:** HANDOFF_POLICY_PASS audited_commits=1; **51/51 testes PASS** (48 anteriores + 3 testes da política); WORK02D_FULL_MCP_REAL_MEM0_E2E_PASS (real MCP subprocess, REST auth, PostgreSQL, Mem0 OSS, Ollama/pgvector e negativas de acesso). Credencial efémera não apareceu em claro nos logs.
**Escopo:** somente provas sintéticas de laboratório; nenhuma alteração ou deployment Jarvis/PULSE, nenhum merge para main. Este novo commit de atualização de evidência altera só os dois documentos de handoff; requer verificação própria do CI, que não deve ser presumida.
**Próximo passo:** WORK-03A reorganizar pastas/packaging sem alterar comportamento; comparar tree e repetir CI. Antes de encerrar as antigas branches, reconciliar os seis PRs e preservar links SHA/CI.

---
---

## SI-MH-0004 — SI-RD-01 investigação técnica comparativa / feedback
**Registado:** 2026-11-12 (Africa/Maputo) · **Classificação:** PESQUISA DOCUMENTAL / HIPÓTESES / RECOMENDAÇÕES · **Branch de base:** develop@521961dd681d55b86cadef823f61243e176b15da.
**Objectivo:** aprender com outras infraestruturas de memória e continuidade de agentes, seus sucessos, issues de produção, resultados e repositórios, antes de ampliar o Shared Intelligence Core.
**Entregável:** [docs/research/SI_RD_01_TECH_LANDSCAPE_2026-11-12.md](research/SI_RD_01_TECH_LANDSCAPE_2026-11-12.md); referências primárias e propostas de comparação mantidas no dossier.
**Achados relevantes:** Mem0: issue histórico de dados ruidosos/realimentação, com soluções da comunidade e um relato de retorno ao Mem0 por usabilidade; issue TS P0 encerrado em Julho 2026; Graphiti: issues de duplicação e embeddings não finitos; Hindsight: resultados reportados e issue de timeout/mitigação; Letta: proposta archival consolidation encerrada; LangGraph/Temporal/A2A já fornecem primitivas de persistência e interoperabilidade, portanto não reinventar sem comparação.
**Hipóteses não aprovadas:** verified operational continuity, memory quality/temporal truth e private enterprise intelligence. Não existe benchmarking novo nem prova comercial neste checkpoint.
**Alterações:** dossier de investigação + actualização dos dois handoffs num commit; sem código, dependencies, DB, migrações, Git branches, PRs, Jarvis ou main alterados.
**Evidência anterior, não reexecutada:** develop@521961dd681d55b86cadef823f61243e176b15da; run 43119637429 SUCCESS, relativo ao núcleo já existente. Nenhum teste ou benchmark executado neste SI-RD-01. CI do commit documental deve ser inspecionado depois, sem antecipar PASS.
**Limites e segurança:** dados sintéticos apenas; não confundir relatos/benchmarks próprios de fornecedores com provas RIGHTWARE; issues podem ter sido corrigidos em versões recentes; actualizações de product-market fit dependem de entrevistas. Nenhum dado sensível publicado.
**Próximo passo:** SI-RD-02 matriz com código/versão/licenças e desenho de benchmark justo; escolher baseline antes de novas funcionalidades. WORK-03A só prossegue respeitando gate de arquitectura e investigação.

## SI-MH-0005 — WORK-03A R0: Consolidar pastas e arquitetura executável
**Data:** 2026-11-12 (Africa/Maputo) · **Classificação:** IMPLEMENTADO; CI DESTE COMMIT PENDENTE · **Base verificada:** develop@`6c257ff70b5ac961b455cc23fb96a6676e575939`.

**Objectivo:** reorganizar a árvore para futuro deployment e continuidade de engenharia sem alterar os 17 blobs existentes de código Python, SQL ou requirements, sem reescrever o núcleo e mantendo somente `develop`/`main` como branches de trabalho.

**Operações executadas na árvore Git:** `rightware_si/**` → `backend/rightware_si/**` (11 blobs), `db/migrations/**` → `database/migrations/**` (3), `requirements-work02*.txt` → `backend/requirements/{core,api,memory}.txt` (3). SHA de blobs de origem/destino conferido: **17/17 idênticos**. `pyproject.toml` ajustado para pacote editável em backend; testes com path atualizado e quatro testes novos de layout. Seis workflows históricos retirados da árvore actual de develop, preservados no Git, e um CI `.github/workflows/ci.yml` consolidado para develop/PR main, com validação de handoffs, build/editable import, PostgreSQL e Mem0/Ollama E2E.

**Artefactos documentais:** README e `docs/ARCHITECTURE.md` actualizados; `backend/README.md`, `database/README.md`, `frontend/README.md` e `infrastructure/README.md` criados. A frontend e deployment continuam NÃO IMPLEMENTADOS. Inventário completo em `docs/work03a/RESTRUCTURE_MANIFEST.md`.

**Conflito concorrente tratado sem perda:** durante preparação, entrou em develop a pesquisa SI-RD-01 no commit `6c257ff70b5ac961b455cc23fb96a6676e575939` com entrada SI-MH-0004. Reconciliado o tree para preservar `docs/research/SI_RD_01_TECH_LANDSCAPE_2026-11-12.md` e a entrada SI-MH-0004. A pesquisa e hipótese de benchmark SI-RD-02 continuam abertas; não as confundimos com validação de produto.

**Evidência ANTES da alteração:** develop@`521961dd681d55b86cadef823f61243e176b15da`, Actions `43119637429`: 51/51 PASS + E2E real PASS. Pesquisa SI-RD-01@`6c257ff`, Actions `43120700147`: SUCCESS (documentação, sem novo benchmark). **Testes da árvore reorganizada NÃO comprovados no instante deste commit; devem ser anotados em nova adenda SI-MH-0006 após CI.**

**Não realizado:** nenhum merge, Jarvis/PULSE alterado, frontend implementado, serviço lançado, fornecedor trocado, modelo textual Qwen testado, branch antiga apagada ou dado privado publicado.

**Riscos:** localização do pacote setuptools, caminhos de migração, testes/imports em CI. **Rollback:** revert do commit por Git (sem force push). **Próxima acção:** CI de develop para novo HEAD; se falhar, corrigir e preservar log. Depois validar gate de arquitectura/benchmarks e staging Jarvis autorizado separadamente.

---

## SI-MH-0006 — WORK-03A R1: CI real validado após reorganização
**Data:** 2026-11-12 (Africa/Maputo) · **Estado:** VALIDADO · **Commit testado:** `54f3664359e884a90902dee3db2c238c26b622a8` · **Ramo:** `develop`.

**Evidência exacta:** GitHub Actions [43121657190](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43121657190), workflow `rightware-shared-intelligence-ci`, conclusão **SUCCESS**. Logs: `HANDOFF_POLICY_PASS audited_commits=1`; `PACKAGE_LAYOUT_PASS backend`; `MIGRATION_PASS` 0001, 0002, 0003 (PostgreSQL16); **55 testes executados, OK**; `WORK02D_FULL_MCP_REAL_MEM0_E2E_PASS` (cliente MCP stdio independente -> REST autenticada -> PostgreSQL scoped -> Mem0 OSS real + Ollama embeddings + pgvector). Chave efémera mascarada, não visível em claro no log.

**Comparação com base anterior:** 51 testes anteriores + 4 novos testes de árvore. A migração preservou **17/17 hashes dos blobs** de código/requisitos/SQL. O workflow consolidado instala `backend/requirements/` e o pacote em `backend/rightware_si/`, que foi confirmado por import editável. O CI não utilizou Qwen text generation e não é uma certificação de segurança em produção.

**Histórico preservado:** pesquisa SI-RD-01 do commit `6c257ff70b5ac961b455cc23fb96a6676e575939` (SI-MH-0004); seis Draft PRs históricos continuam disponíveis e `main` inalterada. Frontend e deployment ainda não implementados.

**Riscos e trabalho pendente:** CI cobre somente runtime de laboratório e dados sintéticos; restrições de produção (identidade OIDC/workload, política de retenção/apagamento, rate limits, TLS, backups, outbox e lease recovery). Reconciliar PRs/branches históricos antes de encerrar, sem remover referências sem prova. Avançar com a investigação SI-RD-02 de alternativas/benchmarks e o desenho operacional do deployment de forma autónoma, sem afetar o Jarvis em produção.

**Handoff pós-verificação:** este commit actualiza MASTER e HANDOFF actual; próprio CI deste commit de documentação ainda precisa de verificação separada (não antecipar resultado).

---


---

## SI-MH-0007 — SI-RD-02: Reverse analysis & benchmark contract
**Data:** 2026-11-12 (Africa/Maputo) · **Classificação:** INVESTIGAÇÃO DOCUMENTAL / RECOMENDAÇÃO, NÃO TESTADO como benchmark · **Parent:** `develop@a357e636f3accb73d8214ede7946b4e6e518142d`.

**Objectivo:** implementar a regra RESEARCH FIRST da RIGHTWARE na próxima etapa do Shared Intelligence; estudar código, licenças, decisões de arquitectura e adaptar, sem reinventar Mem0/Hindsight/Graphiti/Letta/LangGraph/Temporal/A2A.
**Ficheiros criados:** `docs/research/SI_RD_02_SOURCE_CODE_MATRIX_2026-11-12.md` (matriz com SHA de sete repos e anchors de código), `docs/research/SI_RD_02_BENCHMARK_CONTRACT.md` (tracks e métricas), `docs/research/fixtures/SI_RD_02_cases_v1.jsonl` (18 oracles sintéticos; validados estruturalmente: 6 memory, 6 continuity, 6 security).
**Achados:** Mem0 ADD-only/hybrid e graph retirado do OSS; Hindsight já tem mecanismos de memory defense, validator e tenant hooks; Graphiti timestamps episódicos/temporal e retrieval híbrida; Letta Code Git-backed memory; LangGraph e Temporal têm persistência/workflows; A2A requer persistência separada para eventos críticos. Critérios de diferenciação **ainda são hipóteses**, não reivindicações comerciais.
**Método de validação desta entrega:** repositórios analisados por API GitHub com SHA explicitado; fixture JSONL montada e validada sintacticamente com JSON.stringify sobre 18 objectos únicos e oracles. **Nenhum LLM, motor externo, pentest, CI novo, benchmark nem deploy executado por SI-RD-02**; testes anteriores do projecto continuam distintos.
**Evidência histórica do núcleo:** WORK-03A CI 43121657190 SUCCESS (55 testes + E2E); este commit documental precisa do seu próprio CI. `develop` apenas; `main` intocada; nenhum novo branch/PR, migration, código, vendor pin, Jarvis/PULSE ou dado privado alterado.
**Decisão oficial:** nenhuma decisão de produto; apenas recomendação de manter Mem0 enquanto se benchmarka baseline PostgreSQL, Hindsight e Graphiti; workflow engines num track independente.
**Riscos e limitações:** não auditadas dependências/transitive licenses; implementação dos vendors não executada; avaliação funcional e dados de mercado NÃO VALIDADA. Próximo gate SI-RD-03: harness isolado de avaliação com os fixtures; validação dos oracles por humano, pin de ambientes, repetição e resultados reprodutíveis; segurança com critério zero falhas críticas. Responsável: coordenação técnica RIGHTWARE.

## SI-MH-0008 — SI-FG-01: Auditoria de lacunas funcionais

**Data:** 2026-11-12 Africa/Maputo · **Estado:** AUDITORIA DOCUMENTAL, RECOMENDAÇÃO (NÃO implementar código) · **Base:** `develop@5787579f3b2b936e049d386488bb9671778bae52`.

**Objetivo:** confrontar a visão original do Shared Intelligence com as funções reais do backend para determinar se WORK-03B deve ser deployment ou fecho funcional. A pedido do operador, desafiar a suposição de que CI verde implica produto completo.

**Resultado:** núcleo PostgreSQL+FastAPI+MCP(read-only)+Mem0/Ollama está comprovado no laboratório (Actions 43122815508 success, 55 testes + E2E). Mas faltam observação e escrita de memória via API autorizada, handoff contextual estruturado/snapshot, recuperação após crash, verificação de evidências e decisão/review a DONE, gestão da memória/retention/erasure, outbox, integrações reais Jarvis/PULSE e frontend. Não confundir demonstração E2E com os 18 critérios MVP originais.

**Ficheiro criado:** `docs/product/SI_FG_01_FUNCTIONAL_GAP_AUDIT_2026-11-12.md` com inventário de código, cobertura conservadora de M01–M18, jornada mínima demonstrável, sequência recomendada, riscos e fontes. Handoff actual actualizado simultaneamente.

**RECOMENDAÇÃO (ainda não aprovada):** alterar próximo passo para WORK-03B R0 Functional Contract Closure → R1 Context/Handoff/Resume vertical slice → R2 Evidência/Decisões/Lifecycle; só depois deployment/operacionalização e staging Jarvis. Continuar SI-RD-03 como investigação e benchmark separado. Não substituir motor sem comparações.

**Não realizado:** nenhum código, DB schema, CI workflow, benchmark, branch, merge, deployment, Jarvis/PULSE, API externa ou testes novos. A execução CI do commit documental fica PENDENTE até ser consultada.

**Próxima ação:** rever/ratificar o escopo funcional e começar os contratos + critérios de aceitação em `develop` com novos checkpoints MASTER/CURRENT. `main` intocada.

---

## SI-MH-0009 — SI-FG-01 CI verified (document-only checkpoint)

**Data:** 2026-11-12 Africa/Maputo · **Tipo:** VALIDADO · **Tested commit:** `12ea7c3b299b5a84b0d1a96d59a4c78401cbe40b` (SI-FG-01 audit + both handoffs).

**Evidência:** [Actions run 43151016529](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43151016529) **SUCCESS**. Logs: HANDOFF_POLICY_PASS audited_commits=1; 55/55 existing tests PASS; real independent MCP/REST/PostgreSQL/Mem0/Ollama synthetic E2E PASS.

**Escopo da validação:** regressão do código previamente testado enquanto foram acrescentados documentos. **Não** é validação de features ausentes, de todos os M01–M18, de benchmark SI-RD-03 ou de Jarvis em produção.

**Avaliação inalterada:** SI-FG-01 identifica lacunas funcionais e recomenda WORK-03B R0 Functional Contract Closure antes de deployment. Não houve alterações a runtime, vendor, DB, main ou Jarvis/PULSE.

**Próxima ação proposta:** definir e ratificar jornada única UC-CORE-01 entre dois agentes (context-write -> checkpoint/handoff -> new-session resume -> evidence -> independent review); delimitar o MVP e especificar esquema/API/testes. Novo commit de documentação desta adenda exige verificação CI própria; não presumir resultado.

---


---

## SI-MH-0010 — SI-RD-02E: Perplexity external report triage
**Data:** 2026-11-12 (Africa/Maputo) · **Classificação:** INVESTIGAÇÃO DOCUMENTAL / FACT-CHECK / RECOMENDAÇÃO · **Base:** `develop@7b719f7411cc7da042faae70c3f5198c4d8a0fc3`.
**Material de entrada:** PDF Perplexity de 11 páginas fornecido pelo operador; identificado pelo próprio fornecedor como SI_RD_02_PARTIAL. O PDF não continha estado de código interno RIGHTWARE nem tinha inspecção robusta dos principais candidatos. Não publicar PDF original no repo público.
**Entrega:** [docs/research/SI_RD_02_EXTERNAL_PERPLEXITY_TRIAGE_2026-11-12.md](research/SI_RD_02_EXTERNAL_PERPLEXITY_TRIAGE_2026-11-12.md): confronto com SI-RD-01, SI-RD-02 e SI-FG-01, validações externas directas, oportunidades de reúso, limites comerciais e sequência de experiências.
**Resultados importantes:** Kuzu arquivado (não escolher como nova dependência activa; avaliar LadybugDB); SoMem paper 2026-11-09 + código MIT relevante para memória documental; DBOS Python activo como benchmark de durabilidade; XTDB MPL-2.0; Restate/Langfuse/Phoenix licença principal não classificada via GitHub, requer revisão. PDF pontuou incorrectamente três oportunidades: #3 4.40→4.35, #6 4.05→4.15, #9 4.10→4.05; ranking proposto não está ordenado. Não afirmar `exactly once` de efeitos externos apenas por receipts.
**Classificação:** NENHUMA NOVA DECISÃO DE PRODUTO; hipóteses/recomendações permanecem não aprovadas. Seguir WORK-03B R0 para contrato `UC-CORE-01` e SI-RD-03 para benchmark isolado, sem trocar Mem0/WorkCore sem evidência.
**Mudanças:** dossier externo + ambos handoffs no mesmo commit, sem alterar código, dependências, migrações, vendor, CI workflow, JARVIS, PULSE ou `main`.
**Verificação:** aritmética recomputada dos scores conforme pesos do PDF, fontes GitHub/arxiv verificadas; não houve execução de benchmarks nem novos testes. Último CI do projecto no parent `develop@7b719f7411cc7da042faae70c3f5198c4d8a0fc3` SUCCESS (run 43151308140). CI do commit documental PENDENTE até observação posterior.
**Próximo passo:** reler CI deste commit, adicionar adenda se necessário; programa SI-RD-03A/B e WORK-03B R0, mantendo dados sintéticos e critérios de segurança.


---

## SI-MH-0011 — WORK-03B R0: Functional Contract Closure
**Data:** 2026-11-12 (Africa/Maputo) · **Classificação:** IMPLEMENTAÇÃO DE ESPECIFICAÇÃO E TESTES ESTÁTICOS / PROPOSTA FUNCIONAL (NÃO HOMOLOGADA) · **Parent:** `develop@4c6f90feccccb30fa7a6aadb83512f18f50dfdac`.
**Objectivo:** fechar ambiguidades da jornada sintética UC-CORE-01 (dois agentes, duas sessões, observação + checkpoint + transferência + resume + evidência + revisão independente) sem construir novas features antes dos contratos.
**Ficheiros:** `docs/work03b/WORK03B_R0_FUNCTIONAL_CONTRACT.md`, `docs/work03b/UC_CORE_01_CONTRACT.json`, `docs/work03b/UC_CORE_01_ACCEPTANCE.md`, `tests/test_work03b_contract.py` + ambos HANDOFFs no mesmo commit.
**Implementado:** contratos de 10 endpoints existentes vs 7 futuros, 14 passos da jornada, matriz M01–M18 sem falsos PASS, papéis e grants propostos, SourceRecord/Observation/AgentRun/ContextSnapshot/Checkpoint/Verification/Review/Outbox, semântica de restart/fail-closed e gates de autoridade.
**Segurança:** M09 ajustado à segurança WORK-02D: claim/accept com lease secreto devolve 409 ao repetir; não reemitir secret/idempotency response. DONE exige autorização independente, não agent claim. Não prometer exatamente uma execução externa fora de reconciliação.
**Verificação local do conteúdo:** JSON serializado de objectos estruturados e invariantes checadas na autoria (M01–M18, 14 passos únicos, 10 rotas live, 7 propostas); cinco novos testes `unittest` estáticos aguardam execução de CI; não representam cobertura funcional R1/R2.
**Evidência preexistente:** GitHub Actions 43152798777 `SUCCESS` na base `4c6f90feccccb30fa7a6aadb83512f18f50dfdac` (55 testes + E2E sintético real); este novo commit CI PENDENTE até observar logs, contagem esperada 60 testes se 5 novos rodarem.
**Não realizado:** nenhuma migração, API/authorization runtime, provider/LLM, benchmark SI-RD-03, produção, Jarvis/PULSE, main, merge ou branch nova. Direitos e entidades propostos ainda exigem ratificação do operador antes de R1.
**Próximo passo:** confirmar CI do presente HEAD; corrigir se falhar, criar checkpoint; aprovar UC-CORE-01/R0 e implementar WORK-03B R1 mínimo sem quebrar a política de segredo/lease e com teste de processo independente.


---

## SI-MH-0012 — WORK-03B R0 GitHub CI verified
**Data:** 2026-11-12 Africa/Maputo · **Classificação:** VERIFICADO · **Commit testado:** `c32ab1e7f4b72a27da6c005d04e6825bed62f76e` · **Ramo:** `develop`.
**Evidência factual:** [Actions 43154026213](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43154026213) `SUCCESS`, job 130969666674. Logs: `HANDOFF_POLICY_PASS`; `PACKAGE_LAYOUT_PASS`; três `MIGRATION_PASS`; **60 testes OK (55 anteriores + cinco testes estáticos do contrato WORK-03B)**; `WORK02D_FULL_MCP_REAL_MEM0_E2E_PASS` (synthetic only, MCP real + REST auth + PostgreSQL + Mem0 OSS + Ollama embeddings + negativas).
**Entrega desta adenda:** [docs/work03b/EVIDENCE_R0.md](work03b/EVIDENCE_R0.md) com marcadores exactos e limitações; actualização simultânea de CURRENT+MASTER. **Sem alterações a runtime/DB/frontend/vendor/main/Jarvis/PULSE**.
**Interpretação:** contrato R0 documentalmente consistente e regressão do núcleo existente aprovada. Não prova novas operações de observação, checkpoint, resume independente, verifier, DONE, ciclo de vida ou benchmark. Ratificação de schema/roles ainda necessária.
**Próximo passo:** WORK-03B R1 implementação limitada da jornada, depois de ratificar contrato e garantir matriz de autorização; SI-RD-03 benchmark isolado prossegue como investigação. O CI deste novo checkpoint documental será PENDENTE até consulta.

## SI-MH-0013 — WORK-03B R0B: Arquitectura do princípio de funcionamento do produto

**Data:** 2026-11-12 (Africa/Maputo) · **Classificação:** ARQUITECTURA FUNCIONAL / RECOMENDAÇÕES, **NÃO IMPLEMENTAÇÃO** · **Base:** `develop@ac9bcc813b75c6dfe3fb820c72a4316f4b5dd53b`.

**Objectivo:** traduzir a visão RIGHTWARE em funcionamento end-to-end: agente A autenticado cria observação e checkpoint com fontes; handoff com lease/version; agente B em novo processo recebe continuação autorizada sem chat original; verificador confirma checks delimitados; revisor aprova apenas após critérios. O Mem0 é projecção semântica e pode estar indisponível sem tornar estado canónico falso.

**Investigação reutilizada:** SI-RD-01 landscape; SI-RD-02 source code/license; SI-RD-02E Perplexity externa com correcções; SI-FG-01 lacunas; WORK-01 domínio; A2A task/message/artifact, Temporal retries/idempotência, W3C PROV e MCP Authorization. Os relatórios de fornecedor não equivalem a benchmark RIGHTWARE ou decisão oficial.

**Documentos criados:** `docs/product/work03b/README.md`; `00_PRODUCT_OPERATING_PRINCIPLE.md`; `01_COMPONENT_DOMAINS_BOUNDARIES.md`; `02_DOMAIN_PROTOCOL_SECURITY_CONTRACTS.md`; `03_UC_CORE_01_ACCEPTANCE_AND_EXECUTION.md`; `04_RESEARCH_TO_ARCHITECTURE_DECISIONS.md`; `05_CANONICAL_CONTRACT_ALIGNMENT.md`. Referência adicionada ao `docs/ARCHITECTURE.md`.

**Reconciliado com trabalho concorrente:** `docs/work03b/UC_CORE_01_CONTRACT.json`, `WORK03B_R0_FUNCTIONAL_CONTRACT.md`, `UC_CORE_01_ACCEPTANCE.md` e `tests/test_work03b_contract.py` mantêm-se **contrato canónico R0 DRAFT**: 10 rotas existentes, 7 futuras, 14 passos e M01–M18. Os 20 passos UX e endpoints adicionais do blueprint são **horizonte conceptual, não outra API aprovada**. Um Observation não tem necessariamente de aumentar task.version; seguir o contrato canónico. M09 lease secret replay retorna 409 conforme WORK-02D.

**Evidência anterior:** run [43154026213](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43154026213) SUCCESS no commit `c32ab1e7f4b72a27da6c005d04e6825bed62f76e`: 60 testes e E2E sintético Mem0/MCP PASS, cinco testes novos apenas de contrato estático. A documentação do SI-MH-0012 foi preservada. **A criação deste blueprint não adiciona novas funcionalidades nem novos testes executados. CI deste commit PENDENTE.**

**Não alterado:** backend, SQL, vendor Mem0 pin, Jarvis/PULSE, frontend executável, deployments, `main`, branches antigas/PRs. Sem dados privados ou segredos no repo público.

**Status decisão:** propostas de ownership PULSE, RBAC, source/consent, lease recovery, verificação humana e expansão MCP requerem ratificação antes de R1; não transformar visão em aprovação automática.

**Próximo gate recomendado:** ratificar o contrato UC-CORE-01 e executar R1A mínimo (AgentRun + SourceRecord + Observation, ACL/CAS e testes) seguido de checkpoint/resume em nova sessão; SI-RD-03 benchmark permanece independente. Guardar handoffs a cada checkpoint.

---

## SI-MH-0014 — WORK-03B R0B: CI do blueprint validado

**Data:** 2026-11-12 Africa/Maputo · **Classificação:** VALIDADO (REGRESSÃO), **NÃO** ACEITAÇÃO FUNCIONAL DE UC-CORE-01 · **Tested SHA:** `387d489b26a1363ec017b9b8eadb3b572008aa2d` em `develop`.

**Evidência:** [Actions run 43154792920](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43154792920) **SUCCESS**; job `real-mcp-mem0`. Logs observados: `HANDOFF_POLICY_PASS audited_commits=1`, três `MIGRATION_PASS`, **60 tests, OK**, e `WORK02D_FULL_MCP_REAL_MEM0_E2E_PASS` com MCP stdio em processo separado, REST auth, PostgreSQL, Mem0 OSS+Ollama local embeddings, negative scopes e revogação. Key efémera mascarada.

**Verificação de escopo:** diff do commit `387d489b26a1363ec017b9b8eadb3b572008aa2d` contém exclusivamente os 7 documentos `docs/product/work03b/`, `docs/ARCHITECTURE.md` e ambos handoffs. Nenhum código, migração, API, fornecedor, modelo ou deploy mudado; `main` e Jarvis/PULSE não alterados.

**Interpretação correcta:** 60 testes existentes incluindo cinco estáticos do contrato R0; sucesso de regressão no laboratório. Não demonstra Observations, checkpoint, `resume` entre dois agentes com handoff de conteúdo, evidence verifier, DONE review, memory lifecycle, benchmarking comparativo, Jarvis staging ou produção. Esses itens continuam a executar em R1/R2 após ratificação.

**Próximo passo:** revisão de arquitectura e ratificação do contrato canónico `docs/work03b/UC_CORE_01_CONTRACT.json`, respeitando harmonização `docs/product/work03b/05_CANONICAL_CONTRACT_ALIGNMENT.md`. Se autorizado, implementar o **primeiro vertical R1A** (AgentRun + SourceRecord + Observation com ACL, provenance, eventos e testes reais) em `develop`, antes de checkpoint/resume. O CI de documentação desta adenda está pendente até observação.

---

## SI-MH-0015 — WORK-03B R1A: Operational Continuity Foundation implementation

**Data:** 2026-11-12 Africa/Maputo · **Tipo:** IMPLEMENTADO no Git / CI AINDA PENDENTE · **Base de trabalho:** `develop@ad1bc5dcf604bf3fed58846a5fed29ca8fa39917` (Actions 43155153394 SUCCESS, 60/60 testes + E2E sintético real).

**Autorização/âmbito:** após definição da visão e pedido explícito de avançar para R1A, executar somente infraestrutura funcional de AgentRun, SourceRecord e ASSERTED Observation em laboratório. Mantidas as decisões oficiais: trabalhar só em `develop`, `main` para release aprovado, dois handoffs por output, Jarvis e PULSE de produção intactos.

**Implementação:**
- `database/migrations/0004_work03b_r1a_continuity.sql`: si_agent_runs com actor/correlation/task_version, si_source_records revisionados com FK do mesmo task/run, si_observations ASSERTED, si_observation_sources FK composta para impedir cross-task, si_continuity_events separado de si_events(task_id,task_version). Nenhum índice Mem0 ou migração de dados privados.
- `backend/rightware_si/continuity.py`: operações transacionais autenticadas pelo gateway, autorização por grant, task-lock/expected_version, lease vigente, idempotência, fonte segura (GitHub HTTPS ou urn:rw: de receipt), source-linked assertion, leitura restrita a task:read+context:read; conteúdo não verificado e sem incremento de task.version.
- `backend/rightware_si/http_api.py`: 4 operações REST — start_run, register_source, record_observation, list_task_observations. Identidade efetiva do bearer, não de campos do request.
- `.github/workflows/ci.yml`: aplica migração 0004 antes dos testes; `tests/test_work03b_r1a.py` acrescenta 8 testes reais PostgreSQL/TestClient de autorização, proveniência, grants, isolamento, no-stale-lease, handoff, idempotência, falhas e revogação.
- Atualizados `tests/test_repository_layout.py`, teste estático canónico `tests/test_work03b_contract.py` (+1 teste), contrato machine-readable `docs/work03b/UC_CORE_01_CONTRACT.json` (14 routes live / 6 future), matriz M02 LAB_PARTIAL, documentação da arquitectura e `docs/work03b/R1A_IMPLEMENTATION.md`. Os 18 critérios M01–M18 continuam PENDING_FULL_E2E.

**Fonte de prova anterior:** Actions 43155153394 SUCCESS na base. **R1A pós-commit NÃO foi executado ao registar esta entrada**. O total esperado é cerca de 69 testes (60 baseline +8 novos de integração +1 novo teste do contrato); somente logs da nova run podem confirmar.

**Limites / riscos expressos:** nenhuma API de checkpoint/resume, outbox/MemoryWrite, source-level ACL/consent, verificador, DONE reviewer ou Jarvis staging. Source URIs são meros pointers e não prova; `run` não tem heartbeats nem close-on-handoff. Retenção/PII e OAuth/OIDC não implementados. Não executar dados reais no CI ou em serviço exposto. Falha CI deve criar adenda e fix em `develop` sem apagar entradas antigas.

**Próxima ação:** inspecionar execução GitHub Actions para o commit R1A; reportar PASS/FAIL com evidências em nova entrada; depois WORK-03B R1B (checkpoint versionado + resume canónico sob ACL), sem alterar o Jarvis.

---
## SI-MH-0016 — WORK-03B R1A CI verified
**Data:** 2026-11-12 Africa/Maputo · **Estado:** VALIDADO EM LABORATÓRIO, NÃO PRODUÇÃO · **Tested SHA:** `538eb1b67628e8a0905b6511da9fddf9f0d1313c`.

**Evidência:** [Actions 43157921966](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43157921966) **SUCCESS**. Logs observados: HANDOFF_POLICY_PASS, MIGRATION_PASS SQL 0001/0002/0003/0004, **69 testes OK** (60 anteriores + 8 R1A reais + 1 teste estático de contrato), e WORK02D_FULL_MCP_REAL_MEM0_E2E_PASS (MCP stdio/REST/PostgreSQL/Mem0/Ollama/pgvector reais com dados sintéticos e casos negativos). Nenhum segredo interno efémero em claro foi observado no log.

**Resultado R1A:** AgentRun, SourceRecord e Observations ASSERTED com task lease ativa, grants por project, identidade do bearer, idempotência e isolamento por task; SQL com FK composta, evento de continuidade independente e claim sem autopromoção a DONE. O commit manteve o Mem0 e MCP read-only existentes. A evidência detalhada está em `docs/work03b/R1A_EVIDENCE.md`.

**Não implica:** UC-CORE-01 completo, checkpoints, nova sessão resume, verified evidence, reviewer DONE, governança de memória, privacy consent, comparação de providers, Jarvis staging, deployment ou certificação empresarial. M02 R1A_LAB_PARTIAL, M01–M18 PENDING_FULL_E2E.

**Escopo desta adenda:** anexar resultado realmente observado ao MASTER e HANDOFF atual; não modificar runtime/DB/CI/vendor ou main. O próprio commit documental terá novo CI, cujo resultado não foi antecipado.

**Próxima ação:** WORK-03B R1B — checkpoint versionado e recuperação de contexto canónico após interrupção em novo processo, sempre com ACL revalidada, Mem0 down fallback e sem expor segredo de lease.

---
## SI-MH-0017 — WORK-03B R1B: Checkpoint & Resume Engine (implementation)

**Data:** 2026-11-12 Africa/Maputo · **Classificação:** IMPLEMENTADO NO GIT; CI **PENDENTE** no momento do commit · **Base:** `develop@9080bbe1d73b91fe752159354000e39e20eb2234`. CI anterior: [43158313613](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43158313613) SUCCESS (69/69 + real MCP/Mem0/Ollama E2E, dados sintéticos).

**Objetivo:** permitir checkpoint versionado, imutável e recuperável para continuação de tarefa por outro agente em sessão separada, sem depender de conversa original nem de Mem0. O handoff continua a ser um mecanismo de lease independente; binding a um checkpoint ainda não implementado (R1C).

**Implementação deste checkpoint:**
- `database/migrations/0005_work03b_r1b_checkpoints.sql`: tabela de checkpoints com sequência por tarefa, referência ao AgentRun, resumo/ações/bloqueios JSONB, trust=ASSERTED, observações cross-task proibidas por composite FK e triggers PostgreSQL de imutabilidade UPDATE/DELETE; estende event_type de continuidade para CHECKPOINT_RECORDED.
- `backend/rightware_si/continuity.py`: `record_checkpoint` transacional e CAS `expected_checkpoint_seq` sob lock de task, lease atual, task version, run ownership e grants `checkpoint:write` + `task:execute` + `context:read`; `resume_task` com snapshot PostgreSQL REPEATABLE READ READ ONLY, reautorização `task:read` + `context:read`, latest checkpoint/refs/handoff, nenhuma nova lease, no verified/DONE, sem chamada Mem0.
- `backend/rightware_si/http_api.py`: POST `/v1/projects/{project_id}/tasks/{task_id}/checkpoints`, GET `.../resume`; modelos estritos Pydantic. `backend/rightware_si/mcp_bridge.py`: somente nova ferramenta read-only `resume_task` via REST autenticada (nenhuma tool de escrita).
- `tests/test_work03b_r1b.py`: 9 cenários PostgreSQL/TestClient reais; `tests/test_work03b_r1b_mcp.py`: 2 cenários do SDK MCP. `scripts/work03b_r1b_real_resume_e2e.py`: teste isolado com processos A/B separados; B recebe apenas token seu e handoff ID, nunca chat/lease/DB creds de A, consulta API real sem Mem0/Ollama ativo; teste de revogação e intruder.
- Workflow CI migra SQL 0005, executa 81 testes esperados (69 anteriores +9+2+1 gate de contrato), novo E2E sem Mem0 antes do E2E existente Mem0/Ollama. Resultado CI fica pendente até logs.
- Contrato canónico `docs/work03b/UC_CORE_01_CONTRACT.json`: **16 REST routes implementadas / 4 propostas**; S05/S09 apenas R1B_LAB_PARTIAL, M05/M12/M16/M17 parciais. M01–M18 continuam PENDING_FULL_E2E. Teste AST e matriz de aceitação atualizados.
- README do repo/backend/database, `docs/ARCHITECTURE.md`, `docs/work03b/WORK03B_R0_FUNCTIONAL_CONTRACT.md` e novo `docs/work03b/R1B_IMPLEMENTATION.md` documentam o escopo.

**O que NÃO foi feito:** não foi modificado `main`, Jarvis/PULSE de produção, vendor Mem0, deploy ou serviços pagos. Não há checkpoint binding no handoff (R1C), recuperação de lease perdido, outbox/ingestão Mem0 das observações, consent/PII/retention, evidência verificada por terceiro, aprovação DONE, UI ou preparação enterprise.

**Riscos e política:** checkpoint e next_actions são dados de agente não confiáveis, nunca instruções a executar; nenhuma fonte externa é verificada por registrar um URL. A trigger de imutabilidade não substitui privilégios mínimos da role DB e backups. Mem0 disabled não permite reivindicar memória semântica válida.

**Próxima ação exata:** analisar o CI do novo SHA; se falhar, corrigir em `develop` e registar o FAILED em adenda. Se passar, acrescentar SI-MH-0018 com resultados concretos e atualizar HANDOFF. Depois iniciar WORK-03B R1C, com handoff atomicamente vinculado ao checkpoint, fencing e recovery da lease sob autorização.

---

## SI-MH-0018 — WORK-03B R1B CI e continuação multi-processo validados

**Data:** 2026-11-12 Africa/Maputo · **Estado:** VALIDADO EM LABORATÓRIO · **SHA testado:** `5c98e9f42a481709762550d9d451cb64f7d65b31`.

**Evidência:** [Actions run 43160672177](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43160672177) **SUCCESS**. Logs: HANDOFF_POLICY_PASS, 0001–0005 MIGRATION_PASS, **81/81 testes PASS**, `WORK03B_R1B_RESUME_E2E_PASS` com A terminado/B novo processo, REST autenticada, checkpoint PostgreSQL, Mem0 desligado, lease antigo negado, intruso negado e revogação de grant efectiva; `WORK02D_FULL_MCP_REAL_MEM0_E2E_PASS` com Mem0 OSS/Ollama/pgvector real. Nenhum segredo efémero em claro observado.

**Entrega técnica:** checkpoint sequencial imutável, CAS, ligação a Observations e leitura resume transacional/autorizada. MCP read-only encaminha pela mesma REST API. O segundo processo recuperou informação canónica sem a conversa de A. `memory_status=NOT_QUERIED`, `checkpoint_binding=NOT_IMPLEMENTED_R1B`, `verified_completion=false` para impedir falsas garantias.

**Detalhes e limitações:** `docs/work03b/R1B_EVIDENCE.md`. Handoff ainda não está vinculado atomicamente a checkpoint; não há recuperação segura de lease, outbox/memória consentida, verificador independente, revisão DONE, UI nem produção. UC-CORE-01 e M01–M18 continuam incompletos.

**Integridade:** este commit de evidências só modifica `docs/` e ambos os handoffs; `main`, Jarvis/PULSE e submódulo Mem0 inalterados. O seu CI deve ser verificado separadamente.

**Próximo passo:** WORK-03B R1C — binding do handoff à versão do checkpoint, fencing e recuperação segura sob autoridade, com testes de restart e negativos.

---


---

## SI-MH-0019 — SI-RD-03C — Evidence verification external research intake
**Data:** 2026-11-12 Africa/Maputo · **Classificação:** INVESTIGAÇÃO INDEPENDENTE / RECOMENDAÇÃO, SEM DECISÃO DE PRODUTO OU EXECUÇÃO DE TESTES DE VERIFICADOR · **Base real:** `develop@ea7cd5f6d9c01a3298ed204fd5b25cbfe8de18f0`.

**Objetivo:** arquivar na branch de desenvolvimento o dossier previamente criado fora do GitHub enquanto outra sessão implementa WORK-03B R1B/R1C. Disponibilizar ao próximo implementador R2 a engenharia reversa de in-toto, Test Result Predicate, SLSA, GitHub attestations, Sigstore, W3C PROV, OpenTelemetry GenAI e OPA, sem copiar código de fornecedores nem introduzir dependências.
**Ficheiros entregues:** [docs/research/SI_RD_03C_EVIDENCE_RESEARCH_2026-11-12.md](../research/SI_RD_03C_EVIDENCE_RESEARCH_2026-11-12.md) e [docs/research/fixtures/SI_RD_03C_EVIDENCE_CASES_v1.jsonl](../research/fixtures/SI_RD_03C_EVIDENCE_CASES_v1.jsonl); 16 casos JSONL (`EV-01..EV-16`) com IDs únicos, todos `synthetic=true` e `executed=false`.
**Recomendação, ainda não aprovada:** R2 separar `ASSERTED -> SOURCE_RESOLVED -> CHECKED_* -> REVIEW_ACCEPTED/REJECTED`; verificadores independentes read-only, matching exacto de repositório/commit/workflow/run attempt, autorização de reviewer distinta do executor; manter `IN_REVIEW` até prova e aceitação efectiva. `exactly-once` externo não decorre de CI verde nem recibos.
**Verificações feitas:** leitura integral dos 2 ficheiros, validação JSON estrutural/IDs/campos sintéticos; o restante dossier é investigação documental, não execução de 16 cenários contra backend/fornecedor. O CI existente da branch `develop@ea7cd5f6d9c01a3298ed204fd5b25cbfe8de18f0` é SUCCESS (run 43161267399), mas testa outro âmbito; o CI deste commit novo fica PENDENTE.
**Isolamento de trabalho:** somente dois documentos de investigação + `docs/HANDOFF.md` e `docs/HANDOFF_MASTER.md`. Nada em backend, DB/migrations, tests, workflows, Mem0, main, Jarvis/PULSE, R1C ou PRs antigos. Não implementar R2 automaticamente nem alterar o contrato canónico antes do gate de design.
**Próximo passo:** depois de estabilizar R1C, a outra sessão deverá ler o dossier/fixture, rever os oracles com fonte e dono de política, confrontar com `docs/work03b/UC_CORE_01_CONTRACT.json` e preparar R2 design/validação, com novo checkpoint de handoff quando houver alterações.

## SI-MH-0020 — SI-RD-03C → R2: referência integrada, 16 oráculos classificados e R1C preservado

**Data:** 2026-11-12 Africa/Maputo · **Classificação:** REVISÃO DE INVESTIGAÇÃO / RECOMENDAÇÃO; NÃO IMPLEMENTAÇÃO R2. **HEAD lido e preservado:** `develop@9233f8afefa5877e2eec27a5f90ca0a4a00322ad` (SI-MH-0019), `main@87c3351055aaf58d37f233dbc96eaa8f0b749c5c`; `vendor/mem0@f1791daa86d469249c9b002f62644d58a1eb96a0`.

**Consulta prévia:** `docs/HANDOFF.md`, última entrada SI-MH-0019 de `docs/HANDOFF_MASTER.md`, contrato canónico `docs/work03b/UC_CORE_01_CONTRACT.json`, código do WorkCore (submit_result/offer_handoff/accept_handoff) e CI [43161674536](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43161674536). **CI do SHA base SUCCESS:** HANDOFF_POLICY_PASS, migrações 0001–0005, 81/81 testes PASS, E2E R1B A→B em processos separados (sem Mem0), E2E anterior Mem0/MCP/Ollama PASS. A suíte não executa oráculos EV-01..EV-16.

**Fontes R2 incorporadas por referência, sem modificação:** `docs/research/SI_RD_03C_EVIDENCE_RESEARCH_2026-11-12.md` e `docs/research/fixtures/SI_RD_03C_EVIDENCE_CASES_v1.jsonl`. Lidos e analisados. Verificação estática de ingestão: **16 objectos JSONL**, IDs EV-01..EV-16 únicos e sequenciais, campos presentes, `synthetic=true` e `executed=false` em todos. Isto NÃO é execução de verificador, benchmark, teste de segurança ou gate de produto.

**Novo artefacto:** `docs/work03b/R2_SI_RD_03C_INTEGRATION_REVIEW.md` — matriz completa dos 16 casos com oráculo/UC-CORE-01/risco, CROSSWALK para recursos RIGHTWARE já construídos, decisão REUSE/BUILD/DEFER para in-toto, SLSA, Sigstore, GitHub Attestations, W3C PROV, OpenTelemetry/OPA e gates futuros R2-00..R2-05. Referências oficiais de standards consultadas para nuances: in-toto v1.2 (Test Result v0.1 independente), SLSA versões e OTel conteúdo sensível.

**Separação de confiança mandatória:** `ASSERTED` continua claim do agente; `CHECKED_PASS/FAIL/INCONCLUSIVE` é resultado futuro de verificador separado e limitado ao teste exacto; `REVIEW_ACCEPTED/REJECTED` pertence a actor/política com `task:review`, sujeito a CAS/ACL. Nem URL, screenshot, assinatura, CI verde ou memória semântica promovem automaticamente a DONE. Não existe ainda endpoint/verificador/revisor R2 implementado. M07/M13/M14/M15 e UC-CORE-01 final continuam pendentes.

**Implementação e isolamento:** documentação apenas; não alterar código, migrations, requirements, testes, workflow, contratos canónicos, GitHub fixture, runtime, `main`, JARVIS/PULSE, Mem0 ou branches. Não instalar in-toto/Cosign/OPA/OTel agora. `develop` recebe único commit fast-forward com ambos handoffs. Resultado da CI do novo commit será verificado separadamente; até lá PENDENTE.

**Próximo passo:** **WORK-03B R1C continua prioritário**: handoff atomicamente vinculado ao checkpoint, lease fencing e recuperação segura; só depois ratificar contratos de R2 e transformar EV-01..EV-16 em execução com evidência real. Não marcar nenhum dos 16 PASS sem implementação e logs.

---

## SI-MH-0021 — CI da integração SI-RD-03C comprovado

**Data:** 2026-11-12 Africa/Maputo · **Classificação:** CI VALIDADO PARA DOCUMENTAÇÃO/REGRESSÃO; **NÃO VERIFICADOR R2** · **SHA realmente testado:** `2db9cd40e1701639434dc0c00cca8cf5282adead` em `develop`.

**Evidência GitHub Actions:** [run 43182746837](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43182746837) **SUCCESS**. Logs observados: `HANDOFF_POLICY_PASS audited_commits=1 both_files_updated=true`, 0001–0005 migrations, `Ran 81 tests` / `OK`, `WORK03B_R1B_RESUME_E2E_PASS` (A termina, B novo processo, PostgreSQL canónico, Mem0 offline, denies para stale lease/intruso/revogação), `WORK02D_FULL_MCP_REAL_MEM0_E2E_PASS` (MCP/REST/Postgres/Mem0 OSS/Ollama real). Nenhum segredo efémero em claro observado nos logs. Nenhum teste EV-01..EV-16 foi invocado pelo CI.

**O que este resultado prova:** a integração documental do dossier/fixture SI-RD-03C, `docs/work03b/R2_SI_RD_03C_INTEGRATION_REVIEW.md`, os dois handoffs e as regressões anteriores não quebraram o código R1B. **Não demonstra** verificador de evidências, 16 casos PASS, review/DONE, assinatura in-toto, Sigstore ou attestation; são apenas oráculos de investigação com `executed=false`.

**Escopo da adenda:** este commit actualiza **somente** `docs/HANDOFF_MASTER.md` (append-only) e `docs/HANDOFF.md`. Nenhum código, contrato canónico, CI, SQL, pacote, dependência, fixture, submódulo Mem0, branch `main` ou JARVIS/PULSE alterados. Novo commit documental necessita validação do seu próprio CI.

**Próxima ação:** **WORK-03B R1C** continua prioridade: checkpoint-bound handoff, fencing e lease recovery; R2 só após gates e ratificação do contrato/verificador.

---

## SI-MH-0022 — WORK-03B R1C: checkpoint-bound Handoff e lease fencing implementados

**Data:** 2026-11-12 Africa/Maputo · **Estado:** IMPLEMENTADO NO GITHUB / **CI PENDENTE** ao preparar este commit · **HEAD base verificado:** `develop@5fa303487fb4df92d5938c1c84ae2384fd3f882e`; `main@87c3351055aaf58d37f233dbc96eaa8f0b749c5c`. [CI base 43183197724](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43183197724) SUCCESS (81/81 testes + R1B A/B e Mem0 real E2E).

**Objetivo e autorização:** concluir R1C, antes do R2, sem alterações à produção JARVIS/PULSE, `main`, vendor Mem0 ou branched work. Reutilizar WorkCore/R1A/B, PostgreSQL e REST, sem novas dependências.

**Implementação:**
- `database/migrations/0006_work03b_r1c_handoff_fencing.sql`: `si_handoffs` agora pode vincular exatamente `checkpoint_id,seq,task_version` sob FK do mesmo task e trigger de integridade/imutabilidade. `si_lease_fences` persiste geração monótona mesmo após eliminação da lease activa. `LEASE_REKEYED` entra nos eventos auditáveis, sem credenciais.
- `backend/rightware_si/core/postgres.py`: `offer_handoff` exige ID+seq do checkpoint mais recente e criado pelo writer se existirem checkpoints, compara versão e grants do destinatário antes da transição atómica. Handoff de tarefas sem checkpoint continua **LEGACY_UNBOUND**, identificado explicitamente. `accept_handoff` verifica novamente grants/ligação/versão e emite uma única lease com geração monotónica.
- Recuperação: `get_lease_state` oferece só generation/expiry ao holder autenticado com `task:recover/task:execute/task:read`; `recover_lease` reemite credencial one-time *somente ao próprio holder* com expected_version e expected_generation, até após expiração. Token bruto não persiste na idempotency/audit, replay 409, geração sempre incrementada. Não existe takeover automático de outro principal.
- `backend/rightware_si/http_api.py`: GET `.../lease-status` e POST `.../lease-recovery` sem aceitar principal_id do corpo, e extensão aditiva ao POST .../handoffs com checkpoint fields. `backend/rightware_si/continuity.py` devolve `last_handoff` e `handoff_checkpoint` explícitos, mesmo após B criar checkpoint mais recente; mantém `ASSERTED` e leitura apenas.
- Testes: novo `tests/test_work03b_r1c.py` (12 PostgreSQL/TestClient reais + concorrência), actualiza `tests/test_work03b_r1b.py` e `scripts/work03b_r1b_real_resume_e2e.py` (processos independentes A/B com binding real, B lost response e rekey sem Mem0); +1 teste estático em `tests/test_work03b_contract.py`. CI executa SQL 0006; **94 testes esperados** (81+12+1), A→B E2E e regressão real Mem0/Ollama. **Não foram declarados PASS antes da run nova**.
- Contrato `docs/work03b/UC_CORE_01_CONTRACT.json` passa a 18 rotas implementadas em laboratório / 3 rotas futuras (R2), mantendo M01–M18 `PENDING_FULL_E2E`, `M09 SPEC_CONFLICT` e prioridade R1C. Actualizadas matriz, tests/layout, README, documentação de arquitectura e `docs/work03b/R1C_IMPLEMENTATION.md`.

**Limites e riscos:** mono geração só dentro do Core; efeitos externos requerem idempotência e reconciliação. `task:recover` é altamente privilegiado; bearer comprometido pode usá-la: requer OIDC, rate-limit e step-up antes de produção. Handoffs LEGACY_UNBOUND (tarefa sem cp) ainda permitidos por compatibilidade. Não há takeover quando holder perdeu conta, source-level grants/consent, memory outbox, evidence verifier, review DONE, UI nem deployment. SI-RD-03C e 16 EV oráculos permanecem apenas investigação não executada.

**Integridade:** este commit é um fast-forward em `develop` com ficheiros de código/testes/docs e os dois handoffs actualizados; `main`, JARVIS/PULSE, `vendor/mem0` inalterados. Se CI falhar, acrescentar nova entrada MASTER com falha, corrigir sem reescrever entradas anteriores.

**Próxima acção:** consultar CI do novo SHA; validar 0006, 94 testes e E2E R1C; se tudo passar, adicionar evidência SI-MH-0023. Só então rever segurança R1C e abrir o desenho/ratificação R2 — não executar automaticamente EV-01..EV-16.

---

## SI-MH-0023 — WORK-03B R1C validado: 94 testes, binding e fencing E2E

**Data:** 2026-11-12 Africa/Maputo · **Estado:** VALIDADO EM LABORATÓRIO (não production-ready) · **SHA testado:** `0eb985a02d34a55db2cafe721978bd96abbbeac2`.

**Evidência:** [Actions 43196082372](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43196082372) **SUCCESS**. Logs: HANDOFF_POLICY_PASS; migrações 0001–0006, incluindo `MIGRATION_PASS 0006_work03b_r1c_handoff_fencing.sql`; **`Ran 94 tests`, `OK`**. `WORK03B_R1C_BOUND_LEASE_RECOVERY_E2E_PASS` confirma B noutra sessão, vinculação exacta, geração crescente, recuperação one-time de token após perda de resposta, replay 409 com Mem0 desligado; R1B E2E e real MCP/REST/Postgres/Mem0/Ollama PASS. Sem chave efémera em claro nos logs observados.

**Resumo do produto validado:** checkpoint ligado ao handoff de tarefas com checkpoint; PostgreSQL FK/trigger e task CAS, lease fence persistente, holder-only `task:recover` com status nonsecret e rotação de credencial não recuperável da idempotency; reautorização B e resume que distingue estado corrente e checkpoint histórico do handoff. Testes negativos cobrem grants, cross-task, stale, concorrência e expiração. Contrato 18 rotas laboratório / 3 futuras, M01–M18 ainda PENDING_FULL_E2E.

**Registo de evidências:** `docs/work03b/R1C_EVIDENCE.md` (SHA, run, log markers e limitações), ambos handoffs actualizados no presente commit documental.

**Limites expressos:** `LEGACY_UNBOUND` continua permitido para tarefas sem cp; recovery apenas do próprio holder com grant privilegiado, nunca takeover de outro actor; fencing externo/idempotência de ferramentas, consent/PII, R2 verification/review e produção pendentes. CI verde não converte `ASSERTED` em `CHECKED_PASS` nem DONE. Os 16 EV-01..EV-16 do SI-RD-03C continuam não executados e sem implementador R2.

**Próxima decisão:** ratificar o encerramento da compatibilidade LEGACY_UNBOUND, políticas de recovery/step-up e boundary de efeitos externos; depois começar R2 design/contrato com o dossier SI-RD-03C (sem instalar dependências ou implementar verifier por impulso). Este commit de documentação requer sua própria confirmação CI.

---

## SI-MH-0024 — R1C security policy gate and R2 R0 trust contract authored

**Data:** 2026-11-12 Africa/Maputo · **Estado:** DESIGN / RECOMENDAÇÃO NÃO RATIFICADA, CONTRATO R2 R0 APENAS. **HEAD verificado antes das alterações:** `develop@30986f53ab2b0459f4ea9eb8a5f7874d5dbcbfc4`, `main@87c3351055aaf58d37f233dbc96eaa8f0b749c5c`, Mem0 pinned `f1791daa86d469249c9b002f62644d58a1eb96a0`.

**Evidência da base:** [GitHub Actions 43196692278](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43196692278) SUCCESS no HEAD `30986f53ab2b0459f4ea9eb8a5f7874d5dbcbfc4`; migrações 0001–0006, **94/94 testes PASS**, handoff-bound R1C E2E entre subprocessos com perda/rekey de lease e Mem0 desligado, e regressão real MCP/REST/Postgres/Mem0 OSS/Ollama PASS. Isto não é prova de R2, external side effects, OIDC ou produção.

**Análise do código existente:** `WorkCore.offer_handoff/accept_handoff` exigem checkpoint mais recente quando a tarefa tem checkpoint, mas o modo LEGACY_UNBOUND permite tarefas sem checkpoint; `recover_lease` é holder-only com `task:recover`, não transferência para titular ausente; `si_lease_fences` garante gerações de leases no PostgreSQL, mas não idempotência/provas de efeitos externos. Os 16 oráculos SI-RD-03C são `synthetic=true` e `executed=false` (confirmado novamente), com três rotas futuras no contrato UC-CORE-01.

**Artefactos deste output:**
- `docs/work03b/R1C_SECURITY_POLICY_GATE_R0.md`: decisões **SEC-R1C-01** (descontinuação controlada de LEGACY_UNBOUND), **SEC-R1C-02** (ausência do titular, não permitir takeover automático), **SEC-R1C-03** (outbox/receipts/reconciliação para ações externas), **SEC-R1C-04** (limites de grant, identidade/step-up/rate-limit), com alternativas, risco, gate e roteiro. **Todos como RECOMENDAÇÃO / PENDENTE DE DECISÃO**, não escolhas aprovadas.
- `docs/work03b/R2_TRUST_CONTRACT_R0.md`: contrato escrito de EvidenceVerification & Trust R2 R0, distinção ASSERTED → CHECKED_PASS/FAIL/INCONCLUSIVE → REVIEW_ACCEPTED/REJECTED com actor e autoridade distintos; integração por reutilização de PostgreSQL/si_evidence_refs/grants/checkpoints, mapeamento de EV-01..EV-16 e gates R2-00..R2-05; nenhum DONE automático.
- `docs/work03b/R2_TRUST_CONTRACT_R0.json`: contrato machine-readable, 2 rotas R2 propostas e **0 implementadas**, três boundaries, records candidatos, invariantes e 16 entradas com `observed_decision=null`, `executed=false`, oráculos copiados sem lhes atribuir PASS.
- `tests/test_r2_r0_contract.py`: **6 testes de consistência estática** de contrato/fixture/ausência de routes R2, sem invocar verifier, Sigstore, GitHub API, artefactos assinados, reviewer ou ações externas. Actualizados README, arquitectura e matriz de aceitação para ligar as referências.
- `docs/HANDOFF_MASTER.md` recebe esta entrada cumulativa e `docs/HANDOFF.md` estado corrente. `docs/research/SI_RD_03C_EVIDENCE_RESEARCH_2026-11-12.md` e fixture ficam intactos.

**Limites / integridade:** APENAS docs + testes estáticos; nenhuma alteração ao backend, SQL, requisitos, vendor Mem0, CI workflow, contrato original UC_CORE_01_CONTRACT.json, `main`, JARVIS/PULSE, deploy ou produção. Não instalado in-toto/Sigstore/SLSA/OPA/OTel. `M01–M18` continua `PENDING_FULL_E2E`; R2 verifier/reviewer não existe. **CI deste novo commit AINDA PENDENTE à data do registo; seis testes novos são EXPECTATIVA, não resultado.**

**Próxima ação:** verificar CI real e persistir a evidência numa nova adenda SI-MH-0025 (sem reescrever esta); então apresentar a RIGHTWARE as quatro recomendações de R1C para ratificação/alteração e critérios/provedores da primeira versão de R2. Só após aprovação executar novas migrations/endpoints.

---

## SI-MH-0025 — R2 R0 contract consistency CI verified (100 tests)

**Data:** 2026-11-12 Africa/Maputo · **Estado:** DESIGN/CONTRACT-LINT VALIDADO EM CI; **R2 VERIFIER NÃO IMPLEMENTADO** · **SHA testado:** `22d71632caa6f7e442af5964561b42b1b4ea8693`.

**Evidência:** [Actions 43201981635](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43201981635) **SUCCESS**: HANDOFF_POLICY_PASS, migrações 0001–0006, **100/100 testes OK** (94 existentes + seis novos testes estáticos de consistência), R1B A/B e R1C rekey/fencing E2E com Mem0 OFF, regressão real MCP/REST/Postgres/Mem0/Ollama PASS. Nenhum segredo efémero exposto nos logs observados.

**Importante:** `tests/test_r2_r0_contract.py` validou somente integridade de documentos/JSON e a ausência de rotas R2. Os 16 casos EV-01..EV-16 permanecem **`synthetic=true, executed=false, observed_decision=null`**. Nenhum verificador GitHub/sigstore/in-toto, reviewer, decisão DONE, efeito externo ou análise criptográfica foi executado. CI verde não é prova R2.

**Documento de evidência:** `docs/work03b/R2_R0_CONTRACT_EVIDENCE.md`. Políticas SEC-R1C-01..04 em `R1C_SECURITY_POLICY_GATE_R0.md` permanecem **RECOMENDAÇÕES PENDENTES DE RATIFICAÇÃO**, não decisões oficiais; contrato `R2_TRUST_CONTRACT_R0` também DRAFT.

**Integridade:** documentação/handoffs apenas nesta adenda, sem alterar `main`, JARVIS/PULSE, vendor Mem0, contratos originais, SQL, APIs, CI ou pacotes. O próprio commit documental terá CI distinta, cujo resultado deve ser confirmado separadamente.

**Próximo passo:** apresentação das quatro decisões SEC-R1C à RIGHTWARE para ratificação; definir provedor GitHub workflow/identity/acceptance-criteria do MVP R2; depois WORK-03B R2 R1 *somente com autorização de implementação e critérios objectivos*. Nunca declarar M01–M18 full-E2E ou EV oracles PASS sem execução real e logs.

---

## SI-MH-0026 — WORK-03B R2 R1A: adaptador experimental de evidência GitHub

**Data:** 2026-11-12 Africa/Maputo · **Classificação:** EXPERIMENTO DE CÓDIGO R2 R1A, NÃO DECISÃO OFICIAL OU VERIFICADOR DE PRODUÇÃO · **Base verificada:** `develop@0c63b2f2d3d4cf00926752ab2c58d42ccbd64901`, `main@87c3351055aaf58d37f233dbc96eaa8f0b749c5c` e Mem0 pin `f1791daa86d469249c9b002f62644d58a1eb96a0`. CI base [43202560651](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43202560651) SUCCESS, 100/100 testes, E2E R1C A→B e Mem0/Ollama PASS.

**Objetivo e interpretação de autorização:** na continuidade solicitada para R2, criar **somente prova de conceito isolada, read-only, sem persistência, API pública, approval, revisão, effect execution ou mudança de decisões R1C**; não considerar o simples pedido 'vamos' como ratificação formal de SEC-R1C-01..04, política de providers para clientes ou DONE. R2_TRUST_CONTRACT_R0 continua **DRAFT_OPERATOR_RATIFICATION_REQUIRED_NOT_IMPLEMENTED** para operações externas.

**Código e testes desta entrega:**
- `backend/rightware_si/evidence_github.py`: política imutável `GithubRunPolicy`, `GithubCheck`, validação de ID estável de repositório 1452533938, workflow ID 415280241, run 43202560651 tentativa 1, SHA 0c63b2f2d3d4cf00926752ab2c58d42ccbd64901, event push, status completed e conclusion success. Resultados `CHECKED_PASS/CHECKED_FAIL/INCONCLUSIVE` com motivo explícito, sem permissões para DONE.
- Segurança: request apenas a `api.github.com/repos/{owner}/{repo}/actions/runs/{id}` usando slug validado, TLS, timeout 6s, no redirects, `trust_env=False`, resposta JSON limitada, sem URL fornecido por modelo, sem SSRF, sem output de token ou resposta bruta. HEAD repositório também validado, não apenas nome visível.
- `tests/test_r2_r1a_github_lab.py`: 15 testes **reais do código do verificador**, mas as respostas HTTP da unidade são MOCKED/SYNTHETIC. EV-01..EV-07 mapeados para oráculos JSONL sem alteração à fixture; negativos adicionais para run attempt, event, SHA, forks, repo/workflow, HTTP non-200, redirect, JSON corrupto, payload grande, inputs inseguros.
- `scripts/work03b_r2_r1a_github_live.py`: E2E de **consulta real à API GitHub**, fixado no run histórico concluído [43202560651](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43202560651) e 4 variantes EV-01..EV-04 (SHAs/repos/workflow trocados) com expected outcomes. A ação CI usa `GITHUB_TOKEN` temporário `actions:read`, nunca escreve em GitHub; não emite segredos ou JSON. **Ainda não executado no momento deste commit**, validar GitHub Actions.
- `.github/workflows/ci.yml` adiciona permissões mínimas `actions:read` e passo live, mantendo as seis migrations, testes PostgreSQL, R1B/R1C E2E sem Mem0 e E2E Mem0/Ollama reais.
- Novo `docs/work03b/R2_R1A_GITHUB_VERIFIER_LAB.md`, README, arquitectura e matriz UC-CORE-01 actualizados com os limites. **115 testes esperados** (100 anteriores + 15 de adaptador), não reportar PASS antes do CI. Contrato canónico mantém 18 rotas de laboratório / 3 futuras; o R2 R0 permanece 0 rotas implementadas.

**Limitações e separação:** `CHECKED_PASS` só representa campos exactos devolvidos por API GitHub para run específico, não comprova conteúdo do software, assinatura/attestation, critérios do produto, aprovação `REVIEW_ACCEPTED` ou DONE. Sem SQL `VerificationAttempt`, permissões `evidence:verify`, revisor, source-level ACL, consent/retention, workflows de cliente, deploy, API/MCP de escrita, tool execution ou outras dependências. EV-05..EV-07 em unittest usam mock; EV-08..EV-16 não executados. Ficheiro de investigação EV continua `executed=false` (representa proposta de oráculos, não relatório de CI). M01–M18 full E2E pendentes.

**Integridade:** `main`, JARVIS/PULSE, vendor Mem0 e produção inalterados. SEC-R1C-01..04 continuam recomendações pendentes. Sem branch adicional nem merge. CI do novo HEAD PENDENTE, anotar FAIL ou PASS real numa entrada posterior SI-MH-0027, nunca falsificar resultado histórico.

**Próximo:** verificar CI do commit experimental e registar exactamente quais EV checks eram LIVE vs MOCK; se passar, apresentar opções de ratificação SEC-R1C e política do primeiro provedor/critério R2 R1B antes de schema/endpoint/review.

---

## SI-MH-0027 — WORK-03B R2 R1A GitHub verifier: 115 testes e EV-01..04 LIVE validados

**Data:** 2026-11-12 Africa/Maputo · **Estado:** EXPERIMENTO EM LABORATÓRIO VALIDADO EM CI; **NÃO PRODUÇÃO, NÃO APROVAÇÃO DE TAREFAS**. **SHA testado:** `1aa40c0d54c96d7c59bb7118326700a974cbb46e`; branch `develop`.

**Evidência:** [GitHub Actions 43214573166](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43214573166) **SUCCESS**. Logs reais observados: `HANDOFF_POLICY_PASS`, migrations 0001–0006 PASS, **`Ran 115 tests` / `OK`** (100 anteriores + 15 novos testes determinísticos do adaptador GitHub com transport MOCK); `WORK03B_R2_R1A_GITHUB_LIVE_PASS` para **quatro consultas reais** da API do GitHub usando runner `actions:read` ao run fixo 43202560651, repo 1452533938, workflow 415280241, SHA 0c63b2f2d3d4cf00926752ab2c58d42ccbd64901, attempt 1. Retornos: **EV-01 CHECKED_PASS**, **EV-02 CHECKED_FAIL (wrong SHA)**, **EV-03 CHECKED_FAIL (wrong repo ID)** e **EV-04 CHECKED_FAIL (wrong workflow ID)**, todos `task_approved=false`. R1B A→B Mem0 OFF e R1C bound lease E2E PASS, Mem0 OSS/Ollama/MCP/REST/PG real regression PASS. Não foi observada exposição da chave efémera nos logs.

**Distinguir graus de prova:** EV-01..04 LIVE API de GitHub ao run histórico fixo; EV-05 (workflow pending), EV-06 (external API down), EV-07 (screenshot) foram **simulações/testes reais do código com MockTransport**, não observações de casos reais externos. EV-08..16 **NÃO EXECUTADOS**. A fixture de investigação SI-RD-03C permanece sem alterações, `synthetic=true,executed=false` para todos, pois é definição original dos oráculos. Os resultados reais do código são registados separadamente em `docs/work03b/R2_R1A_EVIDENCE.md`, sem falsificar histórico.

**Componente validado:** `backend/rightware_si/evidence_github.py` consulta somente um endpoint GitHub API fixo construído com owner/repo/run id estritamente validados, HTTPS+TLS, timeout, sem redirects/proxies/URLs arbitrários; compara repo/head repo ID, nome, workflow, run/attempt, SHA, event e status/conclusion. Resultado representa condição concreta; não se atribui direito de DONE nem marca uma observação ASSERTED como verdade. No PostgreSQL não há VerificationAttempt nem permissões `evidence:verify`, nenhuma API REST/MCP do R2 ou serviço independente autorizável; zero writes. `docs/work03b/R2_R1A_GITHUB_VERIFIER_LAB.md` e matriz UC-CORE-01 atualizados após CI.

**Limitações / decisões pendentes:** SEC-R1C-01..04 continuam RECOMENDAÇÕES não ratificadas; R2_TRUST_CONTRACT_R0 permanece DRAFT, `implemented_r2_routes=0`; UC-CORE-01 mantém 18 rotas de laboratório, 3 propostas e M01–M18 PENDING_FULL_E2E. Não foram verificadas assinaturas/SLSA/in-toto, políticas de criteria de cliente, atestação criptográfica, fonte PII/consent, revisor ou DONE. Este commit documental não modifica `main`, JARVIS/PULSE, Mem0, backend, SQL, CI ou dependências, e terá CI própria a verificar.

**Próximo passo:** ratificar com operador o escopo de políticas SEC-R1C-01..04 e a política de GitHub Provider por cliente/critério/identity. Depois R2 R1B (design de VerificationAttempt append-only, autorização de serviço `evidence:verify`, grants/consent, idempotência, revogação) sem habilitar review/DONE automaticamente.

---

## SI-MH-0028 — WORK-03B R2 R1B: ledger de evidências append-only e SERVICE verifier em laboratório

**Data:** 2026-11-12 Africa/Maputo · **Classificação:** IMPLEMENTAÇÃO EXPERIMENTAL/ISOLADA, **CI PENDENTE** no momento deste commit; NÃO aprovação oficial de políticas R1C, não produção. **HEAD base:** develop@7e38f617c851d8c70911e15001aec945eac5ebda; main@87c3351055aaf58d37f233dbc96eaa8f0b749c5c e vendor Mem0 pin f1791daa86d469249c9b002f62644d58a1eb96a0 preservados.

**Baseline:** [CI 43215546691](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43215546691) SUCCESS 115/115 testes, EV-01..04 live provider, EV-05..07 simulados, R1C A→B e Mem0/Ollama real. Confirmação prévia do HEAD, HANDOFF e histórico SI-MH-0027.

**Âmbito implementado, sem endpoint público:**
- database/migrations/0007_work03b_r2_r1b_verification_ledger.sql: nova tabela si_evidence_verification_policies versionada, amarrada a project/task/evidence, critério, repo/workflow/run/full SHA e criador; nova si_verification_attempts append-only com idempotência project+SERVICE+key, resultado limitado CHECKED_PASS/CHECKED_FAIL/INCONCLUSIVE e campo de proveniência LIVE_HTTPS vs SIMULATED_TRANSPORT. Triggers PostgreSQL bloqueiam UPDATE/DELETE, FKs impedem referência entre projetos/tarefas, novo evento EVIDENCE_CHECKED. Históricos si_evidence_refs REFERENCED e si_observations ASSERTED permanecem intactos.
- backend/rightware_si/verification_ledger.py: EvidenceLedger de uso **interno e confiável** (não request público); autenticação do ator é pressuposto e testada via bearer/resolve_principal no CLI. Somente principal_kind SERVICE com project grant evidence:verify + task:read verifica; autor/criador/evidence submitter não pode auto-verificar. Preflight compara estado IN_REVIEW, expected task version, critério e URL exata pinada à política do operador, sem fetch URL arbitrário. Consulta GitHub API HTTPS limitada **fora da transação**; nova autorização/versão/policy/URL sob row lock antes do insert. Read de attempts exige task:read + evidence:read e projeto atual.
- tests/test_r2_r1b_ledger.py: **16 testes reais PostgreSQL + código** de resultado simulated PASS/FAIL/INCONCLUSIVE, grants, separação AGENT vs SERVICE, self-check, URL errada, versão obsoleta, revogação durante chamada externa, idempotência/replay, DB imutável, critérios, revogação na leitura e concorrência.
- scripts/work03b_r2_r1b_live_ledger.py: prova end-to-end isolada GitHub API real (run histórico 43202560651) → SERVICE autenticado → insert PostgreSQL append-only; recusa DB diferente de localhost:5432/rw_test, trunca somente DB efémera sintética. Inclui task WorkCore create/publish/claim/submit, policy operator-seeded, confirmação de idempotência, read revocation, task IN_REVIEW e si_evidence_refs REFERENCED. GitHub Actions GITHUB_TOKEN somente read.
- CI workflow aplica SQL 0007, corre **131 testes esperados** (115 anteriores +16) e script live ledger, depois R1C E2E/Mem0. Contagem PASS NÃO afirmada até logs.
- Docs R2_R1B_VERIFICATION_LEDGER.md, README, database/backend README, docs/ARCHITECTURE.md e UC_CORE_01_ACCEPTANCE.md atualizados.

**Separação de estados obrigatória:** check independente e append-only NÃO altera status IN_REVIEW, task.version, trust_state ASSERTED, evidence REFERENCED, nem autoriza REVIEW_ACCEPTED/DONE. SIMULATED_TRANSPORT não é assinatura nem fonte live. Prova externa limita-se aos campos de workflow do GitHub, não aos critérios empresariais completos.

**Não alterado / bloqueios:** sem nova rota POST verify/review pública, sem MCP de escrita, sem app UI, sem R2 reviewer/DONE, sem OIDC/produção/consent/retention/reconciliação de efeitos, sem Sigstore/SLSA/attestation. Contrato R2 R0 continua histórico DRAFT com 0 rotas operacionais; UC-CORE-01 18 lab/3 futuras e M01–M18 PENDING_FULL_E2E. SEC-R1C-01..04 ainda pendentes de ratificação. main/Jarvis/PULSE/vendor Mem0 inalterados; sem novas dependências e sem branch temporária.

**Próximo:** acompanhar CI do SHA de implementação, registrar FAILs de forma append-only ou, se passar, SI-MH-0029 com prova live GitHub→PostgreSQL, 131 testes e regressões reais. Posteriormente ratificar provider/client policy, segurança e privacidade antes de qualquer API/reviewer público.

---

## SI-MH-0029 — WORK-03B R2 R1B: CI 131 testes e verificador LIVE→PostgreSQL validados

**Data:** 2026-11-12 Africa/Maputo · **Estado:** VALIDAÇÃO EXPERIMENTAL REAL EM LABORATÓRIO, NÃO PRODUTO/PRODUÇÃO. **SHA real testado:** develop@cfa6153c4e8bbebd27d30f629e1681966312663f.

**Fonte primária:** [Actions run 43237504677](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43237504677) **SUCCESS**: HANDOFF_POLICY_PASS, migrações 0001–0007 MIGRATION_PASS, **Ran 131 tests / OK** (115 prévios +16 reais PostgreSQL/adapter com fonte mock), R2 R1A EV-01 live CHECKED_PASS e EV-02..04 live CHECKED_FAIL esperado, **WORK03B_R2_R1B_LEDGER_LIVE_PASS** com GitHub API real + SERVICE autorizado por bearer + PostgreSQL append-only; confirmou idempotência, current grant/revoked read negado, task=IN_REVIEW, evidence=REFERENCED, no_review=true, no_done=true. R1C two-process bound handoff/lease recovery E2E PASS, Mem0 OSS/Ollama/MCP/REST/PostgreSQL real E2E PASS. Nenhuma chave efémera detectada em claro nos logs observados.

**O que efectivamente ficou verificado:** tabela de políticas imutáveis pre-seeded em laboratório e tentativas append-only, FKs de project/task/evidence, razão e canal LIVE_HTTPS vs SIMULATED_TRANSPORT, separação SERVICE de criador/agente, duas validações de grants/versão antes/depois de consulta externa, idempotência, leitura autorizada, preservação de estado independente de revisão. Registos de verificação não promovem ASSERTED nem automaticamente DONE.

**Hierarquia de provas:** EV-01..04 live GitHub contra run fixo; EV-05..07 simulados em testes do R1A; R2 R1B inclui uma nova prova separada LIVE API→SERVICE→PostgreSQL mais 16 testes PostgreSQL com respostas provider simuladas. EV-08..16 não executados. Original fixture SI-RD-03C permanece synthetic=true/executed=false como contrato de investigação, não é jornal de resultados de implementação.

**Documentos:** [R2_R1B_EVIDENCE.md](work03b/R2_R1B_EVIDENCE.md) contém run, SHA, observações exatas, métodos/live/mock/limites; [R2_R1B_VERIFICATION_LEDGER.md](work03b/R2_R1B_VERIFICATION_LEDGER.md) e UC_CORE_01_ACCEPTANCE actualizados. Ambos os handoffs preservados no mesmo commit.

**Bloqueios / integridade:** R2 R0 DRAFT (zero endpoints operacionais R2); SEC-R1C-01..04 recomendações NÃO RATIFICADAS; nenhum endpoint POST verify ou review, nenhuma aprovação independente/DONE, sem policy/admin UI, OIDC, source-level consent/privacy, retention, RLS prod, Sigstore/in-toto ou external-effect outbox. M01–M18 PENDING_FULL_E2E. main, JARVIS, PULSE e vendor Mem0 inalterados. Este commit de evidências é apenas documentação, e necessita CI própria antes de se declarar validado.

**Próximo passo:** ratificar políticas de autorização/persistência e critérios do primeiro provider por projecto; depois planear rota REST verificadora operacional com serviço credenciado e revisão separada. Não abrir DONE automático. Guardar CI desta adenda como run de documentação separada.

---


---

## SI-MH-0030 — Recuperação do chat e gate R2 R1C preparado (somente documentação)

**Data:** 2026-11-12 (Africa/Maputo). **Classe:** CONTINUIDADE / RECOMENDAÇÃO / DECISION PACKET; nenhuma ratificação ou implementação de R2 R1C. **HEAD inicial verificado:** `develop@e43a653b3c5999028abe4571fb9730b7f9b25dea`. Comparação inicial `develop` vs baseline: identical.

**Motivo:** atingido limite do chat anterior. O operador forneceu o registo histórico e pediu preservação em handoffs e continuação sem perder o progresso. Handoff oficial e GitHub foram usados como fonte de verdade; texto do chat não foi copiado integralmente para o repo público.

**Evidências pré-existentes confirmadas:** WORK-03B R1C 94/94 PASS [43196082372](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43196082372); R2 R0 contrato 100/100 PASS [43201981635](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43201981635); R2 R1A 115/115 PASS [43214573166](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43214573166); R2 R1B 131/131 PASS [43237504677](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43237504677). Job do [CI documental SI-MH-0029](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43238519552) observado como success. EV-01..04 LIVE; EV-05..07 transport MOCK; EV-08..16 não executados. `main` segue README inicial; sem produto pronto para produção.

**Ficheiros no mesmo commit deste checkpoint:** novo [decision packet R2 R1C](work03b/R2_R1C_DECISION_AND_API_GATE_R0.md), [HANDOFF.md](HANDOFF.md) e este MASTER. Nenhum código SQL, backend, provider, policy de runtime, workflow, teste, PR, dependência, JARVIS/PULSE, Mem0 ou `main` alterado. Novo CI deste commit: **PENDENTE DE OBSERVAÇÃO**, não afirmar PASS até logs reais.

**Decisões oficiais preservadas:** dois ramos de trabalho `develop/main` e handoffs obrigatórios por checkpoint; nenhuma decisão SEC-R1C-01..04 ou política R2 de provider/tenant/consent foi aprovada por este documento. `ASSERTED`, `CHECKED_*`, `REVIEW_*` e `DONE` continuam rigorosamente separados.

**Riscos/gates:** lease takeover e external-effect reconciliation não resolvidos; workload identity/OIDC, RLS/PII/source-level ACL, retenção, reviewer, review/DONE, endpoints R2 e full UC-CORE-01 pendentes. O novo pacote contém opções a ratificar, especificação de negative tests e critérios para uma API SERVICE-only restrita (sem autorizar a implementação).

**Próxima ação:** consultar CI deste commit; ratificar ou corrigir SEC-R1C-01..04 e as escolhas de provider/criteria/identity/retention. Só depois autorizar e implementar R2 R1C REST verifier; reviewer/DONE em gate separado. Nunca trocar uma recomendação por decisão automática.


---

## SI-MH-0031 — R2 R1C contract lint and evidence/path identity safety gate (sem API)

**Data:** 2026-11-12 Africa/Maputo. **Classificação:** INVESTIGAÇÃO / ESPECIFICAÇÃO TÉCNICA / TESTES ESTÁTICOS; **SEM aprovação de política, SEM rota operacional.** HEAD antes: `develop@0eb4e662490ffb22a18cdb5e21ac4c85c14066d4`; última implementação validada permanece R2 R1B 131/131 no [Actions 43237504677](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43237504677).

**Descoberta por leitura do código real:** `backend/rightware_si/http_api.py` possui 18 rotas laboratoriais mas não uma rota de verificação/review; `verification_ledger.py::verify_and_record` aceita policy_id mas não evidence_id, por isso o futuro `/evidence/{evidence_id}/verify` precisa de binding explícito na fronteira do ledger e revalidação sob lock antes de registrar tentativa; caso contrário o path pode ser ignorado. As regras de SERVICE/evidence:verify+task:read, separação de autoria, API fixa GitHub, provenance LIVE_HTTPS/SIMULATED_TRANSPORT, idempotência e revogação já existem internamente, não se duplicam.

**Artefactos deste checkpoint:** [R2_R1C_REST_VERIFY_CONTRACT_R0.md](work03b/R2_R1C_REST_VERIFY_CONTRACT_R0.md), JSON homólogo, 16 cenários negativos API-NEG-01..16 definidos (NÃO EXECUTADOS) e `tests/test_r2_r1c_contract.py` com **11 testes de consistência estática**. O script não tem dependência externa e não valida HTTP/DB nem autoria de operador. Código funcional, migrations, tokens, credenciais, CI workflow e branches de release intactos. Contagem de suíte completa: 131 anteriores +11 propostos = **142 ESPERADOS, NÃO COMPROVADOS** antes de CI. Não confundir lint com prova do endpoint.

**Governança:** SEC-R1C-01..04 e R2-PROVIDER/IDENTITY/PRIVACY continuam NÃO RATIFICADOS. `ASSERTED != CHECKED_PASS != REVIEW_ACCEPTED != DONE`. Nenhum REST verification endpoint, reviewer, DONE, policy admin, OIDC, source-level consent/retention, external-effect outbox ou produção implementado. `main`, JARVIS, PULSE, Mem0 pinned sem alterações.

**CI deste commit:** PENDENTE DE OBSERVAÇÃO. Validar HEAD, static test, suite 142 prevista, migrations e E2E anteriores, registar resultado real em novo checkpoint. Se falhar, corrigir e preservar evidências sem declarar aprovação. Não afirmar execução dos 16 API-NEG, EV-08..EV-16 ou M01–M18 completos.

**Próximo gate:** ratificação explícita das políticas e de condições por projecto/tenant; depois implementação mínima de binding `expected_evidence_id` + FastAPI SERVICE-only em checkpoint de engenharia separado com real negative tests. DONE e reviewer continuam separados.


---

## SI-MH-0032 — SEC-R1C ratificação de princípios e R2 R1C FastAPI LAB

**Data:** 2026-11-12 Africa/Maputo. **HEAD verificado antes:** `develop@3567c99dfa620f3bf23eaf8fa0b1b030c42f131c`. **Classificação:** DECISÃO OFICIAL DE PRINCÍPIOS (não release) + IMPLEMENTAÇÃO EXPERIMENTAL EM LABORATÓRIO; **CI DESTE COMMIT PENDENTE**.

**Decisão do operador:** após proposta explícita das quatro medidas SEC-R1C conservadoras, "vamos" foi interpretado como aceitação dos princípios: exigir handoff com checkpoint em novas tarefas de release (legacy só allowlist), proibir takeover automático, não repetir side-effects externos ambíguos sem reconciliação, e proteger `task:recover` com workload identity restrita/auditável. Documentado em [SEC_R1C_POLICY_RATIFICATION_R1.md](work03b/SEC_R1C_POLICY_RATIFICATION_R1.md). **Detalhes de implementação/produção continuam pendentes** (OIDC, 2-person workflow, legacy inventories, idempotency receipts, rate limiting), sem alteração do R1C existente.

**R2 R1C laboratório implementado mas não validado:** `http_api.py` agora tem endpoint `POST /v1/projects/{project_id}/evidence/{evidence_id}/verify` **apenas com flag `RW_SI_ENABLE_R2_R1C_LAB_API=1`, RW_SI_ENVIRONMENT=lab e `/rw_test` localhost:5432**. `verification_ledger.py` prende explicitamente `expected_evidence_id` à policy antes da chamada GitHub e novamente na transação. JSON/contrato estático atualizados. 16 testes HTTP+DB sintéticos novos, 11 testes estáticos preservados; regressão R1B 131 anterior. **158 testes esperados, NÃO DECLARAR PASS antes da CI**. Diferença TEST MOCK vs LIVE marcada `SIMULATED_TRANSPORT`; nenhuma prova LIVE nova até execução CI.

**Limites:** `ASSERTED != CHECKED_PASS != REVIEW_ACCEPTED != DONE`; REST verifica apenas resultados e nunca faz DONE. Sem API em produção, sem provider policy management, sem OIDC, consent/retention, reviewer, efeitos externos, Migração SQL, alterar `main`, JARVIS/PULSE, vendor Mem0 ou PRs históricos. R2-PROVIDER/IDENTITY/PRIVACY para tenants reais não ratificados, 16 cenários negativos permanecem requisitos até execução/mapping, EV-08..16 não executados, M01–M18 PENDING_FULL_E2E.

**Documentação:** [R2_R1C_LAB_IMPLEMENTATION_R0.md](work03b/R2_R1C_LAB_IMPLEMENTATION_R0.md), [R2_R1C_REST_VERIFY_CONTRACT_R0.json](work03b/R2_R1C_REST_VERIFY_CONTRACT_R0.json) e handoff atualizados. Último CI inequívoco anterior: R2 R1B 131 PASS em [43237504677](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43237504677). CI SI-MH-0031 não confirmado por fonte de workflow PR-only.

**Próximo:** verificar CI do SHA novo; se PASS, criar SI-MH-0033 com resultados de execução reais; se FAIL, preservar causa e corrigir. Só depois avaliar piloto com autorização de policy/identity/privacy formal, hardening e testes de tentativas de exploração. Nunca liberar DONE automaticamente.



---

## SI-MH-0033 — Corrigir matriz de rotas R2 R1C vs contrato R0 histórico (CI PENDENTE)

**Data:** 2026-11-12 Africa/Maputo. **Classe:** CORREÇÃO ESTÁTICA / COMPATIBILIDADE DE CONTRATO, NÃO NOVA IMPLEMENTAÇÃO FUNCIONAL. **Base:** `develop@2cec2c26bdbf63f0ae4b33986ad087c8a70c30b9`.

**Motivo:** depois do SI-MH-0032 foi identificada incompatibilidade em dois testes estáticos preexistentes: `test_work03b_contract.py` e `test_r2_r0_contract.py` ainda exigiam que o endpoint de verificação R2 não tivesse decorator FastAPI. O R2 R1C possui decorator somente dentro de um gate de laboratório desativado por padrão. Sem a reparação, a suite teria falsos negativos de inventário, ainda que o runtime não ativasse a rota.

**Alterado:** `docs/work03b/UC_CORE_01_CONTRACT.json` classifica somente a rota de verificação como `IMPLEMENTED_R2_R1C_LAB_FLAGGED_OFF_BY_DEFAULT`, preserva as 18 rotas regulares e as 3 candidatas (duas ainda UNIMPLEMENTED) e M01–M18 pending. `tests/test_work03b_contract.py` e `tests/test_r2_r0_contract.py` agora distinguem decorator existente do registro de rota em runtime, sem falsificar o draft R2 R0. Adenda em `R2_R1C_LAB_IMPLEMENTATION_R0.md` e ambos handoffs.

**Não alterado:** backend SQL/API, permissões, testes HTTP, feature flags, políticas ratificadas em SI-MH-0032, histórico R2 R0, `main`, Jarvis/PULSE/vendor Mem0. CI desta reparação **PENDENTE**; suíte esperada segue 158 mas não observada. Nenhuma alegação de PASS do SI-MH-0032 nem nova prova live.

**Próximo:** verificar CI real do HEAD, mapear testes positivos/negativos e corrigir apenas falhas verificadas; completar gates de provider/identity/privacy e produção antes de qualquer release.


---

## SI-MH-0034 — Auditados CI R2 R1C e contagem de testes; correção de duplicação (CI NOVO PENDENTE)

**Data:** 2026-11-12 Africa/Maputo. **Classificação:** AUDITORIA DE RESULTADOS REAIS + TEST HARNESS CORRECTION. **HEAD antes:** `develop@9de64471980ad3826b31c92160072fc8a457bb17`.

**Resultados observados diretamente nas Actions:** SI-MH-0030 [43244269984](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43244269984) SUCCESS; SI-MH-0031 [43247901257](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43247901257) SUCCESS 142 testes; SI-MH-0032 [43249446536](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43249446536) **FAILURE 174 tests / failures=2** em dois testes antigos de inventário de rotas (nova rota gated tinha decorator); SI-MH-0033 [43249997206](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43249997206) **SUCCESS 174 tests / OK**, sete migrações e smoke GitHub live+ledger, R1C A/B e Mem0/Ollama E2E concluídos com sucesso. Falha histórica preservada, não reinterpretada como PASS.

**Achado de qualidade dos testes:** `test_r2_r1c_api_lab.py` importou a classe `VerificationLedgerLabTests` diretamente; `unittest discover` executou os 16 testes R1B **duas vezes**. Eram 174 execuções reais mas somente **158 casos distintos** esperados (131+11+16). A presente alteração troca import direto da classe por import de módulo, sem mudar a suite R1B original nem a lógica do endpoint; CI desta correção **PENDENTE**. Registro: [R2_R1C_SI_MH_0034_CI_EVIDENCE.md](work03b/R2_R1C_SI_MH_0034_CI_EVIDENCE.md).

**Segurança/limites:** nova API REST apenas em laboratório isolado, opt-in, com provider mock na suite HTTP. Prova real GitHub→PostgreSQL existente permanece do R1B. Sem promoção a DONE/review, sem production OIDC/policy lifecycle/source consent/retention/rate limits/outbox, sem mudança a `main`, JARVIS, PULSE ou Mem0. Os 16 EV originais não foram todos executados; o catálogo API-NEG também não está totalmente fechado.

**Próximo:** observar Actions do commit SI-MH-0034, confirmar contagem 158 e markers. Se aprovado, novo SI-MH-0035 append-only regista final; se falhar, investigar e corrigir sem apagar falhas anteriores.


---

## SI-MH-0035 — R2 R1C 158 testes distintos e E2E confirmados; matriz de lacunas

**Data:** 2026-11-12 Africa/Maputo. **Classificação:** VERIFIED LAB CI EVIDENCE + GATE REVIEW (documentation only). **HEAD verificado antes:** `develop@f4732da8de086c9f869b3833a66f168a35e82a40`.

**Resultado comprovado:** [GitHub Actions 43251091244](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43251091244) concluído com **SUCCESS** para commit `f4732da8de086c9f869b3833a66f168a35e82a40`; `Ran 158 tests in 23.501s` / `OK`, sem duplicação da classe de testes R1B, `HANDOFF_POLICY_PASS`, migrações 0001–0007 PASS, `WORK03B_R2_R1A_GITHUB_LIVE_PASS`, `WORK03B_R2_R1B_LEDGER_LIVE_PASS`, `WORK03B_R1C_BOUND_LEASE_RECOVERY_E2E_PASS`, `WORK02D_FULL_MCP_REAL_MEM0_E2E_PASS`. A falha anterior SI-MH-0032 [43249446536](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43249446536) com dois asserts de inventário e o sucesso SI-MH-0033 [43249997206](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43249997206) com 174 execuções (16 duplicadas) permanecem registados historicamente.

**Limite de evidência:** testes HTTP do novo endpoint R2 R1C são FastAPI+PostgreSQL com GitHub `MockTransport` (`SIMULATED_TRANSPORT`). As provas LIVE da API GitHub vêm dos E2E R2 R1A/R1B, não de uma chamada real ponta a ponta por esse novo endpoint REST. `ASSERTED != CHECKED_PASS != REVIEW_ACCEPTED != DONE`. Não houve alteração da tarefa para DONE nem reviewer independente.

**Relatório:** [R2_R1C_SI_MH_0035_VERIFIED_EVIDENCE.md](work03b/R2_R1C_SI_MH_0035_VERIFIED_EVIDENCE.md) com runs/SHAs/logs, cruzamento API-NEG-01..16 e bloqueios. Os 16 API-NEG permanecem parcialmente cobertos; política de expiração/desativação ainda bloqueada, 503/segredos precisa teste. O original EV fixture de investigação não foi reescrito.

**Mudança neste checkpoint:** documentação e ambos handoffs apenas. Nenhum novo backend, migration, test code, workflow, grant, feature flag, release, `main`, JARVIS, PULSE ou vendor Mem0 foi alterado. CI do **novo commit documental SI-MH-0035** é PENDENTE de observação e não deve ser confundido com o CI 43251091244 do código anterior.

**Próximo:** R2 R1D-R0 laboratório negativo e contratos de provider/identity/privacy por tenant antes de produção; não confundir segurança de laboratório com autorização de release. Ratificação SEC-R1C-01..04 cobre PRINCÍPIOS, não mecanismos operacionais.


---

## SI-MH-0036 — SI-MH-0035 CI SUCCESS e R2 R1D-R0 security gate proposto

**Data:** 2026-11-12 Africa/Maputo. **Classificação:** VERIFIED CI FOLLOW-UP + FUTURE DESIGN PROPOSAL, SEM CÓDIGO R1D. **HEAD base:** `develop@5adb8165eddf54c5145c5aba983882a72dca4b43`.

**Validação da adenda documental anterior:** [GitHub Actions 43252042999](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43252042999) **SUCCESS** para commit `5adb8165eddf54c5145c5aba983882a72dca4b43`. Logs mostram `HANDOFF_POLICY_PASS`, migrações 0001–0007 PASS, **`Ran 158 tests in 23.972s` / `OK`**, `WORK03B_R2_R1A_GITHUB_LIVE_PASS`, `WORK03B_R2_R1B_LEDGER_LIVE_PASS`, `WORK03B_R1C_BOUND_LEASE_RECOVERY_E2E_PASS`, `WORK02D_FULL_MCP_REAL_MEM0_E2E_PASS`. O run é regressão de laboratório com dados sintéticos; não autoriza produção. SI-MH-0034 código também validado em [43251091244](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43251091244), 158/158.

**Proposta de futuro trabalho:** [R2_R1D_SECURITY_GATES_R0.md](work03b/R2_R1D_SECURITY_GATES_R0.md) prioriza policy lifecycle (expiry/disable/supersede), negative API-NEG ainda parciais, GitHub LIVE através do **novo** REST endpoint num laboratório isolado, identidade/autorização/privacidade por tenant e release gates. **Documento não ratificado e não implementado**; nada passa silenciosamente de hipótese para runtime.

**Alterações do checkpoint atual:** somente novo plano R1D e atualização dos dois handoffs. Não alterou backend, frontend, migrations, testes, configs, CI workflow, políticas de runtime, `main`, JARVIS, PULSE ou vendor Mem0. O CI deste novo commit SI-MH-0036 permanece PENDENTE até leitura dos logs.

**Riscos e próximo passo:** branch `develop` ainda sem proteção remota confirmada, política de tenant/consent/OIDC e reviewer/DONE ausentes. Antes de R1D técnico, ratificar scope e autoridade; continuar a manter a rota R2 R1C desligada por padrão e restrita ao `rw_test` local.


---

## SI-MH-0037 — R2 R1D-G02 ampliou 16 testes HTTP negativos e sanitização de DB (CI PENDENTE)

**Data:** 2026-11-12 Africa/Maputo. **Classificação:** LAB IMPLEMENTATION + TEST MATRIX; AINDA NÃO VALIDADO NESTE COMMIT. **Baseline:** `develop@1cc93652669e1ff8d7377bd5f1474229a971980e`; [CI SI-MH-0036 43252805427](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43252805427) SUCCESS na verificação do metadata. Baseline CI 158/158 comprovada em [43252042999](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43252042999).

**Código:** `tests/test_r2_r1c_api_lab.py` +16 testes (17–32) em HTTP/PG descartável cobrindo HUMAN mesmo com grants, missing task:read, bindings cross-task, estado não-IN_REVIEW, mismatches repo/workflow/attempt, pending/redirect/timeout, idempotência stale, campos proibidos, chave inválida, policy-author self-check, DB failures. `http_api.py` ganhou exception handler para `psycopg.OperationalError` → HTTP 503 genérico sem serializar credenciais/DSN (inclui falha de autenticação antes da rota). [Relatório e escopo](work03b/R2_R1D_G02_NEGATIVE_TESTS_R0.md).

**Qualidade/evidência:** `158 + 16 = 174` testes **ESPERADOS**, CI desta implementação PENDENTE. Provedor HTTP é MOCK `SIMULATED_TRANSPORT`; GitHub LIVE existente no R1B não equivale a G03 LIVE-through-REST. Nenhum DONE/review, produção, policy expiry/disable, OIDC, source consent ou tenant lifecycle implementado.

**Próximo:** observar logs CI do SI-MH-0037. Se PASS, registar SHA/run/contagem e seguir G03 com ensaio provider LIVE via novo endpoint, ainda em `rw_test` isolado; G01/G04/G05 continuam sujeitos a definição e ratificação de regras.


---

## SI-MH-0038 — R2 R1D-G03 GitHub LIVE através do endpoint REST de laboratório (CI PENDENTE)

**Data:** 2026-11-12 Africa/Maputo. **Classe:** LAB ENGINEERING IMPLEMENTATION, NOT YET VALIDATED AT NEW SHA. **Baseline:** `develop@a3a29dfba16b2bcfca1c523ac7c1229b46c10735`.

**Antes comprovado:** [Actions SI-MH-0037 43256900860](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43256900860) **SUCCESS**, `Ran 174 tests in 20.220s / OK`, sete migrations, GitHub R1A/R1B live, R1C A/B e Mem0/Ollama regressions PASS. Os 16 testes G02 negativos novos passaram; nenhuma produção.

**Código e workflow:** `http_api.py` lê token GitHub somente do ambiente do SERVIDOR (`RW_SI_GITHUB_PROVIDER_TOKEN`), nunca HTTP; `scripts/work03b_r2_r1d_live_http.py` novo testa TestClient → SERVICE bearer → GitHub API HTTPS real → ledger PostgreSQL append-only, idempotência, revogação e tarefa sem DONE, no `rw_test` sintético. `.github/workflows/ci.yml` injecta `github.token` só no passo G03, entre R1B LIVE e R1C A/B. Relatório [R2_R1D_G03_LIVE_HTTP_R0.md](work03b/R2_R1D_G03_LIVE_HTTP_R0.md).

**Expectativa, não afirmação:** marker `WORK03B_R2_R1D_LAB_HTTP_GITHUB_LIVE_PASS` e 174 testes na CI deste commit; **PENDENTE** até observar job completo. Nunca afirmar G03 LIVE ou libertar endpoint se GitHub estiver indisponível. Feature gate LAB permanece desligada por default; G01/G04/G05 sem ratificação/implementação, sem review/DONE.

**Não alterado:** SQL migrations, main, JARVIS, PULSE, vendor Mem0, produção ou novas dependências. Próximo: verificar CI, registar resultado em SI-MH-0039 e, se necessário, corrigir failure com evidência.


---

## SI-MH-0039 — Confirmado R2 R1D-G03 LIVE via FastAPI REST → GitHub → PostgreSQL

**Data:** 2026-11-12 Africa/Maputo. **Classificação:** VALIDATED LAB / REAL EXTERNAL GITHUB PROVIDER, DOCUMENTATION CHECKPOINT. **HEAD antes:** `develop@4086e9b62fa06c8c28b9af48c47fe56354e73b2d`.

**Fonte primária real:** [Actions 43257931058](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43257931058) **SUCCESS** para `4086e9b62fa06c8c28b9af48c47fe56354e73b2d`. `HANDOFF_POLICY_PASS`, sete migrations 0001..0007, **174 testes** `Ran 174 tests in 23.223s / OK`. `WORK03B_R2_R1A_GITHUB_LIVE_PASS`, `WORK03B_R2_R1B_LEDGER_LIVE_PASS`, **`WORK03B_R2_R1D_LAB_HTTP_GITHUB_LIVE_PASS`**, `WORK03B_R1C_BOUND_LEASE_RECOVERY_E2E_PASS`, `WORK02D_FULL_MCP_REAL_MEM0_E2E_PASS` todos verificados no log.

**Prova G03:** FastAPI `TestClient` HTTP com SERVICE bearer → token GitHub só no lado do servidor → HTTPS GitHub real run historicamente pinned → PostgreSQL append-only `CHECKED_PASS` `LIVE_HTTPS`, idempotência, revogação 403, task `IN_REVIEW`, evidence `REFERENCED`, sem reviewer/DONE. NÃO é deploy de servidor público nem teste browser externo. Os HTTP MockTransport G02 são ainda SIMULATED, não confundir. Ver [R2_R1D_G03_SI_MH_0039_VERIFIED.md](work03b/R2_R1D_G03_SI_MH_0039_VERIFIED.md).

**Gates não fechados:** G01 policy expiry/disable/supersede por tenant e autoridade pendentes de ratificação e implementação; G04 workload OIDC/consent/source ACL/retention, rate-limit, RLS e audit pendentes; G05 branch protection/release/M01–M18 e reviewer/DONE ausentes. SEC-R1C-01..04 apenas princípios aprovados. R2 continua laboratory opt-in OFF por default, sem prod.

**Neste SI-MH-0039:** ficheiro novo de evidência e atualização de [R2_R1D_G03_LIVE_HTTP_R0.md](work03b/R2_R1D_G03_LIVE_HTTP_R0.md), CURRENT e MASTER. **Zero código, migration, teste ou workflow alterado** neste commit documental. CI do SI-MH-0039 próprio PENDENTE; o PASS acima pertence ao SHA `4086e9b62fa06c8c28b9af48c47fe56354e73b2d`. `main`, JARVIS/PULSE, vendor Mem0 inalterados.

**Próxima decisão:** desenho exato de policy lifecycle G01 num tenant interno RIGHTWARE (eventos append-only e revogação em transação), submetendo autoridade/prazos ao operador antes de implementar qualquer schema novo. Nenhum deployment de produção.


---

## SI-MH-0040 — CI SI-MH-0039 SUCCESS; G01 lifecycle policy decision packet (DESIGN ONLY)

**Data:** 2026-11-12 Africa/Maputo. **Baseline:** `develop@b101aa8f64970524aab496e62e3032862fcf4b6c`. **Classificação:** CI VERIFIED + INVESTIGATION / RECOMMENDATION, NOT RATIFICATION.

**CI comprovado:** [Actions 43258863694](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43258863694) **SUCCESS**, `Ran 174 tests in 26.358s / OK`, migrações 0001–0007, handoff policy e GitHub LIVE R1A/R1B/G03, R1C A/B e Mem0/Ollama regressions PASS. R2 R1D G03 LAB HTTP TestClient → GitHub REAL → PostgreSQL append-only com token do SERVIDOR, idempotência e revoked grant, sem review/DONE.

**Proposta G01:** [R2_R1D_G01_POLICY_LIFECYCLE_DECISION_R0.md](work03b/R2_R1D_G01_POLICY_LIFECYCLE_DECISION_R0.md) define PolicyActivation e PolicyLifecycleEvent append-only sem alterar a policy imutável, expire por tempo PostgreSQL, disable/supersede terminal, mesma task row lock entre admin control e verificador para bloquear midflight, separação author/approver/SERVICE, 14 casos G01-01..14 TODOS NOT_EXECUTED. Autoridade/quorum, prazo/retention/tenant/legacy e consent requerem ratificação explícita. Nada é oficialmente aprovado só por escrever estas recomendações.

**Mudanças neste checkpoint:** apenas documento de decisão G01 e atualização de `docs/HANDOFF.md` e `docs/HANDOFF_MASTER.md`; sem código/SQL/test/workflow/new privileges/main/Jarvis/PULSE/vendor Mem0. CI próprio desta adenda documental ainda PENDENTE.

**Próxima ação:** ratificar ou rever o modelo G01 antes de implementação. G02 174 testes e G03 live REST validados apenas em laboratório; G04 identity/privacy e G05 release continuam bloqueados.


---

## SI-MH-0041 — Guards for PostgreSQL lab connection overrides (CI PENDING)

**2026-11-13 Africa/Maputo. BASE `develop@099b5e9d405bb16660a2b565bf221db33e689638`. STATE:** LAB SECURITY FIX, NOT G01 APPROVAL.

**CI previous verified:** [43259970366](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43259970366) SUCCESS 174/174, seven migrations and GitHub LIVE R2 R1D REST plus Mem0/Ollama regressions PASS.

**Issue:** URI hostname/port/path preflight could be bypassed by libpq `?hostaddr=`, `PGHOSTADDR` or `PGSERVICE` connection override. Synthetic CI scripts run `TRUNCATE`, so avoid remote DB connections even when URI looks like localhost. Added `lab_boundary.py` fail-closed shared guard on API experimental flag and four destructive CI scripts, 16 pure unit tests for URI/env hostile cases. [Detailed review](work03b/R2_R1D_LAB_DB_BOUNDARY_SI_MH_0041.md).

**CI of this commit PENDING:** 190 expected distinct tests (174+16); seven migrations, R1A/R1B/G03 GitHub LIVE, R1C A/B and Mem0/Ollama remain mandatory. G01 policy management still not ratified; zero changes to DB migrations, DONE/reviewer, main/JARVIS/PULSE/vendor Mem0 or production. Next: observe CI and append SI-MH-0042 with actual evidence.


---

## SI-MH-0042 — CI do hardening DB SI-MH-0041 confirmado: 190/190 PASS

**2026-11-13 Africa/Maputo. HEAD de origem:** `develop@d2c06290ec5593324b8c1b84ad96ef3bd335a05e`. **Classificação:** VERIFIED LAB CI EVIDENCE, DOCUMENTATION ONLY.

**Fonte GitHub Actions:** [run 43401900930](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43401900930), job 131806539362 completed SUCCESS. Logs `HANDOFF_POLICY_PASS audited_commits=1 both_files_updated=true`, migrations 0001–0007 PASS, **`Ran 190 tests in 24.218s / OK`**, GitHub R1A/R1B/G03 LIVE markers, R1C bound lease recovery, e WORK02D MCP/REST/PostgreSQL/Mem0/Ollama E2E PASS.

**Evidência detalhada:** [R2_R1D_SI_MH_0042_CI_EVIDENCE.md](work03b/R2_R1D_SI_MH_0042_CI_EVIDENCE.md). A correção de `lab_boundary.py` está VALIDADA dentro dos testes de laboratório; nunca é garantia de isolamento contra administradores maliciosos ou rede comprometida, e não ratifica expiração/consent/tenant policy. O R2 REST continua desativado por default, sem DONE/review.

**Neste checkpoint:** somente documentos/evidência + ambos handoffs. CI deste próprio commit **PENDENTE**, distinto do code SHA validado. Não alterar `main`, JARVIS, PULSE, pinned Mem0. **Próximo:** revisão/ratificação do contrato G01 sobre autoridade, prazos, revogação, tenant e retenção; somente após aprovação migration e 14 testes G01, G04/G05 continuam pendentes.


---

## SI-MH-0043 — CI do checkpoint SI-MH-0042: 190/190 PASS confirmados

**2026-11-13 Africa/Maputo. HEAD base:** `develop@bea6dd3ed4cc27ed841e3fc3d3c8fd6a469c5d27`. **Classificação:** CI VERIFIED LAB / DOCUMENTATION.

[Actions 43402401931](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43402401931) terminou **SUCCESS** no job 131808231744: `HANDOFF_POLICY_PASS`, migrações 0001–0007, `Ran 190 tests in 22.980s / OK`; marcadores LIVE GitHub REST G03 e ledger R1B, R1C A/B e WORK02D MCP/REST/PostgreSQL/Mem0/Ollama todos PASS. A implementação SI-MH-0041 já tinha passado em [43401900930](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43401900930), 190/190.

**Documento:** [R2_R1D_SI_MH_0043_CI_EVIDENCE.md](work03b/R2_R1D_SI_MH_0043_CI_EVIDENCE.md). **Nenhum código nem schema neste commit**, só log comprovado + CURRENT/MASTER; próprio CI do commit documental é separadamente pendente. `lab_boundary` protege laboratório contra opções libpq hostaddr e ambiente, não é firewall nem aprova produção. G01 policy lifecycle, autoridade de tenant, validade, revogação e retenção **NÃO RATIFICADOS**; 14 testes G01 NOT_EXECUTED. G04/G05 e reviewer/DONE bloqueados, main/JARVIS/PULSE/vendor Mem0 preservados.

**Próxima decisão:** ratificar G01 com papéis, âmbito, expiração e consentimento para habilitar migration + testes. Até lá, não criar schema/rotas de administração de policy nem promover a produção.


---

## SI-MH-0044 — 7 PostgreSQL test modules now fail closed before TRUNCATE (CI PENDING)

**2026-11-13 Africa/Maputo. BASE:** `develop@bbd731d6e30640df5f35da95bf9db979456287db`. **STATE:** LAB TEST HARNESS SECURITY FIX, NOT PRODUCTION.

**Baseline:** GitHub run [43402943623](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43402943623) SUCCESS by Actions metadata, preceding 190-test log [43402401931](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43402401931) SUCCESS.

**Finding:** `_SAFE` based on `urlsplit` path/host alone left seven test modules with destructive `TRUNCATE` vulnerable to libpq `hostaddr` URI/environment redirection, even though prior SI-MH-0041 protected CI scripts. **Fix:** shared fail-closed `is_disposable_postgres` for unittest collection + `require_disposable_postgres` at start of `setUp` before any DB connect for all seven modules, including R1B fixture inherited by R1C HTTP. Added four pure unit/static guard tests. [Detailed findings](work03b/R2_R1D_LAB_TEST_FIXTURES_SI_MH_0044.md).

**CI new SHA PENDING:** 190+4=194 tests expected, all migrations & LIVE GitHub G03 / R1C A/B / Mem0 E2E mandatory. No G01 lifecycle implementation/ratification, no G04/G05 or review/DONE, no production/main/JARVIS/PULSE/vendor Mem0 changes.

**Next:** inspect GitHub Actions, record success/failure with real logs in SI-MH-0045. G01 policy authority, expiry, tenant and consent still require operator decision.


---

## SI-MH-0045 — Confirmado 194/194 CI depois do reforço das fixtures PostgreSQL

**2026-11-13 Africa/Maputo. BASE:** `develop@bc50bf4652301ad0770c5463c3efcdc629cae433`. **CLASSIFICAÇÃO:** VERIFIED CI EVIDENCE; DOCUMENTATION ONLY.

**Prova de GitHub Actions:** [43478925313](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43478925313) job 132070019680 completed **SUCCESS**; `HANDOFF_POLICY_PASS audited_commits=1 both_files_updated=true`; migrações 0001–0007 PASS; **`Ran 194 tests in 28.840s`, `OK`**. Marcadores R1A/R1B/G03 GitHub LIVE REST, R1C agents A/B e WORK02D MCP/REST/PostgreSQL/Mem0/Ollama todos PASS.

**Âmbito:** 7 módulos `tests/test_*.py` que executam `TRUNCATE` agora invocam guarda URI PostgreSQL central antes de qualquer conexão em `setUp`; quatro testes de segurança adicionais PASS. Relatório [R2_R1D_SI_MH_0045_VERIFIED.md](work03b/R2_R1D_SI_MH_0045_VERIFIED.md). Isto não certifica isolamento de rede ou produção.

**Neste checkpoint:** documentação e ambos handoffs, nenhum backend/migration/CI workflow alterado. Próprio CI deste commit documental PENDENTE, distinto do comprovado 194/194 do SI-MH-0044. **G01 permanece NÃO RATIFICADO** com 14 oráculos NOT_EXECUTED; política de tenant, aprovadores, prazos, consent/retention e G04/G05 bloqueados. Não mudar `main`, JARVIS/PULSE ou vendor Mem0, não promover reviewer/DONE.

**Next:** submeter contrato G01 para aprovação explícita antes de qualquer migração ou policy-admin API.

---

## SI-MH-0046 — SI-RD-03A Kaggle v0.6 FTS pós-hoc auditado (INVESTIGAÇÃO, NÃO DECISÃO)

**Data:** 2026-11-13 Africa/Maputo. **Base:** `develop@4e6715be0ff811fe6daae6024855a4826d0b36b1`, [CI 43479566985](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43479566985) `completed/success`. **Âmbito:** documentação de pesquisa e handoffs; nenhum código/runtime.

**Evidência recebida:** ZIP sintético Kaggle SHA-256 `ac24694e9a0baa36d88646c741f203e1d890e7ed321c6105bc9bebef2566e1b9`, 6 entradas íntegros, JSON 144 linhas/dados com hash `d974631c755d54b31c3ef7e8dedb3f90abbca5a55965d7ae9f91b330389e0ea6`, fixture hash `c5d3c01e3b3d6dd422a6dc7a09eed84dcf09cfeed7fd5893d2c59e292a202ac4`. Recalculo independente de numeradores. O ZIP não foi enviado ao repo público, apenas os resultados sanitizados: [relatório](research/SI_RD_03A_A0_V06_KAGGLE_DIAGNOSTIC_2026-11-13.md) e [scorecard](research/fixtures/SI_RD_03A_A0_V06_AUDITED_SCORECARD.json).

**Medições:** PostgreSQL 18.3/PGlite 0.5.8 **reportado pelo run Kaggle**; 11 docs, 18 queries, 144 chamadas. Strict AND: 0/15 hit@1/hit@2 (simple e portuguese). OR exploratório **POST-HOC**: simple 7/15 hit@1 e 13/15 hit@2; portuguese 9/15 hit@1 e 13/15 hit@2. Três perguntas de desconhecido excluídas das métricas; Mem0/Hindsight/PostgreSQL Server NÃO executados; nenhuma aprovação de fornecedor.

**Risco metodológico P0:** `WHERE case_id=q.base_case_id` revela ao motor, via fixture, o caso do ground truth e restringe a pesquisa a 1–3 documentos. 13/15 top2 NÃO mede retrieval real cross-case. Outros limites: claims de agente em MEM-04 precedem PostgreSQL, datas não resolvidas semanticamente, duas queries inglesas sem candidatos, OR criado depois de ver baseline. No novo protocolo remover filtro de caso derivado de oráculo e congelar métricas antes da execução.

**Sem alterações:** main, JARVIS/PULSE, código R1/R2, migrations, dependências, workflows, decisões SEC/G01. O presente commit actualiza **apenas** dossier, scorecard e ambos handoffs. Seu CI fica **PENDENTE** até verificação separada. **Próximo gate A0-G01..G05:** teste global não-leaky e depois PostgreSQL Server/Mem0/Hindsight reais, nunca auto-DONE.

---

---

## SI-MH-0047 — SI-RD-03A A0 v0.7 — global-corpus, oráculos isolados e Kaggle self-contained (EXPERIMENTO)

**Data:** 2026-11-13 Africa/Maputo; **base:** `develop@3906bf49f1d67acdacaf55d14af28b660f614ba1` com CI anterior [43482600418](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43482600418) `success`. **Classificação:** PREPARADO, TESTES LOCAIS DE CONTRATO VALIDOS; **PGLITE V07 NÃO EXECUTADO**.

**Motivo:** corrigir oracle leakage da v0.6: `WHERE case_id=q.base_case_id` definia previamente a família correcta de fontes. [Protocolo](research/SI_RD_03A_A0_V07_PROTOCOL_2026-11-13.md), [notebook autónomo completo](research/notebooks/RIGHTWARE_A0_GLOBAL_KAGGLE_V07.ipynb), [manifesto de integridade](research/fixtures/SI_RD_03A_A0_V07_PREEXECUTION_MANIFEST.json) versionados. Notebook SHA256 `034a13379a6153284d33fd9c3f8cab50846e3bb46708630b11cb50fd992af6ca`; portable ZIP embutido SHA256 `170d44e36e513239d68e6fc8e2959b9eeddd18d61bd21fa685775f0117599dab`.

**Fixture:** 49 fontes (29 autorizadas/20 de outro projecto ou organização), 40 queries, 31 com source-oracle, 9 sem. 8 combinações FTS: simple/portuguese, AND/OR de continuidade pós-hoc, top1/top2; 320 SELECT ranking + 160 contagens planeados. Executor tem `scope_id` constante derivado de identidade de laboratório, não da query e nunca acesso ao ficheiro de oráculos. Controlo de ACL durante scoring recusa fonte alheia.

**Evidência REAL desta preparação:** 15/15 testes unitários locais PASS (incluindo fake scoring como teste de contrato, não benchmark), validação JS syntax e bootstrap do notebook, hashes confirmados. **NÃO há resultados PGlite v0.7, PostgreSQL Server, Mem0, Hindsight, abstenção, autoridade, temporalidade nem nova decisão de fornecedor.** CI do presente commit pendente. Limites: sample pequeno, 6 queries históricas ambíguas, novo corpus sintético não cego, OR aprendido com v0.6.

**Isolamento:** nenhum backend, migration, workflows, production deploy, `main`, JARVIS/PULSE nem dependência nova do produto. A engenharia R2 continua independente. **Próximo:** Kaggle Run All + ZIP de evidências v0.7 → auditoria independente/novo checkpoint, nunca auto-DONE.

---

---

## SI-MH-0048 — CI do protocolo A0 v0.7 validado; PGlite ainda não executado

**Data:** 2026-11-14 Africa/Maputo. **Classificação:** CI VALIDADO (contratos/regressões), **NÃO EXECUÇÃO DO BENCHMARK A0 v0.7**.  
**Commit verificado:** `develop@f4841283bdee4ec849fc8bc1f9ccc1cf67254a52`.  
**Evidência:** [GitHub Actions 43486158396](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43486158396) `completed/success`, exact SHA igual ao commit. Job `real-mcp-mem0` concluiu SUCCESS; passos de política dos handoffs, migrações, testes deterministic/PostgreSQL e regressões MCP/REST/Mem0/Ollama aparecem SUCCESS. **O workflow não executa as 320 queries do Kaggle A0 v0.7**; não confundir suite de engenharia com benchmark exploratório.

**Artefactos v0.7 verificados:** notebook autónomo `docs/research/notebooks/RIGHTWARE_A0_GLOBAL_KAGGLE_V07.ipynb`, protocolo pré-execução, manifesto e ambos handoffs existentes. Estado continua `PREPARED_PGLITE_V07_NOT_RUN`. No ensaio anterior v0.6, 13/15 OR Top2 era pós-hoc e filtrado pelo `case_id` de verdade; o v0.7 remove esse leakage.

**Este checkpoint:** altera **somente** `docs/HANDOFF.md` e acrescenta esta adenda a `docs/HANDOFF_MASTER.md`; nenhum código, schema, API, CI, fixture, JARVIS/PULSE ou `main` alterado. CI do novo commit documental será observado separadamente e não significa que um ensaio A0 foi executado.

**Próximo passo:** importar e executar o notebook v0.7 no Kaggle com CPU/Internet, exportar `RIGHTWARE_SI_RD_03A_A0_V07_EVIDENCE.zip`; verificar 49 docs, 40 queries, 320 SELECTs e 160 candidate counts sem oracle leakage. Depois rever as métricas e só então decidir os próximos casos PostgreSQL Server/Mem0/Hindsight.

---


---

## SI-MH-0049 — G01 LAB foundation: immutable event journal + two-human policy approval (CI PENDING)

**2026-11-14 Africa/Maputo. Base:** `develop@dc2daaff69df6357454473d2e7fc7ecdce9903e7`, [Actions 43601430844](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43601430844) SUCCESS. **Class:** INTERNAL TECHNICAL PILOT ONLY, NOT PRODUCTION RATIFICATION.

**Code:** migration 0008 append-only `si_policy_lifecycle_events`; internal `policy_lifecycle.py` with bearer-authenticated HUMAN proposer/independent HUMAN approver and 7-day DB-clock expiry, disable/supersede terminal, project grants + shared task row lock, opt-in LAB only. Eight new real PostgreSQL tests, 202 expected total; workflow includes migration 0008. **CI NOT YET CHECKED**. [Implementation scope](work03b/R2_R1D_G01_SI_MH_0049_FOUNDATION.md).

**Remaining:** connect policy event validity to EvidenceLedger before GitHub + locked post-GitHub commit and old idempotent replays; test G03 LIVE REST and midflight; real backup/restore, production tenant/OIDC/privacy/consent, reviewer/DONE still OPEN. No code to authorize policy lifecycle via HTTP/MCP and no implicit customer approval. Parallel SI-RD research untouched.

**Next:** CI validation and second G01 checkpoint for verification enforcement.


---

## SI-MH-0050 — Targeted fix after SI-MH-0049 CI FAIL (NEW CI PENDING)

**2026-11-14 Africa/Maputo. BASE:** `develop@4b1d9eff569b0d108dd8e1c6fd3a7589619f1b20`. [CI failure 43602331541](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43602331541): migrations 0001..0008 PASS, 202 tests executed, **1 FAIL + 1 ERROR**. The ledger code and real GitHub smoke were not reached after test failure. Error: `dict_row` `fetchone()[0]` KeyError in G01 event count after disable, not a lifecycle DB failure. Failure: migration layout static allowlist listed 0001..0007 but new 0008 is legitimate. Fixed both narrowly in `tests/test_r2_r1d_g01_policy_lab.py` and `tests/test_repository_layout.py`. [Report](work03b/R2_R1D_G01_SI_MH_0050_FAILURE_FIX.md).

**Next CI expected:** 202 tests + 8 migrations + existing R1A/R1B/G03 GitHub LIVE and Mem0/Ollama. **PENDING**. No changes runtime G01, no production/main/JARVIS/PULSE/vendor Mem0; G01 enforcement in verifier and missing midflight/replay gates still open.


---

## SI-MH-0051 — G01 enforcement integrated into R2 verifier and real GitHub REST lab smoke (CI PENDING)

**2026-11-14 Africa/Maputo. BASE:** `develop@ac0512a731207b9d2b521b33e0041108f45c1127`. Prior [Actions 43602557496](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43602557496) SUCCESS, 202/202 tests and 8 SQL migrations, G03 LIVE + Mem0/Ollama. Earlier [43602331541](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43602331541) FAILED with two test setup issues then corrected.

**New G01 LAB code:** opt-in policy state enforced before real provider GET and rechecked under task lock after GET in `verification_ledger.py`, including old idempotency replay; disables/expiry/supersede deny 409 and cannot write a new attempt after revoke. `http_api` rejects G01 flag without R2 lab route. Six new PG negative/positive tests, now 208 expected. CI dedicated G03 step enables G01 and uses HUMAN author + independent HUMAN approver bearers, then SERVICE real GitHub HTTPS REST verification; disable → replay 409, grant revocation → 403, unique `WORK03B_R2_R1D_G01_LAB_POLICY_LIVE_PASS` expected. [Detailed work](work03b/R2_R1D_G01_SI_MH_0051_ENFORCEMENT.md).

**CI NEW SHA PENDING**. Never label these HTTP MockTransport tests LIVE, and never infer DONE/review, backup/restore G01-12, source ACL/consent, tenant/OIDC or G04/G05 production. No migrations or vendor/main/JARVIS/PULSE modifications this commit. Next observe real CI and repair if needed.


---

## SI-MH-0052 — R2 R1D G01 LIVE via REST + 208/208 testes CI confirmados

**2026-11-14 Africa/Maputo. HEAD baseline:** `develop@ff39c4f5e8b964b01bbe410b2004bd95c38027ea`. **CLASSIFICATION: LAB VALIDATED, DOCUMENTATION ONLY.** [GitHub Actions 43603129072](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43603129072) SUCCESS: `Ran 208 tests in 30.451s / OK`, migrations 0001..0008 PASS, handoff policy PASS; markers `WORK03B_R2_R1D_G01_LAB_POLICY_LIVE_PASS`, `WORK03B_R2_R1D_LAB_HTTP_GITHUB_LIVE_PASS`, R1A/R1B LIVE, R1C bound agents and real MCP/REST/PostgreSQL/Mem0/Ollama E2Es all PASS.

**Evidence report:** [R2_R1D_G01_SI_MH_0052_VERIFIED.md](work03b/R2_R1D_G01_SI_MH_0052_VERIFIED.md). Distinct HUMAN bearer proposer/approver, 7-day DB-clock policy, SERVICE verification, append-only DISABLED and prior-key replay HTTP409 confirmed with actual provider HTTPS. No review/DONE; MockTransport negative tests remain SIMULATED. Original FAIL run 43602331541 retained, fixed in 43602557496.

**Residual G01:** independent multi-process race load, expiry mid-GET, cross-tenant admin, policy-idempotency payload conflict, actual PostgreSQL backup/restore and tenant consent/access/retention remain OPEN; G04/G05, workload identity, branch protection and product release not implemented. No main/JARVIS/PULSE/vendor Mem0 changes; R2 G01 requires explicit LAB opt-in flags. CI of this documentary SI-MH-0052 separately pending.

**Next:** G01 hardening/security negative tests and recovery proof; never mark DONE or production from this pilot.

---

## SI-MH-0053 — SI-RD-03A A0 v0.7: auditoria independente de resultados Kaggle (EXPERIMENTO)

**Data:** 2026-11-14 Africa/Maputo. **Classificação:** EVIDÊNCIA EXPERIMENTAL VALIDADA EM ARTEFACTO, **NÃO DECISÃO DE FORNECEDOR/PRODUÇÃO**. Base de leitura `develop@9ce3286a121ff6b0c9287dd39d314570278d064c`, run anterior [43603562803](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43603562803) `success`.

**Artefacto recebido:** `RIGHTWARE_SI_RD_03A_A0_V07_EVIDENCE.zip`, SHA256 `064c4ce8ec24c257ee9b34adb973fa832df725fcaffd5a8bb095b870c0eab4f9`, ZIP CRC PASS, **14 hashes e tamanhos do manifesto conferidos**. Recontagem independente em Python das 320 linhas de retrieval e os 8 scores, com 160 candidate counts reportados; campos `source_ids`, `top_k`, `candidate_count` e separação dos âmbitos validados. **Não reexecutado PGlite localmente**; versão Kaggle reportada 0.5.8 / PostgreSQL 18.3 WASM.

**Resultados em 31 perguntas com fonte:** simple AND 0/31 top1/top2; portuguese AND 4/31 top1 e 5/31 top2; simple OR pós-hoc 11/31 top1 e 14/31 top2; portuguese OR pós-hoc **14/31 top1 e 19/31 top2**. PT 14/18 vs EN 5/13 na melhor configuração; histórico 9/15 e desafio 10/16. 49 documentos (29 autorizados/20 não autorizados) e 40 perguntas. **Nenhuma fonte fora de scope foi devolvida** neste laboratório, mas o filtro usa scope fixo e não constitui autenticação de produção. Todas as 4 sondagens ACL e 5 perguntas desconhecidas tiveram candidatos internos sob OR, sem validação de abstention; MEM-04 agiu com claim não verificada primeiro no Top 1. Seis perguntas históricas têm ambiguidade real. **Nenhum verificador, revisão ou DONE inferido.**

**Documentos:** [auditoria completa](research/SI_RD_03A_A0_V07_KAGGLE_EVIDENCE_AUDIT_2026-11-14.md), [scorecard de auditoria](research/fixtures/SI_RD_03A_A0_V07_INDEPENDENT_AUDIT.json); ZIP bruto permanece fora do repo. Limites: corpus pequeno, não-ciego, OR pós-hoc; Mem0/Hindsight/PostgreSQL Server NOT_RUN. **Próximo:** fixar benchmark global cego e comparar exact-ID, FTS PT/EN e motores reais. Não alterar `main`, JARVIS/PULSE, migrações, API/WorkCore/R2, políticas G01 e nenhum runtime. Commit é apenas documental; observar o seu CI próprio.

---


---

## SI-MH-0054 — G01-HARDEN: independent-process revoke, provider expiry, admin idempotency payload (CI PENDING)

**2026-11-14 Africa/Maputo. BASE:** `develop@690100e46d10a4b9c6d80b609c4cbac860dba795`, prior [CI 43605297383](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43605297383) SUCCESS 208/208 + G01 LIVE and Mem0/Ollama. **Classification:** INTERNAL LAB SECURITY IMPLEMENTATION; NOT PRODUCT / PRODUCTION AUTHORIZATION.

`policy_lifecycle.py` administration idempotency now checks reason_code, successor policy ID, and expected predecessor generation; old PROPOSED/ACTIVATED retries after a terminal event fail closed, exact terminal retries remain safe. Added eight synthetic PostgreSQL regression tests: reason/successor/generation replay mismatches; terminal proposal replay; cross-org HUMAN denial; expiry during slow provider fetch; **two spawned separate verifier/disabler processes**, with disable committing while verifier is paused outside the DB transaction and post-provider commit rejecting; exact disable replay. No migration/API/CI workflow change.

[Implementation and limits](work03b/R2_R1D_G01_SI_MH_0054_HARDEN.md). **216 tests expected, new CI PENDING.** Tests with MockTransport are SIMULATED_TRANSPORT; actual LIVE GitHub marker must remain from separate smoke. G01-12 real backup/restore and other production/tenant/OIDC/consent/retention gates OPEN. No review/DONE, no main/JARVIS/PULSE/vendor Mem0 edits. Preserve research SI-MH-0053.

**Next:** confirm new CI outcome and report under SI-MH-0055; do not claim PASS from expected count.


---

## SI-MH-0055 — G01-HARDEN CI 216/216 confirmed; native PostgreSQL logical restore gate added (CI PENDING)

**2026-11-14 Africa/Maputo. BASE:** `develop@fc768ac8f99d4f4fc3a572c7eac26ae3c7e7493e`. **Class:** VERIFIED LAB G01 SECURITY + NEW LAB RECOVERY ENGINEERING, NOT PRODUCTION.

**CI previous code:** [Actions 43606091450](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43606091450) **SUCCESS** `Ran 216 tests in 32.455s / OK`, migrations 0001..0008, R1A/R1B/G03 LIVE HTTPS, `WORK03B_R2_R1D_G01_LAB_POLICY_LIVE_PASS`, R1C bound agents and WORK02D MCP/Mem0/Ollama end-to-end PASS. Eight G01 adversarial tests including two separate spawned processes and during-fetch expiry passed on synthetic lab.

**New G01-12:** `scripts/work03b_r2_r1d_g01_restore_lab.py` + CI step use actual PostgreSQL 16 native custom-format `pg_dump` and `pg_restore` between **separate ephemeral synthetic databases**, compare immutable lifecycle events/attempts/policy/task/evidence and prove terminal DISABLED still denies ACTIVE, restored trigger still immutable; clear archive and random DB. `WORK03B_R2_R1D_G01_NATIVE_RESTORE_PASS` is **EXPECTED ONLY, NOT VERIFIED** until new Actions run. [Detailed evidence and limits](work03b/R2_R1D_G01_SI_MH_0055_LOGICAL_RESTORE.md).

**Scope limitations:** not physical PITR/DR SLA, production identity/consent/retention/OIDC, private source data or G04/G05 readiness; no task review/DONE, main/JARVIS/PULSE/vendor Mem0 change. New CI PENDING; if failed, preserve and repair in following checkpoint.


---

## SI-MH-0056 — G01-HARDEN + native PostgreSQL logical backup/restore CI verified 216/216

**2026-11-14 Africa/Maputo. BASE:** `develop@ecb3a45e4a0be6b55eba561a3519c19fd76ebfa2`. **STATE:** VERIFIED INTERNAL LAB / DOCUMENTATION ONLY; NO PRODUCTION AUTHORIZATION.

**Actual evidence:** [Actions 43606718445](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43606718445), job 132482831414, **SUCCESS**. `Ran 216 tests in 36.279s / OK`; migrations 0001..0008 PASS; `HANDOFF_POLICY_PASS`; real GitHub G03 G01 ACTIVE→CHECKED_PASS→DISABLED and replay 409 PASS; `WORK03B_R2_R1D_G01_NATIVE_RESTORE_PASS` proves native pg_dump -Fc + pg_restore to a fresh ephemeral PostgreSQL database with exact policy/lifecycle/attempt/task/evidence match, revocation still terminal, immutable event trigger enforced, archive+target cleanup. R1C agent recovery, real MCP/REST/PostgreSQL/Mem0/Ollama also PASS. Prior [SI-MH-0054 CI 43606091450](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43606091450) 216/216 PASS separately.

**Gate status:** G01-12 LAB LOGICAL RESTORE **VERIFIED**, but physical PITR, offsite retention, RPO/RTO and production disaster recovery are OPEN. Independent-process race and during-provider expiration proven under deterministic synthetic testing; not general safety under arbitrary traffic. [Complete evidence and 14-gate matrix](work03b/R2_R1D_G01_SI_MH_0056_VERIFIED.md).

**Not authorized:** tenant/client/private source access, production G04/G05 identity/OIDC/consent/retention/deletion, reviewer/DONE, main/JARVIS/PULSE/vendor Mem0. `develop` branch protection remains absent (observed GitHub metadata protected=false). SI-MH-0056 changes documents+both handoffs only, its own CI PENDING.

**Next:** G04 identity/privacy threat model and explicit operator approval before tenant/product staging.


---

## SI-MH-0057 — G04-00 identity/tenancy/privacy audit and threat model R0 (DESIGN DRAFT; NO CODE)

**2026-11-14 Africa/Maputo. Baseline:** `develop@072f7f4a5922eab105dc2d063a376c9a8a7c974c`. [CI 43607079915](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43607079915) **SUCCESS 216/216**, 8 migrations, G01 GitHub LIVE, G01 native PostgreSQL logical restore, Mem0/Ollama integration. `develop` `protected=false` confirmed. **Classification:** RESEARCH/ARCHITECTURAL PROPOSAL, NOT OPERATOR-RATIFIED G04 IMPLEMENTATION.

**Audit facts:** current `api_auth.py` hashed opaque bearer with expiry/revoke, no OIDC issuer; project permissions via `si_project_grants`, no complete tenant memberships/resource ACL/RLS; `MemoryScope` Mem0 user_id is project namespace, not independent tenant auth; local Mem0 service has trusted shared key and caller `user_id`; private sources, consent, deletion/retention, workload identity and staging need separate approval. Existing G01 is LAB-only and OFF by default.

**Artifacts:** [G04 architecture](work03b/G04_00_IDENTITY_TENANCY_PRIVACY_ARCHITECTURE_R0.md), [G04 threats/T01–T18](work03b/G04_01_THREAT_MODEL_AND_TRUST_BOUNDARIES_R0.md), [D01–D12 decisions & role/action matrix](work03b/G04_02_DECISION_AND_ACCEPTANCE_MATRIX_R0.md), [28 machine-readable NOT_IMPLEMENTED test oracles](work03b/fixtures/G04_ACCEPTANCE_ORACLES_R0.jsonl). Technical recommendations cite OWASP API Security 2023, IETF RFC9700 2025 and NIST 800-63-4 2025.

**Not performed:** no migrations, API/token/ACL changes, RLS, private connector, outbound private fetch, Mem0 authority, deletion, release, G04 test execution or tenant provisioning. No main/JARVIS/PULSE/vendor Mem0 changes; production/customer access G04/G05 still BLOCKED. This commit updates both HANDOFF files and proposes design artifacts only. Its own CI is PENDING and must be observed separately.

**Next:** explicitly resolve D01–D05/D12 for internal synthetic pilot and approve separate narrow G04 implementation, then G04 negative-first tests before implementation gates; review legal basis/privacy residency/retention under D09–D10 independently.

---

## SI-MH-0058 — G04-00 design checkpoint CI SUCCESS 216/216; operator decisions remain OPEN

**2026-11-14 Africa/Maputo. BASE:** `develop@aaee51f592d0746b5c25fde122909d1f4175f41c`. **CLASS:** VERIFIED DOCUMENTATION G04 DRAFT, NO PRODUCTION/STAGING CODE.

**CI evidence:** [Actions 43608329040](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43608329040), job 132487669927, completed **SUCCESS**; `Ran 216 tests in 29.006s / OK`, migrations 0001..0008 PASS; G01 true GitHub REST LIVE and native PostgreSQL logical restore, R1C lease recovery and MCP/Mem0/Ollama E2E PASS; both handoffs updated in code CI.

**Scope:** SI-MH-0057 delivered G04 identity/tenancy/privacy architecture R0, threat register T01–T18, decision packet D01–D12, 28 negative future oracles. **None of the G04 oracles was executed** or counts toward 216. [Evidence detail](work03b/G04_SI_MH_0058_DESIGN_CI_VERIFIED.md). No implementation, migrations, API exposure, OIDC, private connector, RLS, data deletion or customer onboarding, and no main/JARVIS/PULSE/vendor Mem0 change. The current commit itself is only documentation+handoff and its CI is pending.

**Decision gate:** D01–D05/D12 require explicit scope/architecture approval before synthetic G04 engineering; D06–D11 and legal/privacy classification unresolved. G04/G05 production release BLOCKED.

---

## SI-MH-0059 — G04 design documentation CI confirmed 216/216, G04 code STILL NOT IMPLEMENTED

**2026-11-14 Africa/Maputo. BASE:** `develop@8df0d374dd7fcb83b2109ac7380c138935a02b23`. [Actions 43608719030](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43608719030) **SUCCESS**: `Ran 216 tests in 32.437s / OK`, eight migrations, G01 real GitHub LIVE + native PG restore, R1C, Mem0/Ollama E2Es PASS; handoff gate PASS. **G04: 18 DRAFT threats, 12 OPEN operator decisions, 28 NOT_IMPLEMENTED oracles, zero new runtime code or test execution.** [Evidence report](work03b/G04_SI_MH_0059_CI_VERIFIED.md).

**Scope:** documentation + CURRENT/MASTER only. Own CI pending. D01–D05 and D12 require explicit approval for synthetic internal G04 proof; privacy/jurisdiction D09–D10 separate. No main/JARVIS/PULSE/vendor Mem0, production/tenants/private source/DONE modifications. G04/G05 release blocked.

---

## SI-MH-0060 — SI-RD-03A A0-GLOBAL-02 v0.8 sealed challenge pré-registado (CONTRATO; SEM VENDOR RUN)

**2026-11-14 Africa/Maputo. Classe:** EXPERIMENT / BENCHMARK CONTRACT, **NOT PRODUCT DECISION**. Baseline remoto `develop@60f8e51a0df4d5be0b25246eb30f7d741207711a`; CI anterior [run 43609135330](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43609135330) status `completed/success`.

**Novo:** [protocolo congelado](research/SI_RD_03A_A0_GLOBAL_02_PREREG_2026-11-14.md), [pacote binário público v0.8](research/bundles/RIGHTWARE_SI_RD03A_A0_GLOBAL02_PUBLIC_v08.zip), [registo JSON](research/fixtures/SI_RD_03A_A0_G02_PUBLIC_REGISTER.json). ZIP SHA256 `c946ef45f97d932796e6ddc80c453da797f2523b0c06b19ae7dfecb38dcc1707`, Git blob SHA `16ece24ee29d4c336a28f742f0139bb0cfc451eb`; corpus SHA256 `79d864eec2fd046f3102ca29dd94f61758f9d6d7db04048fd62b36579997d3e0`, questions SHA256 `d6b6cd11c091968ecf35ce34ec0d5eb7bc152d1d9b3f880d13f9f9f8983e4402`, compromisso oracle SHA256 `585494484292f8c92eea9961174f63fae9cb8295beacaadc48842d8a4e772694`. Chave de avaliação **fora do GitHub**, pacote privado SHA256 `f3903e8892e17d5a2f0d806b7e8db6a4c0e9c728d000b2c1d2241d6211f5270c`.

**Escopo:** 82 docs sintéticos (70 elegíveis, 12 fora de escopo), 56 perguntas (12 exact-ID, 18 multilingual, 8 authority conflict, 6 temporal, 6 unknown, 6 foreign), **44** fontes gold e **12** negativas. Comparação R (retrieval nativo) / G (gateway comum) / E (resposta humana futura) sem `case_id` de oráculo. Gate de disclosure = zero. PostgreSQL Server, Mem0 e Hindsight NÃO EXECUTADOS. Testes locais **10 públicos + 18 privados PASS**, test mocks **NÃO** são resultados de fornecedor.

**Limites:** desafio selado mas criado pelos próprios investigadores, não duplo-cego independente; scope fixo sintético não autenticação de produção; v0.7 best PGlite 19/31 pós-hoc apenas baseline histórica, não comparável directamente. No source-of-truth/lease/approval/reviewer/DONE, runtime, migração, API, CI logic, `main`, JARVIS/PULSE ou decisão G04/G01 alterados; R2 paralelo preservado. O próprio CI deste commit fica PENDING até auditoria.

**Próximo passo:** verificar CI/documentos no HEAD; construir adaptadores isolados e observáveis de PostgreSQL Server, Mem0 OSS (infer=false) e Hindsight chunks com pins revalidados; recolher raw imutável 56 queries; score só offline com chave retida pelo operador. Escolha de fornecedor **NÃO AUTORIZADA**.

---


---

## SI-MH-0061 — RATIFIED scoped G04-A0 synthetic lab (21 pure negative tests, NEW CI PENDING)

**2026-11-17 Africa/Maputo. BASE:** develop@61a5d18a17c5fddb60373bf4e664cc89a1dc8ac4, SI-MH-0060 [Actions 43610801921](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/43610801921) SUCCESS 216 tests, 8 migrations, G01 LIVE/restore + Mem0/Ollama. **OFFICIAL DECISION LIMITED TO SYNTHETIC LAB**: D01 internal RIGHTWARE+2 fake tenants, D02 OIDC+PKCE/MFA design only with provider OPEN, D03 short-lived asymmetric workload identity design only with provider OPEN, D04 explicit subject/tenant membership, D05 deny-by-default resource authorization and future RLS, D12 independent review+branch protection as release gate NOT CONFIGURED. D06–D11 OPEN. [Decision R1](work03b/G04_A0_OPERATOR_DECISION_R1.md).

**IMPLEMENTATION:** standalone synthetic-only policy evaluator backend/rightware_si/g04_a0_synthetic_policy.py, no cryptographic authentication or runtime integration; 21 unit tests, 237 total EXPECTED, CI PENDING. [Evidence and limitations](work03b/G04_A0_SI_MH_0061_IMPLEMENTATION.md). 28 real G04 R0 oracles remain NOT_IMPLEMENTED. No new migrations/HTTP, private source, staging or production, review/DONE, main/JARVIS/PULSE/vendor Mem0 changes. SI-RD-0060 research preserved.

**NEXT:** run CI and record result; G04-A1 real IdP and A2 ACL/RLS require further technical decisions.


---

## SI-MH-0062 — G04-A0 237/237 synthetic-lab CI verified; real G04 acceptance remains OPEN

**2026-11-17 Africa/Maputo. BASE:** develop@c387217e75bb6fab836e62a4306f648debd9e213, [Actions 44113475872](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/44113475872), job 134145055234 **SUCCESS**. Ran **237 tests in 35.672s / OK**, migrations 0001–0008 PASS, G01 real GitHub LIVE, native pg_dump/pg_restore, R1C and MCP/REST/PostgreSQL/Mem0/Ollama E2Es PASS; HANDOFF_POLICY_PASS. [Evidence](work03b/G04_A0_SI_MH_0062_VERIFIED.md).

**Actual G04 progress:** limited operator ratification D01–D05/D12 *for synthetic internal design only*, 21 pure negative tests of a standalone in-memory policy evaluator PASS. **No real OIDC cryptography, active DB tenant memberships, per-resource DB ACL, RLS, source consent or product enforcement**. All 28 original G04 DB/E2E acceptance oracles remain NOT_IMPLEMENTED. D02 IDP vendor, D03 workload implementation, D12 branch protection config and D06–D11 open. No production, review/DONE, main, JARVIS/PULSE/vendor Mem0 changes.

**This commit:** docs-only report + both handoffs, own CI PENDING. Next choose G04-A1 identity implementation and G04-A2 DB/RLS designs under separate approval; maintain independent SI-RD work.


---

## SI-MH-0063 — RIGHTWARE proprietary Intelligence Engine strategic mandate, scientific E0 reference (CI PENDING)

**2026-11-18 Africa/Maputo. BASE** develop@25ed1695b5daafc14c182aad288304398fda81e5, [CI 44114227352](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/44114227352) SUCCESS 237/237, G01 LIVE/native PG restore, Mem0/Ollama. **Official direction:** build RIGHTWARE-owned intelligence/data-science engine rather than only reverse-engineer or wrap Mem0/Hindsight/Ollama/Qwen. **Not official:** foundation LLM training, vendor choice, E0 algorithm as product, any accuracy superiority, production integration.

[Strategic IP/architecture R0](research/RIGHTWARE_INTELLIGENCE_ENGINE_STRATEGY_R0.md) and [experiment protocol R0](research/RIGHTWARE_INTELLIGENCE_ENGINE_RESEARCH_PROTOCOL_R0.md) distinguish governed scope/authority/temporal evidence, learned ranking, calibrated abstention, provenance, memory continuity, LLM adapters; plan E1/E2 held-out train/dev/test & ablations independent of SI-RD-03A A0-GLOBAL-02 sealed evaluator. Novel trainable ranker **NOT IMPLEMENTED**.

**Research-only implementation:** `backend/rightware_si/experimental_engine_e0.py` independent of network/DB/vendor, baseline BM25 (non-proprietary) with synthetic time/scope, authority conflict and abstention; 22 pure tests. **259 EXPECTED** suite, new CI PENDING. Evidence [SI-MH-0063 report](research/SI_MH_0063_RIGHTWARE_ENGINE_E0.md). No HTTP/MCP/Mem0 gateway wiring, migrations, client data, G04-A1 OIDC/G04-A2 RLS, review/DONE, main/JARVIS/PULSE/vendor Mem0 changes.

**NEXT:** verify CI and retain as new checkpoint; perform dataset/label design on independent public training data, evaluate models blinded with metrics and strict source isolation; proceed G04 IAM independently.


---

## SI-MH-0064 — RIGHTWARE proprietary engine E0 synthetic baseline 259/259 CI VERIFIED

**2026-11-18 Africa/Maputo. BASE:** `develop@7aa7ae0749d6f0606eba65fa2d3dc0249a53ff87`. [Actions 44313829879](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/44313829879), job 134834575340 **SUCCESS**: `Ran 259 tests in 32.131s / OK` (237 previous + 22 engine E0), migrations 0001–0008 PASS, HANDOFF policy PASS, G01 GitHub LIVE and native PostgreSQL logical restore, agent bound recovery and actual MCP/Mem0/Ollama E2Es PASS. [Verified evidence](research/SI_MH_0064_RIGHTWARE_ENGINE_E0_VERIFIED.md).

**Scope:** research-only own E0 evidence candidate/temporal/authority/conflict model with public BM25 baseline, synthetic trusted scope and fake facts. No learned RIGHTWARE ML model, no empirical superiority or vendor comparison, no real auth, private source, customer data, production, reviewer/DONE. SI-RD-03A sealed 82-source/56-query benchmark and private oracle key not touched. G04-A1/OIDC and G04-A2/RLS still unimplemented; 28 G04 acceptance oracles NOT_IMPLEMENTED. Main/JARVIS/PULSE/vendor Mem0 unchanged.

**SI-MH-0064:** docs plus two handoffs only, its CI PENDING. NEXT create independent licensed E1 dataset/splits and trainable ranker, validate scientifically without sealed-benchmark leakage; continue G04 identity/tenant security separately.


---

## SI-MH-0065 — E1 is full Learning & Evaluation, G04 parallel identity/security (PRIORITY REAFFIRMED)

**2026-11-18 Africa/Maputo. BASE:** `develop@9461e8c8cc4ab506ad9441ea2910c058cd1b26b7`, [Actions 44314535706](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/44314535706) SUCCESS 259/259 + eight migrations, R2 G01 LIVE/native restore and Mem0/Ollama. **Official intent:** do not forget the E1 step; it includes independent training data, a **trainable RIGHTWARE ranker**, BM25 and external-vendor benchmarking, and calibrated answering/abstaining; BEIR/LongMemEval/RAGAS are methodological references, not own models.

**Execution correction:** `ENG-E1-01` is the **E1.1 dataset foundation**, not the entire E1. [Frozen ordered E1 plan](research/RIGHTWARE_ENGINE_E1_EXECUTION_ORDER_R1.md): E1.1 data/labels/splits and reproducible runner → E1.2 controlled BM25/dense/hybrid baselines → E1.3 trained RW-R1 weights → E1.4 calibration and risk-coverage/abstention → E1.5 blind held-out comparative science review. Each milestone NOT_IMPLEMENTED; E0's 259-test CI **does not satisfy** E1 gates. No vendor accuracy claimed. Sealed A0-GLOBAL-02 oracle and key not used for tuning.

**G04 parallel:** HUMAN/OIDC, SERVICE identity, DB resource ACL/RLS and privacy gates proceed independently; never replace or block offline synthetic E1 work, but block client/private deployment until actually implemented. D12 branch protection still unconfigured. **This checkpoint is docs-only** ([detailed receipt](research/SI_MH_0065_E1_FOCUS_AND_SEQUENCE.md)) plus both handoffs; own CI PENDING. No new code/migration/main/JARVIS/PULSE/vendor Mem0, source credentials or reviewer/DONE.

**NEXT one main engineering deliverable:** E1.1/ENG-E1-01 independent corpus, leak-free splits and evaluation runner; then E1.2, never skip learning/evaluation.


---

## SI-MH-0066 — E1 full Learning & Evaluation priority sequence CI VERIFIED 259/259

**2026-11-18 Africa/Maputo. BASE:** `develop@5c618eb4080ed86500157d7a4275a5df54d07f7e`. [Actions 44320181640](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/44320181640), job 134856732253, **SUCCESS**, `Ran 259 tests in 37.933s / OK`, all 8 migrations, HANDOFF gate, G01 LIVE and native PostgreSQL logical restore, real MCP/Mem0/Ollama E2E PASS.

**Verified artifact:** [E1 execution order R1](research/RIGHTWARE_ENGINE_E1_EXECUTION_ORDER_R1.md) defines complete E1.1 data/runner → E1.2 BM25/dense/hybrid → E1.3 learned RW-R1 → E1.4 calibrated abstention → E1.5 held-out blind science review. **These E1 gates are NOT IMPLEMENTED**, 259 tests do NOT prove a trained model or comparison. BEIR/LongMemEval/RAGAS methodological references only; sealed SI-RD challenge untouched. G04 IAM/tenant security separate parallel gate, with real OIDC/RLS still OPEN. [Exact CI evidence](research/SI_MH_0066_E1_ORDER_CI_VERIFIED.md).

**Scope:** documentation-only report + both handoffs, own CI PENDING. No code/migration/client sources/prod/main/JARVIS/PULSE/vendor Mem0 modifications. Next **ENG-E1-01 / E1.1** dataset, leakage-safe splits and evaluation runner.


---

## SI-MH-0067 — ENG-E1-01 E1.1 independent synthetic dataset and offline evaluation runner (CI PENDING)

**2026-11-18 Africa/Maputo. BASE** `develop@134739d4ae7a89ce01931a365d9ae045e21c49f6`, [CI 44320181640](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/44320181640) SUCCESS 259/259 + 8 migrations, G01 LIVE/restoration and Mem0/Ollama; SI-MH-0066 own run 44320844769 observed SUCCESS. **Classification:** E1.1 ENGINEERING IMPLEMENTATION, SCIENTIFIC DATA ACCEPTANCE NOT YET MET.

**Files:** 84 original synthetic documents + 60 PT/EN graded questions, 12 project-group families split 6 train/3 dev/3 test (42/21/21 docs, 30/15/15 queries) including 36 positives/24 negatives and foreign/cross-project sources; [manifest SHA256](research/e1_01/manifest.json). Rule-authored labels, no independently human-adjudicated gold, shared templates across splits, public held-out labels — **REVIEW_REQUIRED**, not a science benchmark. `e1_01_data_eval.py` validates hashes/scope/splits/gold/temporal integrity, computes deterministic E0 BM25 diagnostic hit@k/MRR/nDCG and negative emissions, hard-denies out-of-scope IDs; `scripts/e1_01_evaluate.py` exposes CLI; 24 new unit tests and new CI integrity step. **283 tests expected (259+24), CI PENDING**. [Scope/limits](research/ENG_E1_01_DATA_FOUNDATION.md).

**Does NOT implement:** E1.2 dense/hybrid baselines, E1.3 trained RW-R1, E1.4 calibration, E1.5 blind comparisons or E1_DATA_READY sign-off. Sealed A0-GLOBAL-02 oracle untouched, no vendor results. G04 OIDC/ACL/RLS and 28 G04 real tests OPEN. No private data, production, main/JARVIS/PULSE/vendor Mem0/reviewer/DONE.

**Next:** observe actual CI; do not confuse synthetic engineering fixture correctness with independent expert labels. Prioritize human-review/diverse E1.1 dataset before E1.2.


---

## SI-MH-0068 — E1.1 CI FAILED: synthetic cross-project decoy rejected, narrow guard repair (CI PENDING)

**2026-11-18 Africa/Maputo. BASE:** `develop@f027a1fdde4d6cda7cb4a8fc186d6d7b96931531`. [CI 44322381727](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/44322381727) **FAILED**: `test_e1_01_data_eval.E101DatasetTests.setUpClass` raised `DataIntegrityError: non-synthetic document identifier`. `Ran 259 tests / FAILED(errors=1)`, because E1.1 tests never ran. Prior CI baseline 259/259 remains historic, not current. [Diagnosis](research/SI_MH_0068_E1_01_CI_REPAIR.md).

Root cause: valid synthetic `other-project` decoy uses `syn-other-project-*`, but global schema guard required `syn-e1-project-*`. **Fix** generic `syn-` namespace and preserve stricter role-aware project/organization check. Dataset files, SHA256 manifest, 60 gold questions, other Core code and 24 tests unchanged. **283 expected, CI PENDING**. E1.1 remains synthetic fixture/REVIEW_REQUIRED (not `E1_DATA_READY`); E1.2–E1.5 NOT STARTED, G04 and sealed SI-RD unchanged, no production/customer data.

NEXT: observe new exact Actions logs for 283 tests and E1.1 runner plus R2/G01/Mem0 regression.


---

## SI-MH-0069 — ENG-E1-01 data/runner CI 283/283 PASS; E1.1 scientific gate REVIEW_REQUIRED

**2026-11-18 Africa/Maputo. BASE** `develop@c1ea2f947033cc7f05cbf207df7ef7203d64c6c3`. [Actions 44323032454](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/44323032454) job 134866806363 **SUCCESS**: `Ran 283 tests in 26.377s / OK` (259 prior + 24 E1.1), 8 migrations PASS, HANDOFF_PASS, E1_01_DATA_INTEGRITY_PASS, G01 LIVE and native PostgreSQL restore, Mem0/Ollama E2E PASS. Previous SI-MH-0067 run [44322381727](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/44322381727) **FAILED**, repaired in SI-MH-0068; preserve failure in history.

**E0 offline diagnostic:** 36/36 answerable queries had Hit@1/2/5, MRR@5 and nDCG@5 = 1.0 across train/dev/test on **easy shared synthetic templates** — **NOT** scientific performance/generalization. **24/24 negative queries still emitted `EVIDENCE_CANDIDATE`** (important limitation); 0 out-of-scope IDs returned. This is not final-answer hallucination measurement. Rule-derived labels not independently reviewed, publicly visible test gold, template leakage and easy per-family project isolation: **scientific `E1_DATA_READY` remains REVIEW_REQUIRED**, even though dataset integrity and runner pass. [Report](research/SI_MH_0069_E1_01_CI_VERIFIED.md).

**Next task:** ENG-E1-02/E1.1B improve data difficulty, independent annotation and blind held-out scientific splits before claiming data readiness; E1.2 baseline comparison, E1.3 trained RW-R1, E1.4 calibrated abstention and E1.5 blind comparison remain NOT_STARTED. G04 IAM/RLS and 28 E2E oracles OPEN; sealed SI-RD 03A challenge untouched. This docs-only checkpoint updates both handoffs; own CI PENDING. No main/JARVIS/PULSE/vendor Mem0/production changes.


---

## SI-MH-0070 — ENG-E1-02 E1.1B harder synthetic multi-domain corpus, leakage and review gates (CI PENDING)

**2026-11-18 Africa/Maputo. BASE:** `develop@0ccfa21b8650a95d9cff0ac6cdd918556f5542cb`, [CI 44323888002](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/44323888002) **SUCCESS** 283/283, 8 migrations, E1_01 data and R2/G01 real GitHub/restored PostgreSQL, MCP/Mem0/Ollama. **Implementation:** new `docs/research/e1_02` original synthetic **56 docs / 32 PT/EN queries** over 8 diverse topics, per split **shared authorized projects** to force cross-topic ranking; 24 **RULE_PROVISIONAL_NOT_HUMAN** train/dev labels; 8 evaluation questions deliberately **UNLABELED**, no gold or eval scoring. SHA256 manifest, normalized 4-token cross-split near-duplicate audit, strict expiry/org/project/role/gold boundary, negative-first 20 tests and CI runner. **303 tests EXPECTED; NEW CI PENDING**. [Engineering report](research/SI_MH_0070_E1_02_QUALITY.md) / [independent review protocol](research/e1_02/ANNOTATION_RUBRIC_R0.md).

**Scientific state:** `E1_DATA_READY` **REVIEW_REQUIRED**; no independent annotators, inter-rater agreement, adjudicated gold or secret evaluator gold. Public unlabeled eval queries are NOT a blind scientific benchmark. Shared synthetic topic text/partial semantic leakage cannot be ruled out by Jaccard alone. No claim of trained RW-R1 or E1.2/E1.4/E1.5 completion. E1.1 v1 unchanged; sealed SI-RD A0-GLOBAL-02 untouched; G04 OIDC/RLS and privacy still OPEN. No SQL/API/production/private data or main/JARVIS/PULSE/vendor Mem0 edits.

**NEXT:** confirm 303 tests + E1_02 marker; if fail preserve/log and fix, else obtain independent human annotation and true evaluator-held-out gold.


---

## SI-MH-0071 — ENG-E1-02 E1.1B CI 303/303 PASS; E0 candidate/negative weaknesses proven in synthetic diagnostics

**2026-11-18 Africa/Maputo. BASE:** `develop@6260fc220b7112382de80608cc1593c756b6af52`. [Actions 44327416091](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/44327416091), job 134882338189, **SUCCESS**: `Ran 303 tests in 33.807s / OK`, migrations 0001–0008 PASS; E1_01 DATA PASS, new E1_02_QUALITY_AUDIT_PASS, G01 real GitHub LIVE, native PostgreSQL restore, R1C recovery and full Mem0/Ollama E2E PASS. [Verified report](research/SI_MH_0071_E1_02_CI_VERIFIED.md).

**Actual synthetic E0 diagnostic** on **provisional labels, NOT peer-reviewed model science**: train hit@1 **7/8** positive, negative candidate emission **8/8**; dev hit@1 **3/4**, negative candidate emission **3/4**; foreign ID leaks **0**. Eval 8 questions NOT SCORED (no gold). Old 84/60 synthetic E1.1 fixture retained; new E1.1B 56 documents/32 queries/24 rule labels creates cross-topic competition within one authorized project. Human reviewers **0**, adjudicated labels absent, truly blind evaluator gold absent. `E1_DATA_READY` **REVIEW_REQUIRED**, E1.2–E1.5 NOT IMPLEMENTED. Sealed SI-RD 03A oracle untouched; G04 identity/RLS open. No source credentials, client data, production, main/JARVIS/PULSE/vendor Mem0 edits.

**This checkpoint:** docs-only report + two handoffs, own CI PENDING. NEXT **ENG-E1-03 / E1.1C** independent human annotation and secure evaluator holdout, not fictitious reviews or a trained RW-R1 claim.

---

## SI-MH-0072 — SIC central knowledge and custody dossier (DOCUMENTAL)

**2026-11-18 Africa/Maputo. Base:** `develop@9ce74749bbb62d8ed17e915e94bbf9d303446005`; GitHub Actions [44328297491](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/44328297491) `completed/success`. **Origem:** pedido explícito do operador para registar o que foi feito, ficheiros e correspondência com os handoffs, para não depender do chat.

**Criado:** `docs/SIC_SHARED_INTELLIGENCE_CORE/` (README, 00 recovery, 01 chronology, 02 files/evidence, 03 strategy/gates, 04 metrics, 05 custody, ARTIFACT_REGISTRY.json). Confirmados 40 caminhos preexistentes na tree do develop; registados 10 artefactos ZIP/PDF/chave em formato nome+SHA, **sem** publicar os bytes externos, oráculo plaintext ou chave privada. O ZIP público A0-GLOBAL-02 v0.8 permanece no seu path original com SHA256 `c946ef45f97d932796e6ddc80c453da797f2523b0c06b19ae7dfecb38dcc1707`. Hashes externos NÃO significam backup durável.

**Reconciliado:** após SI-MH-0071, CI **303/303 testes de engenharia**; E1.1B `E1_DATA_READY=REVIEW_REQUIRED`, 0 anotadores humanos, 8 eval sem gold; E1.2–E1.5 e RW-R1 trained NÃO implementados. Próximo gate principal **ENG-E1-03/E1.1C** revisão humana independente + custódia. G04 só D01–D05/D12 sintéticos ratificados; OIDC/ACL/RLS de produção não implementados. Benchmark PostgreSQL Server/Mem0/Hindsight v0.8 NOT_RUN. O `Next exact work` antigo de CURRENT foi actualizado; histórico MASTER permanece inalterado.

**Commit:** adiciona 8 ficheiros SIC, actualiza o README raiz e ambos handoffs. **Sem** implementação, schema, CI workflow, main, modelos, R2, JARVIS/PULSE, deployment, decisão de fornecedor ou divulgação de segredos. CI próprio **PENDING** até verificação em adenda futura.

---


---

## SI-MH-0073 — ENG-E1-03 E1.1C offline independent review tooling, no actual reviewers (CI PENDING)

**2026-11-24 Africa/Maputo. BASE:** `develop@8417dd163e0e55f3de0a80d6847f912449bfada2`, SI-MH-0072 SIC documentary registry, [Actions 44335025606](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/44335025606) **SUCCESS** (existing 303-test E1.1B). New `e1_03_review_protocol.py`, `scripts/e1_03_review.py`, **25 negative-first tests**, CI self-check step and [review custody protocol](research/e1_03/REVIEW_CUSTODY_AND_GATE_R0.md). [Exact engineering report](research/SI_MH_0073_E1_03_REVIEW_WORKFLOW.md).

**Actual functionality:** deterministic label-free review packet 42 train/dev synthetic sources and 24 queries, NO eval sources/questions or provisional grades; 2 **BLANK** local reviewer templates; field/coverage/scope/expiry/authority/quote and packet hash checks; pseudonymous independent attestation flags; comparative Cohen kappa and weighted kappa. Review outputs restricted to ignored local `.runtime/`. **328 tests EXPECTED, CI PENDING**. Source/split/hashes unchanged. Test-only `RV-MOCK-` submissions are NOT human reviews. **No human submissions, authenticated reviewers, adjudication or held-out evaluator gold**; `E1_DATA_READY=REVIEW_REQUIRED`. Real G04 OIDC/RLS and privacy decisions remain OPEN, E1.2–E1.5 not started; SI-RD sealed benchmark untouched. No SQL/public API/prod/private client/main/JARVIS/PULSE/vendor Mem0/approval DONE edits.

**NEXT:** inspect actual CI; if green checkpoint evidence only, then obtain actual independent human reviews, verify identity out-of-band and adjudicate, independent evaluator custodian to hold blind gold.


---

## SI-MH-0074 — ENG-E1-03 review workflow initial CI FAILED, local scratch and packet-label-hash repair (CI PENDING)

**2026-11-24 Africa/Maputo. BASE:** `develop@249f82d0c70003e71e9d6bae298907e8a8eeefb9`, [Actions 45344586199](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/45344586199) **FAILED**, job 138275989859; `Ran 328 tests ... FAILED(errors=1)` because `test_24_private_file_exclusive_create_prevents_overwrite` assumed ignored `.runtime/` already existed in new checkout. Other 24 new E1.1C tests PASS. No CI self-check marker reached. [Forensic repair receipt](research/SI_MH_0074_E1_03_CI_REPAIR.md).

**Fix:** make test create .runtime before temporary files, still test exclusive create; remove labels_provisional SHA metadata key from review packet (while `read_data` continues to verify all three manifest hashes), add assertion no provisional-label key exported. 25 review tests unchanged, **328 expected CI, NEW CI PENDING**. Human submissions=0, independent identities unverified, private evaluator gold none, E1_DATA_READY REVIEW_REQUIRED. No corpus, SQL/API, main, JARVIS/PULSE/vendor Mem0 changes.

**NEXT:** validate 328 tests and E1_03_REVIEW_CONTRACT_PASS on new run, with full GitHub/PostgreSQL/Mem0 regressions; then append verified evidence.


---

## SI-MH-0075 — ENG-E1-03 E1.1C REVIEW-INFRA CI 328/328 PASS; human scientific review still OPEN

**2026-11-24 Africa/Maputo. BASE:** `develop@d160ad7aa3c5cd8554c10bc26d2a6caacdd72b40`. [Actions 45344939725](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/45344939725), job 138277116787 **SUCCESS**: `Ran 328 tests in 36.135s / OK` (303 existing + 25 E1.1C), 8 PostgreSQL migrations, HANDOFF policy, E1_01 and E1_02 data checks, `E1_03_REVIEW_CONTRACT_PASS` 42 sources/24 queries **without gold or eval**, G01 real GitHub native PG restore, independent agents and real Mem0/Ollama PASS. [Verified report](research/SI_MH_0075_E1_03_CI_VERIFIED.md).

**Failure preserved:** SI-MH-0073 [CI 45344586199](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/45344586199) FAILED one test due missing ignored `.runtime/`; SI-MH-0074 fixed it and excluded provisional label metadata from reviewer packet. Software REVIEW INFRA READY, but **HUMAN REVIEWERS=0**, identity independence unproven, adjudication none, evaluator gold none, `E1_DATA_READY=REVIEW_REQUIRED`. E1.2–E1.5 not started. G04 OIDC/RLS/privacy separate open gate. No source/oracle leakage, model training, private client data, production, main/JARVIS/PULSE/vendor Mem0 edits.

**This checkpoint:** only CI report + both handoffs; own docs-only CI PENDING. **NEXT:** coordinate two real independent human annotators and third adjudicator plus offline evaluator-controlled genuinely blind gold. Do not mark DONE or E1_DATA_READY without evidence.

---

## SI-MH-0076 — E1.1C P0 metodológico: IDs dos packets revelam 24/24 labels provisórios (AUDITORIA)

**2026-11-24 Africa/Maputo. Base:** `develop@ae7d2f58b062c1814b7b78e024dc08d1ea8b1b61`. [CI E1.1C 45344939725](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/45344939725) **SUCCESS 328/328** e E1_03_REVIEW_CONTRACT_PASS, conforme SI-MH-0075. Auditoria adicional da fixture E1.1B e `make_packet` descobriu que os IDs originais `q1→d1`, `q2→d2` e `q3/q4→negativo` codificam **12/12 positivos e 12/12 negativos**; `source_id` e `query_id` originais são incluídos nos pacotes mesmo sem a coluna gold. **Leitura dos labels não é necessária para inferir 24/24 labels provisórios**: ocultação de `labels_provisional` não significa blind review. Os formulários A/B são idênticos. [Auditoria e correcção proposta](research/SI_MH_0076_E1_03_BLIND_ID_AUDIT.md).

**Efeito:** E1_REVIEW_INFRA_READY continua válido como engenharia, mas NÃO distribuir o pacote actual como avaliação cientificamente cega. `E1_DATA_READY=REVIEW_REQUIRED`, 0 revisores humanos, 0 adjudicação, 8 eval públicos sem gold. Recomendação **ENG-E1-03B**: aliases opacos independentes A/B, mapping privado, shuffle, novos testes adversariais; separar relevância de fonte da elegibilidade na classe AUTHORITY_CONFLICT (risco P1). Mesmo essa correcção não cria um held-out independente: requer curador externo e gold privado.

**Âmbito:** docs-only auditoria, SIC index e ambos handoffs; sem alteração a código/CI, data, G04, R2, backend runtime, main, JARVIS/PULSE, vendor/production. CI próprio deste commit PENDING. Próximo: patch ENG-E1-03B antes de submissões humanas; não avançar E1.2–E1.5 por contagem de testes de software.

---


---

## SI-MH-0077 — ENG-E1-03B mitigação P0 de IDs preditivos nos packets (CI PENDING)

**2026-11-24 Africa/Maputo. BASE:** develop@e06c1e6e497ad716e604a6e7a5bd7322fab22704, SI-MH-0076 metodológico [CI 45345658739](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/45345658739) SUCCESS. Ordinais originais q1/d1 e q2/d2 permitiam inferir 24/24 rótulos provisórios, portanto pacotes anteriores BLOQUEADOS PARA REVISÃO. Nova geração A/B com aliases criptográficos DOC-/QUE-, ordem aleatória, crosswalk fora do Git em CUSTODY_ONLY, comparação offline. [Report](research/SI_MH_0077_E1_03B_OPAQUE.md), [custódia](research/E1_03B_OPAQUE_REVIEWER_CUSTODY.md).

**13 novos testes (total 341 esperado), CI PENDING**. Não confundir alias opaco com benchmark verdadeiramente blindado: corpus/gold públicos e rótulos por regra ainda permitem procura textual; 0 humanos, 0 adjudicação, 0 evaluator gold, E1_DATA_READY REVIEW_REQUIRED. P1 AUTHORITY_CONFLICT ainda OPEN, G04 IAM/RLS, E1.2–E1.5 sem execução. Sem SQL/API/produção, main, JARVIS/PULSE/vendor Mem0 changes.

**NEXT:** verificar CI e depois planejar rótulos humanos + conjunto independente reservado; sem distribuir pacotes antigos.

---

## SI-MH-0078 — ENG-E1-03C versioned contradiction annotation (IMPLEMENTED; CI PENDING)

**2026-11-24 Africa/Maputo. Base:** `develop@a09cd71413c559380de8cffd0f5b992a1cb62581`; SI-MH-0077 CI [45346421772](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/45346421772) completed/success. Fix P1 from SI-MH-0076: v2 opaque reviewer packet and map, explicit conflict pair with current eligible official anchor and scoped/current opposing source, literal quote and rationale. UNVERIFIED_CLAIM stays grade 0 for authoritative support, not ignored as contradictory evidence. Canonical pair comparison private; no automated truth validation. Legacy v1 kept for historical tests, not current distribution. [Contract](research/SI_MH_0078_E1_03C_CONFLICT_CONTRACT.md).

**Evidence:** +15 mock negative/positive contract tests, 356 total expected conditional on previous CI. No local execution (network unavailable), own CI PENDING. Corpus, labels, holdout and sealed A0-GLOBAL-02 unchanged; 0 human submissions, adjudication absent; E1_DATA_READY REVIEW_REQUIRED. E1.2–E1.5, G04 real IAM/RLS and production still open. No Core SQL/API, main/JARVIS/PULSE/vendor changes. Next verify CI, then arrange independent humans and reserved curator holdout. Both handoffs and SIC index updated.

---


---

## SI-MH-0079 — E1.1C P0/P1 reviewer contract CI 356/356 VERIFIED, SCIENCE STILL OPEN

**2026-11-24 Africa/Maputo. BASE:** `develop@65c2e8b0315af898e5b0771beed123001665775b`. [Actions 45346784374](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/45346784374), job 138283161244 **SUCCESS**: `Ran 356 tests in 33.764s / OK`, 8 migrations, HANDOFF gate, E1_03B opaque alias A/B no raw ID/gold and full MCP/Mem0/Ollama PASS. P0 patch [Actions 45346421772](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/45346421772) **SUCCESS 341/341** also independently verified. [Full evidence](research/SI_MH_0079_E1_03_REVIEW_CI_VERIFIED.md).

**Engineering achievements:** reviewer-specific random opaque source/query IDs and private reverse-map custody; v2 explicit `conflict_claims` citations distinct from authority-support grade, offline alias-pair comparison. **LIMITS:** original public E1.1B source texts/provisional labels remain searchable, so NOT a true blind benchmark; 0 human reviews, 0 adjudication, no evaluator-only hidden gold; `E1_DATA_READY=REVIEW_REQUIRED`. E1.2–E1.5 and real G04 IAM/RLS OPEN. No model trained/production/customer data, SQL/API/main/JARVIS/PULSE/vendor Mem0 changes.

**This checkpoint** updates only report and BOTH handoffs; own CI PENDING. **NEXT:** ENG-E1-04 genuine human expert review and independent hidden evaluator custody with real adjudication; do NOT distribute old v1 packets.

---

## SI-MH-0080 — ENG-E1-04 reviewer execution package; HUMAN INPUT REQUIRED (PREPARED)

**2026-11-24 Africa/Maputo. Base:** `develop@d8ab95aa86ae72a5b277f7d6bffd8906185cbb17`; CI [45347242669](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/45347242669) completed/success, verified 356-test engineering v2 run 45346784374. **Actual:** [operational report](research/SI_MH_0080_E1_04_REVIEW_OPERATIONS.md), PT/EN guide, local-only HTML blank/draft editor, export/dispatch/compare runbook, blank private adjudication receipt and independent curator requirements. Existing v2 Python protocol unchanged. Browser form uses no external resources; 8 isolated mock JS helper checks PASS; browser E2E and actual packet export NOT_RUN; CI own commit PENDING.

**Hard boundary:** no real reviewers recruited, no submissions, no adjudication, no independent held-out gold. Each reviewer needs 24 questions/560 judgments. Operator must verify real independence and provide private custody; never distribute root or mapping, never treat test mocks as human. No new runtime/backend/API/SQL/G04/main/JARVIS/PULSE/vendor changes, no training or provider results, sealed SI-RD untouched. E1_DATA_READY REVIEW_REQUIRED. Next: actual human execution; if unavailable mark BLOCKED_HUMAN_REVIEW. Both handoffs and SIC registry updated.

---

## SI-MH-0081 — Continuidade por output: decisão oficial e recuperação CI SI-MH-0080

**Data:** 2026-11-24 Africa/Maputo (UTC+02:00). **Classificação:** DECISÃO OFICIAL DO OPERADOR / CI ANTERIOR VERIFIED. **Base:** `develop@d30395071eed1fbaa94055f986d4fb10a4b8b2a0`.

**Contexto:** a conversa de desenvolvimento anterior atingiu o limite. A recuperação por Git identificou SI-MH-0080, um commit depois do SI-MH-0079, sem perda dos handoffs versionados. O operador determinou que cada output relevante seja registado no GitHub, com histórico detalhado suficiente para retomar sem a conversa.

**Decisão e implementação documental:** reforço de [HANDOFF_POLICY.md](HANDOFF_POLICY.md), com checkpoints por output, registo de trabalho parcial, decisões, erros e evidências, verificação remota antes de declarar conclusão, recuperação após interrupção, e bloqueio REGISTO PENDENTE quando indisponível. Ambos os handoffs actualizados atomicamente no mesmo commit. Política aplica-se a agentes e ferramentas no SIC; não equivale a nova protecção técnica nem à publicação integral de conversas privadas.

**Evidência anterior confirmada directamente:** [Actions 45348458409](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/45348458409), job 138288701428, HEAD d30395071eed1fbaa94055f986d4fb10a4b8b2a0, completed/success; logs `Ran 356 tests in 36.416s / OK`, HANDOFF_POLICY_PASS, E1_03B_OPAQUE_IDS_PASS (actual_reviewers=0), G01_NATIVE_RESTORE_PASS e WORK02D_FULL_MCP_REAL_MEM0_E2E_PASS. 8 migrações e passos CI de verificação GitHub aprovados. A adenda preserva o estado PENDING original do SI-MH-0080; não altera retroactivamente o histórico.

**Limites:** CI próprio deste novo commit PENDING até observação; não houve novos testes locais, runtime, SQL/API, alteração de corpus, G04, vendor, JARVIS/PULSE, main ou produção. Browser smoke e exportação real NÃO EXECUTADOS, revisores=0, submissões=0, adjudicação=0, holdout independente ausente; E1_DATA_READY=REVIEW_REQUIRED. Não divulgar pacotes privados ou gold.

**Próximo passo:** verificar CI deste checkpoint; continuar ENG-E1-04 com browser smoke local, exportação V2, custódia e revisores humanos reais segundo [runbook](research/e1_04/OPERATOR_RUNBOOK.md). E1.2–E1.5 permanecem pendentes. Se não houver revisores, registar BLOCKED_HUMAN_REVIEW, não simular resultados.

---

---

## SI-MH-0082 — ENG-E1-04 local packaging helper; human-input gate (CI PENDING)

**2026-11-24 Africa/Maputo. BASE:** develop@d0a13f571aa12595d954ef258914f11fbda7945b, SI-MH-0081 continuity policy, CI [45353879662](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/45353879662) in_progress/null. Initial publish stopped by HEAD guard and reconciled. New `scripts/e1_04_prepare_review.py` wraps v2 exporter, exact per-reviewer allowlist ZIPs, blank/hash/CRC checks, no overwrite, local custody receipt. [Report](research/SI_MH_0082_E1_04_PACKAGING_GATE.md). Five actual mock Python smoke checks PASS; browser remote download failed DNS, E2E NOT_RUN. Real local operator export, dispatch, reviewers, adjudication and reserved gold absent. E1_DATA_READY REVIEW_REQUIRED; human-input blocker. New CI pending. No Core/API/SQL/G04/main/JARVIS/PULSE/vendor/production or sealed A0 changes. Both handoffs and SIC registry updated. NEXT operator local smoke/export and actual human recruitment; no repetitive infrastructure unless concrete issue.

---

## SI-MH-0083 — ENG-E1-04A actual ZIP browser smoke prepared; CI PENDING
- Base `develop@afadeb936772a90c94f7ce7b357712d9a059463c`; concurrent advance reconciled without overwrite. SI-MH-0081 [CI 45353879662](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/45353879662) SUCCESS 356/356 (34.495s) with handoff, review contract and real MCP/Mem0/Ollama E2E. SI-MH-0082 CI 45354167631 observed in_progress/PENDING.
- [Report](research/SI_MH_0083_E1_04_BROWSER_SMOKE.md). Added real Chromium smoke script and isolated test-only job to existing CI; actual exporter and SI-MH-0082 archive reused; A/B ZIPs, 24 questions/560 ratings each, mismatched pair and incomplete submission rejection, draft roundtrip, offline context. No completed submissions or human attestations; no uploaded artifacts. Local exact checkout DNS blocked, browser NOT_RUN; own CI PENDING.
- E1_DATA_READY REVIEW_REQUIRED; actual operator export/dispatch NOT_RUN, humans/submissions/adjudication=0, independent holdout absent. No model/Core/SQL/G04/main/JARVIS/PULSE/vendor changes. NEXT verify both CI jobs; local packaging and real human gate, not more infrastructure without concrete issue.

---

---

## SI-MH-0084 — E1-X01 provisional ranking notebook (LOCAL EXECUTED; KAGGLE NOT_RUN)

**2026-11-24 Africa/Maputo. Base:** develop@91da42178ceabe9ea73e464d7c71792b2bd71b6e, CI 45354460769 completed/failure. Operator authorized remote experimental notebook without local clone. [Protocol/results](research/SI_MH_0084_E1_X01_EXPERIMENT.md), [notebook](research/notebooks/RIGHTWARE_SIC_E1_X01_KAGGLE.ipynb). Exact notebook blob bd8475a477d38b12256917da8c1518cdaa44f91c, SHA256 069cf9e71fb66c51be6e781bc29f3a7356ec81e6e6c56406c21b217e34af678b. 288 synthetic documents,192 queries, 48 disjoint groups 28/10/10, 15,680 training pairs (56 positives), 7 methods incl 2 real fitted logistic models, 1,344 rankings. Local execution complete, 10 manifest entries verified. Diagnostic 20 answerable queries BM25 nDCG@5 .496, hard authority hybrid .758, learned text .222, learned meta .385; prototypes underperform. Dev threshold 1.01 yields zero acceptance in both dev and diagnostic; risk undefined. No provider decision, no science gate advancement. SI-MH-0083 browser dependency setup failure remains separate; real Core CI job success. Kaggle execution NOT_RUN; actual human reviewers=0. Official E1_DATA_READY REVIEW_REQUIRED and E1.2–E1.5 pending; no A0 sealed data, API/SQL/runtime/G04/main or product changes. Next operator Kaggle Run All and evidence ZIP audit. Both handoffs and registry updated; own CI PENDING.

---

## SI-MH-0085 — Parallel engineering allocation + ENG-E1-04B runner compatibility repair (CI PENDING)

**2026-11-24 Africa/Maputo. Base:** develop@2b4159b08423ac3ae4f9a66520d1b74f8724035c. **DECISÃO OFICIAL DO OPERADOR:** ambos os agentes desenvolvem em paralelo em áreas distintas, sem duplicar missões. [Registo de coordenação e ownership](SIC_SHARED_INTELLIGENCE_CORE/06_PARALLEL_ENGINEERING.md) atribui TRUST/ENG-E1-04B à conversa de recuperação e LEARN/E1-X01 à conversa original; preserva dois ramos oficiais, publicação atómica com HEAD esperado, handoffs por output, gates e reconciliação sem overwrite. G04/Core future scope requires scoped mission and existing ratifications. No actual distributed lock implemented.

**Evidência:** SI-MH-0084 [CI 45359421948](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/45359421948) completed/failure: core job 138325363680 SUCCESS (logs 356 tests in 36.216s, HANDOFF_POLICY_PASS, real MCP/Mem0/Ollama E2E PASS); browser job 138325361282 FAILED at Playwright installation, exact error "Playwright does not support chromium on ubuntu26.04-x64", same cause as 45354460769. Browser test not reached. **Repair:** pin ONLY e1-04-offline-browser-smoke runner from ubuntu-latest to ubuntu-24.04; core job, pinned Playwright version, notebook and model code unchanged. New CI PENDING; no browser PASS claimed.

**LEARN reconciliation:** E1-X01 reported local fit, 288 docs/192 queries/15680 training pairs, two prototypes underperform, threshold accepts zero, Kaggle NOT_RUN; [frozen report](research/SI_MH_0084_E1_X01_EXPERIMENT.md) unchanged. Operator to return Kaggle ZIP in other conversation. TRUST does not tune or alter X01. Real humans=0, adjudication/holdout absent, E1_DATA_READY REVIEW_REQUIRED. No formal E1.2–E1.5, runtime/SQL/API/G04/main/JARVIS/PULSE/vendor changes. NEXT TRUST verify browser CI, address concrete failure, then local packaging and human review; LEARN reproduce X01 and audit returned ZIP. Both handoffs updated.

---

---

## SI-MH-0086 — LEARN E1-X01 Kaggle audit verified; experimental prototypes underperform (VERIFIED)

**2026-11-24 Africa/Maputo. Base:** develop@77e98da07db7105b8f8ec5716f2ff6f31d3d9e36; CI 45361352225 completed/failure. [Audit](research/SI_MH_0086_E1_X01_KAGGLE_AUDIT.md), [scorecard](research/fixtures/E1_X01_KAGGLE_AUDITED_SCORECARD.json). Operator ZIP SHA256 ec3cc94effbcec167cbf4b3593b403c8def3888b5ceac92f8d11dac446168882; 10 manifest files CRC/hash/length verified, 1344 rankings/63 metric rows/102 dev threshold entries independently reconciled. Corpus/queries/gold/metrics/abstention byte-identical to local X01; weights/raw differ across libraries. Diagnostic (20 positive,20 negative) nDCG BM25 .4961, hybrid .5133, hard-authority hybrid .7579, text learned .2217, meta learned .3851. Meta train hit1 56/56 vs dev 5/20 and diagnostic 3/20. Scope violations 0 in fixed synthetic scopes, not production authorization. Abstention 1.01 accepts zero; risk undefined. Post-hoc exact-ID inspection narrows 20 positive and 10 unknown diagnostic queries to 3 official current candidates, 10 foreign-only to 0. No new benchmark or training in this audit.

**Next LEARN:** E1-X02 proposal: new synthetic families, equal candidate eligibility, exact-ID/property features, query-balanced pairwise learning, frozen X01 comparator, dev-only thresholds. Not formal E1.2/E1.3. TRUST ownership retained; no browser CI fixes here. E1_DATA_READY REVIEW_REQUIRED, 0 humans, no independent gold, A0 sealed untouched. No runtime/SQL/API/G04/main/JARVIS/PULSE/vendor changes. Raw ZIP external; sanitized scorecard + handoffs/SIC registered; own CI PENDING.

---

## SI-MH-0087 — TRUST / ENG-E1-04B: CSP-compatible browser test repair (CI PENDING)

**2026-11-24 Africa/Maputo. Base:** develop@8c372187a578dd86d7a8a4c080539713f5b474b5. **Owner:** TRUST. Scoped repair only to existing e1_04 browser test, coordination status and both handoffs; LEARN owns E1-X02 and its artifacts.

**Verified failures:** [SI-MH-0085 CI 45361352225](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/45361352225) and [SI-MH-0086 CI 45362876461](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/45362876461) completed/failure. Ubuntu 24.04 resolved browser installation (Chromium 143.0.7499.4); exporter printed E1_03B_EXPORT_READY. Browser jobs 138331921347 and 138337073002 then failed at smoke line 67, Page.wait_for_function EvalError: string evaluation violates CSP because unsafe-eval is not allowed by script-src 'unsafe-inline'. Latest core job 138337073534 SUCCESS, logs 356 tests in 32.024s, HANDOFF_POLICY_PASS, E1_03B_OPAQUE_IDS_PASS actual_reviewers=0, real MCP/Mem0/Ollama E2E PASS. Full workflows NOT green.

**Repair:** replace all 3 string wait_for_function calls with Playwright locator assertions (error prefix via regex, correct slot success status and visible review panel). Explicit bypass_csp=False; retain offline context, HTTP(S) request detection and abort, existing HTML CSP, actual exporter and ZIP archive checks. No unsafe-eval, no bypass, no product HTML changes. Static replacement checked (no remaining wait_for_function calls); actual new browser run NOT_RUN until CI. New CI PENDING. If failure persists, inspect exact failing step, do not weaken CSP.

**LEARN reconciliation:** [SI-MH-0086 audit](research/SI_MH_0086_E1_X01_KAGGLE_AUDIT.md) records reproduced metrics and 1344 rankings, 10 manifest files verified, two prototypes underperform baseline, zero abstention coverage and risk undefined. This conversation did not receive/re-audit raw ZIP, tune or train X02. LEARN next E1-X02 comparative ranking experiment.

**Next TRUST:** verify browser A/B PASS and core CI, then stop browser infrastructure work absent concrete defects. Real operator export/dispatch, two independent human reviews, adjudication and reserved holdout remain pending. If people not available record BLOCKED_HUMAN_REVIEW; propose separately scoped G04 work within existing approvals instead of blocking all engineering. E1_DATA_READY REVIEW_REQUIRED; formal E1.2–E1.5 unchanged. No G04 implementation, model, corpus, sealed A0, runtime/API/SQL, main/JARVIS/PULSE/vendor changes.

---

---

## SI-MH-0088 — LEARN E1-X02 pairwise experiment (LOCAL EXECUTED; KAGGLE NOT_RUN)

**2026-11-24 Africa/Maputo. Base:** develop@965cff0861cda46d282bd22703822ba40db1d741; CI 45364884789 completed/success. [Notebook](research/notebooks/RIGHTWARE_SIC_E1_X02_KAGGLE.ipynb), [report](research/SI_MH_0088_E1_X02_EXPERIMENT.md), [scorecard](research/fixtures/E1_X02_LOCAL_VERIFIED_SCORECARD.json). Exact notebook SHA256 1aea1cf2007450ffc4353e7263a1d62bc0e344b5777a2de68b9935d3c0dbaf53, blob c83149c3eb5b29677912c284e3c401efd290494d. New 576 docs/432 queries/72 groups, 4 fitted logistic models, 14112 pointwise rows/84 positives, 1344 pairwise comparisons (2688 directions), 4320 rankings. Full local run passed, 14 manifest files and independent recalculation of 90 metrics validated. Diagnostic 30 positives: pointwise .9385, explicit hybrid .9341, full pairwise .9052, no-ID .5714 nDCG@5. Pairwise minus explicit -0.0290, descriptive bootstrap interval [-.0825,.0202]; no superiority. Threshold 1.01 again accepts zero (0/90 dev and diagnostic), risk undefined. X01 historical comparator only; different corpus. No provider runs or real authorization evidence. No promotion. Kaggle NOT_RUN. E1_DATA_READY REVIEW_REQUIRED; 0 humans, formal gates unchanged. TRUST scope preserved, no Core/API/SQL/G04/main/product/CI workflow or sealed A0 changes. Next operator Kaggle Run All and return ZIP; audit before next experiment. Both handoffs and registry updated; own CI PENDING.

---

## SI-MH-0089 — TRUST: ENG-E1-04B verified; G04-A1-LAB-01 proposed

**2026-11-24 Africa/Maputo. Base:** develop@c4e46021afef8c55b7deda2e60e4af2c3f205470. [Detailed evidence and next decision packet](research/SI_MH_0089_TRUST_BROWSER_CLOSE_G04_A1_SCOPE.md). CI 45364884789 and 45365605458 SUCCESS both jobs, exact logs 356/356 and real Chromium A/B PASS (24 questions/560 ratings each, wrong pair/blank/partial rejected, draft roundtrip, external HTTP(S) requests=0). Prior failures preserved; engineering ENG-E1-04B CLOSED. Operator dispatch and real human reviews=0 documented; adjudication and reserved holdout absent. AWAITING_HUMAN_INPUT / BLOCKED_HUMAN_REVIEW for science, E1_DATA_READY REVIEW_REQUIRED. Do not add review infrastructure without concrete defect.

**Next TRUST:** proposed G04-A1-LAB-01 isolated signed synthetic credential verification, no real IdP or runtime integration. Re-read G04-A0 ratification: only synthetic in-memory evaluator approved; A1/A2 need explicit authorization. Detailed allowed paths, negative test families, identity-vs-authorization boundaries and exit criteria in report. 28 original G04 oracles unchanged NOT_IMPLEMENTED; no new G04 code or tests run. Operator approval requested before implementation.

**LEARN:** SI-MH-0088 X02 local experiment completed, Kaggle evidence pending as recorded, no model promotion. LEARN owns reproduction/audit. No notebook/model/corpus changes. Documentation-only checkpoint, both handoffs and coordination updated; own CI PENDING. No runtime, SQL/API, dependencies, G04, main, JARVIS/PULSE/vendor changes.

---

---

## SI-MH-0090 — LEARN E1-X02 Kaggle reproduction audited; evidence support bottleneck (VERIFIED)

**2026-11-24 Africa/Maputo. Base:** develop@71cc5a9140ea809cca20f96f41bd471f2e402277; CI 45367296242 in_progress/unknown. [Audit](research/SI_MH_0090_E1_X02_KAGGLE_AUDIT.md), [scorecard](research/fixtures/E1_X02_KAGGLE_AUDITED_SCORECARD.json). ZIP 719fa6fa93bfd934720c80b5d5fe1168574c15ca9b4c7d76adf333d7e23b7538; 14 manifest files, 4320 ranking records/candidate counts and source sequences, 90 metrics, 1344 training pair records, 432 decision arithmetic checks, 102 dev threshold outcomes and 15 group deltas verified. All source sequences match local, eight data/metric artifacts byte-identical; weights differ. Pairwise nDCG .9052, explicit .9341, pointwise .9385; no superiority. Dev 19 positive-confidence candidates, 9 wrong sources, zero negative queries positive confidence. Diagnostic 30 positive-confidence candidates, 7 wrong sources, zero negative queries positive confidence. Best nonempty dev empirical risk 25% (2/8); threshold 1.01 accepts zero in dev and diagnostic, risk undefined. Cross-mentions and ambiguous property phrases are concrete failure modes. No promotion, no new training or threshold change. Next proposed LEARN E1-X03: assertion/value/span evidence support and answerability separate from retrieval, stronger negatives and matched controls, dev-only selection. Human review still required; formal E1 gates unchanged. No Core/API/SQL/G04/main/TRUST/vendor/workflow/ sealed A0 changes. Raw ZIP external; report, scorecard, handoffs and registry updated. Own CI PENDING.

---

## SI-MH-0091 — TRUST G04-A1-LAB-01 approved and implemented (CI PENDING)
- Base `develop@17dbc2523b09cec494c7a72d96e5eebed34ba9b1`; operator explicitly approved SI-MH-0089 synthetic-only scope. SI-MH-0090 CI 45367338050 and SI-MH-0089 CI 45367296242 SUCCESS. LEARN retains X03; no algorithm changes.
- [Implementation/decision report](work03b/G04_A1_LAB_01_IMPLEMENTATION.md): isolated RS256 verifier with strict profiles/schema, synthetic clock, snapshot freshness, revocation/generation, fail-closed handling and atomic single-instance one-time exchange receipt. PyJWT 2.15.1 / cryptography 50.0.2 lab-only pinned; 26 real RSA unit tests authored; new isolated workflow, existing CI unchanged. Local exact pinned execution NOT_RUN (checkout DNS unavailable); new CI pending, no PASS claimed.
- No real IdP, real authentication/authorization, provider, DB/ACL/RLS, runtime, API, customer data, main/JARVIS/PULSE/vendor, sealed A0 or LEARN changes. 28 G04 oracles remain NOT_IMPLEMENTED, E1_DATA_READY REVIEW_REQUIRED. NEXT inspect actual CI and record evidence/repairs; human gate remains separate.

---

## SI-MH-0092 — TRUST G04-A1 fixture error and retired-key continuity repair (CI PENDING)
- Base `develop@b0cba7b78f362932373342ad6f0ada0b615f6133`. Dedicated [CI 45368151669](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/45368151669) FAILED 25/26 passed, 1 fixture ERROR: pinned PyJWT 2.15.1 rejects non-string iss during encode. cryptography 50.0.2 installed successfully. [Repair report](work03b/G04_A1_LAB_01_SI_MH_0092_CI_REPAIR.md).
- Fix synthetic malformed-issuer fixture using library-backed RSA signing; audit gap in prior snapshot history repaired with bounded retired-key/fingerprint continuity and 3 new negative tests (29 expected). New CI pending, no PASS claimed. No runtime, API/SQL, provider, LEARN, main or model changes; 28 original G04 oracles unchanged. Next verify actual lab/core/browser jobs.

---

## SI-MH-0093 — TRUST: preserve single-workflow CI invariant (CI PENDING)
- Base `develop@8fc5b199d7727bb53a1a91b156d144bcad059ab4`. SI-MH-0091 core/browser [CI 45368151387](https://github.com/rightware-corporations/rightware-shared-intelligence/actions/runs/45368151387) FAILED: browser job 138355169941 SUCCESS (E1_04_BROWSER_SMOKE_PASS); core job 138355170314 ran 356 tests, 1 failure in test_repository_layout.test_single_current_workflow_and_pinned_vendor: expected only ci.yml, got ci.yml plus g04-a1-lab.yml. 355 other tests passed; downstream core steps not reached. This is a real repository-layout regression, not a cryptographic defect.
- CI 45368411599 observed completed/success. Job 138356043979 success: [36;1mpython -c "import jwt, cryptography; print('G04_A1_VERSIONS', jwt.__version__, cryptography.__version__)"[0m; G04_A1_VERSIONS 2.15.1 50.0.2; Ran 29 tests in 0.384s; OK. SI-MH-0092 cryptographic changes preserved unchanged.
- Repair: move identical isolated synthetic-signed-credentials job into existing ci.yml, explicit read-only permission; remove standalone YAML, retain existing Core/browser jobs verbatim and existing layout test unchanged. No dependency change for other jobs, no production runtime changes. New combined CI pending; 356 core + 29 isolated tests expected, browser separate. Both handoffs and coordination updated, no LEARN/model/API/SQL/G04-A0/main changes. Next verify all three jobs, record evidence. Original 28 G04 acceptance oracles remain NOT_IMPLEMENTED; E1_DATA_READY REVIEW_REQUIRED.

---

---

## SI-MH-0094 — LEARN E1-X03 evidence support and answerability (LOCAL EXECUTED; KAGGLE NOT_RUN)

**2026-11-24 Africa/Maputo. Base:** develop@14d4327ad0bf887826f452cfcf89b81b22540e51; CI 45368557908 completed/success. [Notebook](research/notebooks/RIGHTWARE_SIC_E1_X03_KAGGLE.ipynb), [report](research/SI_MH_0094_E1_X03_EXPERIMENT.md), [scorecard](research/fixtures/E1_X03_LOCAL_VERIFIED_SCORECARD.json). Exact notebook SHA256 679fc4ad5e61d099f4f957d30e444ac189315221c853ad35ef16375567735c3c, blob 64e53b464a841ec11a458f6bc133156340b6455c. 792 docs/648 queries/72 disjoint groups, 3 fitted logistic models, 57600 training rows/160 positives, 1920 pair comparisons/3840 directions, 4536 rankings and 1944 decision inputs. All 17 cells executed; 20 manifest entries checked, separate audit 105 retrieval metrics/99 decision metrics/306 threshold outcomes and final actions verified. Diagnostic 48 support-bearing queries: learned verifier nDCG 1.000 vs explicit .83849, pointwise .78344, pairwise .76838; synthetic grammar caveat. **Decision still fails:** dev 32 correct accepts/0 wrong, diagnostic 35 accepts (24 correct,11 wrong), 31.43% selective risk, 7/16 correct conflict signals, 102 abstain. Five uncertainty and six incomplete conflict cases wrongly accepted. Rule and learned policy aggregate outcomes identical. Mention-only policy abstains all. No promotion, no production or independent science claim. Zero observed synthetic scope leakage, no real authorization proof. Kaggle NOT_RUN, E1_DATA_READY REVIEW_REQUIRED, formal gates unchanged. TRUST checkpoints preserved; no Core/API/SQL/G04/main/product/vendor/workflow or sealed A0 edits. Next operator Kaggle reproduction ZIP then audit before any X04. Both handoffs and registry updated, own CI PENDING.

---

## SI-MH-0095 — TRUST: SIC vision and actual-client interoperability review
- Base `develop@e737f8d1687b0268365bc7fadbfe6f12426c51bd`. [Review and proposed pilot](research/SI_MH_0095_SIC_VISION_CLIENT_INTEROPERABILITY_REVIEW.md). Verified SI-MH-0093 CI 45368557908 all three jobs SUCCESS: 356 core + 29 isolated RSA tests, browser smoke, real synthetic MCP/REST/Mem0 and independent-agent bound handoff/fence recovery PASS. No product or science approval.
- Actual MCP stdio tool surface has 4 read-only tools; REST experimental task/checkpoint/handoff writes exist. No verified ChatGPT/Claude live client connection, remote MCP service or automatic cross-account execution. Interactive connectors require user initiation unless supported trigger exists; autonomous dispatch requires supported runtime/API adapters and an orchestrator. Separate account auth, scopes and billing. No native account/memory merging.
- Proposed SIC-PILOT-01 synthetic real-client vertical slice (read-only first, separately approved narrow writes and remote authorization); human review, G04 and formal E1 gates preserved. No deployment or implementation in this review. TRUST principal binding remains candidate; LEARN X03 independent. Both handoffs updated; own CI PENDING. Next operator chooses pilot prioritization and authorized scope.

---

## SI-MH-0096 — TRUST G04-A1-LAB-02 synthetic principal binding (CI PENDING)
- Base `develop@c434031e32333351738cfa8509bdd22aa873db6b`. SI-MH-0095 CI 45369616977 SUCCESS all 3 jobs: 356 core, 29 RSA lab tests, browser and real synthetic MCP/REST/Mem0 plus bound handoff/fence recovery PASS. Operator resumed existing engineering after vision review; no deployment or new real-identity approval inferred.
- [Implementation and limits](work03b/G04_A1_LAB_02_PRINCIPAL_BINDING.md). Extend existing isolated lab with SyntheticPrincipalResolver: fresh raw-token verification, exact issuer+subject binding, separate principal kinds, unique IDs, active/expiry checks, version/freshness and bounded history; no caller-supplied identity objects or authority. 21 new tests authored, 50 expected lab tests; actual new test execution PENDING CI. Existing workflow, 29 tests and dependencies unchanged.
- No real account linking, IdP, tenancy/ACL/RLS, SQL/API/MCP, remote deployment, LEARN, main or production changes. Original 28 G04 oracles unchanged, E1_DATA_READY REVIEW_REQUIRED. Next inspect exact CI, record PASS/FAIL and decide next bounded integration scope. Both handoffs updated.

---

## SI-MH-0097 — TRUST G04-A1-LAB-03 explicit synthetic scope binding (CI PENDING)
- Base `develop@3414cb35e4039f13feda90830e6a816b226ce3ab`. CI 45371435583 observed completed/success; lab job 138366401968 success (50 tests in 0.897s), browser job 138366402674 success. Core job 138366402894 success: 2026-11-24T10:06:12.1054236Z HANDOFF_POLICY_PASS audited_commits=1 both_files_updated=true; 2026-11-24T10:06:58.0026916Z Ran 356 tests in 30.752s; 2026-11-24T10:07:05.1772835Z WORK03B_R1C_BOUND_LEASE_RECOVERY_E2E_PASS bound_checkpoint=true independent_agents=true fencing_rekey=true secret_replay_denied=true memory_offline=true synthetic_only=true; 2026-11-24T10:08:03.4565873Z WORK02D_FULL_MCP_REAL_MEM0_E2E_PASS mcp_stdio=true rest_auth=true postgres=true mem0_oss=true ollama_embed=true project_denied=true revocation=true intruder_denied=true synthetic_only=true. [Implementation report](work03b/G04_A1_LAB_03_SCOPE_BINDING.md).
- Existing lab extended with fresh signed identity -> principal -> explicit active organization AND project memberships, topology checks, version/freshness/retired-row safeguards, no resource grants. Three fictitious organizations. LAB-02 key-snapshot lifetime and post-directory recheck reinforced. 23 new tests, 73 expected lab tests; new CI PENDING. No DB/runtime/API/MCP, real tenancy, deployment, LEARN, main or production changes. Original oracles unchanged, E1_DATA_READY REVIEW_REQUIRED. NEXT verify all jobs and record result before further scope. Both handoffs updated.

---

## SI-MH-0098 — TRUST G04-A1-LAB-04 synthetic resource authorization (CI PENDING)
- Base `develop@daab717b743f347e8c51f168b6038bf20d80b2ea`. CI 45372048743 completed/success: core job 138368509061 356 tests in 21.771s, HANDOFF_POLICY_PASS, WORK03B_R1C_BOUND_LEASE_RECOVERY_E2E_PASS, WORK02D_FULL_MCP_REAL_MEM0_E2E_PASS; lab job 138368509482 73 tests in 0.767s; browser job 138368509478 E1_04_BROWSER_SMOKE_PASS. Prior publication transient updateRefs error recovered by verifying commit and retrying expected parent without force.
- [Implementation and limits](work03b/G04_A1_LAB_04_RESOURCE_AUTHORIZATION.md). Existing lab extends verified credential -> principal -> org/project -> resource/action/purpose decision, exact allowlist, deny default, freshness, revoked grant and lineage checks, revalidation and non-capability result. 25 new tests, 98 expected lab; CI PENDING. No real execution, DB/runtime/API/MCP, provider, deployment, LEARN/main, approval or DONE changes. Original 28 oracles unchanged; E1_DATA_READY REVIEW_REQUIRED. Next verify CI and delimit vertical integration, no endless isolated lab extensions. Both handoffs updated.

---

## SI-MH-0099 — TRUST G04-A1 verified closure; G04-A2-LAB-01 decision packet
- Base `develop@fd7903da5af80fbefebbdcdd0592e2cadcd4540b`. CI 45374656422 SUCCESS all 3 jobs: 356 core (27.066s), 98 A1 (0.926s), browser, handoff and real synthetic MCP/REST/Mem0 and bound handoff recovery PASS. Close isolated A1 sequence; no G04 production or formal science promotion.
- Static audit all eight SQL migrations and actual project/bearer authorization: no RLS/policies/role creation in migrations; existing project grants and composite task FKs preserved. [G04-A2-LAB-01 decision packet](work03b/G04_A2_LAB_01_DECISION_PACKET.md) freezes disposable PostgreSQL 16 separate database, restricted direct-login roles, explicit persisted membership/resource/purpose grants, FORCE RLS and 16 DB_REAL_LAB test families. Existing schema/migrations/CI unchanged. No SQL run, tables, provider, deployment, LEARN/model/main changes. Prior approvals exclude new DB tables; explicit bounded approval requested. Original 28 G04 oracles unchanged, E1_DATA_READY REVIEW_REQUIRED. Next after authorization implement and verify isolated DB proof. Both handoffs updated; own CI pending.

---

## SI-MH-0100 — TRUST G04-A2-LAB-01 approved and implemented (CI PENDING)
- Base `develop@15f510418bfc788cc7c37d814d43ca2cb51f82b9`; operator explicitly approved SI-MH-0099 disposable synthetic PostgreSQL scope. CI 45375432132 SUCCESS. [Implementation](work03b/G04_A2_LAB_01_IMPLEMENTATION.md).
- New lab-only SQL, disposable PostgreSQL 16 runner, generated credentials, guard/marker, protected session_user binding, composite FKs, explicit resource grants, FORCE RLS, direct restricted login tests, 16 test families. Fourth isolated job appended to existing ci.yml; previous jobs and migrations unchanged. Actual DB execution NOT_RUN locally (tools unavailable); CI PENDING. No production, real accounts, DB migrations, runtime/API/MCP, LEARN/main or original oracle changes. E1_DATA_READY REVIEW_REQUIRED. NEXT inspect four jobs, fix failures, record exact evidence. Both handoffs updated.

---

## SI-MH-0101 — TRUST G04-A2-LAB-01 verified real PostgreSQL evidence
- Base `develop@958c486d59a9524250eade6856a6840bcd22d840`. [Evidence](work03b/G04_A2_LAB_01_VERIFIED_EVIDENCE.md): CI 45377653608, A2 job 138388097032 SUCCESS, PostgreSQL 16.16, guard PASS, 16/16 real DB test families (0.707s); A1 98/98 and browser PASS. Core job 138388097049: in_progress/PENDING at evidence publication; deterministic/real PostgreSQL suite step success.
- Verified prior jobs preserved, no existing migration/runtime changes. A2 lab DB proof only; original 28 G04 oracles unchanged, E1_DATA_READY REVIEW_REQUIRED. No real identity integration/deployment/LEARN changes. Next verify any pending Core result and delimit signed-identity-to-DB integration separately. Both handoffs updated; documentation-only commit CI pending.

---

## SI-MH-0102 — TRUST G04-A2-LAB-02 signed identity-to-DB integration (CI PENDING)
- Base `develop@ea242e2f73b508431e1f0a95b5ade5e9165a3481`. SI-MH-0100 CI 45377653608 SUCCESS all four jobs: 356 Core, 98 A1, 16 A2, browser and real synthetic integration PASS. [Integration contract](work03b/G04_A2_LAB_02_IDENTITY_DB_INTEGRATION.md).
- Existing disposable A2 lab only: signed RSA -> A1 principal resolver -> trusted provisioned DB login -> exact persisted identity recheck in RLS query. Read-only fresh connection, uniform deny, reverify and re-read; 13 new tests, 29 expected A2, CI PENDING. Fourth job installs existing pinned A1 deps; prior jobs, migrations, backend runtime and LEARN unchanged. No real account linking, external service, provider, production, original G04 oracle or E1 gate promotion. Next verify exact CI. Both handoffs updated.

---

## SI-MH-0103 — TRUST SEC-R security research and adversarial engineering proposal
- Base `develop@a476db6cef4fe5314f4aaf437e98a0c549a6f47d`. CI 45378895388 all four jobs SUCCESS: Core 356 (21.139s), A1 98 (0.777s), A2 29 (2.992s PostgreSQL 16.16), browser plus integration markers PASS; 483 total named tests, no production or formal oracle promotion. develop API protected=false, rulesets not audited.
- Operator requested deeper security research before further feature growth. [Research register and proposed gates](research/SI_MH_0103_TRUST_SECURITY_RESEARCH_ADVERSARIAL_PROGRAM.md): NIST, OWASP ASVS/Agentic, IETF OAuth, MCP, PostgreSQL, Zanzibar/Cedar/OpenFGA/SpiceDB/SPIFFE; eight preliminary risk hypotheses, especially direct DB login after external identity deletion and final-query revocation race; no exploit reproduced. Compare architectures using independent oracles, mutation/property/fuzz/race tests and AI-specific abuse tests. Recommend pausing MCP expansion for SEC-R0/R1 then isolated negative-first experiment; no real attacks, code, CI changes, deployment, production or LEARN edits. Original 28 G04 oracles unchanged, E1_DATA_READY REVIEW_REQUIRED. Own CI pending. Both handoffs updated.

---

## SI-MH-0104 — TRUST independent research A intake and source audit
- Base `develop@6fdefe5dff3e825db7b518c920835ecaaeec53a4`; SI-MH-0103 CI 45412560422 completed SUCCESS. Operator uploaded ten-page PDF (SHA-256 5b7c73f3492b9bfc00eb9c17b6fac6c80d429689394fe43b82a2d92adab2250b). [Audit and experiment proposal](research/SI_MH_0104_SEC_R_INDEPENDENT_RESEARCH_A_AUDIT.md).
- Reviewed all pages; selected primary sources verified, not all 45 refs or full methods. NIST 207A final replaces draft; RFC 9700 supplements older OAuth; PG16 docs pinned; distinguish Cedar/OpenFGA/SpiceDB consistency, AgentDojo, MPBench and MCP studies; ref 22 unavailable, ref 18 ACM denied but author abstract corroborated. No technology selection or independent pentest claim. No original PDF republished.
- Propose SEC-R2-X01 negative-first SR-F01/F02 in existing disposable lab with pre-registered revocation semantics, independent session/barriers and baseline evidence; NOT_RUN, no code/CI/runtime/LEARN/main changes or deployment. Original 28 G04 oracles unchanged, E1_DATA_READY REVIEW_REQUIRED. Next bounded operator approval; both handoffs updated, own CI pending.

---

## SI-MH-0105 — TRUST SEC-R2-X01 authorized baseline diagnostics (CI PENDING)
- Base `develop@0038c177f42b568d8b197dc2f33a25bb7155fc21`. Operator approved SI-MH-0104 SR-F01/F02 disposable laboratory only; no fixes or MCP. [Frozen protocol](research/SI_MH_0105_SEC_R2_X01_EXPERIMENT_PROTOCOL.md). SI-MH-0104 CI 45438968050 in_progress/PENDING; previous research CI success.
- Three diagnostic test methods appended to existing 29-test A2 suite; test-only helper observes real DB reads, independent committed revocation and deterministic barriers. F01 3 trials, F02 3 each at two barriers. Positive/unrelated controls, restoration, no payload mutation. Original enforcement and workflow unchanged, 32 expected A2 tests. CI pending; no observations claimed. No production, runtime, migration, MCP, LEARN or original oracle changes. Next record actual results before any mitigation. Both handoffs updated.

---

## SI-MH-0106 — TRUST SEC-R2-X01 observed evidence; stop for operator analysis
- Executed base `develop@054869d0fe134a6f25cdd45d97b9f60c612c8a9b`, CI 45439599363, A2 job 138606696905 SUCCESS, PostgreSQL 16.16, 32/32 in 5.789s; nine trials. [Evidence](research/SI_MH_0106_SEC_R2_X01_OBSERVED_EVIDENCE.md). SR-F01 REPRODUCED 3/3 signed DENY but existing/fresh restricted DB ALLOW after external identity deletion. SR-F02 early recheck DENY 3/3; late in-flight delivery ALLOW 3/3; all six new post-revocation reads DENY. Stronger delivery cutoff not adopted; mutation race NOT_RUN. No production exploit, credential theft or cross-tenant breach claimed.
- synthetic-signed-credentials (138606696798): completed/success; g04-a2-real-postgres-isolation (138606696905): completed/success; real-mcp-mem0 (138606697064): in_progress/PENDING; e1-04-offline-browser-smoke (138606697235): completed/success. Diagnostic CI PASS is not security PASS. Baseline enforcement/workflow verified unchanged, fixture restored, no corrective code, MCP, operational migrations, runtime, LEARN or main changes. Original 28 G04 oracles unchanged; E1_DATA_READY REVIEW_REQUIRED. NEXT operator evaluates F01 revocation and F02 in-flight semantics before remediation. Both handoffs updated; own docs-only CI pending.

---

## SI-MH-0107 — TRUST SEC-R1 revocation consistency decision packet
- Base `develop@306b03097c3934c9a1a02b5756c65b45fc851ffd`. CI 45439599363 and 45439918495 all four jobs SUCCESS; 356 Core + 98 A1 + 32 A2 each, integration/browser PASS. 18 diagnostic trials across two runs reproduce F01 and late F02, no new post-revoke reads allowed. No independent reviewer or SLA claim.
- [Research and proposed X02 contract](research/SI_MH_0107_SEC_R_REVOCATION_CONSISTENCY_DECISION_PACKET.md): RFC 7009/7662, PG16 RLS/isolation/locking/role management, Zanzibar/SpiceDB/OpenFGA primary sources; C0–C4 qualitative candidates. Proposed persistent principal lifecycle + version/fencing, R0 durable admission block and R1 verified containment completion; explicitly distinguish in-flight release, external receipt and future mutation commit. X02 candidate lab comparisons and eight test families NOT_RUN; explicit approval requested. No correction, runtime/DB/workflow/MCP/deployment/main/LEARN change. Original 28 G04 oracles unchanged, E1_DATA_READY REVIEW_REQUIRED. Own CI pending. Both handoffs updated.

---

## SI-MH-0108 — TRUST SEC-R2-X02 authorized initial candidate comparison (CI PENDING)
- Base `develop@de755f631dcdb0943befa26386d57a4b892faaf0`, operator approved SI-MH-0107. [Implementation and limits](research/SI_MH_0108_SEC_R2_X02_CANDIDATE_IMPLEMENTATION.md). Separate disposable C1/C2 schemas and restricted roles, persistent lifecycle/generation/NOLOGIN/session containment; C2 persistent release permits and controlled local byte sink. C0 preserved, two added test methods, 34 A2 expected. No operational changes.
- Partial X02 coverage: positive, revocation, selective scope, old MVCC session observation, replay/regrant, uncertain-delivery simulation, integrity. Actual process death/outage, exhaustive barriers, mutation and performance benchmark NOT_RUN. Trusted bootstrap only; no production broker or full gate claim. CI PENDING; inspect exact results. LEARN, main, MCP, runtime/migrations/workflow and original G04/E1 gates unchanged. Both handoffs updated.

---

## SI-MH-0109 — TRUST SEC-R2-X02 observed evidence (PARTIAL)
- Recorded 2026-12-04; execution 2026-11-24, `develop@3617e85b19ea530b532805ec912ec44c679d1024`, CI 45443794055 all four jobs SUCCESS: 356 Core, 98 A1, 34 A2 (7.383s), browser and integration PASS. [Evidence](research/SI_MH_0109_SEC_R2_X02_INITIAL_OBSERVED_EVIDENCE.md). Prior evidence publication blocked by call limit, now reconciled.
- Both candidates deny new signed/fresh login/existing fresh transaction, but old REPEATABLE READ snapshot ALLOW. C1 buffered release; C2 reserved cancellation/containment, R1 blocked on uncertain release, replay denied. 253.100ms single sample, not SLA. Full X02 gate NOT ACHIEVED. Docs only; C0/X01, Core, migrations, MCP, LEARN/main unchanged. Next X02B isolation/containment; no production. Both handoffs updated.

---

## SI-MH-0110 — TRUST X02B isolation/containment candidate (CI PENDING)
- Base `develop@429b1825102d3492a9aad0198eb681d2bdaa7894`. Operator requested continuation within approved X02. [Protocol](research/SI_MH_0110_SEC_R2_X02B_ISOLATION_CONTAINMENT_PROTOCOL.md). Four independent disposable candidate schemas: restrictive READ COMMITTED-only RLS, separate omitted-policy mutant, independent-connection release barrier and real lock timeout/closed connection. 4 new tests, 38 A2 expected; actual results pending. No C0/X01/C1/C2 enforcement changes, no workflow, runtime, migrations, MCP, main or LEARN edits.
- Partial experiment only; process death/cluster outage/cursor and exhaustive tests remain NOT_RUN; no full security gate or SLA. Original G04/E1 gates unchanged. Next verify exact CI and record actual evidence. Both handoffs updated.

---

## SI-MH-0111 — TRUST X02B observed evidence (PARTIAL)
- Executed `develop@4a90774ee54cd249aa0a4fe2a62b600e8e906bd2`, CI 47308731246, A2 job 144958295508 SUCCESS, PostgreSQL 16.16, 38/38 in 8.940s. [Evidence](research/SI_MH_0111_SEC_R2_X02B_OBSERVED_EVIDENCE.md). Restrictive isolation predicate blocks three non-RC modes; old RC transaction's new statement after R0 denied; omitted-policy mutant detected. Independent-connection admitted-release barrier, no premature R1/replay; actual lock timeout and closed connection fail closed. Individual timings only. Full security gate NOT ACHIEVED.
- real-mcp-mem0 144958294927 in_progress/PENDING; e1-04-offline-browser-smoke 144958295360 completed/success; synthetic-signed-credentials 144958295490 completed/success; g04-a2-real-postgres-isolation 144958295508 completed/success. C0/X01/C1/C2 preserved, no operational runtime/migration/MCP/workflow/LEARN/main changes. Pending actual process death/uncertain reconciliation, cursor and wider races, broader mutation/benchmark. No production approval; original G04/E1 gates unchanged. Both handoffs updated.

---

## SI-MH-0112 — TRUST X02C durable local delivery recovery (CI PENDING)
- Base `develop@54ef5a06203f2bc17af318962811916f8e663261`. Prior CI 47308731246/47309009216 all four jobs SUCCESS (356 Core/98 A1/38 A2 each, browser/integration). [Protocol](research/SI_MH_0112_SEC_R2_X02C_CRASH_RECOVERY_PROTOCOL.md). Four separate disposable schemas; actual spawned worker with durable claim, separate exclusive SQLite receipt, confirmed child exit, reconciliation/cancellation seal, idempotent retry and fail-closed missing sink. Three real kill checkpoints plus normal exit control, 42 expected A2 tests. Actual execution pending.
- Trusted supervisor/local synthetic sink only, no distributed exactly-once or actual supervisor crash recovery. No C0/X01/X02/X02B changes, workflow/runtime/migrations/MCP/LEARN/main unchanged. Full X02 gate open; original G04/E1 unchanged. Both handoffs updated.

---

## SI-MH-0113 — TRUST X02C observed evidence (PARTIAL)
- Executed `develop@12f161e1e5abc21cdb44e87509a947e64697d55c`, CI 47310085388, A2 job 144962908018 SUCCESS, PostgreSQL 16.16, 42/42 in 14.158s. [Evidence](research/SI_MH_0113_SEC_R2_X02C_OBSERVED_EVIDENCE.md). Three actual worker kills (-9), one normal exit; cancellation before/uncommitted sink (0 bytes), delivered after commit/normal (18 bytes each), one receipt each. New admission, premature R1 and replay denied, missing sink blocked, retry idempotent, unrelated/integrity PASS. Local trusted supervisor/SQLite sink only; injected cross-store interruption not actual supervisor crash. Full X02 gate NOT ACHIEVED.
- g04-a2-real-postgres-isolation 144962908018 completed/success; real-mcp-mem0 144962908303 in_progress/PENDING; synthetic-signed-credentials 144962908354 completed/success; e1-04-offline-browser-smoke 144962908488 completed/success. No operational changes, MCP/LEARN/main unchanged; original G04/E1 gates unchanged. Next buffered cursor/scope-level containment and remaining acceptance gaps; no production. Both handoffs updated.

---

## SI-MH-0114 — TRUST X02D scope and buffered data (CI PENDING)
- Base `develop@71e2d4903e67a93d730f1bc47df83c7dae44106f`. CI 47310085388/47310375953 all jobs SUCCESS, 356 Core/98 A1/42 A2 each; X02C replicated. [Protocol](research/SI_MH_0114_SEC_R2_X02D_SCOPE_BUFFER_PROTOCOL.md). Four isolated candidate tests: holdable cursor/client buffer observation, exact resource epoch/cancellation, independent release barrier, uncertain scope containment. 46 expected A2, actual CI pending.
- Conservative scope R1 waits for all principal DB sessions plus target permits; unrelated grant remains active, no automatic session kill. No durable X02C integration or full scope guarantee. C0/X01/X02/B/C, Core/migrations/workflow/MCP/LEARN/main unchanged; original gates unchanged. Both handoffs updated.

---

## SI-MH-0115 — TRUST X02D observed evidence (PARTIAL)
- Executed `develop@0c4b052c7442b2fe269ed5aeeeb8e9e7a62f62d6`, CI 47311675814, A2 job 144968355123 SUCCESS, PostgreSQL 16.16, 46/46 in 10.678s. [Evidence](research/SI_MH_0115_SEC_R2_X02D_OBSERVED_EVIDENCE.md). Holdable cursor/client buffer retained old data after scope R0, fresh target denied and unrelated memory allowed. R1 waits for direct session closure; exact scope cancellation, regrant epoch, independent release ordering and uncertain-scope fail-closed verified. 7.445 ms single sample, not SLA. Full X02 gate NOT ACHIEVED.
- real-mcp-mem0 144968354859 in_progress/PENDING; synthetic-signed-credentials 144968354997 completed/success; e1-04-offline-browser-smoke 144968355021 completed/success; g04-a2-real-postgres-isolation 144968355123 completed/success. Scope fixture uses volatile sink and conservatively waits for all principal DB sessions; no integrated X02C durable scope recovery or auth-in-progress race proof. No operational changes, MCP/LEARN/main unchanged. Next consolidate acceptance matrix and test bounded integrated candidate; no production. Both handoffs updated.

---

## SI-MH-0116 — TRUST X02E integrated scope and durable recovery (CI PENDING)
- Base `develop@2f031e1b860f639a710e68c0c785dc85c0a1122e`, prior CI 47311675814 all four jobs SUCCESS (356 Core,98 A1,46 A2, browser/integration). [Protocol and acceptance matrix](research/SI_MH_0116_SEC_R2_X02E_INTEGRATED_CANDIDATE.md). Four new tests: actual target worker kills before/after durable receipt while unrelated memory completes; exact bound receipt/retry/regrant; stale epoch independent oracle and separate stale authority view injection. 50 expected A2, CI pending.
- Fixed synthetic fixture, trusted local supervisor, no distributed recovery or generalized full-principal proof; conservative direct-session R1 and remaining finite gate blockers documented. Original variants, runtime/migrations/workflow/MCP/LEARN/main unchanged, G04/E1 gates unchanged. Both handoffs updated.

---

## Modelo para cada NOVA entrada
### SI-MH-XXXX — [WORK / checkpoint]
- Data UTC e Africa/Maputo; estado declarado: DECISÃO, PROPOSTA, IMPLEMENTADO, VALIDADO, FALHOU ou BLOQUEADO.
- Objetivo / motivo / âmbito.
- Antes: branch e HEAD verificado.
- Alterações: ficheiros, migrations, testes, mudanças funcionais, documentação e restrições.
- Evidências: commit(s), PR, CI run(s), comandos (sem segredos), PASS/FAIL/SKIP e ambiente.
- Decisões oficiais distintas de recomendações e hipóteses.
- Riscos/limites, não alterado, rollback e próximo passo exato.
- Se uma execução ainda estiver pendente, nova adenda SI-MH-XXXX registra resultado; nunca editar o registro antigo como se fosse originalmente PASS.

