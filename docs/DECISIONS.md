# Decisions

| Date | Decision | Rationale and tradeoff |
| --- | --- | --- |
| 2026-12-16 | Modular monorepo with FastAPI and React | Fast end-to-end slices with explicit boundaries; deploy modules together until separation is justified. |
| 2026-12-16 | Local-first storage and mock provider | Reproducible work without cloud spend; Azure adapter differences require later integration tests. |
| 2026-12-16 | Versioned evaluation and price snapshots | Reproducible comparisons; adds metadata but prevents changing denominators and unverifiable savings. |
| 2026-12-16 | Git-ignored private daily function log | Preserve personal learning notes without publishing them; fresh clones need the log recreated. |
| 2026-12-16 | Native agent definitions with reusable instructions | Configure supported file format without changing global Codex settings; client discovery remains unverified. |

Record significant changes with context, alternatives, consequences and verification. Runtime/package versions remain undecided until Day 1 compatibility checks.

