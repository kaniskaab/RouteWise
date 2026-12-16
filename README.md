# RouteWise

AI model routing, RAG, evaluation and cost intelligence for an engineering portfolio. **Status: initialization only; no runnable application yet.**

## Begin development
Read [product](docs/PRODUCT.md), [architecture](docs/ARCHITECTURE.md) and the [15-day roadmap](docs/ROADMAP.md). Tell Codex "Begin Day 1" to start the first slice. No dependencies or cloud resources are needed to review this scaffold.
Day 1 will select compatible Python and Node versions, create uv/Vite projects, lock dependencies, and document actual run/test commands. The installed Python is 3.15.0; dependency compatibility has not been checked. Do not assume it is the eventual project runtime.
When configuration is implemented, copy .env.example to .env and keep credentials local. Its entries currently describe a proposed contract.

## Layout
- apps/api/src/routewise/: API/auth, providers, routing, evaluation, RAG, analytics, persistence, jobs, observability.
- apps/api/tests/: future backend tests.
- apps/web/src/ and apps/web/tests/: future dashboard and tests.
- infra/bicep/: future Azure infrastructure.
- tests/e2e/: future deployed smoke tests.
- docs/: product, architecture, roadmap, decisions, learning, cost, evaluation and deployment records.
- .agents/skills/: ten reusable workflows.
- .codex/agents/: seven specialist role definitions.

## Skills and agents
Invoke a skill using its name, for example "$feature-implementation Begin Day 1" or "$documentation-and-learning Wrap up today's functions". See [capabilities](docs/CODEX-CAPABILITIES.md) for all names, agent roles and limitations.
[AGENTS.md](AGENTS.md) preserves project rules and the learning-log preference across repository sessions.

## Private learning notes
[Daily learning log](docs/local/DAILY-LEARNING.md) is local and ignored by Git. Entries explain the functions you should understand, where they live and how to practice them. Codex updates it during work and day-end wrap-ups; there is no background schedule. It will not be included in a clone; AGENTS.md instructs Codex to recreate it.

