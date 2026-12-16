# Product and acceptance scope

RouteWise chooses an LLM using request complexity, estimated quality, latency and cost, and explains its choice. Success is a reproducible demo comparing strategies on the same versioned evaluation set, with grounded RAG answers and transparent estimated costs.

## Required capabilities
- Providers: replaceable OpenRouter/compatible adapters, small/large models, usage reporting, timeouts, errors and fallback.
- Routing: always-small/large baselines, rules, classifier and confidence escalation, recorded reasons.
- Evaluation: question CRUD/search, categories/difficulty/tags, expected answers/rubrics, versioned imports/exports, dev/held-out splits, strategy runs, per-question and aggregate results, regression gates.
- RAG: PDF/TXT/DOCX ingestion, chunks/embeddings, local vector search, source metadata, citations and context-aware routing; cloud retrieval adapter later.
- Dashboard: request/token/cost/savings metrics, model mix, escalation, cache hits, latency, quality, logs, routing explanations, RAG metrics and release history.
- Dedicated Evaluation Set page: searchable table, add/edit/delete, import/export, execute runs and detailed results.

## Demo acceptance
Run identical versioned questions against baseline and routing strategies; show quality/cost/latency tradeoffs and failures, then upload a document and trace a cited answer to a source. Report measured usage separately from estimated price and real billing. Public deployment requires authentication, cost approval and a smoke test.

## Boundaries
One modular backend; no premature microservices. Azure breadth includes explicitly labeled learning exercises; not every service must be deployed. No arbitrary savings or quality claims before experiments. All features are currently planned.

