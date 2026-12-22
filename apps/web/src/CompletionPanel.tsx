import { useState } from 'react'
import { useMutation } from '@tanstack/react-query'
import { useMsal } from '@azure/msal-react'
import {
    InteractionRequiredAuthError,
    InteractionStatus,
} from '@azure/msal-browser'

import { apiScopes } from './auth'
import { checkKeyVault, submitCompletion } from './api'

export default function CompletionPanel() {
    const { instance, accounts, inProgress } = useMsal()
    const account = accounts[0]

    const [prompt, setPrompt] = useState('')
    const [authError, setAuthError] = useState<string | null>(null)
    const [authBusy, setAuthBusy] = useState(false)

    const completion = useMutation({
        mutationFn: async (text: string) => {
            if (!account) {
                throw new Error('Sign in before submitting a prompt.')
            }

            let accessToken: string

            try {
                const result = await instance.acquireTokenSilent({
                    account,
                    scopes: apiScopes,
                })
                accessToken = result.accessToken
            } catch (error) {
                if (error instanceof InteractionRequiredAuthError) {
                    throw new Error(
                        'Please sign in again, then retry your prompt.',
                        { cause: error },
                    )
                }

                throw new Error(
                    'Could not obtain API access. Try signing in again.',
                    { cause: error },
                )
            }

            return submitCompletion(text, accessToken)
        },
        retry: false,
    })

    const vaultCheck = useMutation({
        mutationFn: async () => {
            if (!account) {
                throw new Error('Sign in before checking key vault.')
            }

            let accessToken: string

            try {
                const result = await instance.acquireTokenSilent({
                    account,
                    scopes: apiScopes,
                })
                accessToken = result.accessToken
            } catch (error) {
                throw new Error(
                    'Could not obtain API access. Sign in again.',
                    { cause: error },
                )
            }

            return checkKeyVault(accessToken)
        },
        retry: false
    })

    const busy =
        authBusy ||
        inProgress !== InteractionStatus.None ||
        completion.isPending ||
        vaultCheck.isPending

    async function signIn() {
        setAuthError(null)
        setAuthBusy(true)
        completion.reset()
        vaultCheck.reset()

        try {
            await instance.loginPopup({
                scopes: apiScopes,
                ...(account ? { loginHint: account.username } : {}),
            })
        } catch {
            setAuthError(
                'Sign-in did not complete. Check popup permissions and try again.',
            )
        } finally {
            setAuthBusy(false)
        }
    }

    async function signOut() {
        setAuthError(null)
        setAuthBusy(true)
        setPrompt('')
        completion.reset()

        try {
            await instance.logoutRedirect({ account })
        } catch {
            setAuthError('Sign-out did not complete. Please try again.')
        } finally {
            setAuthBusy(false)
        }
    }

    return (
        <section aria-labelledby="completion-title">
            <h2 id="completion-title">Try RouteWise</h2>

            <p>
                {account
                    ? `Signed in as ${account.username}`
                    : 'Sign in to submit a prompt.'}
            </p>

            <button
                type="button"
                onClick={() => void signIn()}
                disabled={busy}
            >
                {account ? 'Sign in again' : 'Sign in'}
            </button>

            {account && (
                <button
                    type="button"
                    onClick={() => void signOut()}
                    disabled={busy}
                >
                    Sign out
                </button>
            )}

            {authError && <p role="alert">{authError}</p>}

            {account && (
                <form
                    onSubmit={(event) => {
                        event.preventDefault()

                        const text = prompt.trim()
                        if (text && !busy) {
                            completion.mutate(text)
                        }
                    }}
                >
                    <p>
                        <label htmlFor="prompt">Your prompt</label>
                    </p>

                    <textarea
                        id="prompt"
                        value={prompt}
                        onChange={(event) => setPrompt(event.target.value)}
                        rows={5}
                        maxLength={4000}
                        required
                        disabled={busy}
                    />

                    <p>
                        <button
                            type="submit"
                            disabled={busy || !prompt.trim()}
                        >
                            {completion.isPending ? 'Submitting...' : 'Submit prompt'}
                        </button>
                    </p>
                </form>
            )}

            {account && completion.isError && (
                <p role="alert">{completion.error.message}</p>
            )}

            {account && completion.isSuccess && (
                <div role="status">
                    <h3>Response</h3>
                    <p>{completion.data.text}</p>
                    <p>Provider: {completion.data.provider}</p>
                </div>
            )}

            {account && (
                <section arial-labelledby="value-title">
                    <h3 id="value-title">
                        Azure learning diagnostics
                    </h3>
                    <p>
                        Check whether the API can read its secret key.
                        The secret is never displayed
                    </p>
                    <button
                        type="button"
                        disabled={busy}
                        onClick={() => vaultCheck.mutate()}
                    >
                        {
                            vaultCheck.isPending ?
                                'Checking key vault'
                                : 'Check Key Vault'
                        }
                    </button>

                    {
                        vaultCheck.isError && (
                            <p role="alert">{vaultCheck.error.message}</p>
                        )
                    }
                    {
                        vaultCheck.isSuccess && (
                            <p role="status">
                                Key Vault status : { vaultCheck.data }
                            </p>
                        )
                    }
                </section>

            )}
        </section>
    )
}