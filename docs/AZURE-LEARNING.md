# Azure learning and evidence ledger

## 2026-12-24 — Azure Monitor checkpoint complete per user report

- Purpose: detect a failed protected Key Vault diagnostic from AppRequests telemetry and notify the user by email. A workspace-scoped scheduled query supports filtering by API path and result code; a metric alert is an alternative when only a numerical platform signal is needed.
- Implementation: separate alerts.bicep / alerts.bicepparam, existing workspace/Insights references, 15-minute evaluation, 30-minute window, count > 0, severity 3, stateful automatic mitigation and an email action group. No SMS or automated remediation.
- Learning corrections: Application Insights uses requests while the workspace uses AppRequests; plain multiline Bicep strings did not interpolate the resource ID, so format() was used.
- User reports email received, secret access restored and rule disabled. Source confirms false; cloud/email evidence not independently inspected. Automatic resolution remains unverified, distinct from rule disablement or manually closing an alert.
- The controlled-failure procedure temporarily selected an absent secret name and restored day4-demo; it required no secret deletion or role removal. README records execution and recovery steps.
- Cost proposal approved 2026-12-22; actual spend unmeasured. Alert/action group retained, rule disabled. Costs and optional scoped cleanup are in COST-TRACKER. User mastery is not inferred from task completion.

Day 4 required service exercises are user-reported complete. Earlier entries below are dated historical snapshots. Next hands-on service is Azure SQL after local persistence and cost approval.

## 2026-12-22 — Day 4 evidence update

| Concept | Actual application / learning | Evidence and remaining work |
| --- | --- | --- |
| Entra ID | Single-tenant SPA/API registrations, delegated scope, MSAL token acquisition and independent API signature/claim validation | Hosted sign-in/completion and rejection user-confirmed. Contrast user identity with workload identity; client IDs are not secrets. |
| Managed Identity | API system-assigned identity uses ManagedIdentityCredential to access the vault without embedded Azure credentials | Denied before RBAC and successful read after grant user-confirmed. Identity alone does not grant permission. User-assigned identity would have an independent lifecycle; local Azure CLI identity is not this app identity. |
| Key Vault | Standard dedicated vault, harmless secret, temporary operator Secrets Officer grant and API Secrets User role at vault scope | User confirmed the instructed flow works. Reader returns status only. Public endpoint plus RBAC used; private networking remains a later lab. Recovery retention is seven days with purge protection. |
| Bicep / RBAC | Reproducible identity/vault/role definitions; deployment-known api.id names assignment, runtime principalId identifies recipient | Final source inspected. Permission-only change enabled the same deployed read. Current template grants the role immediately on fresh deployment. |
| Azure Monitor | Existing Application Insights/Log Analytics receives API telemetry | Alert creation, controlled failure and fired notification remain outstanding; the service is not fully covered for 4B. |

35 offline backend tests independently passed on this date, with one existing warning. Cloud behavior is user-confirmed, not independently rerun in this update. Steps, alternatives, access boundaries and cleanup are recorded in README Day 4 and COST-TRACKER. No real provider credential/model call was used. All other mandatory coverage remains on the roadmap.

Every concept below is mandatory. The approved plan distributes hands-on targets across the project; it does not authorize any resource creation. Day 3 infrastructure has been verified; the user reports completing the deployed health walkthrough on 2026-12-17. See the evidence update below. Later-service targets remain Not started.

## Coverage map
| Concept | Roadmap targets | Required hands-on evidence |
| --- | --- | --- |
| App Service | 3B, 14B | Deployed API responds; later slot rollback verified. |
| Static Web Apps | 3B | Hosted React reaches the API from the browser. |
| Azure SQL Database | 5A–5B | Question CRUD persists and version/import rollback tests pass. |
| Azure Cosmos DB | 11A | A request event can be retrieved by the history flow. |
| Azure Blob Storage | 6B, 7A | Authorized report download and document upload work. |
| Azure Functions | 7B | Queue-triggered processing updates visible status. |
| Application Insights | 3B, 4B | Find a real deployed request/failure using correlation metadata. |
| Azure Monitor | 4B, 15B | Trigger and inspect an alert; review actual spend/telemetry. |
| Azure Key Vault | 4B | Read a harmless secret through approved identity; denied access tested. |
| Microsoft Entra ID | 4A | Sign-in succeeds; invalid/missing API tokens fail. |
| Managed Identity | 4B | API accesses the vault without embedding Azure credentials. |
| GitHub Actions CI/CD | 3A–3B, 14B | Test/build gates and an actual deployment run are evidenced. |
| Azure Managed Redis / managed Redis equivalent | 11B | A repeat request is a hit; isolation, expiry and fallback demonstrated. |
| Azure API Management | 12A | Gateway request succeeds and policy/throttle behavior is observed. |
| Azure Event Grid | 8B | Blob event triggers ingestion; duplicate event is harmless. |
| Azure Storage Queues | 7A–7B | Enqueue/consume/status flow plus failure handling verified. |
| Azure Service Bus | 10B | Evaluation job completes; dead-letter recovery is demonstrated. |
| Azure AI Search | 9B | Known cloud retrieval yields a resolvable source citation. |
| Deployment slots | 14B | Staging verification, swap and rollback are exercised. |
| Azure Front Door / CDN | 13B | Edge frontend and static-cache behavior verified without caching private API data. |
| Azure Virtual Machines | 12B | VM networking/access checked in an approved isolated lab. |
| SQL Server on an Azure VM | 13A | Dataset import/query works; operational differences from Azure SQL explained. |
| Private Endpoints and networking | 12B | Private DNS/access success and disallowed path failure evidenced. |
| Data import/export | 5B, 13A | Dataset round-trip plus cloud database transfer verified. |
| WebJobs | 6B | Triggered report generation runs and logs/results are checked; compare Functions. |

## Completion rule
A service counts as covered only after its small application flow or isolated lab has run and its evidence is recorded. Design notes prepare the work; they do not replace hands-on coverage. Lab resources need not remain deployed. A blocked service remains incomplete and cannot be silently omitted.

For each target record:
- Actual date and status: Not started / In progress / Blocked / Verified.
- Problem solved, why it fits RouteWise, alternatives and exact module/data flow.
- Subscription/region/SKU/runtime checks, current price source, approved budget and ongoing charges.
- Configuration and deployment steps the user executed.
- Observable success, relevant failure case, tests and monitoring evidence (sanitized IDs/logs).
- What the user should understand and a practical interview explanation.
- Exact scoped cleanup commands, approval and actual cleanup result; list any resources still running.

## Cost and availability
No pricing, student-subscription eligibility or regional capacity has been assumed. Review them before each target; use disposable groups for labs where practical. VM disks, network resources, telemetry, gateways and data services may have charges beyond compute. Document actual remaining resources after cleanup. Never automatically delete shared resources.

## Implementation-time references
- [Azure Managed Redis](https://learn.microsoft.com/en-us/azure/redis/overview): validate current service/SKU suitability before target 11B.
- [WebJobs hosting/runtime support](https://learn.microsoft.com/en-us/azure/app-service/overview-webjobs): verify the selected App Service environment before target 6B.
These references support planning; recheck current support and pricing when performing the exercises.

## 2026-12-17 - Day 3 hands-on evidence

| Concept | Actual use and purpose | Alternative/tradeoff | Evidence and remaining work |
| --- | --- | --- | --- |
| App Service | Linux F1/Python 3.12 hosts FastAPI; ZIP remote build installs dependencies | A VM requires more server operations | Deployment independently checked; working health flow user-confirmed. Slots remain Day 14. |
| Static Web Apps | Free-tier React hosting with Azure API URL embedded at build time | Serving assets from the API combines release lifecycles | Hosted UI user-confirmed; exact CORS origin configured. No integrated Functions API. |
| Application Insights | Production OpenTelemetry captures requests | Plain server logs provide less tracing context | Resource/code inspected; walkthrough completion user-reported. Preserve a sanitized KQL result for independent evidence. Failure/alert exercise remains Day 4. |
| Log Analytics / Azure Monitor | Stores/query telemetry with 30-day retention and 0.1 GB daily cap | Sampling reduces collection before ingestion; cap is not a spending guarantee | Workspace verified; walkthrough includes KQL. No alert rule or actual cost review completed yet. |
| GitHub Actions | Backend tests and frontend lint/build in CI | Local checks alone do not verify clean-runner builds | Workflow reviewed; latest post-telemetry run not independently inspected. Deployment was manual; automated CD remains pending. |
| Bicep / Azure CLI | Parameters, provider checks, validation, preview and outputs | Portal-only creation is harder to reproduce | User supplied what-if; Succeeded and five resource identities independently checked. |

Configuration, deployment, monitoring queries and scoped cleanup are maintained step by step in [README](../README.md). Student credit of about INR 5,000 was user-reported before deployment, not a verified current balance. Explicit approval covered these five resources. Actual charges await billing data; keep resources for the demo and obtain separate approval before cleanup. Remaining services in the coverage map have not been exercised by this milestone.

