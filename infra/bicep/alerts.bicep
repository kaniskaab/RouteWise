targetScope = 'resourceGroup'

param location string = 'centralindia'
param workspaceName string
param insightsName string

@secure()
param notificationEmail string 

@description('Enable only while running the alert exercise')
param alertEnabled bool = false

resource workspace 'Microsoft.OperationalInsights/workspaces@2023-09-01' existing = {
  name: workspaceName
}

resource insights 'Microsoft.Insights/components@2020-02-02' existing = {
  name: insightsName
}

resource emailGroup 'Microsoft.Insights/actionGroups@2023-01-01' = {
  name: 'routewise-day4-email'
  location: 'global'
  properties: {
    groupShortName: 'RW-Day4'
    enabled: true
    emailReceivers: [
      {
        name: 'LearningNotification'
        emailAddress: notificationEmail
        useCommonAlertSchema: true
      }
    ]
  }
}

resource vaultAlert 'Microsoft.Insights/scheduledQueryRules@2023-12-01' = {
  name: 'routewise-day4-vault-alert'
  location: location
  kind: 'LogAlert'
  properties: {
    displayName: 'RouteWise Day 4 vault diagnostic failure'
    description:'Learning exercise: a protected vault diagnostic returned HTTP 503.'
    enabled: alertEnabled
    severity: 3
    evaluationFrequency: 'PT15M'
    windowSize: 'PT30M'
    scopes: [
      workspace.id
    ]
    criteria: {
      allOf: [
        {
          query : format('''
AppRequests
| where _ResourceId =~ '{0}'
| where Url endswith "diagnostics/key-vault"
| where ResultCode == "503"
''', insights.id)
        timeAggregation: 'Count'
        operator: 'GreaterThan'
        threshold: 0
        failingPeriods: {
          numberOfEvaluationPeriods: 1
          minFailingPeriodsToAlert: 1
        }
        }
      ]
    }
    autoMitigate: true
    actions: {
      actionGroups: [
        emailGroup.id
      ]
    }
  }
} 

output alertRuleId string = vaultAlert.id
output actionGroupId string = emailGroup.id
