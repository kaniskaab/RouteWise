# Implementation history

## 2026-12-24 — Day 4 closeout and pre-push documentation

- User reports alert email received, Key Vault secret reads restored and alert disabled; Day 4 closed as user-reported complete. Automatic resolution was not separately confirmed, and no independent cloud/email inspection was performed.
- Inspected alert Bicep/parameters: corrected format() query substitution and alertEnabled=false. Retained disabled rule/action group, with no cleanup claimed.
- Updated README with alert deployment, query-scope troubleshooting, controlled failure/restoration, verification and disablement; synchronized current roadmap, deployment, Azure learning, cost and project status. Updated private learning notes while preserving dated history.
- Application code and infrastructure source were not edited by the assistant. No Azure mutation, commit or push performed. Last backend tests remain the 35-pass run on 2026-12-22; this documentation update does not claim a new app test run.
- Next: user reviews/pushes the files and checks CI; begin Day 5 local evaluation-question persistence. Cloud SQL needs its own cost proposal and approval.

## 2026-12-22 — Day 4 authentication and vault checkpoint wrap-up

- User implemented and confirmed hosted Entra/MSAL sign-in, protected mock completion, sign-out and unauthorized rejection.
- Approved Key Vault/identity scope on 2026-12-21; user deployed the vault, created the harmless secret, and exercised denied access before the API role grant and success afterward. Anonymous diagnostic rejection and existing completion flow confirmed as working as required.
- Added shared authentication dependency, bounded async ManagedIdentityCredential/SecretClient reader, protected diagnostic route, manual React mutation/button and offline tests. All application changes were user-written.
- Corrected follow-along errors: module placement, missing fixture decorator, function-vs-string monkeypatch, detail keyword, class/function indentation and spelling; Bicep resource-name input corrected from runtime principal ID to api.id.
- Independent wrap-up verification: 35 backend tests passed, one existing Starlette deprecation warning, with bytecode and pytest cache writes disabled. Hosted results remain user-reported. Frontend/remote CI and billing were not rechecked.
- Updated README runbook, roadmap, deployment/evidence ledger, cost status, decisions and private function-learning notes. No application code/cloud mutation or commit performed during documentation wrap-up.
- Day 4 remains incomplete only for the planned Azure Monitor controlled-error/alert exercise. Prepare its cost review next; do not silently skip it before Day 5.

## 2026-12-16 — Initialization
- Inspected the empty D:/RouteWise workspace and user initialization requirements.
- Created project rules, product/architecture/evaluation/deployment documentation, a 15-day plan, ten skills, seven specialist definitions, environment example and monorepo placeholder directories.
- Added a Git-ignored daily function-learning log and persistent maintenance instructions.
- No application features, dependencies, cloud resources or model calls created.
- Verification: Git initialized on main; learning log, .env and local data confirmed ignored; .env.example confirmed shareable. Seven agent files parsed with Python tomllib. Ten skills passed constrained frontmatter/section checks; all required docs, 15 roadmap days and 14 placeholder directories verified.
- Validation limitation: the bundled quick_validate.py was attempted for all ten skills but failed because PyYAML is absent. No dependency was installed. The fallback checks are not a full YAML validator. Native skill/agent discovery, application tests/builds and Azure eligibility are unverified.
- Git state: files are uncommitted; no remote configured.
- Next: wait for instruction to begin Day 1.

## 2026-12-16 — Roadmap revision (planning only)
- User confirmed Day 1 complete. Day 2 remains in progress; assistant-generated implementation was rolled back and does not count as completed work.
- Replaced the roadmap with 30 separately checkable targets across 15 planning days, targeting deployed health on Day 3 and integrating cloud learning throughout.
- Mapped all 25 Azure concept entries to concrete target IDs and required hands-on evidence, including focused comparison labs.
- Preserved follow-along mode, resource cost approvals and honest blocked/incomplete status. Updated project instructions to match.
- No application, tests, dependencies, infrastructure or cloud resources changed by this revision.
- Next: await the user's Day 2 results; review them before starting target 3A.

## 2026-12-17 - User-built provider layer and first cloud deployment
- User implemented providers/factory through follow-alongs; corrected factory test indentation. Pre-publication verification: 12 tests passed with one known Starlette warning.
- User prepared Bicep and explicitly approved five resources. Independently observed routewise-day3 Succeeded and the expected resource inventory.
- User added production telemetry and built an API ZIP. Independently checked archive integrity, exact source/requirements equality and exclusion of unexpected entries.
- User reports completing deployment steps and confirms the hosted website works. Browser/telemetry completion is user-reported, not independently rechecked in this documentation update.
- Rewrote README with the full Azure walkthrough; updated deployment, roadmap, Azure learning, cost status and private function notes; clarified the existing artifacts ignore rule.
- Actual billing review deferred by request. No application code/resources modified, costs fabricated or commit created by this documentation update.
- Next: user commits and checks latest CI; Day 4 starts on instruction.

