import { useQuery } from '@tanstack/react-query'
import { getHealth } from './api'
import CompletionPanel from './CompletionPanel'
import { useMsal } from '@azure/msal-react'
import EvaluationQuestions from './EvaluationQuestions'

export default function App() {
  const health = useQuery({
      queryKey: ['health'],
      queryFn: getHealth,
      retry: false,
  })

  const { accounts } = useMsal()
  const accountKey = accounts[0]?.homeAccountId ?? 'signed-out'

  return (
    <main>
      <h1>RouteWise</h1>
      <p>Sign in and submit a prompt</p>

      {health.isPending && <p role="status">Checking API...</p>}

      {health.isError && (
        <p role="alert">
          Could not reach the API: {health.error.message}
        </p>
      )}

      {health.isSuccess && (
        <p role="status">
          API: {health.data.status} Environment: {health.data.environment}
        </p>
      )}

      <button 
        onClick={() => void health.refetch()}
        disabled={health.isFetching}
      >
        Check again
      </button>
      <CompletionPanel/>
      <EvaluationQuestions key={accountKey}/>
    </main>
  )
}