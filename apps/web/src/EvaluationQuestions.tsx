import { useState } from 'react'
import { useMsal } from '@azure/msal-react'
import { InteractionStatus } from '@azure/msal-browser'
import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query'

import { apiScopes } from './auth'
import { archiveQuestion, createQuestion, listQuestions, updateQuestion } from './api'
import type { EvaluationQuestion, QuestionInput } from './api'


export default function EvaluationQuestions() {
    const { instance, accounts, inProgress } = useMsal()
    const account = accounts[0]
    const queryClient = useQueryClient()

    const [prompt, setPrompt] = useState('')
    const [expectedAnswer, setExpectedAnswer] = useState('')

    const [rubric, setRubric] = useState('')
    const [category, setCategory] = useState('general')
    const [difficulty, setDifficulty] = useState<QuestionInput['difficulty']>('medium')
    const [split, setSplit] = useState<QuestionInput['split']>('dev')
    const [tagsText, setTagsText] = useState('')

    const [editing, setEditing] = useState<EvaluationQuestion | null>(null)
    const [searchInput, setSearchInput] = useState('')
    const [search, setSearch] = useState('')
    const [page, setPage] = useState(0)

    const pageSize = 10

    const ownerQueryKey = [
        'evaluation-questions',
        account?.tenantId,
        account?.localAccountId,
    ]

    const queryKey = [...ownerQueryKey, search, page]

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
        queryFn: async () => listQuestions(await getAccessToken(), {
            q: search,
            limit: pageSize,
            offset: page * pageSize,
        }),
        enabled: Boolean(account) && inProgress === InteractionStatus.None,
        retry: false,
    })

    function clearEditor() {
        setEditing(null)
        setPrompt('')
        setExpectedAnswer('')
        setRubric('')
        setCategory('general')
        setDifficulty('medium')
        setSplit('dev')
        setTagsText('')
    }

    function beginEdit(question: EvaluationQuestion) {
        setEditing(question)
        setPrompt(question.prompt)
        setExpectedAnswer(question.expected_answer ?? '')
        setRubric(question.rubric)
        setCategory(question.category)
        setDifficulty(question.difficulty)
        setSplit(question.split)
        setTagsText(question.tags.join(', '))
        save.reset()
    }
    const save = useMutation({
        mutationFn: async () => {
            const body: QuestionInput = {
                prompt: prompt.trim(),
                expected_answer: expectedAnswer.trim() || null,
                rubric: rubric.trim(),
                category: category.trim(),
                difficulty,
                split,
                tags: [...new Set(
                    tagsText
                        .split(',')
                        .map((tag) => tag.trim())
                        .filter(Boolean),
                )],
            }
            const token = await getAccessToken()

            if (editing) {
                return updateQuestion(
                    token,
                    editing.id,
                    body,
                    editing.version,
                )
            }

            return createQuestion(token, body)
        },
        onSuccess: async () => {
            clearEditor()
            setPage(0)
            await queryClient.invalidateQueries({ queryKey: ownerQueryKey })
        },
        retry: false,
    })

    const archive = useMutation({
        mutationFn: async (question: EvaluationQuestion) =>
            archiveQuestion(
                await getAccessToken(),
                question.id,
                question.version,
            ),
        onSuccess: async () => {
            setPage(0)
            await queryClient.invalidateQueries({
                queryKey: ownerQueryKey,
            })
        },
        retry: false,
    })

    if (!account) {
        return <p>Sign in above to manage your evaluation questions.</p>
    }

    const busy =
        save.isPending || archive.isPending || inProgress !== InteractionStatus.None

    return (
        <section aria-labelledby="questions-title">
            <h2 id="questions-title">Evaluation questions</h2>

            <form
                onSubmit={(event) => {
                    event.preventDefault()

                    if (prompt.trim() && category.trim() && !busy) {
                        save.mutate()
                    }
                }}
            >
                <p>
                    {editing
                        ? `Editing question, revision ${editing.version}`
                        : 'Create a question'}
                </p>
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
                    <label htmlFor="question-rubric">Grading rubric</label>
                </p>
                <textarea
                    id="question-rubric"
                    value={rubric}
                    onChange={(event) => setRubric(event.target.value)}
                    maxLength={12000}
                    rows={3}
                    disabled={busy}
                />

                <p>
                    <label htmlFor="question-category">Category</label>
                </p>
                <input
                    id="question-category"
                    value={category}
                    onChange={(event) => setCategory(event.target.value)}
                    maxLength={100}
                    required
                    disabled={busy}
                />

                <p>
                    <label htmlFor="question-difficulty">Difficulty</label>
                </p>
                <select
                    id="question-difficulty"
                    value={difficulty}
                    onChange={(event) =>
                        setDifficulty(
                            event.target.value as QuestionInput['difficulty'],
                        )
                    }
                    disabled={busy}
                >
                    <option value="easy">Easy</option>
                    <option value="medium">Medium</option>
                    <option value="hard">Hard</option>
                </select>

                <p>
                    <label htmlFor="question-split">Dataset split</label>
                </p>
                <select
                    id="question-split"
                    value={split}
                    onChange={(event) =>
                        setSplit(event.target.value as QuestionInput['split'])
                    }
                    disabled={busy}
                >
                    <option value="dev">Development</option>
                    <option value="held_out">Held-out</option>
                </select>

                <p>
                    <label htmlFor="question-tags">
                        Tags, separated by commas
                    </label>
                </p>
                <input
                    id="question-tags"
                    value={tagsText}
                    onChange={(event) => setTagsText(event.target.value)}
                    aria-describedby="tags-help"
                    disabled={busy}
                />
                <p id="tags-help">
                    Up to 20 tags, each at most 50 characters.
                </p>

                <p>
                    <button disabled={busy || !prompt.trim() || !category.trim()}>
                        {save.isPending ? 'Saving...' : editing ? 'Save changes' : 'Create question'}
                    </button>
                    {editing && (
                        <button
                            type="button"
                            disabled={busy}
                            onClick={() => {
                                clearEditor()
                                save.reset()
                            }}
                        >
                            Cancel editing
                        </button>
                    )}
                </p>
            </form>

            <form
                onSubmit={(event) => {
                    event.preventDefault()
                    setPage(0)
                    setSearch(searchInput.trim())
                }}
            >
                <label htmlFor="question-search">Search questions</label>
                <input
                    id="question-search"
                    value={searchInput}
                    onChange={(event) => setSearchInput(event.target.value)}
                    maxLength={200}
                    disabled={busy || editing !== null}
                />
                <button disabled={busy || editing !== null}>
                    Search
                </button>
            </form>

            <button
                type="button"
                disabled={busy || editing !== null || questions.isFetching}
                onClick={() => void questions.refetch()}
            >
                Reload questions
            </button>

            {archive.isError && <p role="alert">{archive.error.message}</p>}
            {archive.isSuccess && <p role="status">Question archived.</p>}

            {save.isError && <p role="alert">{save.error.message}</p>}
            {save.isSuccess && <p role="status">Question saved.</p>}

            {questions.isPending && <p role="status">Loading questions...</p>}
            {questions.isError && (
                <p role="alert">{questions.error.message}</p>
            )}

            {questions.isSuccess && questions.data.items.length === 0 && (
                <p>No questions saved yet.</p>
            )}

            {questions.isSuccess && (
                <ul>
                    {questions.data.items.map((question) => (
                        <li key={question.id}>
                            <p>{question.prompt}</p>
                            <p>
                                Expected answer: {question.expected_answer ?? 'Not provided'}
                            </p>
                            <p>Rubric: {question.rubric || 'Not provided'}</p>
                            <p>
                                Category: {question.category} ·
                                Difficulty: {question.difficulty} ·
                                Split: {question.split}
                            </p>
                            <p>
                                Tags: {question.tags.join(', ') || 'None'}
                            </p>
                            <p>Revision: {question.version}</p>

                            <button
                                type="button"
                                disabled={busy || editing !== null}
                                onClick={() => beginEdit(question)}
                            >
                                Edit
                            </button>

                            <button
                                type="button"
                                disabled={busy || editing !== null}
                                onClick={() => {
                                    const confirmed = window.confirm(
                                        'Archive this question? It will leave the active list, but remain stored.',
                                    )

                                    if (confirmed) {
                                        archive.mutate(question)
                                    }
                                }}
                            >
                                Archive
                            </button>
                        </li>
                    ))}
                </ul>
            )}
                  {questions.isSuccess && (
        <nav aria-label="Question pages">
          <p>
            {questions.data.total} matching questions · Page {page + 1}
          </p>

          <button
            type="button"
            disabled={
              busy ||
              editing !== null ||
              questions.isFetching ||
              page === 0
            }
            onClick={() => setPage((current) => current - 1)}
          >
            Previous
          </button>

          <button
            type="button"
            disabled={
              busy ||
              editing !== null ||
              questions.isFetching ||
              (page + 1) * pageSize >= questions.data.total
            }
            onClick={() => setPage((current) => current + 1)}
          >
            Next
          </button>
        </nav>
      )}
        </section>
    )
}