<!--
	Cache-cache, page d'un duel (lot 3c, docs/archive/wip/qui-est-ce-progress.md).
	La partie elle-même : DuelBoard ; ici, le titre, le retour au jeu et le canal.
-->
<script lang="ts">
	import { page } from '$app/state';
	import { goto } from '$app/navigation';
	import BackLink from '#lib/components/navigation/BackLink.svelte';
	import { Button } from '#lib/components/ui/button/index.ts';
	import DuelBoard from '#lib/components/game/polonais-masque/DuelBoard.svelte';
	import { openDuelChannel } from '#lib/games/polonais-masque/duel-channel.ts';
	import { duelPath, GAME_PATH } from '#lib/games/polonais-masque/paths.ts';
	import { toaster } from '#lib/stores/toaster.svelte.ts';
	import type { PageData } from './$types';

	let { data }: { data: PageData } = $props();

	const UNAVAILABLE = 'Le serveur ne répond pas. Réessaie dans un instant.';

	let sending = $state(false);

	async function newChallenge() {
		if (sending) return;
		sending = true;
		try {
			const response = await fetch('/api/games/polonais-masque/duel', { method: 'POST' });
			const body = (await response.json().catch(() => ({}))) as { duelId?: string; error?: string };
			if (response.ok && body.duelId) {
				await goto(duelPath(body.duelId));
				return;
			}
			toaster.error(body.error ?? UNAVAILABLE);
		} catch {
			toaster.error(UNAVAILABLE);
		} finally {
			sending = false;
		}
	}
</script>

<svelte:head>
	<title>Cache-cache, duel — Chiphre</title>
	<meta name="robots" content="noindex" />
</svelte:head>

<div class="container mx-auto max-w-3xl space-y-6 px-4 py-8">
	<header class="space-y-2">
		<BackLink href={GAME_PATH} label="Retour au jeu" />
		<h1 class="text-3xl font-bold">Cache-cache : duel</h1>
	</header>

	{#if 'failure' in data && data.failure}
		<section class="space-y-3 rounded-lg border border-border p-4">
			<h2 class="font-semibold">{data.failure.message}</h2>
			<div class="flex flex-wrap gap-2">
				{#if data.failure.canRetry}
					<Button onclick={newChallenge} disabled={sending}>Nouveau défi</Button>
				{/if}
				<Button variant="outline" href={GAME_PATH}>Retour au jeu</Button>
			</div>
		</section>
	{:else if 'state' in data && data.state}
		{@const state = data.state}
		{@const userId = data.userId}
		<!-- Nouveau défi : même page, autre partie → composant neuf -->
		{#key state.duelId}
			<DuelBoard
				initial={state}
				canPlay={data.canPlay}
				subscribe={(onMoved) => openDuelChannel(page.data.supabase, userId, state.duelId, onMoved)}
			/>
		{/key}
	{/if}
</div>
