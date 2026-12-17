# RouteWise

AI model routing, RAG, evaluation and cost intelligence, built through guided end-to-end exercises.

**Current milestone (2026-12-17):** the user reports completing the Day 3 deployment walkthrough and confirms the hosted website works. Azure infrastructure deployment and all five resource identities were independently checked earlier; 12 backend tests passed before API publication. Browser/telemetry completion is user-reported, not independently rechecked in this documentation update. Actual Azure charges are pending delayed billing data; they are not assumed to be zero.

Implemented: health UI/API, validated configuration, mock and compatible provider services with offline tests, Azure hosting and production telemetry configuration. The current HTTP application exposes health and generated API docs; provider services are not yet exposed as a completion endpoint. Authentication, evaluation UI, routing strategies, RAG and automated deployment remain future work. CI runs automatically; this release was deployed manually with CLI commands.

## Start locally

Use PowerShell. Python 3.12 is selected by apps/api/.python-version; Node 26 is used in CI.

~~~powershell
cd D:\RouteWise\apps\api
uv sync --locked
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

Run checks:

~~~powershell
cd D:\RouteWise\apps\api
uv run --locked pytest -q
cd D:\RouteWise\apps\web
npm.cmd run lint
npm.cmd run build
~~~

Known warning: Starlette reports deprecation of its HTTPX-backed TestClient. This did not fail the 12-test run.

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

- [Hosted frontend](https://gentle-beach-075ada800.6.azurestaticapps.net)
- [API health](https://routewise-api-lv4rubve7ezb4.azurewebsites.net/health)

These URLs describe the current deployment and may stop working after cleanup. Resource names use uniqueString(resourceGroup().id); a different group/subscription generates different names. The monitoring cap is not a guaranteed financial limit. Actual costs will be reviewed later in [COST-TRACKER](docs/COST-TRACKER.md).

## Day 3 deployment walkthrough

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

## What to commit

Commit source, tests, Bicep/parameter files, documentation, CI workflow, pyproject.toml, uv.lock and package-lock.json. Generated artifacts/api.zip and artifacts/requirements.txt are reproducible outputs and are excluded by /artifacts/. Also keep .env, .venv, node_modules, dist and docs/local out of Git.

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

The [daily learning log](docs/local/DAILY-LEARNING.md) is private and Git-ignored, so its link is available locally but absent from fresh clones until recreated. It records actual symbols, inputs/outputs, errors, exercises and user-reported comfort. Next planned target: Day 4 sign-in and a protected mock-completion flow.

