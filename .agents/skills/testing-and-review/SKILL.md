---
name: testing-and-review
description: Verify a RouteWise change against acceptance criteria and report defects.
---

# testing-and-review

## When to use
Verify a RouteWise change against acceptance criteria and report defects.

## Required inputs
Diff, expected behavior, relevant contracts and test configuration.

## Workflow
Read root AGENTS.md and relevant project docs. Inspect behavior and risks before selecting tests. Prioritize routing/cost correctness, dataset versioning, retrieval access/citations and critical user flows. Use deterministic fixtures; paid calls require authorization. Report findings with reproduction and source locations.

## Verification checklist
Run relevant tests/lint/types/build if configured; disclose unavailable checks and do not invent results.

## Expected outputs
Findings, actual check results and unresolved acceptance gaps.

## Project conventions
Root AGENTS.md is the shared authority for coding, security, costs, documentation and Definition of Done. Use existing module boundaries; do not duplicate or override those rules here.

