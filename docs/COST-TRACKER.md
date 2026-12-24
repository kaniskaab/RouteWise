# Cost tracker

## Day 4 Azure Monitor alert — approved 2026-12-22; completed per user report 2026-12-24

Closeout: user reports receiving the alert email, restoring successful secret reads and disabling the rule. Source independently confirms alertEnabled=false. Cloud enabled state, email type/content and automatic resolution were not independently inspected; automatic resolution remains unverified. Rule and action group are retained, not deleted. The prices below are dated estimates; no billing query or zero-cost claim is made. Existing telemetry/vault usage continues.

- Scope: existing resource group/workspace; one Central India scheduled-query rule `routewise-day4-vault-alert` and one Global email action group `routewise-day4-email`, notifying only an address selected by the user. No SMS, webhook, automated remediation or dimension splitting.
- Query target: AppRequests for the existing RouteWise Application Insights resource and POST /diagnostics/key-vault with ResultCode 503. Count > 0, one evaluation required, 15-minute frequency, 30-minute lookback, severity 3, stateful/auto-resolving. A query/telemetry check precedes deployment.
- Controlled trigger: temporarily change only ROUTEWISE_KEY_VAULT_SECRET_NAME to an intentionally absent test name, click the authenticated diagnostic once, confirm secret_missing/HTTP 503, and immediately restore day4-demo. No secret deletion, role revocation or real-provider call. App setting changes can restart the API.
- Azure Retail Prices API checked 2026-12-22, Central India: Alerts System Log Monitored at 15 Minute Frequency = USD 0.50 per month. Email meters include a free tier and USD 0.00002 per message beyond it; do not assume unused allowance. Estimate one rule at USD 0.50/month plus a few notifications and existing telemetry ingestion/retention; taxes, conversion and actual subscription billing are not verified. No new secret storage or private networking charges. This is not a hard spending cap.
- Keep enabled only for the lab, then disable in source and deployment after recording fired alert/email and resolution evidence. Disabled state must persist in Bicep to avoid re-enabling accidentally.
- Scoped optional cleanup, only if later requested: `az resource delete --resource-group rg-routewise-dev --resource-type Microsoft.Insights/scheduledQueryRules --name routewise-day4-vault-alert --api-version 2023-12-01`; then delete only the lab action group using `az monitor action-group delete --resource-group rg-routewise-dev --name routewise-day4-email`. Remove matching IaC declarations when retiring them. Do not delete shared monitoring resources.
- Approval: explicitly granted by the user on 2026-12-22 for the proposed alert rule, email action group and temporary diagnostic setting change. User executed the workflow and reported completion on 2026-12-24. Notification and disabled state are user-reported; automatic resolution remains unverified.

Sources: [Azure Monitor pricing](https://azure.microsoft.com/en-us/pricing/details/monitor/), [Retail Prices API](https://prices.azure.com/api/retail/prices), [Log alert tutorial](https://learn.microsoft.com/en-us/azure/azure-monitor/alerts/tutorial-log-alert).

## Day 4B proposal — approved 2026-12-21; deployment user-confirmed 2026-12-22

Update 2026-12-22: the user confirms the deployed vault/identity flow, denied read before the role grant, successful read afterward and anonymous API rejection. The estimates below remain dated planning estimates, not measured bills. No live billing or cloud inventory was queried for this wrap-up. The Azure Monitor alert remains unprovisioned in this workflow and needs its separate cost review/approval.

Day 4A was reported complete by the user; this proposal covers only the next Managed Identity / Key Vault checkpoint. No cloud mutations were performed for this review.

- Read-only checks: Azure for Students subscription is Enabled; Microsoft.KeyVault is NotRegistered; Central India is listed for vaults. Deployment validation and role-assignment permissions remain to be checked.
- Proposed scope: register Microsoft.KeyVault; enable system-assigned identity on the existing API; create Standard vault `rw-kv-lv4rubve7ezb4` in `rg-routewise-dev`, Central India, with Azure RBAC, seven-day soft-delete retention and purge protection. Public HTTPS endpoint with authenticated RBAC access; private networking is a later lab.
- Store only harmless `day4-demo` content. Grant the operator Key Vault Secrets Officer at this vault for setup if needed; grant the API identity Key Vault Secrets User at this dedicated vault after verifying denied access. Remove the lab-created operator grant after setup. No subscription-wide grant.
- Price checked through Azure Retail Prices API: Key Vault / Standard / Operations / centralindia = USD 0.03 per 10K. At up to 1,000 operations, modeled vault operation cost is USD 0.003. Managed identity has no additional charge. No fixed idle/storage charge for this secrets-only Standard configuration; no HSM, certificate renewal, automated rotation, private endpoint or SKU upgrade proposed. Existing monitoring and any applicable transfer charges remain separate; no guaranteed all-in INR estimate or spending cap.
- Keep reads manually triggered and bounded, not part of health checks or polling. Acceptance: hosted API obtains a managed-identity token, receives denied access before its role grant, and reads the test secret after RBAC propagation; responses/logs never expose its value.
- Rollback: disable the new diagnostic flow and remove only lab-created role assignments. Vault removal, only when explicitly requested: `az keyvault delete --name rw-kv-lv4rubve7ezb4 --resource-group rg-routewise-dev`. Purge protection retains deleted data/name for seven days. Do not delete the resource group or disable an identity later shared by other services.
- Approval: explicitly approved by the user on 2026-12-21 ("all set, I approve"). Applies to the proposed vault, identity and vault-scoped setup/read permissions, with the user implementing and executing the deployment. Deployment and access checks were subsequently user-confirmed on 2026-12-22. Azure Monitor alert provisioning is a separate checkpoint.

Sources: [Key Vault pricing](https://azure.microsoft.com/en-us/pricing/details/key-vault/), [Retail Prices API](https://prices.azure.com/api/retail/prices), [Managed identity overview](https://learn.microsoft.com/en-us/entra/identity/managed-identities-azure-resources/overview), [Key Vault RBAC](https://learn.microsoft.com/en-us/azure/key-vault/general/rbac-guide), [Soft delete](https://learn.microsoft.com/en-us/azure/key-vault/general/soft-delete-overview).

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

