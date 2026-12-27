<!--
  Confirmer son adresse personnelle (/auth/confirm-email/[token])

  La page ne lit rien : un antivirus de messagerie qui l'ouvre ne confirme pas. Le bouton
  confirme ; la réponse vient après. Tutoiement : elle s'adresse à l'élève.
-->
<script lang="ts">
	import { enhance } from '#lib/utils/enhance.ts';
	import { resolve } from '$app/paths';
	import type { ActionData, PageData } from './$types';
	import { Button } from '#lib/components/ui/button/index.ts';
	import * as Card from '#lib/components/ui/card/index.ts';
	import * as Alert from '#lib/components/ui/alert/index.ts';

	let { data, form }: { data: PageData; form: ActionData } = $props();

	let pending = $state(false);

	const invalid = $derived(!data.wellFormed || form?.outcome === 'invalid');

	function submitting() {
		pending = true;
		return async ({ update }: { update: () => Promise<void> }) => {
			await update();
			pending = false;
		};
	}
</script>

<svelte:head>
	<title>Confirmer ton adresse — Chiphre</title>
	<meta name="robots" content="noindex, nofollow" />
	<!-- Jeton dans l'adresse : l'origine seule, jamais le chemin (pas `no-referrer`, écart E98). -->
	<meta name="referrer" content="strict-origin" />
</svelte:head>

<div class="flex min-h-screen items-center justify-center bg-background px-4">
	<Card.Root class="w-full max-w-md">
		<Card.Header>
			<Card.Title class="text-center text-3xl"
				><h1 class="text-3xl! leading-none!">Ton adresse</h1></Card.Title
			>
		</Card.Header>
		<Card.Content class="space-y-4 text-center">
			{#if form?.outcome === 'confirmed'}
				<p role="status">
					{#if form.hasLoginId}
						C'est fait. Tu peux te connecter avec cette adresse ou avec ton identifiant, au choix.
						Ton mot de passe ne change pas.
					{:else}
						C'est fait. Connecte-toi maintenant avec cette adresse. Ton mot de passe ne change pas.
					{/if}
				</p>
				<Button href={resolve('auth/login')}>Aller à la connexion</Button>
			{:else if invalid}
				<p role="alert">
					Ce lien n'est plus valable : il a déjà servi, il est trop ancien ou un autre l'a remplacé.
					Si ton adresse ne marche pas, demande un nouveau lien à ton professeur.
				</p>
			{:else}
				<p>Confirme que cette adresse est bien la tienne pour t'en servir sur Chiphre.</p>
				{#if form?.outcome === 'error'}
					<Alert.Root variant="destructive">
						<Alert.Description>
							Une erreur est survenue. Réessaie dans un instant.
						</Alert.Description>
					</Alert.Root>
				{/if}
				<form method="POST" action="?/confirm" use:enhance={submitting}>
					<Button type="submit" class="w-full" disabled={pending}>Confirmer mon adresse</Button>
				</form>
			{/if}
		</Card.Content>
	</Card.Root>
</div>
