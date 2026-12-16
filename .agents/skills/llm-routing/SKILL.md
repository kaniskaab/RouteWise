---
name: llm-routing
description: Implement or compare RouteWise provider adapters and routing strategies.
---

# llm-routing

## When to use
Implement or compare RouteWise provider adapters and routing strategies.

## Required inputs
Normalized provider contract, strategies, model configuration, evaluation set.

## Workflow
Read root AGENTS.md and relevant project docs. Preserve always-small/large baselines. Record strategy version and route reasons. Bound retries/escalation and collect every attempt's usage. Calibrate thresholds using development data; do not infer calibrated confidence from self-rating.

## Verification checklist
Test decisions, fallback, timeout, attempt limits, unknown usage and reproducibility with mocks.

## Expected outputs
Routing changes, comparison evidence and stated limitations.

## Project conventions
Root AGENTS.md is the shared authority for coding, security, costs, documentation and Definition of Done. Use existing module boundaries; do not duplicate or override those rules here.

