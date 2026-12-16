---
name: evaluation-engine
description: Build versioned datasets, reproducible runs, graders and regression comparisons.
---

# evaluation-engine

## When to use
Build versioned datasets, reproducible runs, graders and regression comparisons.

## Required inputs
Dataset schema/version, splits, strategy configs, rubric, thresholds.

## Workflow
Read root AGENTS.md and relevant project docs. Follow docs/EVALUATION-DESIGN.md. Freeze run inputs; keep dev and held-out data separate. Preserve historical versions across edits. Account for failed questions and all cost-bearing attempts. Choose thresholds before final held-out evaluation.

## Verification checklist
Test CRUD/import rollback, immutable run snapshots, scoring, aggregation, missing usage and split leakage.

## Expected outputs
Reproducible evaluation outputs and quality-gate evidence.

## Project conventions
Root AGENTS.md is the shared authority for coding, security, costs, documentation and Definition of Done. Use existing module boundaries; do not duplicate or override those rules here.

