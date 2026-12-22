import { PublicClientApplication } from "@azure/msal-browser";


const tenantId = import.meta.env.VITE_ENTRA_TENANT_ID
const spaClientId = import.meta.env.VITE_ENTRA_SPA_CLIENT_ID
const apiClientId = import.meta.env.VITE_ENTRA_API_CLIENT_ID

if (!tenantId || !spaClientId || !apiClientId){
    throw new Error('Entra configuration is missing')
}

export const apiScopes = [
    `api://${apiClientId}/access_as_user`,
]

export const msalInstance = new PublicClientApplication({
    auth: {
        clientId: spaClientId,
        authority: `https://login.microsoftonline.com/${tenantId}`,
        redirectUri:  `${window.location.origin}/redirect.html`,
        postLogoutRedirectUri: `${window.location.origin}/`,
    },
    cache: {
        cacheLocation: 'sessionStorage',
    }
})