# Azure learning and evidence ledger

Every concept below is mandatory. The approved plan distributes hands-on targets across the project; it does not authorize any resource creation. No Azure deployment or lab has been verified in this conversation. All entries currently have status **Not started**.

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

