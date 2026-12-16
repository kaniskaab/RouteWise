# Codex project capabilities

Verified documentation on 2026-12-16:
- [Build skills](https://learn.chatgpt.com/docs/build-skills): repository skills live under .agents/skills, each with a SKILL.md and name/description frontmatter.
- [Custom agents](https://learn.chatgpt.com/docs/agent-configuration/subagents): project definitions live under .codex/agents as TOML with name, description and developer_instructions.

The installed skill-creator workflow was read and followed. Instruction-only skills require no extra metadata or scripts.

## Skills
- $feature-implementation — Implement an end-to-end RouteWise feature with explicit acceptance evidence.
- $fastapi-backend — Implement RouteWise API endpoints, schemas, repositories and backend jobs.
- $react-dashboard — Build RouteWise analytics and Evaluation Set workflows in React.
- $llm-routing — Implement or compare RouteWise provider adapters and routing strategies.
- $rag-pipeline — Implement RouteWise ingestion, retrieval and grounded source citations.
- $evaluation-engine — Build versioned datasets, reproducible runs, graders and regression comparisons.
- $azure-deployment — Prepare or execute an explicitly approved RouteWise Azure deployment.
- $azure-cost-guard — Review proposed RouteWise cloud or model spend before billable work.
- $testing-and-review — Verify a RouteWise change against acceptance criteria and report defects.
- $documentation-and-learning — Update RouteWise progress and the private daily function-learning log after work or at day-end.

Example: "$feature-implementation Begin Day 1". If the client does not discover the new skill immediately, restart/reopen the repository session or explicitly ask Codex to read its SKILL.md.

## Specialist definitions
- architect — Architecture decisions, module boundaries, API contracts and dependencies.
- backend-engineer — FastAPI, persistence, routing service integration and background jobs.
- frontend-engineer — React dashboard, evaluation management and API integration.
- ai-engineer — Routing, retrieval, grading and reproducible experiments.
- azure-engineer — Infrastructure, deployment, identity, monitoring and cloud cost.
- qa-engineer — Behavioral tests, integration verification and regression review.
- technical-mentor — Practical explanations and private function-learning notes.

Definitions inherit model/effort and permissions; no global configuration was changed. This session exposes subagent tools with four total concurrent slots, so seven roles do not imply seven simultaneous workers. Coordinate independent tasks and assign exclusive file ownership.
Native discovery of these newly written definitions has not been exercised. If a client cannot load them, pass the same role instructions to its generic subagent tool or use them sequentially. A definition file does not create a running agent. No specialist execution is needed for this scaffold.

