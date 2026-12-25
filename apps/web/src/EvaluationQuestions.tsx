import { useState } from 'react'
import { useMsal } from '@azure/msal-react'
import { InteractionStatus } from '@azure/msal-browser'
import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query'

import { apiScopes } from './auth'
import { createQuestion, listQuestions } from './api'


export default function EvaluationQuestions() {
  const { instance, accounts, inProgress } = useMsal()
  const account = accounts[0]
  const queryClient = useQueryClient()

  const [prompt, setPrompt] = useState('')
  const [expectedAnswer, setExpectedAnswer] = useState('')

  const queryKey = [
    'evaluation-questions',
    account?.tenantId,
    account?.localAccountId,
  ]

  async function getAccessToken() {
    if (!account) {
      throw new Error('Sign in first.')
    }

    try {
      const result = await instance.acquireTokenSilent({
        account,
        scopes: apiScopes,
      })

      return result.accessToken
    } catch (error) {
      throw new Error(
        'Please sign in again before accessing questions.',
        { cause: error },
      )
    }
  }

  const questions = useQuery({
    queryKey,
    queryFn: async () => listQuestions(await getAccessToken()),
    enabled: Boolean(account) && inProgress === InteractionStatus.None,
    retry: false,
  })

  const save = useMutation({
    mutationFn: async () =>
      createQuestion(
        await getAccessToken(),
        prompt.trim(),
        expectedAnswer,
      ),
    onSuccess: async () => {
      setPrompt('')
      setExpectedAnswer('')
      await queryClient.invalidateQueries({ queryKey })
    },
    retry: false,
  })

  if (!account) {
    return <p>Sign in above to manage your evaluation questions.</p>
  }

  const busy =
    save.isPending || inProgress !== InteractionStatus.None

  return (
    <section aria-labelledby="questions-title">
      <h2 id="questions-title">Evaluation questions</h2>

      <form
        onSubmit={(event) => {
          event.preventDefault()

          if (prompt.trim() && !busy) {
            save.mutate()
          }
        }}
      >
        <p>
          <label htmlFor="question-prompt">Question</label>
        </p>
        <textarea
          id="question-prompt"
          value={prompt}
          onChange={(event) => setPrompt(event.target.value)}
          maxLength={12000}
          rows={4}
          required
          disabled={busy}
        />

        <p>
          <label htmlFor="expected-answer">
            Expected answer (optional)
          </label>
        </p>
        <textarea
          id="expected-answer"
          value={expectedAnswer}
          onChange={(event) => setExpectedAnswer(event.target.value)}
          maxLength={12000}
          rows={3}
          disabled={busy}
        />

        <p>
          <button disabled={busy || !prompt.trim()}>
            {save.isPending ? 'Saving...' : 'Save question'}
          </button>
        </p>
      </form>

      {save.isError && <p role="alert">{save.error.message}</p>}
      {save.isSuccess && <p role="status">Question saved.</p>}

      {questions.isPending && <p role="status">Loading questions...</p>}
      {questions.isError && (
        <p role="alert">{questions.error.message}</p>
      )}

      {questions.isSuccess && questions.data.length === 0 && (
        <p>No questions saved yet.</p>
      )}

      {questions.isSuccess && (
        <ul>
          {questions.data.map((question) => (
            <li key={question.id}>
              <p>{question.prompt}</p>
              <p>
                Expected answer: {question.expected_answer ?? 'Not provided'}
              </p>
            </li>
          ))}
        </ul>
      )}
    </section>
  )
}