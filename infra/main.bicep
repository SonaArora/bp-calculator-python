@description('Azure region for every resource')
param location string = resourceGroup().location

@description('Image to run, e.g. ghcr.io/owner/repo:commit-sha')
param image string

@description('GitHub repository allowed to deploy, as owner/repo (case matters)')
param githubRepo string = 'SonaArora/bp-calculator-python'

@secure()
@description('Django secret key for both apps')
param djangoSecretKey string

var prefix = 'bp'

// --- Monitoring ---
resource logs 'Microsoft.OperationalInsights/workspaces@2023-09-01' = {
  name: '${prefix}-logs'
  location: location
  properties: {
    sku: { name: 'PerGB2018' }
    retentionInDays: 30
  }
}

resource appInsights 'Microsoft.Insights/components@2020-02-02' = {
  name: '${prefix}-insights'
  location: location
  kind: 'web'
  properties: {
    Application_Type: 'web'
    WorkspaceResourceId: logs.id
  }
}

// --- Hosting ---
resource containerEnv 'Microsoft.App/managedEnvironments@2025-01-01' = {
  name: '${prefix}-env'
  location: location
  properties: {
    appLogsConfiguration: {
      destination: 'log-analytics'
      logAnalyticsConfiguration: {
        customerId: logs.properties.customerId
        sharedKey: logs.listKeys().primarySharedKey
      }
    }
    environmentMode: 'WorkloadProfiles'
    workloadProfiles: [
      {
        name: 'Consumption'
        workloadProfileType: 'Consumption'
      }
    ]
  }
}

var apps = [
  { name: '${prefix}-qa', revisionsMode: 'Single' }
  { name: '${prefix}-prod', revisionsMode: 'Multiple' }
]

resource containerApps 'Microsoft.App/containerApps@2025-01-01' = [for item in apps: {
  name: item.name
  location: location
  properties: {
    managedEnvironmentId: containerEnv.id
    workloadProfileName: 'Consumption'
    configuration: {
      activeRevisionsMode: item.revisionsMode
      ingress: {
        external: true
        targetPort: 8000
        transport: 'auto'
        allowInsecure: false
      }
      secrets: [
        { name: 'django-secret-key', value: djangoSecretKey }
        { name: 'appinsights-connection', value: appInsights.properties.ConnectionString }
      ]
    }
    template: {
      containers: [
        {
          name: 'web'
          image: image
          resources: { cpu: json('0.25'), memory: '0.5Gi' }
          env: [
            { name: 'DJANGO_SECRET_KEY', secretRef: 'django-secret-key' }
            { name: 'DJANGO_ALLOWED_HOSTS', value: '.${containerEnv.properties.defaultDomain}' }
            { name: 'APPLICATIONINSIGHTS_CONNECTION_STRING', secretRef: 'appinsights-connection' }
          ]
        }
      ]
      scale: { minReplicas: 1, maxReplicas: 2 }
    }
  }
}]

// --- The identity GitHub Actions uses to log in (OIDC, no password) ---
resource deployer 'Microsoft.ManagedIdentity/userAssignedIdentities@2023-01-31' = {
  name: '${prefix}-github'
  location: location
}

var githubEnvironments = [ 'qa', 'production' ]

@batchSize(1)
resource federated 'Microsoft.ManagedIdentity/userAssignedIdentities/federatedIdentityCredentials@2023-01-31' = [for name in githubEnvironments: {
  parent: deployer
  name: 'github-${name}'
  properties: {
    issuer: 'https://token.actions.githubusercontent.com'
    subject: 'repo:${githubRepo}:environment:${name}'
    audiences: [ 'api://AzureADTokenExchange' ]
  }
}]

var contributorRoleId = 'b24988ac-6180-42a0-ab88-20f7382dd24c'

resource deployerRole 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  name: guid(resourceGroup().id, deployer.id, contributorRoleId)
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', contributorRoleId)
    principalId: deployer.properties.principalId
    principalType: 'ServicePrincipal'
  }
}

output qaUrl string = 'https://${containerApps[0].properties.configuration.ingress.fqdn}'
output prodUrl string = 'https://${containerApps[1].properties.configuration.ingress.fqdn}'
output githubClientId string = deployer.properties.clientId
output tenantId string = tenant().tenantId
output subscriptionId string = subscription().subscriptionId
