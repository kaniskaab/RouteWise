# Evaluation design

## Dataset contract
Questions need stable IDs, prompt, optional expected answer, rubric, category, difficulty, tags, split and dataset version. Imports validate atomically and export a versioned documented format. Preserve snapshots used by existing runs when questions change or are deleted.

## Experiment protocol
Use a development set for rules, classifier fitting and thresholds; keep held-out questions untouched until final comparison. Freeze dataset, strategy configuration, provider/model IDs, price snapshot, seed where applicable and code revision per run. Compare always-small, always-large, rules, classifier and escalation on the same questions. Report retries, failures, incomplete runs and sample size.

## Metrics and gates
Track rubric quality, input/output tokens, estimated USD, latency p50/p95 and escalation/fallback rates. RAG adds retrieval relevance, citation validity and groundedness. Cache statistics must distinguish cached responses from provider requests.
Use deterministic graders where possible; any LLM judge must disclose model, rubric, cost and uncertainty. Calibrate confidence on development data; a model's self-reported confidence is not a probability guarantee.
Set numeric quality and regression thresholds from an initial development baseline before held-out runs; thresholds are not yet selected.

## Cost comparison
Actual estimated request cost includes every attempted call with known usage. Compare to an explicitly identified always-large baseline run or label a token-based counterfactual as modeled. Savings = baseline estimate - routed estimate; percentage = savings / baseline * 100 only for positive baseline. Missing usage means unknown cost, not zero; allow negative savings.

## Verification plan
Fixtures cover CRUD/version isolation, malformed import rollback, score aggregation, split leakage, Decimal rounding/zero baseline, provider failures, unknown usage and invalid citations. Live paid evaluations require authorization and a budget.

