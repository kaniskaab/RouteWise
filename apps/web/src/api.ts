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

export type QuestionInput = {
    prompt: string
    expected_answer: string | null
    rubric: string
    category: string
    difficulty: 'easy' | 'medium' | 'hard'
    split: 'dev' | 'held_out'
    tags: string[]
}

export type EvaluationQuestion = QuestionInput & {
    id: string
    version: number
}

export type QuestionPage = {
    items: EvaluationQuestion[]
    total: number
    limit: number
    offset: number
}

export async function listQuestions(
    accessToken: string,
    options: { q: string; limit: number; offset: number },
): Promise<QuestionPage> {
    const baseUrl = import.meta.env.VITE_API_BASE_URL

    if (!baseUrl) {
        throw new Error('VITE_API_BASE_URL is not conifgured')
    }

    const params = new URLSearchParams({
        q: options.q,
        limit: String(options.limit),
        offset: String(options.offset),
    })
    const response = await fetch(`${baseUrl}/questions?${params}`, {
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
    body: QuestionInput,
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
        body: JSON.stringify(body),
        signal: AbortSignal.timeout(10000),
    })

    if (!response.ok) {
        throw new Error(`Could not save question: HTTP ${response.status}`)
    }

    return response.json()

}

export async function updateQuestion(
    accessToken: string,
    id: string,
    body: QuestionInput,
    expectedVersion: number,
): Promise<EvaluationQuestion> {
    const baseUrl = import.meta.env.VITE_API_BASE_URL

    if (!baseUrl) {
        throw new Error('VITE_API_BASE_URL is not configured')
    }

    const response = await fetch(`${baseUrl}/questions/${id}`, {
        method: 'PUT',
        headers: {
            Authorization: `Bearer ${accessToken}`,
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({
            ...body,
            expected_version: expectedVersion,
        }),
        signal: AbortSignal.timeout(10000),
    })
    if (response.status === 409) {
        throw new Error(
            'This question changed elsewhere. Cancel editing, reload, and try again.',
        )
    }

    if (response.status === 404) {
        throw new Error('This question is no longer available.')
    }

    if (!response.ok) {
        throw new Error(`Could not update question: HTTP ${response.status}`)
    }

    return response.json()
}

export async function archiveQuestion(
  accessToken: string,
  id: string,
  expectedVersion: number,
): Promise<void> {
  const baseUrl = import.meta.env.VITE_API_BASE_URL

  if (!baseUrl) {
    throw new Error('VITE_API_BASE_URL is not configured')
  }

  const response = await fetch(
    `${baseUrl}/questions/${id}?expected_version=${expectedVersion}`,
    {
      method: 'DELETE',
      headers: { Authorization: `Bearer ${accessToken}` },
      signal: AbortSignal.timeout(10000),
    },
  )

  if (response.status === 409) {
    throw new Error('This question changed elsewhere. Reload before archiving.')
  }

  if (response.status === 404) {
    throw new Error('This question is no longer available.')
  }

  if (!response.ok) {
    throw new Error(`Could not archive question: HTTP ${response.status}`)
  }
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
        'not_configured',
        'access_denied',
        'secret_missing',
        'unavailable',
    ]

    if (!allowedStatuses.includes(data.status)) {
        throw new Error('The API returned an unknown diagnostic status.')
    }

    return data.status
}