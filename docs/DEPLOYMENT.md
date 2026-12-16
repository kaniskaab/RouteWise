# Deployment runbook (planned)

No deployment exists. No Azure CLI session, subscription or resource eligibility has been checked.

## Approval gate
Prepare a concrete resource/SKU/region inventory, subscription check, current price evidence, expected ongoing cost, IaC diff and cleanup commands. Obtain explicit user approval before provisioning or paid calls. Do not delete shared resources.

## Intended sequence
1. Reproduce tests and build locally with locked dependencies.
2. Prepare Bicep for the minimal approved API, frontend and storage scope.
3. Configure Entra identity, managed identity and Key Vault access with least privilege; restrict CORS and protect API endpoints.
4. Configure GitHub Actions using federated identity where supported; avoid long-lived deployment secrets.
5. Review infrastructure changes, obtain approval, deploy and apply database migrations with a rollback plan.
6. Run authenticated smoke tests, verify logs/correlation IDs and inspect cost/monitoring settings.

## Rollback and cleanup
Specify the release artifact, migration compatibility and previous version before rollout. Use deployment slots only if the selected plan supports them at an approved price. Inventory an experiment resource group before suggesting deletion; provide exact verified resource names and obtain required approval.
Commands will be added only when real resource names, tooling and deployment choices are known.

