# Decisions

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

