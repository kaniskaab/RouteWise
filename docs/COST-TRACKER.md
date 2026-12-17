# Cost tracker

Initialization created no Azure resources. On 2026-12-17, the user approved and deployed the five-resource Day 3 environment. Student subscription and about INR 5,000 remaining credit were user-reported before deployment. Current balance and actual bills have not been queried; cost calculation is deferred at the user's request until billing data is available.

| Resource/experiment | Status | Region | Price source/date | Expected recurring cost | Actual billed cost | Approval | Cleanup |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Initialization | Local files only | N/A | N/A | No provisioned resources | Not queried | Local setup authorized | N/A |

Before provisioning, record SKU, quantity, currency, usage assumptions, storage/egress/monitoring charges and subscription eligibility. Verify current official prices. Budgets/alerts are monitoring, not a guaranteed spending cap. Keep app estimates and provider/Azure bills separate.

## Day 3 inventory - actual charges pending

| Resource | Region / tier | Cost assumption | Actual billed cost | Status |
| --- | --- | --- | --- | --- |
| App Service plan + API | Central India / Linux F1 | Free-tier hosting; no B1 upgrade authorized | Pending billing data | Approved; retained for demo |
| Static Web App | East Asia / Free | Free-tier hosting within limits | Pending billing data | Approved; retained for demo |
| Log Analytics workspace | Central India / PerGB2018 | Usage-based ingestion; 30-day retention, 0.1 GB daily cap | Pending billing data | Approved; retained for telemetry |
| Application Insights | Central India / workspace-backed | Feeds workspace; do not double-count the same ingestion | Pending billing data | Approved; retained for telemetry |

Resource names and cleanup scope are in [README](../README.md). No resources were deleted. Official pricing references consulted on 2026-12-17: [App Service](https://azure.microsoft.com/en-us/pricing/details/app-service/linux/), [Static Web Apps](https://azure.microsoft.com/en-us/pricing/details/app-service/static/), [Monitor](https://azure.microsoft.com/en-us/pricing/details/monitor/). Shared allowances may already be consumed; this is not a guaranteed zero-cost estimate.

Follow-up: when data arrives, filter Cost Management to rg-routewise-dev and record period, currency, actual charges and updated credit balance. No cost query/calculation was performed during this documentation update. The ingestion cap is not a hard money limit.

