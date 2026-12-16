export type HealthResponse = {
    status: 'ok',
    environment: string
}

export async function getHealth(): Promise<HealthResponse> {
    const baseUrl = import.meta.env.VITE_API_BASE_URL

    if(!baseUrl) {
        throw new Error('VITE_API_BASE_URL is not configured')
    }

    const response = await fetch(`${baseUrl}/health`, {
        signal: AbortSignal.timeout(5000),
    })

    if (!response.ok) {
        throw new Error(`Health request failed: HTTP ${response.status}`)
    }

    return response.json()
}