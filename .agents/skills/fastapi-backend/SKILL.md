---
name: fastapi-backend
description: Implement RouteWise API endpoints, schemas, repositories and backend jobs.
---

# fastapi-backend

## When to use
Implement RouteWise API endpoints, schemas, repositories and backend jobs.

## Required inputs
Endpoint contract, domain rules, storage needs.

## Workflow
Read root AGENTS.md and relevant project docs. Keep HTTP validation and auth in api, business decisions in services and transactions in persistence. Model errors and usage explicitly. For jobs define idempotency and failure recovery; use existing dependency injection patterns.

## Verification checklist
Test validation, authorization where applicable, transaction rollback and failure responses using local fixtures.

## Expected outputs
Typed backend changes and API/adapter evidence.

## Project conventions
Root AGENTS.md is the shared authority for coding, security, costs, documentation and Definition of Done. Use existing module boundaries; do not duplicate or override those rules here.

