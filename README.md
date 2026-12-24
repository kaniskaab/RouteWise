# RouteWise

AI model routing, RAG, evaluation and cost intelligence, built through guided end-to-end exercises.

**Current milestone (2026-12-24): Day 4 complete per user report.** Hosted authentication, protected mock completions, Managed Identity / Key Vault access and the alert exercise have been completed. The user reports receiving the alert email, restoring successful secret access and disabling the rule; retain `alertEnabled = false` in source. The email and live alert were not independently inspected; automatic alert resolution remains unverified. Last backend verification on 2026-12-22: **35 tests passed**, one existing warning. Actual charges and latest remote CI evidence remain follow-ups. Next: Day 5 evaluation-set persistence.

Implemented: public health, Entra/MSAL sign-in, protected mock completions, a protected Key Vault diagnostic, Managed Identity and vault-scoped RBAC, provider adapters with offline tests, Azure hosting, production telemetry and an email alert lab (now disabled). Evaluation UI, routing strategies, RAG and automated deployment remain future work. CI is configured; publication is manual. The HTTP completion endpoint deliberately uses MockProvider; the compatible adapter is not exposed for paid calls.

## Start locally

Use PowerShell. Python 3.12 is selected by apps/api/.python-version; Node 26 is used in CI.

~~~powershell
cd D:\RouteWise\apps\api
uv sync --locked
$env:ROUTEWISE_ENTRA_TENANT_ID = "YOUR-TENANT-ID"
$env:ROUTEWISE_ENTRA_API_CLIENT_ID = "YOUR-API-CLIENT-ID"
$env:ROUTEWISE_ENTRA_SPA_CLIENT_ID = "YOUR-SPA-CLIENT-ID"
uv run uvicorn routewise.main:create_app --factory --app-dir src --reload --host localhost --port 8000
~~~

In a second terminal:

~~~powershell
cd D:\RouteWise\apps\web
npm.cmd ci
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
npm.cmd run dev -- --host localhost --port 5173 --strictPort
~~~

Open http://localhost:5173 and http://localhost:8000/docs. Frontend .env is loaded by Vite; the backend currently reads environment variables directly, not an automatic .env file. Never put secrets in VITE_* variables.

Before starting Vite, set these in `apps/web/.env.local` (Git-ignored):

```dotenv
VITE_API_BASE_URL=http://localhost:8000
VITE_ENTRA_TENANT_ID=YOUR-TENANT-ID
VITE_ENTRA_API_CLIENT_ID=YOUR-API-CLIENT-ID
VITE_ENTRA_SPA_CLIENT_ID=YOUR-SPA-CLIENT-ID
```

Register `http://localhost:5173/redirect.html` as a SPA redirect URI and restart Vite after environment changes. Managed Identity secret reads run on App Service; local tests simulate Azure. A locally running diagnostic with no vault URL returns `503/not_configured`.

Run checks:

~~~powershell
cd D:\RouteWise\apps\api
uv run --locked pytest -q
cd D:\RouteWise\apps\web
npm.cmd run lint
npm.cmd run build
~~~

Known warning: Starlette reports deprecation of its HTTPX-backed TestClient. This did not fail the latest 35-test run.

## Repository layout

| Path | Purpose |
| --- | --- |
| apps/api/src/routewise | FastAPI app, settings and provider services |
| apps/api/tests | Health, configuration, provider and factory tests |
| apps/web | React/TypeScript health UI |
| infra/bicep | Azure resource definitions and development parameters |
| .github/workflows/ci.yml | Backend tests and frontend lint/build on GitHub |
| docs | Roadmap, architecture, deployment, Azure learning and project history |
| docs/local | Private learning notes; ignored by Git |
| artifacts | Generated requirements and deployment ZIP; ignored by Git |
| .agents/skills and .codex/agents | Guided workflows and specialist role definitions |

## Azure resource map

Resource group: **rg-routewise-dev**. The user approved these five resources using an Azure student subscription; future resources or paid-tier upgrades require their own cost review.

| Resource | Deployed name | Region / tier | Purpose |
| --- | --- | --- | --- |
| App Service plan | routewise-plan-lv4rubve7ezb4 | Central India / Linux F1 | Compute capacity for the API |
| API web app | routewise-api-lv4rubve7ezb4 | Central India / Python 3.12 | Runs FastAPI |
| Static Web App | routewise-web-lv4rubve7ezb4 | East Asia / Free | Hosts built React assets |
| Log Analytics | routewise-logs-lv4rubve7ezb4 | Central India / PerGB2018 | Stores monitoring data; 30-day retention, requested 0.1 GB daily ingestion cap |
| Application Insights | routewise-insights-lv4rubve7ezb4 | Central India / workspace-backed | Request traces and application diagnostics |
| Key Vault | rw-kv-lv4rubve7ezb4 | Central India / Standard | Harmless test secret; API reads through Managed Identity and vault-scoped Secrets User role |

The Key Vault and identity/role changes were separately approved on 2026-12-21. They were reported working on 2026-12-22. The API uses a system-assigned identity; no separate user-assigned identity resource was created.

- [Hosted frontend](https://gentle-beach-075ada800.6.azurestaticapps.net)
- [API health](https://routewise-api-lv4rubve7ezb4.azurewebsites.net/health)

These URLs describe the current deployment and may stop working after cleanup. Resource names use uniqueString(resourceGroup().id); a different group/subscription generates different names. The monitoring cap is not a guaranteed financial limit. Actual costs will be reviewed later in [COST-TRACKER](docs/COST-TRACKER.md).

## Day 3 deployment walkthrough

Historical baseline: Day 3 created five resources. The current Bicep also includes Day 4 identity, Key Vault, role assignment and required Entra parameters. A fresh deployment of today's template is therefore not the original five-resource preview. Follow the Day 4 configuration below and review the actual what-if.

These steps document the user-executed workflow. Repeat deployment only when intended; inspect what-if and stay within the approved resource scope. Run commands individually, stopping on errors. Keep one PowerShell session so variables survive between steps.

### 1. Check Azure context and support

~~~powershell
cd D:\RouteWise
az login
az account show --query "{Name:name,State:state}" --output table
az webapp list-runtimes --os linux --output table
az appservice list-locations --sku F1 --linux-workers-enabled --output table
az provider show --namespace Microsoft.Web --query "resourceTypes[?resourceType=='staticSites'].locations | [0]" --output table
az provider show --namespace Microsoft.Web --query registrationState --output tsv
az provider show --namespace Microsoft.Insights --query registrationState --output tsv
az provider show --namespace Microsoft.OperationalInsights --query registrationState --output tsv
~~~

The selected configuration is Python 3.12, Central India for API/monitoring and East Asia for the frontend. Listed availability does not guarantee subscription quota or deployment capacity.

### 2. Compile the infrastructure

[main.bicep](infra/bicep/main.bicep) defines the five resources, HTTPS, Python runtime/startup, exact frontend CORS origin and monitoring settings. [dev.bicepparam](infra/bicep/dev.bicepparam) selects regions and F1.

~~~powershell
az bicep version
# Only if the compiler is absent:
# az bicep install

az bicep build --file infra/bicep/main.bicep --stdout > $null
az bicep build-params --file infra/bicep/dev.bicepparam --stdout > $null
~~~

Compilation creates no Azure resources. The parameter file's using declaration must point to the same main.bicep supplied to deployment commands.

### 3. Create/check the group, validate and preview

~~~powershell
az group exists --name rg-routewise-dev
~~~

On first setup, only if it does not exist:

~~~powershell
az group create --name rg-routewise-dev --location centralindia --tags project=RouteWise environment=learning
~~~

If it exists, inspect its contents; do not reuse a group containing unrelated resources.

~~~powershell
az resource list --resource-group rg-routewise-dev --query "[].{Name:name,Type:type}" --output table
az deployment group validate --resource-group rg-routewise-dev --template-file infra/bicep/main.bicep --parameters infra/bicep/dev.bicepparam --validation-level Provider
az deployment group what-if --resource-group rg-routewise-dev --template-file infra/bicep/main.bicep --parameters infra/bicep/dev.bicepparam
~~~

The first preview showed five creations. Validation checks the provider configuration and permissions; what-if previews changes, not costs. A repeat deployment may show changes/no-change instead. Inspect unexpected changes before continuing.

### 4. Deploy the approved infrastructure

~~~powershell
az deployment group create --name routewise-day3 --resource-group rg-routewise-dev --template-file infra/bicep/main.bicep --parameters infra/bicep/dev.bicepparam --query properties.provisioningState --output tsv
~~~

Expected: Succeeded. If deployment fails, inspect partial resources before retrying; do not automatically upgrade F1 to a paid tier.

Read outputs (the first line is one complete command):

~~~powershell
$routewiseOutputs = az deployment group show --name routewise-day3 --resource-group rg-routewise-dev --query properties.outputs --output json | ConvertFrom-Json
$routewiseApiName = $routewiseOutputs.apiName.value
$routewiseApiUrl = $routewiseOutputs.apiUrl.value
$routewiseWebName = $routewiseOutputs.frontendName.value
$routewiseWebUrl = $routewiseOutputs.frontendUrl.value
$routewiseInsightsName = $routewiseOutputs.insightsName.value
$routewiseWorkspaceName = $routewiseOutputs.workspaceName.value
~~~

Assignment normally prints nothing. A reopened terminal needs these variables loaded again.

### 5. Enable application telemetry

The existing code in [main.py](apps/api/src/routewise/main.py) calls configure_telemetry() before constructing fastapi.FastAPI in production. It reads APPLICATIONINSIGHTS_CONNECTION_STRING, uses the Azure Monitor OpenTelemetry distribution, retains all traces for this small exercise and disables Live Metrics. lru_cache prevents repeated initialization in one process.

The dependency was added with uv add azure-monitor-opentelemetry and is now recorded in pyproject.toml/uv.lock. On a fresh checkout use uv sync --locked, rather than adding it again. A connection-string setting alone does not instrument the app. See [Microsoft's FastAPI import-order guidance](https://learn.microsoft.com/en-us/troubleshoot/azure/azure-monitor/app-insights/telemetry/opentelemetry-troubleshooting-python).

Before packaging:

~~~powershell
cd D:\RouteWise\apps\api
uv sync --locked
uv run --locked pytest -q
~~~

### 6. Export dependencies and package Python source

Stay in D:\RouteWise\apps\api:

~~~powershell
New-Item -ItemType Directory -Force -Path D:\RouteWise\artifacts | Out-Null
uv export --locked --no-dev --no-emit-project --format requirements-txt --output-file ../../artifacts/requirements.txt
~~~

Paste the complete PowerShell here-string below. It passes Python source to the interpreter; the closing '@ must begin its line.

~~~powershell
@'
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

api_root = Path.cwd()
artifact_dir = api_root.parent.parent / "artifacts"
archive_path = artifact_dir / "api.zip"

with ZipFile(archive_path, "w", ZIP_DEFLATED) as archive:
    for source in sorted((api_root / "src").rglob("*.py")):
        archive.write(source, source.relative_to(api_root).as_posix())
    archive.write(artifact_dir / "requirements.txt", "requirements.txt")

with ZipFile(archive_path) as archive:
    assert "requirements.txt" in archive.namelist()
    assert "src/routewise/main.py" in archive.namelist()
    assert archive.testzip() is None

print(f"Created {archive_path}")
print("Verified package layout.")
'@ | uv run --locked python -
~~~

The ZIP root contains requirements.txt and src/routewise/*.py. No .env, Windows .venv or tests are uploaded. This packaging rule covers today's Python-only source; add explicit non-Python runtime assets if later features require them. Rebuild after source or dependency changes.

### 7. Publish the API

~~~powershell
cd D:\RouteWise
az webapp deploy --resource-group rg-routewise-dev --name $routewiseApiName --src-path D:\RouteWise\artifacts\api.zip --type zip
Invoke-RestMethod -Uri "$routewiseApiUrl/health" -TimeoutSec 120
~~~

SCM_DO_BUILD_DURING_DEPLOYMENT enables remote installation of the exported requirements. The configured startup command is:

~~~text
python -m uvicorn routewise.main:create_app --factory --app-dir src --host 0.0.0.0 --port 8000
~~~

Expected health response: status=ok, environment=production. On failure inspect App Service Deployment Center logs and Log stream. F1 can need time to start after idle. [ZIP deployment reference](https://learn.microsoft.com/en-us/azure/app-service/deploy-zip).

### 8. Build React with the Azure API URL

~~~powershell
cd D:\RouteWise\apps\web
npm.cmd ci
$env:VITE_API_BASE_URL = $routewiseApiUrl
npm.cmd run lint
npm.cmd run build
~~~

Stop if lint/build fails. Vite embeds the public API URL at build time. The localhost URL in CI is only a build-check value; deployment needs a fresh build with the Azure URL.

### 9. Deploy the static frontend

Retrieve the existing app's token directly into an environment variable; never print, commit or share it.

~~~powershell
$env:SWA_CLI_DEPLOYMENT_TOKEN = az staticwebapp secrets list --resource-group rg-routewise-dev --name $routewiseWebName --query properties.apiKey --output tsv
if ($LASTEXITCODE -ne 0 -or [string]::IsNullOrWhiteSpace($env:SWA_CLI_DEPLOYMENT_TOKEN)) {
    throw "Could not retrieve the Static Web Apps deployment token."
}

try {
    npx.cmd --yes @azure/static-web-apps-cli@2.1.0 deploy ./dist --env production
    if ($LASTEXITCODE -ne 0) {
        throw "Static Web Apps deployment failed."
    }
}
finally {
    Remove-Item Env:\SWA_CLI_DEPLOYMENT_TOKEN -ErrorAction SilentlyContinue
    Remove-Item Env:\VITE_API_BASE_URL -ErrorAction SilentlyContinue
}
~~~

The token targets the already-created Static Web App. No integrated Functions API is deployed here; React calls the separate App Service API. [SWA CLI deployment reference](https://learn.microsoft.com/en-us/azure/static-web-apps/static-web-apps-cli-deploy).

### 10. Verify browser, CORS and telemetry

Open $routewiseWebUrl. Expect API: ok and Environment: production. In browser Network tools, Check again must call the Azure API /health, not localhost, and return HTTP 200.

~~~powershell
$routewiseHealth = Invoke-WebRequest -UseBasicParsing -Uri "$routewiseApiUrl/health" -Headers @{ Origin = $routewiseWebUrl } -TimeoutSec 120
$routewiseHealth.StatusCode
$routewiseHealth.Headers["Access-Control-Allow-Origin"]
~~~

Expected: 200 and the exact frontend origin. If a five-second UI timeout coincides with F1 cold start, wait for API startup and retry; persistent failures still need investigation.

In Application Insights > Logs, run:

~~~kusto
requests
| where timestamp > ago(30m)
| where url contains "/health"
| project timestamp, name, resultCode, success, duration, operation_Id
| order by timestamp desc
| take 20
~~~

If querying the Log Analytics workspace instead:

~~~kusto
AppRequests
| where TimeGenerated > ago(30m)
| where Url contains "/health"
| project TimeGenerated, Name, ResultCode, Success, DurationMs, OperationId
| order by TimeGenerated desc
| take 20
~~~

Telemetry can take several minutes to appear. A deployed monitoring resource is not itself proof of ingestion. Keep a sanitized result/date as evidence.

### 11. Review costs later and record the release

Check the actual F1/Free tiers, 30-day retention and 0.1 GB ingestion cap. Actual billing review is deferred at the user's request because the deployment is new; billing delays do not imply zero spend. No cost alerts have been implemented yet.

Record the deployment result, browser/telemetry evidence, Git revision and resource inventory in [DEPLOYMENT](docs/DEPLOYMENT.md). Update [ROADMAP](docs/ROADMAP.md), [Azure learning](docs/AZURE-LEARNING.md), [implementation history](docs/IMPLEMENTATION-LOG.md) and the private daily log. Push the intended source/configuration changes and verify the latest CI run.

## Day 4 walkthrough: authentication and Key Vault

Completed below means user-confirmed hosted behavior; local backend tests were independently rerun on 2026-12-22. The alert lab was reported complete on 2026-12-24; automatic resolution was not separately confirmed.

### 1. Register the user-facing applications

Create two single-tenant Entra app registrations in the same tenant:

- **RouteWise API:** request v2 access tokens (`api.requestedAccessTokenVersion = 2`); expose `api://<API_CLIENT_ID>/access_as_user` for delegated access.
- **RouteWise SPA:** configure the SPA platform with local and hosted root URLs plus `/redirect.html` callbacks. Add the API's delegated `access_as_user` permission. No client secret or implicit grant is needed. Tenant consent policy still applies.

The production callback is `https://gentle-beach-075ada800.6.azurestaticapps.net/redirect.html`. Keep the local callback as well. Do not confuse tenant ID, API client ID, SPA client ID and the later Managed Identity principal ID.

### 2. Connect browser sign-in to API authorization

`apps/web/src/auth.ts` configures MSAL; `main.tsx` initializes it and supplies MsalProvider. `redirect.html` handles the MSAL bridge and is included as a separate Vite build entry. CompletionPanel signs in, acquires an access token for the API scope, and sends it as a bearer token.

`api/auth.py` verifies RS256 signatures using the tenant's signing keys, required claims, expiry, issuer, API audience, tenant, token version, user object ID, scope and calling SPA. `build_require_user()` is shared by completion and diagnostic routes. An ID token is not a substitute for an API access token.

| Endpoint | Access / expected behavior |
| --- | --- |
| `GET /health` | Public; returns status and environment |
| `POST /completions` | Requires valid user token; returns mock output |
| `POST /diagnostics/key-vault` | Requires valid user token; performs one bounded secret read and returns only a status |

### 3. Configure and publish authentication

Set `entraTenantId`, `entraApiClientId` and `entraSpaClientId` in `infra/bicep/dev.bicepparam`. Bicep maps these to the API's `ROUTEWISE_ENTRA_*` runtime settings. Validate, preview and deploy within the approved scope using the commands below. The authentication deployment was named `routewise-day4-auth`.

```powershell
Set-Location D:\RouteWise
az bicep build --file infra/bicep/main.bicep --stdout > $null
az deployment group validate --resource-group rg-routewise-dev --parameters infra/bicep/dev.bicepparam
az deployment group what-if --resource-group rg-routewise-dev --parameters infra/bicep/dev.bicepparam
# Only after inspecting the preview and confirming the approved scope:
az deployment group create --name routewise-day4-auth --resource-group rg-routewise-dev --parameters infra/bicep/dev.bicepparam --query properties.provisioningState --output tsv
```

Regenerate requirements and the API ZIP using Day 3 steps 6–7 after every backend/dependency change. For the frontend build, set all four `VITE_*` values shown under local setup, using the Azure API URL and actual registration IDs. Process environment variables override `.env.local`. Run lint/build, verify `Test-Path .\dist\redirect.html` returns True, then use the token-based publication in Day 3 step 9. Clear the temporary `VITE_*` environment variables afterward. Never publish the local API URL or a secret in the browser bundle.

Verify hosted sign-in, mock completion HTTP 200, sign-out, and anonymous completion HTTP 401. The user confirmed this checkpoint.

### 4. Provision the approved vault and API identity

Register the provider before deployment:

```powershell
az provider register --namespace Microsoft.KeyVault --wait
az provider show --namespace Microsoft.KeyVault --query registrationState --output tsv
```

Bicep adds Standard vault `rw-kv-${suffix}` in Central India, RBAC authorization, seven-day soft delete and purge protection. The public HTTPS endpoint requires authenticated RBAC access; private networking remains a later lab. The API gains a system-assigned identity and `ROUTEWISE_KEY_VAULT_URL` / `ROUTEWISE_KEY_VAULT_SECRET_NAME` settings. Neither setting contains the secret value.

The initial vault deployment was `routewise-day4-vault`. It intentionally omitted `apiKeyVaultReader` to allow a denied-access check. **Today's template contains that assignment:** a fresh deployment grants access immediately. To repeat the initial denial lab, omit the assignment before the first deployment in an isolated approved environment. Removing a declaration from an incremental template does not revoke an existing assignment.

### 5. Create the harmless test secret

Read `keyVaultName`, `keyVaultId` and `apiPrincipalId` from deployment outputs. Give the signed-in operator a temporary Key Vault Secrets Officer assignment at this vault only, using `az role assignment create` with a recorded unique assignment name. The API identity is a different principal and receives no permission from this operator grant.

After role propagation, create the test value without printing it:

```powershell
az keyvault secret set --vault-name rw-kv-lv4rubve7ezb4 --name day4-demo --value "routewise-day4-demo-only" --query "{name:name,enabled:attributes.enabled}" --output json
```

This value is intentionally non-sensitive; do not use shell literals for real credentials. Remove only the temporary operator assignment by its recorded resource ID using `az role assignment delete --ids <EXACT-TEMPORARY-ASSIGNMENT-ID>`. Do not remove pre-existing or inherited access.

### 6. Deploy and check the secret reader before the API role grant

`services/key_vault.py` uses async ManagedIdentityCredential and SecretClient, a ten-second timeout, no automatic secret-request retries, and context-manager cleanup. The URL and secret name come from validated settings, not request input. Secret values are not returned or explicitly logged.

Run tests and republish both apps with the new dependencies/source. Sign in and click **Check Key Vault** once. Before the API role grant, the user confirmed HTTP 503 with `{"status":"access_denied"}`. This differs from a caller's HTTP 401/403 authentication failure. `not_configured`, `secret_missing` and `unavailable` require separate investigation.

### 7. Grant API read access and repeat the check

The final `apiKeyVaultReader` Bicep resource grants Key Vault Secrets User (`4633458b-17de-408a-b874-0445c86b69e6`) at this dedicated vault. Its deterministic name uses `guid(keyVault.id, api.id, keyVaultSecretsUserRoleId)`; its recipient uses `api.identity.principalId`. A runtime principal ID cannot be used to calculate the resource name during template evaluation.

After reviewing what-if, the user deployed `routewise-day4-vault-reader`. After RBAC propagation, the same button returned HTTP 200 with `{"status":"ok"}`. Anonymous diagnostic requests still returned HTTP 401, and mock completions continued working. No code change was required between denial and success; permission changed.

### 8. Evidence, costs and remaining work

Backend tests: 35 passed on 2026-12-22, one known warning. Hosted authentication and denied/allowed/anonymous checks are user-confirmed. No new cloud query, frontend build or remote CI inspection was performed for this documentation wrap-up.

Actual charges remain unverified; see [COST-TRACKER](docs/COST-TRACKER.md). Keep ZIPs, environment files, deployment tokens and private learning notes out of Git. The alert resources and controlled diagnostic setting change were separately approved on 2026-12-22.

**Day 4 exit status (2026-12-24):** alert email, restored secret access and disabled rule reported by the user. Live evidence was not independently inspected, and automatic resolution remains unverified. Day 5 evaluation-set persistence is next; a disabled rule is not proof that an existing alert resolved.

For vault cleanup only after explicit instruction, use `az keyvault delete --name rw-kv-lv4rubve7ezb4 --resource-group rg-routewise-dev`; purge protection retains deleted data for seven days. Remove the diagnostic flow/its assignments when retiring the lab, and preserve any identity dependencies introduced later. Do not delete the shared resource group to finish this checkpoint.

## Day 4 alert runbook

Files: `infra/bicep/alerts.bicep` and `alerts.bicepparam`. These deploy separately from `main.bicep`, referencing the existing workspace and Application Insights resource. The retained rule is `routewise-day4-vault-alert` (Central India); the action group is `routewise-day4-email` (Global). The current parameter file disables the rule.

1. **Verify telemetry.** Sign in and click Check Key Vault. Open the **Log Analytics workspace** Logs view and run:

```kusto
AppRequests
| where TimeGenerated > ago(30m)
| where Url endswith "/diagnostics/key-vault"
| project TimeGenerated, Name, ResultCode, Success, _ResourceId
| order by TimeGenerated desc
| take 20
```

Application Insights Logs instead uses `requests`, `timestamp`, `url`, `name`, `resultCode`, `success`, and `operation_Id`. An unresolved AppRequests table can mean the wrong query scope; confirm workspace telemetry before deploying. The alert itself targets the workspace and must use AppRequests.

2. **Load parameters without committing the recipient.** From the repository root:

```powershell
$routewiseOutputs = az deployment group show --name routewise-day4-vault-reader --resource-group rg-routewise-dev --query properties.outputs --output json | ConvertFrom-Json
$routewiseApiName = $routewiseOutputs.apiName.value
$env:ROUTEWISE_ALERT_WORKSPACE = $routewiseOutputs.workspaceName.value
$env:ROUTEWISE_ALERT_INSIGHTS = $routewiseOutputs.insightsName.value
$env:ROUTEWISE_ALERT_EMAIL = Read-Host "Enter your notification email"
```

The parameter file uses `readEnvironmentVariable`; notificationEmail is a secure template parameter, but the recipient remains visible to authorized readers of the action group. Never put credentials in these values.

3. **Preview and deploy when intentionally running the approved lab.** Set `alertEnabled = true` in `alerts.bicepparam` only for the exercise, then run:

```powershell
az bicep build --file infra/bicep/alerts.bicep --stdout > $null
az deployment group validate --resource-group rg-routewise-dev --parameters infra/bicep/alerts.bicepparam
az deployment group what-if --resource-group rg-routewise-dev --parameters infra/bicep/alerts.bicepparam
az deployment group create --name routewise-day4-alert --resource-group rg-routewise-dev --parameters infra/bicep/alerts.bicepparam --query properties.provisioningState --output tsv
```

Initial creation adds two resources; repeat deployment updates them. The rule counts diagnostic HTTP 503 rows for this Application Insights resource, evaluates every 15 minutes over a 30-minute window, uses severity 3 and automatic mitigation, and sends email through the action group. The multiline query uses `format(..., insights.id)` with `{0}`: plain triple-quoted `${insights.id}` remained literal text and produced an unused-resource warning. Compilation alone did not catch the logical failure.

4. **Generate and restore a controlled failure.** Capture the original `ROUTEWISE_KEY_VAULT_SECRET_NAME` and confirm it is `day4-demo`. Temporarily set only that setting to `day4-alert-intentionally-missing` using `az webapp config appsettings set --output none`. After the API restarts, click the authenticated diagnostic once and record `secret_missing` / HTTP 503. Restore `day4-demo` immediately, using a PowerShell `finally` block, and confirm the diagnostic returns `ok`. Do not delete a secret or revoke the working role. Setting changes can restart the API.

5. **Inspect the result.** Confirm the 503 in workspace logs, a Fired alert for this rule, and its fired-alert email (not merely an action-group welcome/test message). Allow evaluation and ingestion delays. A successful later request does not immediately clear the 30-minute lookback. Automatic resolution requires subsequent healthy evaluations; changing the user response to Closed or disabling the rule does not prove resolution. User reports email delivery and restored reads; automatic resolution was not separately confirmed.

6. **Disable the lab rule in source and Azure.** Set `alertEnabled = false` in `alerts.bicepparam`, rerun the deployment command above, and verify:

```powershell
az resource show --resource-group rg-routewise-dev --resource-type Microsoft.Insights/scheduledQueryRules --name routewise-day4-vault-alert --api-version 2023-12-01 --query properties.enabled --output tsv
Remove-Item Env:\ROUTEWISE_ALERT_EMAIL -ErrorAction SilentlyContinue
Remove-Item Env:\ROUTEWISE_ALERT_WORKSPACE -ErrorAction SilentlyContinue
Remove-Item Env:\ROUTEWISE_ALERT_INSIGHTS -ErrorAction SilentlyContinue
```

Expected enabled value: false. The user reports the rule disabled; source was independently inspected with false on 2026-12-24. Rule/action group resources are retained, not deleted. Existing App Service, vault and telemetry remain active; actual costs have not been measured. See COST-TRACKER for dated estimates and exact optional cleanup commands.

## What to commit

Commit source, tests, Bicep/parameter files, documentation, CI workflow, pyproject.toml, uv.lock and package-lock.json. Generated artifacts/api.zip and artifacts/requirements.txt are reproducible outputs and are excluded by /artifacts/. Also keep .env, .venv, node_modules, dist and docs/local out of Git.

For the Day 4 push, include both new alert files and keep `alerts.bicepparam` set to false. Review `git diff --check` and `git status --short`, then confirm both CI jobs pass after your push. No commit or push is performed by the assistant during documentation updates.

~~~powershell
cd D:\RouteWise
git check-ignore -v artifacts/api.zip artifacts/requirements.txt docs/local/DAILY-LEARNING.md
git ls-files '*.zip' 'artifacts/*'
git status --short
~~~

The second command should print nothing for this project. Ignore rules do not untrack already committed files; none were tracked during this documentation review.

## Rollback and cleanup

For a code rollback, rebuild and redeploy a previously verified source revision using its lockfiles and the same Azure URLs; automatic rollback and deployment slots are not implemented yet. An infrastructure failure may leave partial resources.

Cleanup is destructive and separate from normal deployment. Inspect the dedicated group, confirm it contains only disposable RouteWise resources, and obtain explicit cleanup approval before executing the deletion:

~~~powershell
az resource list --resource-group rg-routewise-dev --query "[].{Name:name,Type:type}" --output table
# Only after explicit cleanup approval:
# az group delete --name rg-routewise-dev
~~~

Verify remaining resources and billing afterward. Do not delete the group merely to finish Day 3; it currently hosts the working demo.

## Learning workflow

The user writes application code; Codex supplies follow-alongs and reviews. [AGENTS.md](AGENTS.md) preserves that preference. Invoke workflows such as $feature-implementation or $documentation-and-learning; see [capabilities](docs/CODEX-CAPABILITIES.md).

The [daily learning log](docs/local/DAILY-LEARNING.md) is private and Git-ignored, so its link is available locally but absent from fresh clones until recreated. It records actual symbols, inputs/outputs, errors, exercises and user-reported comfort. Next target: Day 5, create and persist an evaluation question through the protected API and UI; review Azure SQL costs before provisioning.

