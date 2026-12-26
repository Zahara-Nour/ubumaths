<!--
  Login Page - Simplified Design

  Authentication methods:
  1. Google OAuth ("Lycée Voltaire" button) - CURRENTLY DISABLED via GOOGLE_LOGIN_ENABLED.
     The server infrastructure (googleSignIn action + /auth/callback) is kept intact so
     the button can be re-enabled by flipping the flag to true (and updating the domain
     label below) if a Google Workspace domain is used again.
  2. Email/Password - Traditional authentication method.

  Both methods use SvelteKit form actions (server-side) to ensure cookies are
  properly set on the server.

  ERROR HANDLING:
  Errors are displayed in a single Alert at the top of the form. Sources:
  - urlError: From URL query params (OAuth callback errors, e.g., domain restriction)
  - form?.error: From form action responses (rate limiting, auth failures)

  This unified error display ensures users always see feedback, regardless of
  which authentication method they use or what type of error occurs.
-->
<script lang="ts">
	import { enhance } from '#lib/utils/enhance.ts';
	import { resolve } from '$app/paths';
	import { page } from '$app/state';
	import { slide } from 'svelte/transition';
	import type { ActionData } from './$types';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { Input } from '#lib/components/ui/input/index.ts';
	import { Label } from '#lib/components/ui/label/index.ts';
	import * as Card from '#lib/components/ui/card/index.ts';
	import * as Alert from '#lib/components/ui/alert/index.ts';
	import { Loader2 } from '@lucide/svelte';
	import MyPasswordInput from '#lib/components/MyPasswordInput.svelte';
	import { browser } from '$app/env';
	import type { Component } from 'svelte';
	import { GOOGLE_LOGIN_ENABLED } from '#lib/config/google-login.ts';

	// Feature flag: Google OAuth login button (single source of truth in
	// #lib/config/google-login, also enforced server-side in the googleSignIn action
	// and /auth/callback). Disabled after the school change (@voltairedoha.com gone).

	// Form action result (contains error if login failed)
	let { form }: { form: ActionData } = $props();

	// State for showing email form. When Google login is disabled, email/password is the
	// only method, so show it directly instead of behind the "Email et mot de passe" reveal.
	let showEmailForm = $state(!GOOGLE_LOGIN_ENABLED);

	// Loading states for buttons
	let isGoogleLoading = $state(false);
	let isEmailLoading = $state(false);

	// Extract error from URL query params (for OAuth callback errors)
	let urlError = $derived(page.url.searchParams.get('error'));
	// Page à rejoindre après la connexion (vérifiée côté serveur).
	let redirectTo = $derived(page.url.searchParams.get('redirectTo') ?? '');

	// Connexion en un geste aux comptes fictifs : serveur de dev seulement.
	// `import.meta.env.DEV` est remplacé par `false` au build, qui n'embarque donc ni
	// les boutons ni les comptes (garde de CI « Comptes fictifs absents du build »).
	let DevAccountButtons = $state<Component | null>(null);
	$effect(() => {
		if (!browser || DevAccountButtons) return;
		if (import.meta.env.DEV) {
			import('#lib/components/dev/DevAccountButtons.svelte')
				.then((module) => (DevAccountButtons = module.default))
				.catch((e) => console.debug('[Comptes fictifs] Chargement impossible :', e));
		}
	});
</script>

<div class="flex min-h-screen items-center justify-center bg-background px-4">
	<Card.Root class="w-full max-w-md">
		<Card.Header>
			<Card.Title class="text-center text-3xl"
				><h1 class="text-3xl! leading-none!">Connexion à votre compte</h1></Card.Title
			>
		</Card.Header>

		<Card.Content class="space-y-6">
			<!-- Display errors from OAuth callback, form actions, or rate limiting -->
			<!-- L'erreur du formulaire d'abord : l'adresse reste après un échec (stayOnPage), un
			     `?error=` venu d'un lien ne doit pas masquer « Identifiants invalides » -->
			{#if form?.error || urlError}
				<Alert.Root variant="destructive">
					<Alert.Description>{form?.error || urlError}</Alert.Description>
				</Alert.Root>
			{/if}

			{#if GOOGLE_LOGIN_ENABLED}
				<!-- Primary: Google Sign In for Voltaire accounts -->
				<form
					method="POST"
					action="?/googleSignIn"
					use:enhance={() => {
						isGoogleLoading = true;
						return async ({ update }) => {
							await update({ navigate: false });
							isGoogleLoading = false;
						};
					}}
				>
					<Button
						type="submit"
						variant="default"
						class="h-auto w-full flex-col gap-1 py-4"
						disabled={isGoogleLoading || isEmailLoading}
					>
						<span class="flex items-center gap-2 text-lg font-semibold">
							{#if isGoogleLoading}
								<Loader2 class="h-5 w-5 animate-spin" />
							{:else}
								<svg class="h-5 w-5" viewBox="0 0 24 24" fill="currentColor">
									<path
										d="M22.56 12.25c0-.78-.07-1.53-.2-2.25H12v4.26h5.92c-.26 1.37-1.04 2.53-2.21 3.31v2.77h3.57c2.08-1.92 3.28-4.74 3.28-8.09z"
									/>
									<path
										d="M12 23c2.97 0 5.46-.98 7.28-2.66l-3.57-2.77c-.98.66-2.23 1.06-3.71 1.06-2.86 0-5.29-1.93-6.16-4.53H2.18v2.84C3.99 20.53 7.7 23 12 23z"
									/>
									<path
										d="M5.84 14.09c-.22-.66-.35-1.36-.35-2.09s.13-1.43.35-2.09V7.07H2.18C1.43 8.55 1 10.22 1 12s.43 3.45 1.18 4.93l2.85-2.22.81-.62z"
									/>
									<path
										d="M12 5.38c1.62 0 3.06.56 4.21 1.64l3.15-3.15C17.45 2.09 14.97 1 12 1 7.7 1 3.99 3.47 2.18 7.07l3.66 2.84c.87-2.6 3.3-4.53 6.16-4.53z"
									/>
								</svg>
							{/if}
							Lycée Voltaire
						</span>
						<span class="text-sm font-normal opacity-80">Comptes @voltairedoha.com</span>
					</Button>
				</form>

				<!-- Separator -->
				<div class="relative">
					<div class="absolute inset-0 flex items-center">
						<span class="w-full border-t"></span>
					</div>
					<div class="relative flex justify-center text-xs uppercase">
						<span class="bg-card px-2 text-muted-foreground">ou</span>
					</div>
				</div>
			{/if}

			<!-- Email/Password option -->
			{#if !showEmailForm}
				<Button
					variant="outline"
					class="h-auto w-full flex-col gap-1 py-4"
					onclick={() => (showEmailForm = true)}
				>
					<span class="flex items-center gap-2 text-lg font-semibold">
						<svg
							class="h-5 w-5"
							viewBox="0 0 24 24"
							fill="none"
							stroke="currentColor"
							stroke-width="2"
						>
							<rect x="2" y="4" width="20" height="16" rx="2" />
							<path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7" />
						</svg>
						Email et mot de passe
					</span>
					<span class="text-sm font-normal opacity-80">Autres comptes</span>
				</Button>
			{:else}
				<!-- Email/Password Form -->
				<div transition:slide={{ duration: 200 }}>
					<form
						method="POST"
						action="?/login"
						use:enhance={() => {
							isEmailLoading = true;
							return async ({ update }) => {
								await update({ navigate: false });
								isEmailLoading = false;
							};
						}}
						class="space-y-4"
					>
						<!-- L'action `?/login` efface la query : la page demandée passe par ce champ. -->
						<input type="hidden" name="redirectTo" value={redirectTo} />
						{#if GOOGLE_LOGIN_ENABLED}
							<!-- "Retour" only makes sense when there is another method to go back to -->
							<div class="mb-4 flex items-center justify-between">
								<span class="text-sm font-medium text-muted-foreground">Connexion par email</span>
								<Button
									variant="ghost"
									size="sm"
									type="button"
									onclick={() => (showEmailForm = false)}
								>
									Retour
								</Button>
							</div>
						{/if}

						<div class="space-y-2">
							<Label for="email">Adresse email ou identifiant</Label>
							<Input
								id="email"
								name="email"
								type="text"
								autocomplete="username"
								autocapitalize="none"
								spellcheck="false"
								required
								value={form?.email ?? ''}
							/>
						</div>

						<div class="space-y-2">
							<div class="flex items-center justify-between">
								<Label for="password">Mot de passe</Label>
								<a
									href={resolve('auth/reset-password')}
									class="text-sm text-primary hover:underline"
								>
									Mot de passe oublié ?
								</a>
							</div>
							<MyPasswordInput
								id="password"
								name="password"
								autocomplete="current-password"
								required
							/>
						</div>

						<Button
							type="submit"
							variant="default"
							class="w-full"
							disabled={isEmailLoading || isGoogleLoading}
						>
							{#if isEmailLoading}
								<Loader2 class="mr-2 h-4 w-4 animate-spin" />
							{/if}
							Se connecter
						</Button>
					</form>
				</div>
			{/if}

			<!-- Controlled self-registration: students create an account with their class code -->
			<p class="text-center text-sm text-muted-foreground">
				Nouvel élève ?
				<a href={resolve('auth/register')} class="text-primary hover:underline">Créer un compte</a>
			</p>

			<!-- Comptes fictifs : serveur de dev seulement -->
			{#if DevAccountButtons}
				<DevAccountButtons />
			{/if}
		</Card.Content>
	</Card.Root>
</div>
