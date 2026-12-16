# 15-day execution plan

Development days begin only on the user's instruction; calendar dates are not assumed. Initialization does not count as Day 1. All days are **Not started**. If approval or access blocks cloud work, continue local deliverables and keep deployment incomplete.

## Day 1 — Foundation
- Objective/deliverables and tasks: Create uv/FastAPI and Vite/React projects; health endpoint, environment validation and frontend API health display.
- Azure concepts: Hosting boundaries (design only).
- Acceptance: Health returns 200; UI displays API result; backend test and frontend build pass.
- Actual progress: Not started.
- Blockers: Prior day acceptance gates pending.
- Next steps: Await Day 1 instruction, then implement foundation.

## Day 2 — Provider interface
- Objective/deliverables and tasks: Define completion/usage types; mock and compatible provider adapter; errors, timeouts and bounded retries.
- Azure concepts: Key Vault/managed identity configuration boundaries.
- Acceptance: Mock success, timeout, rate-limit and unknown-usage tests pass without paid calls.
- Actual progress: Not started.
- Blockers: Prior day acceptance gates pending.
- Next steps: Baseline routing after this day's acceptance.

## Day 3 — Baselines and cost
- Objective/deliverables and tasks: Implement always-small/large routing, Decimal cost calculator and request persistence.
- Azure concepts: Azure SQL versus local SQLite.
- Acceptance: Strategy choice and known/unknown usage costs pass fixture tests; persisted request can be read.
- Actual progress: Not started.
- Blockers: Prior day acceptance gates pending.
- Next steps: Dataset CRUD after this day's acceptance.

## Day 4 — Evaluation datasets
- Objective/deliverables and tasks: Implement question CRUD/search, schemas, versioned import/export and split metadata.
- Azure concepts: SQL transactions and migrations.
- Acceptance: CRUD API and adapter tests pass; invalid imports roll back; historical snapshots stay unchanged.
- Actual progress: Not started.
- Blockers: Prior day acceptance gates pending.
- Next steps: Evaluation runner after this day's acceptance.

## Day 5 — Evaluation runner
- Objective/deliverables and tasks: Run datasets outside UI; deterministic rubric grading and per-question/aggregate results.
- Azure concepts: Blob report storage design.
- Acceptance: Fixture run is reproducible; failures are explicit; both baselines compare on the same snapshot.
- Actual progress: Not started.
- Blockers: Prior day acceptance gates pending.
- Next steps: Rules and escalation after this day's acceptance.

## Day 6 — Rules and escalation
- Objective/deliverables and tasks: Add complexity rules, configurable thresholds, escalation and provider fallback explanations.
- Azure concepts: Application Insights and correlation design.
- Acceptance: Routing/fallback tests cover limits and failures; every attempt contributes known cost.
- Actual progress: Not started.
- Blockers: Prior day acceptance gates pending.
- Next steps: Dashboard after this day's acceptance.

## Day 7 — Dashboard and evaluation UI
- Objective/deliverables and tasks: Build analytics shell and searchable Evaluation Set page with editing/import/export/run/details.
- Azure concepts: Static Web Apps hosting design.
- Acceptance: Critical UI component tests pass; user can create a question, run fixtures and inspect results.
- Actual progress: Not started.
- Blockers: Prior day acceptance gates pending.
- Next steps: Ingestion after this day's acceptance.

## Day 8 — Document ingestion
- Objective/deliverables and tasks: Add PDF/TXT/DOCX parsing, source metadata, chunking and repeat-safe ingestion.
- Azure concepts: Blob, Functions and Storage Queues boundaries.
- Acceptance: Fixtures for all formats produce traceable chunks; bad files and duplicate ingestion are handled.
- Actual progress: Not started.
- Blockers: Prior day acceptance gates pending.
- Next steps: Retrieval after this day's acceptance.

## Day 9 — Retrieval and citations
- Objective/deliverables and tasks: Add embeddings, Chroma retrieval, grounded generation and context-aware route inputs.
- Azure concepts: Azure AI Search adapter design.
- Acceptance: Known document queries retrieve expected sources; citations resolve; empty retrieval is explicit.
- Actual progress: Not started.
- Blockers: Prior day acceptance gates pending.
- Next steps: Classifier after this day's acceptance.

## Day 10 — Classifier and RAG evaluation
- Objective/deliverables and tasks: Train a simple complexity classifier on dev data; calibrate thresholds; add RAG scoring.
- Azure concepts: Azure ML alternatives discussion only if needed.
- Acceptance: Held-out leakage checks pass; compare strategies with frozen configs; RAG score fixtures pass.
- Actual progress: Not started.
- Blockers: Prior day acceptance gates pending.
- Next steps: Analytics hardening after this day's acceptance.

## Day 11 — Analytics and caching
- Objective/deliverables and tasks: Add cache, historical metrics, savings, latency percentiles, RAG and release history views.
- Azure concepts: Managed Redis and Cosmos event adapters.
- Acceptance: Cache keys isolate config/context; aggregates match fixture totals; baseline labels are visible.
- Actual progress: Not started.
- Blockers: Prior day acceptance gates pending.
- Next steps: Security and CI after this day's acceptance.

## Day 12 — Security and CI
- Objective/deliverables and tasks: Implement auth boundary, redaction, CORS, deterministic CI and reproducible build.
- Azure concepts: Entra ID, Managed Identity, Key Vault, Monitor.
- Acceptance: Unauthorized access fails; sensitive text stays out of logs; CI test/build gates pass.
- Actual progress: Not started.
- Blockers: Prior day acceptance gates pending.
- Next steps: Deployment preparation after this day's acceptance.

## Day 13 — Deployment preparation
- Objective/deliverables and tasks: Write minimal Bicep and GitHub Actions deployment; prepare approved-cost proposal and cleanup.
- Azure concepts: App Service, Azure SQL, Blob, SWA; Cosmos if justified.
- Acceptance: IaC validates with available tooling; subscription/prices checked; exact deployment awaits explicit approval.
- Actual progress: Not started.
- Blockers: Cloud access/budget approval and prior acceptance gates pending.
- Next steps: Approved deployment after this day's acceptance.

## Day 14 — Deployment and targeted labs
- Objective/deliverables and tasks: Deploy approved scope; verify telemetry; perform selected disposable labs or document design exercises.
- Azure concepts: APIM, Event Grid, Service Bus, slots, Front Door, VM/SQL VM, networking, WebJobs, import/export.
- Acceptance: Approved deployment smoke test passes or is explicitly blocked; every lab has evidence/status/cost/cleanup.
- Actual progress: Not started.
- Blockers: Cloud access/budget approval and prior acceptance gates pending.
- Next steps: Release evidence after this day's acceptance.

## Day 15 — Final evaluation and demo
- Objective/deliverables and tasks: Run frozen held-out comparison within approved model budget; complete README/demo and interview notes.
- Azure concepts: Cost review and approved cleanup.
- Acceptance: Quality gates and deployed smoke checks pass; report quality/cost/latency with sample sizes; limitations disclosed.
- Actual progress: Not started.
- Blockers: Cloud access/budget approval and prior acceptance gates pending.
- Next steps: Next iteration after this day's acceptance.

