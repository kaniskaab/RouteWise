import { useQuery } from '@tanstack/react-query'
import { getHealth } from './api'

export default function App() {
  const health = useQuery({
      queryKey: ['health'],
      queryFn: getHealth,
      retry: false,
  })

  return (
    <main>
      <h1>RouteWise</h1>
      <p>Day 1: API Connectivity</p>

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
    </main>
  )
}