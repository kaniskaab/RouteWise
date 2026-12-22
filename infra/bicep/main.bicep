targetScope = 'resourceGroup'

@description('Region for the API and monitoring resources.')
param location string = 'centralindia'

@description('Supported Static Web Apps region, selected before deployment.')
param staticWebLocation string 

@description('Tenant containing the Routewise app registrations.')
param entraTenantId string

@description('Application client ID of the Routewise API registration.')
param entraApiClientId string

@description('Application client ID of the RouteWie SPA registration.')
param entraSpaClientId string

@allowed([
    'F1'
    'B1'
])

@description('App Service tier. F1 is the initial candidate; B1 needs cost approval.')
param appServiceSku string = 'F1'

var suffix = uniqueString(resourceGroup().id)
var tags = {
    project: 'RouteWise'
    environment: 'learning'
}

var keyVaultSecretsUserRoleId = subscriptionResourceId(
    'Microsoft.Authorization/roleDefinitions',
    '4633458b-17de-408a-b874-0445c86b69e6'
)

resource apiKeyVaultReader 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
    name: guid(
        keyVault.id,
        api.id,
        keyVaultSecretsUserRoleId
    )
    scope: keyVault
    properties: {
        roleDefinitionId: keyVaultSecretsUserRoleId
        principalId: api.identity.principalId
        principalType: 'ServicePrincipal'
    }
}

resource frontend 'Microsoft.Web/staticSites@2024-11-01' = {
    name: 'routewise-web-${suffix}'
    location: staticWebLocation
    tags: tags
    sku: {
        name: 'Free'
        tier: 'Free'
    }
    properties: {}
}


resource plan 'Microsoft.Web/serverfarms@2024-11-01' = {
    name: 'routewise-plan-${suffix}'
    location: location
    tags: tags
    kind: 'linux'
    sku: {
        name: appServiceSku
        tier: appServiceSku == 'F1' ? 'Free' : 'Basic'
    }
    properties: {
        reserved: true
    }
}

resource workspace 'Microsoft.OperationalInsights/workspaces@2023-09-01' = {
    name: 'routewise-logs-${suffix}'
    location: location
    tags: tags
    properties: {
        sku: {
            name: 'PerGB2018'
        }
        retentionInDays: 30
        workspaceCapping: {
            dailyQuotaGb: json('0.1')
        }
    }
}

resource insights 'Microsoft.Insights/components@2020-02-02' = {
    name: 'routewise-insights-${suffix}'
    location: location
    tags: tags
    kind: 'web'
    properties: {
        Application_Type: 'web'
        WorkspaceResourceId: workspace.id
    }
}

resource keyVault 'Microsoft.KeyVault/vaults@2024-11-01' = {
    name: 'rw-kv-${suffix}'
    location: location
    tags: tags
    properties: {
        tenantId: subscription().tenantId
        sku: {
            family: 'A'
            name: 'standard'
        }
        enableRbacAuthorization: true
        accessPolicies: []
        enableSoftDelete: true
        softDeleteRetentionInDays: 7
        enablePurgeProtection: true
        publicNetworkAccess: 'Enabled'
        networkAcls: {
            bypass: 'None'
            defaultAction: 'Allow'
        }
    }
}

resource api 'Microsoft.Web/sites@2024-11-01' = {
    name: 'routewise-api-${suffix}'
    location: location
    tags: tags
    kind: 'app,linux'
    identity: {
        type: 'SystemAssigned'
    }
    properties: {
        serverFarmId: plan.id
        httpsOnly: true
        siteConfig: {
            linuxFxVersion: 'PYTHON|3.12'
            alwaysOn: appServiceSku == 'B1'
            minTlsVersion: '1.2'
            ftpsState: 'Disabled'
            appCommandLine: 'python -m uvicorn routewise.main:create_app --factory --app-dir src --host 0.0.0.0 --port 8000'
            appSettings: [
                {
                    name: 'SCM_DO_BUILD_DURING_DEPLOYMENT'
                    value: 'true'
                }
                {
                    name: 'ROUTEWISE_ENV'
                    value: 'production'
                }
                {
                    name: 'ROUTEWISE_WEB_ORIGIN'
                    value: 'https://${frontend.properties.defaultHostname}'
                }
                {
                    name: 'APPLICATIONINSIGHTS_CONNECTION_STRING'
                    value: insights.properties.ConnectionString
                }
                {
                    name: 'ROUTEWISE_LLM_PROVIDER'
                    value: 'mock'
                }
                {
                    name: 'ROUTEWISE_ENTRA_TENANT_ID'
                    value: entraTenantId
                }
                {
                    name: 'ROUTEWISE_ENTRA_API_CLIENT_ID'
                    value: entraApiClientId
                }
                {
                    name: 'ROUTEWISE_ENTRA_SPA_CLIENT_ID'
                    value: entraSpaClientId
                }
                {
                    name: 'ROUTEWISE_KEY_VAULT_URL'
                    value: keyVault.properties.vaultUri
                }
                {
                    name: 'ROUTEWISE_KEY_VAULT_SECRET_NAME'
                    value: 'day4-demo'
                }
            ]
        }
    }
}

output apiUrl string = 'https://${api.properties.defaultHostName}'
output frontendUrl string = 'https://${frontend.properties.defaultHostname}'
output apiName string = api.name
output frontendName string = frontend.name
output insightsName string = insights.name
output workspaceName string = workspace.name
output keyVaultName string = keyVault.name
output keyVaultId string = keyVault.id
output keyVaultUrl string = keyVault.properties.vaultUri
output apiPrincipalId string = api.identity.principalId
