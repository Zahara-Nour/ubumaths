<!--
  Page du parent, élève qui a déjà un compte (chantier `parcours-inscription`, S3)

  Le parent donne seulement son accord : ni mot de passe, ni CGU, ni identifiant à l'écran (si
  l'adresse du parent a été mal tapée, un inconnu tient ce lien).
-->
<script lang="ts">
	import { enhance } from '#lib/utils/enhance.ts';
	import { Button } from '#lib/components/ui/button/index.ts';
	import * as Card from '#lib/components/ui/card/index.ts';
	import * as Alert from '#lib/components/ui/alert/index.ts';
	import MyCheckbox from '#lib/components/MyCheckbox.svelte';
	import { Loader2 } from '@lucide/svelte';

	let {
		firstname,
		schoolName,
		gradeLabel,
		expires,
		error,
		consentError
	}: {
		firstname: string;
		schoolName: string;
		gradeLabel: string;
		/** Échéance du lien, déjà écrite en français. */
		expires: string;
		error?: string;
		consentError?: string;
	} = $props();

	let isLoading = $state(false);
	let consent = $state(false);
</script>

<Card.Header>
	<Card.Title class="text-center text-3xl"
		><h1 class="text-3xl! leading-none!">Les cours particuliers de {firstname}</h1></Card.Title
	>
	<Card.Description class="text-center">
		Cours particuliers · {schoolName} · {gradeLabel}
	</Card.Description>
</Card.Header>

<Card.Content class="space-y-6">
	{#if error}
		<Alert.Root variant="destructive">
			<Alert.Description>{error}</Alert.Description>
		</Alert.Root>
	{/if}

	<p class="text-sm">
		{firstname} a déjà un compte sur Chiphre. Avec votre accord, il servira à ses cours particuliers :
		son travail et son mot de passe sont conservés, ses classes actuelles sont archivées.
	</p>

	<form
		method="POST"
		action="?/accept"
		use:enhance={() => {
			isLoading = true;
			return async ({ update }) => {
				await update({ reset: false });
				consent = false;
				isLoading = false;
			};
		}}
		class="space-y-4"
	>
		<div class="space-y-2">
			<input type="hidden" name="consent" value={consent ? 'true' : 'false'} />
			<MyCheckbox bind:checked={consent} labelClass="leading-snug">
				<span
					>Je suis le parent ou le responsable légal de {firstname}. J'accepte qu'il ou elle utilise
					Chiphre pour ses cours particuliers.</span
				>
			</MyCheckbox>
			{#if consentError}
				<p class="text-sm text-destructive">{consentError}</p>
			{/if}
			<p class="text-sm text-muted-foreground">
				Vous recevrez le lien de votre carnet de liaison, pour suivre son travail (sans les notes).
			</p>
		</div>

		<Button type="submit" class="w-full" disabled={isLoading || !consent}>
			{#if isLoading}
				<Loader2 class="mr-2 h-4 w-4 animate-spin" />
			{/if}
			Donner mon accord
		</Button>
	</form>

	<p class="text-center text-xs text-muted-foreground">
		Ce lien sert une seule fois et expire le {expires}.
	</p>
</Card.Content>
