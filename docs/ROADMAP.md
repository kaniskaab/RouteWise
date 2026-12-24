# RouteWise — end-to-end execution roadmap

Revised 2026-12-16 with the user's authorization. Day 1 is complete per user report and earlier checks. As of 2026-12-17, Day 2 has 12 passing backend tests and Day 3 deployment is user-reported complete. Infrastructure and packaging were independently checked; actual billing and final release/CI evidence remain follow-ups.

## How we work
- The user implements; Codex provides follow-alongs and reviews. This revision changes planning only.
- Each numbered target is a separate checkpoint. Present one target at a time with purpose, files/code, commands, tests, expected result, learning notes and next step.
- A day is a planning bucket, not a fixed time promise. Stop at a verified checkpoint and carry unfinished targets forward. Do not compress required Azure coverage to hit Day 15.
- Every original Azure concept is mandatory. Hands-on application integration or a focused end-to-end lab counts; reading/design alone is preparation, not completed coverage.
- Prefer a working local slice first, followed promptly by its approved cloud deployment. Target first deployed health on Day 3; no real model endpoint is exposed before authentication.
- Before each cloud/lab target: verify current subscription/SKU/runtime/region support and costs, prepare scoped cleanup and obtain explicit approval. Approval to revise this plan does not authorize provisioning.
- Every completed target records actual date, test/demo evidence, limitations and the functions to review in the private learning log. Never infer understanding from passing tests.
- If time is tight, simplify presentation and advanced AI sophistication first. Do not remove listed product requirements silently; explicitly track anything deferred.
- Targets 12–14 carry higher infrastructure risk. Reassess after Days 4, 8 and 11 using actual effort and spend. Keep Day 15 for verification; extend the schedule if needed.

## Progress tracking
Use status: Not started / In progress / Blocked / Verified. For each target, append actual result, date and evidence when available. A cloud-dependent target stays blocked if approval/access is unavailable even if its local portion works.
Required Azure evidence is mapped in [AZURE-LEARNING.md](AZURE-LEARNING.md).

## Day 1 — Local foundation

Actual progress: Complete — user reported Day 1 done; health tests and frontend lint/build passed in the earlier review.

| Target | End-to-end outcome | Implementation steps | Acceptance evidence |
| --- | --- | --- | --- |
| 1A | See API health in React | Start the API and frontend; render loading, success and failure states. | Health returns 200; browser displays the result and recovers after API restart. |
| 1B | Reproduce the foundation | Validate environment settings and run backend tests plus frontend lint/build. | Checks pass; configuration errors are explained rather than silently ignored. |

Azure concepts: Hosting boundaries: browser assets versus a server process.

Blockers/dependencies: None reported.

Next step: Finish the existing Day 2 follow-along.

## Day 2 — Provider contract — finish current follow-along

Actual progress: Verified on 2026-12-17 for the user-written provider slice: 12 backend tests passed, including the corrected factory test. No live provider call verified.

| Target | End-to-end outcome | Implementation steps | Acceptance evidence |
| --- | --- | --- | --- |
| 2A | Run the mock through the shared interface | Create completion/message/usage types and a mock; call it through a test. | Deterministic response returned; unknown usage stays null. |
| 2B | Run the HTTP adapter against simulated providers | Add validated config, factory, timeouts, bounded retries and per-attempt records. | Success, timeout, rate limit, exhausted retries, malformed response and missing-usage tests pass without paid calls. |

Azure concepts: Key Vault and Managed Identity boundaries introduced here; hands-on verification is target 4B.

Blockers/dependencies: No blocker for offline provider acceptance; live-provider behavior remains unverified.

Next step: Preserve the provider interface for Day 4 after deployment.

## Day 3 — First deployed health flow

Actual progress: Completed per user report on 2026-12-17. Five-resource deployment and ZIP/test checks independently verified; hosted website confirmed working by the user. Telemetry completion is user-reported without query output independently reviewed. Actual billing, release commit and latest CI evidence remain follow-ups.

| Target | End-to-end outcome | Implementation steps | Acceptance evidence |
| --- | --- | --- | --- |
| 3A | Prepare a reproducible deployment | Use Azure CLI to inspect subscription eligibility; draft minimal Bicep, exact region/SKU cost proposal and cleanup. Add GitHub Actions tests/build. | CI checks pass and a concrete deployment proposal is ready; no provisioning before approval. |
| 3B | Open the deployed health page | After approval, deploy FastAPI to App Service and React to Static Web Apps; configure origins and basic Application Insights telemetry. | Browser calls the deployed API successfully; locate its request telemetry; record URLs and deployment revision. |

Azure concepts: App Service, Static Web Apps, GitHub Actions CI/CD, Bicep, Azure CLI, Application Insights.

Blockers/dependencies: Five-resource deployment explicitly approved and deployed using student credits. Actual cost calculation deferred at user request until billing data arrives.

Next step: User commits the release and confirms latest CI; begin Day 4 only on instruction. Retain the demo and later review actual costs.

## Day 4 — Sign in and submit one prompt

Actual progress (2026-12-24): Complete per user report. Hosted authentication, protected mock completions and Key Vault denied-then-allowed access were confirmed earlier; the user now reports alert email delivery, restored secret access and a disabled rule. Source confirms alertEnabled=false. Live alert/email evidence was not independently inspected; automatic resolution remains unverified. Last independent backend run on 2026-12-22: 35 passed, one warning.

| Target | End-to-end outcome | Implementation steps | Acceptance evidence |
| --- | --- | --- | --- |
| 4A | Protect the completion flow | Add a small prompt form and completion endpoint backed by the mock; use Entra ID sign-in and validate API token audience/issuer. | Signed-in user receives mock output; missing/invalid token fails; backend validates authorization independently of the UI. |
| 4B | Read a secret without embedding Azure credentials | Enable API Managed Identity, grant minimal Key Vault access and read a harmless test secret; configure an Azure Monitor alert and trigger a controlled error. | Identity-based access succeeds; denied access and alert evidence are recorded; no secret or prompt in logs. A real provider call needs separate approval. |

Azure concepts: Microsoft Entra ID, Managed Identity, Key Vault, Azure Monitor; extend Application Insights.

Blockers/dependencies: Vault scope approved on 2026-12-21; alert/action-group and controlled-setting-change scope approved on 2026-12-22. Both exercises are user-reported complete. Automatic alert resolution, latest remote CI and actual billing remain evidence follow-ups; no Day 5 database provisioning is authorized yet.

Next step: Day 5, create an evaluation question through the protected UI/API and persist it locally, then review Azure SQL costs before cloud provisioning. Keep the mock provider default and the lab alert disabled.

## Day 5 — Save and manage evaluation questions

Actual progress: Not started

| Target | End-to-end outcome | Implementation steps | Acceptance evidence |
| --- | --- | --- | --- |
| 5A | Create a question and see it after refresh | Build SQLAlchemy/Alembic repository and minimal Evaluation Set table/form; test locally, then use approved Azure SQL. | Create/read/update/delete and search work through browser/API/database; restart preserves records; unauthorized access fails. |
| 5B | Round-trip a versioned dataset | Add tags, category, difficulty, rubric, expected answer, dev/held-out split and versioned import/export. | Export then import preserves data; malformed import rolls back; old snapshots survive later edits. |

Azure concepts: Azure SQL Database, migrations, data import/export.

Blockers/dependencies: Database approval and previous authentication target.

Next step: Evaluate a tiny frozen dataset.

## Day 6 — Run and export a baseline evaluation

Actual progress: Not started

| Target | End-to-end outcome | Implementation steps | Acceptance evidence |
| --- | --- | --- | --- |
| 6A | Compare two baselines | Implement always-small/large strategies and Decimal costs; execute a tiny fixed dataset outside the UI and from its Run button. | Per-question and aggregate quality/latency/cost results appear; all attempts count, unknown stays unknown and baseline assumptions are explicit. |
| 6B | Download a report and regenerate it with a WebJob | Store report in Blob Storage and expose authorized download. Run a small report-generation task as a triggered WebJob on a verified supported App Service configuration. | Download matches run/version; WebJob output and logs are observed; record its hosting/lifecycle tradeoffs and cleanup. |

Azure concepts: Blob Storage, WebJobs comparative hands-on exercise.

Blockers/dependencies: Approved storage; verify WebJobs runtime/hosting support and cost before the exercise.

Next step: Introduce durable asynchronous work.

## Day 7 — Upload TXT and observe asynchronous processing

Actual progress: Not started

| Target | End-to-end outcome | Implementation steps | Acceptance evidence |
| --- | --- | --- | --- |
| 7A | Upload a document | Add authenticated TXT upload to Blob with a document/status record; submit an ingestion message to Storage Queues. | UI shows uploaded/queued status; ownership and size validation work. |
| 7B | Process the queue with a Function | Use Azure Functions to consume the queue, produce source-tagged chunks and update status. | UI reaches processed or failed; duplicate delivery is idempotent; poison-message/failure handling and logs are demonstrated. |

Azure concepts: Azure Functions, Azure Storage Queues, Blob Storage.

Blockers/dependencies: Approved Function/queue resources and chosen hosting runtime.

Next step: Extend formats and event-driven ingestion.

## Day 8 — Ingest PDF/DOCX through storage events

Actual progress: Not started

| Target | End-to-end outcome | Implementation steps | Acceptance evidence |
| --- | --- | --- | --- |
| 8A | Parse each required format | Add PDF and DOCX fixtures to the existing ingestion path; preserve document/page or section metadata. | TXT/PDF/DOCX each yield traceable chunks; corrupt files show a recoverable failure. |
| 8B | Trigger ingestion from a Blob event | Connect Event Grid Blob events to the existing ingestion path; choose one enqueue owner to avoid duplicate submissions. | One upload reaches processed via the event path; replaying the event creates no duplicate chunks; failed delivery is observable. |

Azure concepts: Azure Event Grid; compare event notification with a work queue.

Blockers/dependencies: Event subscription approval and duplicate-delivery strategy.

Next step: Answer questions over ingested documents.

## Day 9 — Ask a document question with citations

Actual progress: Not started

| Target | End-to-end outcome | Implementation steps | Acceptance evidence |
| --- | --- | --- | --- |
| 9A | Retrieve locally and show the source | Add embeddings and Chroma retrieval behind an interface; show a cited answer/source panel for a known document. | Expected chunk is retrieved; citations resolve; empty results and unauthorized document access are handled. |
| 9B | Run the same flow using Azure AI Search | Create the approved index and retrieval adapter; run fixed retrieval/citation checks and record RAG metrics. | Cloud path retrieves the expected source and produces a grounded answer; compare it with the local fixture. Live embedding/generation calls require approved budget. |

Azure concepts: Azure AI Search; Blob-to-index lifecycle.

Blockers/dependencies: Search/embedding budget and resource eligibility.

Next step: Compare routing behavior and durable evaluation jobs.

## Day 10 — Explain route decisions and recover evaluation jobs

Actual progress: Not started

| Target | End-to-end outcome | Implementation steps | Acceptance evidence |
| --- | --- | --- | --- |
| 10A | Compare rules and escalation | Add rules, confidence threshold/escalation and provider fallback to the evaluation flow; include retrieved-context signals. | UI shows choice/reason/attempt chain; fixtures prove bounded escalation/fallback and correct cost aggregation. |
| 10B | Complete and recover a Service Bus evaluation job | Use a small evaluation workload with Service Bus; implement idempotency, acknowledgment and failure/dead-letter handling. | Run finishes through a worker; induce a failure, inspect dead-letter state and recover it without duplicate results. |

Azure concepts: Azure Service Bus; explicit comparison with Storage Queues and Event Grid.

Blockers/dependencies: Approved messaging tier; no migration of all ingestion work just to use another service.

Next step: Make request history and cache behavior visible.

## Day 11 — Inspect request history and repeat a cached request

Actual progress: Not started

| Target | End-to-end outcome | Implementation steps | Acceptance evidence |
| --- | --- | --- | --- |
| 11A | Trace a request into Cosmos DB | Persist redacted request events with correlation IDs and a deliberate partition key; show history/model distribution/latency/usage in React. | Submit one request and find its event in UI and telemetry; no prompt/document body is stored by default. |
| 11B | Demonstrate managed Redis caching | Add configuration/context/user-safe cache keys and expiry; show cache-hit metrics and clearly labeled estimated savings. | Second eligible request hits cache; changed context/config/user cannot receive an incorrect cached answer; outage has a defined fallback. |

Azure concepts: Azure Cosmos DB, Azure Managed Redis (verify current offering/SKU).

Blockers/dependencies: Both services need approved cost/eligibility review.

Next step: Exercise the API boundary and private networking.

## Day 12 — Control API traffic and prove private access

Actual progress: Not started

| Target | End-to-end outcome | Implementation steps | Acceptance evidence |
| --- | --- | --- | --- |
| 12A | Call the API through API Management | Configure approved APIM with auth/policy and throttling; route a test client through it while retaining backend token validation. | Valid request succeeds; invalid auth fails; controlled excess traffic is throttled; trace the gateway request. |
| 12B | Reach a private resource from an approved VM | Create an isolated VNet/NSG/VM lab and a Private Endpoint/private DNS path to a disposable data resource; configure required backend VNet integration if exercised. | Allowed client reaches the resource using private resolution; disallowed path fails; explain inbound private endpoint versus outbound integration; record cleanup. |

Azure concepts: Azure API Management, Virtual Machines, Private Endpoints, VNet/NSG/DNS networking.

Blockers/dependencies: Potentially costly SKUs; exact supported network topology and cleanup must be approved.

Next step: Reuse the approved lab only if retained under its budget.

## Day 13 — Restore data on SQL VM and exercise edge delivery

Actual progress: Not started

| Target | End-to-end outcome | Implementation steps | Acceptance evidence |
| --- | --- | --- | --- |
| 13A | Import a small dataset into SQL Server on an Azure VM | Use a supported approved SQL Server VM image/configuration; export a tiny non-sensitive dataset and import/query it; compare operations with Azure SQL. | Row count and representative values match; explain patching/backups/licensing responsibilities; remove lab resources after approval. |
| 13B | Load the frontend through Front Door/CDN | Configure approved Front Door edge delivery for static content; explicitly avoid caching authenticated API/document responses. | Frontend loads through edge; verify a static cache/header observation and API exclusion; capture health/configuration evidence. |

Azure concepts: SQL Server on an Azure VM, data import/export, Azure Front Door/CDN.

Blockers/dependencies: VM/image/license costs and edge-service eligibility; do not retain lab infrastructure without budget.

Next step: Close remaining feature comparisons and practice release rollback.

## Day 14 — Evaluate a classifier and rehearse a safe release

Actual progress: Not started

| Target | End-to-end outcome | Implementation steps | Acceptance evidence |
| --- | --- | --- | --- |
| 14A | Compare the classifier on frozen data | Train a simple classifier using dev data, calibrate thresholds, keep held-out separate, and compare all strategies; expose quality/RAG/regression results and release history. | No split leakage; configured quality gates execute; reports disclose failures, sample size, estimated cost and latency. Simplify presentation before cutting Azure coverage. |
| 14B | Deploy to a slot, verify, swap and roll back | After checking plan support/cost, deploy a harmless release to an App Service staging slot; use CI/CD and exercise rollback with migration compatibility considered. | Slot smoke tests pass; swap and rollback restore the expected release; record any outstanding regression or coverage gaps. |

Azure concepts: Deployment slots, GitHub Actions CI/CD, Application Insights/Monitor.

Blockers/dependencies: Slot-capable plan approval and classifier/evaluation data quality.

Next step: Use Day 15 for acceptance and outstanding work, not new service introductions.

## Day 15 — Verify the deployed demo and all Azure evidence

Actual progress: Not started

| Target | End-to-end outcome | Implementation steps | Acceptance evidence |
| --- | --- | --- | --- |
| 15A | Run the complete demo and regression suite | Sign in, manage/import questions, run comparisons, upload documents, retrieve cited answers, inspect history/cache/costs and download a report. | Relevant unit/API/adapter/UI tests and deployed smoke checks pass; all required Azure ledger entries have verified evidence or remain explicitly incomplete. |
| 15B | Explain, review spend and clean up | Prepare a concise demo/interview walkthrough; review bills versus estimates; inventory resources and execute only approved cleanup. | Each Azure concept can be explained from its actual exercise; record remaining resources/costs, known limits, cleanup evidence and outstanding targets. |

Azure concepts: All-service evidence review, monitoring, cost review and safe cleanup.

Blockers/dependencies: Any earlier incomplete target carries forward; Day 15 is not an automatic completion claim.

Next step: Extend the schedule if required; do not silently drop required Azure coverage.

