# Decisions

## 2026-12-24 — Retain the alert lab disabled

Deploy the log alert and email action group through a separate template referencing the existing monitoring resources. Keep alertEnabled=false in its tracked parameter file after the exercise, so redeployment preserves the disabled state. Use environment input for the recipient rather than committing an email address. Public Application Insights resource IDs are inserted into the multiline query using format().

Treat alert condition, user response and rule enabled state as separate facts. Email delivery and disabled/restored behavior are user-reported; do not infer automatic resolution. Day 4 closes with that evidence limitation recorded, while billing/CI checks carry forward. This does not authorize Day 5 Azure SQL provisioning.

## 2026-12-22 — Identity boundaries and diagnostic scope

Use single-tenant Entra delegated access for browser users; independently validate tokens in FastAPI. Use system-assigned Managed Identity for the API's Azure access. This separates user authorization from workload permission without client secrets. Restrict the workload to Secrets User at the dedicated vault; use only a temporary operator setup grant.

Keep completion HTTP calls on MockProvider. The protected vault diagnostic performs one manually requested, bounded async read and returns a status only; its upstream denial maps to 503, distinct from caller authentication failures. It is a learning diagnostic, not a health probe or general secret-reading API. Offline tests replace Azure clients; the hosted denial/success check supplies integration evidence.

Persist the API reader role in Bicep using deployment-known resource IDs for its name and runtime principalId for its recipient. The final template grants access on first deployment; do not claim a new denied-access test without staging the role grant separately. Alerts remain a separate, cost-reviewed Day 4 exit requirement.

| Date | Decision | Rationale and tradeoff |
| --- | --- | --- |
| 2026-12-16 | Modular monorepo with FastAPI and React | Fast end-to-end slices with explicit boundaries; deploy modules together until separation is justified. |
| 2026-12-16 | Local-first storage and mock provider | Reproducible work without cloud spend; Azure adapter differences require later integration tests. |
| 2026-12-16 | Versioned evaluation and price snapshots | Reproducible comparisons; adds metadata but prevents changing denominators and unverifiable savings. |
| 2026-12-16 | Git-ignored private daily function log | Preserve personal learning notes without publishing them; fresh clones need the log recreated. |
| 2026-12-16 | Native agent definitions with reusable instructions | Configure supported file format without changing global Codex settings; client discovery remains unverified. |

Record significant changes with context, alternatives, consequences and verification.

## 2026-12-16 — Small end-to-end targets with mandatory Azure coverage
The user authorized revamping the roadmap after Day 2. Preserve the current Day 2 follow-along and wait for user results. Replace the module-first/cloud-late sequence with two separately verifiable targets per development day; aim for deployed health on Day 3 and add capabilities incrementally.
Every listed Azure concept has a required hands-on target and evidence entry. Comparative labs (for example SQL VM and WebJobs) need not become permanent application dependencies. Reading alone is not verified coverage.
Tradeoff: earlier integration reveals cloud problems sooner, but approval, subscription access and learning effort can extend the schedule. Day 15 is a target, not a guarantee. Reduce polish before dropping required coverage; explicitly track any deferred product work. User implements; Codex guides and reviews.

