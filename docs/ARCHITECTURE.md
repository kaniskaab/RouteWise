# Initial architecture

## Request path
React dashboard -> FastAPI API/auth -> routing service -> provider adapter -> response plus usage. Analytics computes estimated cost from a versioned price snapshot and writes structured request events through repositories. Correlation IDs connect API, provider and persistence observations.

## Module ownership
| Module | Responsibility |
| --- | --- |
| api | HTTP validation, authentication boundary and service calls |
| providers | Common request/response/usage types, provider adapters and error normalization |
| routing | Strategy selection, complexity features, classifier and escalation |
| evaluation | Dataset versions, run orchestration, grading and comparisons, callable outside HTTP |
| rag | Ingestion, chunks, embedding, retrieval and citation validation |
| analytics | Decimal costs, baseline comparisons and aggregate metrics |
| persistence | Repository interfaces, transactions, migrations and storage adapters |
| jobs | Ingestion/evaluation background tasks with idempotency |
| observability | Redacted structured logs, timing and correlation |

## Storage and deployment direction
SQLite and local document storage first; Chroma for vectors. Azure SQL holds datasets/runs and structured application records; Cosmos is the planned request-event adapter; Blob holds uploads/reports; AI Search replaces cloud vector retrieval when feasible. Keep the extra cloud adapters separate from the local demo critical path.
A single API hosting unit and separately hosted React bundle are the initial deployment shape. App Service/Static Web Apps are candidate targets, subject to current eligibility and price verification before approval. Functions and queues are introduced only for a real background-job boundary.

## Key contracts to define during implementation
A normalized completion includes text, model/provider identity, token usage (including unknown usage), latency and errors. A route decision records strategy/version, selected model, reason and escalation/fallback chain. An evaluation run freezes dataset, strategy, model and pricing versions. Source chunks carry document ID, location and retrieval score.
As of 2026-12-17, health and provider contracts exist with 12 passing backend tests. Provider classes are not yet connected to an HTTP completion endpoint. Route decisions, evaluation, RAG and persistence remain planned.

## Implemented Day 3 path
React on Static Web Apps -> HTTPS GET /health -> FastAPI on Linux App Service F1 -> typed JSON response. VITE_API_BASE_URL is embedded at build time; ROUTEWISE_WEB_ORIGIN uses the frontend hostname for CORS. Production configure_telemetry initializes Azure Monitor before FastAPI construction and exports to workspace-backed Application Insights. Bicep defines five resources; publication is manual CLI and GitHub Actions provides CI only. The maintained runbook is in README.

