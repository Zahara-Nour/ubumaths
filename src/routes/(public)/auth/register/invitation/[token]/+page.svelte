<!--
  Invitation de cours particulier — page du parent (/auth/register/invitation/[token])

  Le parent crée l'espace de son enfant : prénom déjà écrit (non modifiable), mot de passe
  (deux fois), CGU, accord du parent (même texte à tout âge) → identifiant affiché, et redit par courriel.
  Élève qui a déjà un compte : l'accord seul (`TransferConsent.svelte`).
  Le jeton est dans l'adresse : aucun referer ne part de cette page (N3, audit de la PR 2).
-->
<script lang="ts">
	import { enhance } from '#lib/utils/enhance.ts';
	import { resolve } from '$app/paths';
	import type { ActionData, PageData } from './$types';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { Input } from '#lib/components/ui/input/index.ts';
	import { Label } from '#lib/components/ui/label/index.ts';
	import * as Card from '#lib/components/ui/card/index.ts';
	import * as Alert from '#lib/components/ui/alert/index.ts';
	import MyCheckbox from '#lib/components/MyCheckbox.svelte';
	import MyPasswordInput from '#lib/components/MyPasswordInput.svelte';
	import TransferConsent from './TransferConsent.svelte';
	import { CircleCheck, CircleAlert, Loader2 } from '@lucide/svelte';

	let { data, form }: { data: PageData; form: ActionData } = $props();

	let isLoading = $state(false);
	let studentEmail = $state('');
	let acceptTerms = $state(false);
	let consent = $state(false);

	const invitation = $derived(data.invitation);
	const linkInvalid = $derived(!invitation || (form !== null && 'invalid' in form));
	const succeeded = $derived(form !== null && 'success' in form && form.success === true);

	function fieldError(field: string): string | undefined {
		return form && 'errors' in form ? form.errors?.[field]?.[0] : undefined;
	}

	function formatDate(iso: string): string {
		return new Date(iso).toLocaleDateString('fr-FR', {
			weekday: 'long',
			day: 'numeric',
			month: 'long',
			timeZone: 'Europe/Paris'
		});
	}
</script>

<svelte:head>
	<title
		>{invitation?.isTransfer || (form && 'transferred' in form)
			? 'Votre accord'
			: "Créer l'espace de votre enfant"} — Chiphre</title
	>
	<!-- Le jeton est dans l'adresse : le Referer ne porte que l'origine du site, jamais le
	     chemin. Pas `no-referrer` : un formulaire envoyé avant le JavaScript partirait avec
	     `Origin: null`, refusé par csrfHandle (écart E98). -->
	<meta name="referrer" content="strict-origin" />
	<meta name="robots" content="noindex, nofollow" />
</svelte:head>

<div class="flex min-h-screen items-center justify-center bg-background px-4 py-8">
	<Card.Root class="w-full max-w-md">
		{#if form && 'success' in form && succeeded}
			<Card.Header>
				<div class="flex flex-col items-center gap-3 text-center">
					<CircleCheck class="h-12 w-12 text-primary" />
					<Card.Title class="text-2xl"
						><h1 class="text-2xl! leading-none!">
							L'espace de {form.childFirstname} est prêt
						</h1></Card.Title
					>
				</div>
			</Card.Header>
			<Card.Content class="space-y-4 text-center">
				<div class="rounded-lg border bg-muted/40 p-4">
					<p class="text-sm text-muted-foreground">Identifiant de connexion — notez-le&nbsp;:</p>
					<p class="mt-1 font-mono text-3xl font-bold tracking-wide">{form.loginId}</p>
					<p class="mt-2 text-sm text-muted-foreground">
						Avec le mot de passe que vous venez de choisir.
					</p>
				</div>
				<p class="text-sm text-muted-foreground">
					Pour se connecter : <span class="font-medium">chiph.re</span>, « Se connecter », puis
					l'identifiant et le mot de passe.
				</p>
				{#if form.studentEmailGiven}
					<p class="text-sm text-muted-foreground">
						Si l'adresse de {form.childFirstname} peut être utilisée, un courriel vient de lui demander
						de la confirmer, avec l'identifiant ci-dessus. D'ici là, seul l'identifiant sert à se connecter.
					</p>
				{/if}
				{#if form.emailSent}
					<p class="text-sm text-muted-foreground">
						Un courriel vient de vous redire l'identifiant et l'adresse de connexion{form.carnetSent
							? ', avec le lien de votre carnet de liaison. Gardez-le'
							: ''}.
					</p>
				{:else}
					<Alert.Root>
						<Alert.Description>
							Le courriel récapitulatif n'a pas pu partir : notez bien l'identifiant ci-dessus.
						</Alert.Description>
					</Alert.Root>
				{/if}
			</Card.Content>
			<Card.Footer class="justify-center">
				<Button variant="outline" href={resolve('auth/login')}>Aller à la connexion</Button>
			</Card.Footer>
		{:else if form && 'transferred' in form && form.transferred}
			<Card.Header>
				<div class="flex flex-col items-center gap-3 text-center">
					<CircleCheck class="h-12 w-12 text-primary" />
					<Card.Title class="text-2xl"
						><h1 class="text-2xl! leading-none!">Merci, c'est fait</h1></Card.Title
					>
				</div>
			</Card.Header>
			<Card.Content class="space-y-3 text-center text-sm text-muted-foreground">
				<p>
					{form.childFirstname} utilise maintenant Chiphre pour ses cours particuliers, avec le même compte
					et le même mot de passe.
				</p>
				{#if form.carnetSent}
					<p>Un courriel vient de vous envoyer le lien de votre carnet de liaison. Gardez-le.</p>
				{/if}
			</Card.Content>
		{:else if linkInvalid}
			<Card.Header>
				<div class="flex flex-col items-center gap-3 text-center">
					<CircleAlert class="h-12 w-12 text-muted-foreground" />
					<Card.Title class="text-2xl"
						><h1 class="text-2xl! leading-none!">Ce lien n'est plus valable</h1></Card.Title
					>
				</div>
			</Card.Header>
			<Card.Content class="space-y-3 text-center text-sm text-muted-foreground">
				{#if data.loadError}
					<p>Une erreur est survenue. Rechargez la page dans un instant.</p>
				{:else}
					<p>Il a peut-être déjà servi, expiré ou été annulé.</p>
					<p>Demandez-en un nouveau à votre professeur.</p>
				{/if}
			</Card.Content>
		{:else if invitation?.isTransfer}
			<TransferConsent
				firstname={invitation.firstname}
				schoolName={invitation.schoolName}
				gradeLabel={invitation.gradeLabel}
				expires={formatDate(invitation.expiresAt)}
				error={form && 'error' in form ? form.error : undefined}
				consentError={fieldError('consent')}
			/>
		{:else if invitation}
			<Card.Header>
				<Card.Title class="text-center text-3xl"
					><h1 class="text-3xl! leading-none!">
						Créer l'espace de {invitation.firstname}
					</h1></Card.Title
				>
				<Card.Description class="text-center">
					Cours particuliers · {invitation.schoolName} · {invitation.gradeLabel}
				</Card.Description>
			</Card.Header>

			<Card.Content class="space-y-6">
				{#if form && 'error' in form && form.error}
					<Alert.Root variant="destructive">
						<Alert.Description>{form.error}</Alert.Description>
					</Alert.Root>
				{/if}

				<form
					method="POST"
					action="?/create"
					use:enhance={() => {
						isLoading = true;
						return async ({ update }) => {
							// Les mots de passe ne restent pas dans les champs après un refus ; l'adresse, si.
							const typedEmail = studentEmail;
							await update({ reset: true });
							studentEmail = typedEmail;
							acceptTerms = false;
							consent = false;
							isLoading = false;
						};
					}}
					class="space-y-4"
				>
					<div class="space-y-2">
						<p class="text-sm font-medium">Prénom de l'enfant</p>
						<p class="rounded-md border bg-muted/40 px-3 py-2 text-sm font-medium">
							{invitation.firstname}
						</p>
					</div>

					<div class="space-y-2">
						<Label for="password">Mot de passe de {invitation.firstname}</Label>
						<MyPasswordInput id="password" name="password" autocomplete="new-password" required />
						{#if fieldError('password')}
							<p class="text-sm text-destructive">{fieldError('password')}</p>
						{/if}
					</div>

					<div class="space-y-2">
						<Label for="confirmPassword">Confirmer le mot de passe</Label>
						<MyPasswordInput
							id="confirmPassword"
							name="confirmPassword"
							autocomplete="new-password"
							required
						/>
						{#if fieldError('confirmPassword')}
							<p class="text-sm text-destructive">{fieldError('confirmPassword')}</p>
						{/if}
					</div>

					<div class="space-y-2">
						<Label for="studentEmail">Adresse email de {invitation.firstname} (facultatif)</Label>
						<Input
							id="studentEmail"
							name="studentEmail"
							type="email"
							autocomplete="off"
							maxlength={254}
							bind:value={studentEmail}
						/>
						<p class="text-sm text-muted-foreground">
							Pour se connecter sans retenir l'identifiant et retrouver un mot de passe oublié. Un
							courriel lui demandera de la confirmer.
						</p>
						{#if fieldError('studentEmail')}
							<p class="text-sm text-destructive">{fieldError('studentEmail')}</p>
						{/if}
					</div>

					<div class="space-y-1">
						<input type="hidden" name="acceptTerms" value={acceptTerms ? 'true' : 'false'} />
						<MyCheckbox bind:checked={acceptTerms} labelClass="leading-snug">
							<span
								>J'accepte les
								<a
									href={resolve('legal/cgu')}
									target="_blank"
									rel="noopener noreferrer"
									class="text-primary hover:underline">conditions générales d'utilisation</a
								>
								et la
								<a
									href={resolve('legal/confidentialite')}
									target="_blank"
									rel="noopener noreferrer"
									class="text-primary hover:underline">politique de confidentialité</a
								>.</span
							>
						</MyCheckbox>
						{#if fieldError('acceptTerms')}
							<p class="text-sm text-destructive">{fieldError('acceptTerms')}</p>
						{/if}
					</div>

					<div class="space-y-2">
						<input type="hidden" name="consent" value={consent ? 'true' : 'false'} />
						<MyCheckbox bind:checked={consent} labelClass="leading-snug">
							<span
								>Je suis le parent ou le responsable légal de {invitation.firstname}. J'accepte
								qu'il ou elle utilise Chiphre pour ses cours particuliers.</span
							>
						</MyCheckbox>
						{#if fieldError('consent')}
							<p class="text-sm text-destructive">{fieldError('consent')}</p>
						{/if}
						<p class="text-sm text-muted-foreground">
							Vous recevrez le lien de votre carnet de liaison, pour suivre son travail (sans les
							notes).
						</p>
					</div>

					<Button
						type="submit"
						variant="default"
						class="w-full"
						disabled={isLoading || !acceptTerms || !consent}
					>
						{#if isLoading}
							<Loader2 class="mr-2 h-4 w-4 animate-spin" />
						{/if}
						Créer l'espace de {invitation.firstname}
					</Button>
				</form>

				<p class="text-center text-xs text-muted-foreground">
					Ce lien sert une seule fois et expire le {formatDate(invitation.expiresAt)}.
				</p>
			</Card.Content>
		{/if}
	</Card.Root>
</div>
