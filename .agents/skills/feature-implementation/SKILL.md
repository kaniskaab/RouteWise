---
name: feature-implementation
description: Guide the user through implementing a RouteWise feature with code examples and verification checkpoints.
---

# feature-implementation

## When to use
Use when the user asks to build, implement or fix a RouteWise feature. Default to teaching the user to implement it.

## Required inputs
Feature request, affected modules, acceptance criteria.

## Workflow
Read root AGENTS.md and relevant project docs. Inspect existing code without modifying it. Map the request to PRODUCT and ROADMAP; define the API/service/UI boundary. Provide numbered steps with exact file paths, code to type, PowerShell commands, explanations and expected results. The user writes the code and runs setup commands. Diagnose reported errors and show corrections for the user to apply. Follow AGENTS.md's follow-along rule even when another specialized skill uses imperative implementation language. Direct implementation requires an explicit request for Codex to edit files itself.

## Verification checklist
Provide relevant test commands and expected behavior. Review user results or requested read-only checks. Never claim examples were executed or a feature is complete without evidence; leave unmet criteria incomplete.

## Expected outputs
A follow-along guide, learning checkpoints and accurately stated verification status; no application edits by default.

## Project conventions
Root AGENTS.md is the shared authority for coding, security, costs, documentation and Definition of Done. Use existing module boundaries; do not duplicate or override those rules here.

