using './alerts.bicep'

param location = 'centralindia'
param workspaceName = readEnvironmentVariable('ROUTEWISE_ALERT_WORKSPACE')
param insightsName = readEnvironmentVariable('ROUTEWISE_ALERT_INSIGHTS')
param notificationEmail = readEnvironmentVariable('ROUTEWISE_ALERT_EMAIL')

param alertEnabled = false
