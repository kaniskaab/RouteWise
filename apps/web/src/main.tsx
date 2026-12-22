import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import { QueryClient, QueryClientProvider } from '@tanstack/react-query'
import { MsalProvider } from '@azure/msal-react'

import './index.css'
import App from './App.tsx'
import { msalInstance } from './auth.ts'

const queryClient = new QueryClient()

async function bootstrap() {
  await msalInstance.initialize()

  createRoot(document.getElementById('root')!).render(
  <StrictMode>
    <MsalProvider instance={msalInstance}>
      <QueryClientProvider client={queryClient}>
        <App />
      </QueryClientProvider>
    </MsalProvider>
  </StrictMode>,
)
}

void bootstrap().catch(() => {
  document.getElementById('root')!.textContent = 
    'Authentication could not initialize. Check the configuration and reload.'
})
