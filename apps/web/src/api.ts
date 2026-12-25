export type HealthResponse = {
    status: 'ok',
    environment: string
}

export type CompletionResponse = {
    provider: string
    model: string
    text: string
    usage: {
        input_tokens: number | null
        output_tokens: number | null
    }
    latency_ms: number
    attempts: Array<{
        number: number
        latency_ms: number
        status_code: number | null
        error: string | null
        usage: {
            input_tokens: number | null
            output_tokens: number | null
        }
    }>
}

export type EvaluationQuestion = {
    id: string
    prompt: string
    expected_answer: string | null
}

export async function listQuestions(
    accessToken: string,
): Promise<EvaluationQuestion[]> {
    const baseUrl = import.meta.env.VITE_API_BASE_URL

    if (!baseUrl) {
        throw new Error('VITE_API_BASE_URL is not conifgured')
    }

    const response = await fetch(`${baseUrl}/questions?limit=50`, {
        headers: { Authorization: `Bearer ${accessToken}` },
        signal: AbortSignal.timeout(10000),
    })

    if (!response.ok) {
        throw new Error(`Could not load questions: HTTP ${response.status}`)
    }

    return response.json()
}

export async function createQuestion(
    accessToken: string,
    prompt: string,
    expectedAnswer: string,
): Promise<EvaluationQuestion> {
    const baseUrl = import.meta.env.VITE_API_BASE_URL

    if (!baseUrl) {
        throw new Error('VITE_API_BASE_URL is not configured')
    }

    const response = await fetch(`${baseUrl}/questions`, {
        method: 'POST',
        headers: {
            Authorization: `Bearer ${accessToken}`,
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            prompt,
            expected_answer: expectedAnswer.trim() || null,
        }),
        signal: AbortSignal.timeout(10000),
    })

    if (!response.ok) {
        throw new Error(`Could not save question: HTTP ${response.status}`)
    }

    return response.json()

}

export async function submitCompletion(
    prompt: string,
    accessToken: string,
): Promise<CompletionResponse> {
    const baseUrl = import.meta.env.VITE_API_BASE_URL

    if (!baseUrl) {
        throw new Error('VITE_API_BASE_URL is not configured')
    }
    const response = await fetch(`${baseUrl}/completions`, {
        method: 'POST',
        headers: {
            Authorization: `Bearer ${accessToken}`,
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            model: 'test-model',
            messages: [
                { role: 'user', content: prompt },
            ],
            max_tokens: 256,
        }),
        signal: AbortSignal.timeout(15000),
    })

    if (response.status === 401) {
        throw new Error('Your access token was rejected. Sign in again.')
    }

    if (response.status === 403) {
        throw new Error('Your account or application lacks API permission.')
    }

    if (!response.ok) {
        throw new Error(`Completion failed: HTTP ${response.status}`)
    }
    return response.json()
}

export async function getHealth(): Promise<HealthResponse> {
    const baseUrl = import.meta.env.VITE_API_BASE_URL

    if (!baseUrl) {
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

export async function checkKeyVault(
    accessToken: string,
): Promise<string> {
    const baseUrl = import.meta.env.VITE_API_BASE_URL

    if (!baseUrl) {
        throw new Error('VITE_API_BASE_URL is not configured')
    }

    const response = await fetch(`${baseUrl}/diagnostics/key-vault`, {
        method: 'POST',
        headers: {
            Authorization: `Bearer ${accessToken}`,
        },
        signal: AbortSignal.timeout(20000),
    })

    if (response.status === 401) {
        throw new Error('Your access token was rejected. Sign in again.')
    }

    if (response.status === 403) {
        throw new Error('You do not have permission to run this check.')
    }

    if (response.status !== 200 && response.status !== 503) {
        throw new Error(`Vault check failed: HTTP ${response.status}`)
    }

    const data: unknown = await response.json()

    if (
        typeof data !== 'object' ||
        data === null ||
        !('status' in data) ||
        typeof data.status !== 'string'
    ) {
        throw new Error('The API returned an unexpected diagnostic response.')
    }

    const allowedStatuses = [
        'ok',
        'not_confiugured',
        'access_denied',
        'secret_missing',
        'unavailable',
    ]

    if (!allowedStatuses.includes(data.status)) {
        throw new Error('The API returned an unknown diagnostic status.')
    }

    return data.status
}