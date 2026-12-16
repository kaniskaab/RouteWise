---
name: azure-deployment
description: Prepare or execute an explicitly approved RouteWise Azure deployment.
---

# azure-deployment

## When to use
Prepare or execute an explicitly approved RouteWise Azure deployment.

## Required inputs
Target subscription/region, architecture, budget, resource inventory and approval scope.

## Workflow
Read root AGENTS.md and relevant project docs. Read DEPLOYMENT and COST-TRACKER. Verify current eligibility/pricing. Prepare IaC, identity, monitoring, rollback and exact scoped cleanup. Complete the reviewable plan before requesting provisioning approval; execute only approved mutations.

## Verification checklist
Validate IaC and CI build; after approved deployment run authenticated smoke checks and inspect telemetry.

## Expected outputs
Deployment plan or deployment evidence, resource inventory and cleanup instructions.

## Project conventions
Root AGENTS.md is the shared authority for coding, security, costs, documentation and Definition of Done. Use existing module boundaries; do not duplicate or override those rules here.

