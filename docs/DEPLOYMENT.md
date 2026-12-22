# Deployment status and evidence

## Current checkpoint — 2026-12-22

- Day 4A hosted Entra sign-in, protected mock completion and unauthorized rejection: user-confirmed complete.
- Day 4B Standard Key Vault `rw-kv-lv4rubve7ezb4`, system-assigned API identity and vault-scoped Secrets User role: user-confirmed working. Denied read before role grant, successful read afterward, and anonymous diagnostic HTTP 401 were confirmed as working as required.
- Backend verification rerun for documentation: 35 passed, one Starlette warning. No hosted request, Azure provisioning state, frontend build or latest GitHub CI result independently rechecked in this wrap-up.
- Deployments used in the guide: `routewise-day4-auth`, `routewise-day4-vault`, `routewise-day4-vault-reader`. The final template includes the reader role; it no longer reproduces an initial denied state on a new deployment.
- Runtime settings include Entra IDs, vault URL and test secret name. Browser configuration contains only public IDs/API URL. MSAL callback bridge is bundled in `redirect.html`.
- Walkthrough: [README Day 4](../README.md#day-4-walkthrough-authentication-and-key-vault).
- Remaining Day 4 acceptance: cost-reviewed Azure Monitor alert, controlled failure, fired alert/notification evidence. No alert deployment is claimed complete. Actual costs and release/CI evidence remain pending.

The dated Day 3 section below is historical; its five-resource and unauthenticated-health description is not the current application state.

## Current release — 2026-12-17
- Resource group: rg-routewise-dev.
- Infrastructure deployment: routewise-day3; independently observed Succeeded with five expected resources.
- API: https://routewise-api-lv4rubve7ezb4.azurewebsites.net
- Frontend: https://gentle-beach-075ada800.6.azurestaticapps.net
- User reports completing the walkthrough and confirms the hosted website is running.
- Backend: 12 tests passed in the pre-publication review; one known Starlette TestClient deprecation warning.
- Packaging: ZIP integrity/layout checked; eight Python files and requirements matched local files; no unexpected entries.
- Browser and telemetry verification: reported as part of the user's completed walkthrough; no query output or browser capture independently inspected in this documentation update.
- CI: workflow configured for backend tests and frontend lint/build; latest post-telemetry GitHub run has not been independently inspected.
- Release Git revision: pending the user's commit of current changes.
- Actual Azure charges: deferred pending billing data, by user request.

## Reproduce the deployment
The maintained step-by-step runbook is in [README — Day 3 deployment walkthrough](../README.md#day-3-deployment-walkthrough). It covers context checks, Bicep compilation, provider validation, what-if, infrastructure deployment, telemetry, dependency export, ZIP creation, API publication, frontend build/token-based publication, CORS and KQL verification.

## Configuration and boundaries
Linux F1/Python 3.12 API in Central India; Free Static Web App in East Asia. Workspace retention 30 days and requested ingestion cap 0.1 GB/day. No paid model calls, authentication, database resources or automated deployment were added for this milestone. The cap is not a hard money limit.

The user authorized only the reviewed five-resource deployment. Obtain approval for additional resources, paid-tier changes or destructive cleanup. Day 4 adds identity; current public behavior is health, not a public model endpoint.

## Rollback and resource cleanup
Rebuild/redeploy the last verified code revision and lockfiles; deployment slots are a future exercise. Keep the current resources for the demo. Before any approved group deletion, inventory rg-routewise-dev and confirm no shared resources were added. Exact commands are maintained in the README cleanup section. Record resource/billing state after cleanup.

