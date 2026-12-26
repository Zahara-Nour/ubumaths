<!--
@component
Cache-cache : « Tes défis en cours » (D20, lot 3c, docs/archive/wip/qui-est-ce-progress.md).
L'invitation ouverte et les parties en cours (3 au plus), lues par l'API ; rien quand la liste
est vide. Pour un élève seulement (`enabled`).
-->
<script lang="ts">
	import { onMount } from 'svelte';
	import { summaryText } from '#lib/games/polonais-masque/duel-display.ts';
	import type { DuelSummary } from '#lib/server/polonais-masque/duel.ts';
	import { duelPath } from '#lib/games/polonais-masque/paths.ts';

	interface Props {
		enabled: boolean;
	}

	let { enabled }: Props = $props();

	let duels = $state<DuelSummary[]>([]);
	let now = $state(new Date());

	onMount(() => {
		if (!enabled) return;
		fetch('/api/games/polonais-masque/duel')
			.then(async (response) => {
				if (!response.ok) return;
				const body = (await response.json()) as { duels?: DuelSummary[] };
				now = new Date();
				duels = Array.isArray(body.duels) ? body.duels : [];
			})
			.catch(() => {
				// liste absente : le jeu reste jouable
			});
	});
</script>

{#if duels.length > 0}
	<section class="space-y-2 rounded-lg border border-border p-4" aria-labelledby="mes-defis">
		<h2 id="mes-defis" class="font-semibold">Tes défis en cours</h2>
		<ul class="space-y-1">
			{#each duels as duel (duel.duelId)}
				{@const text = summaryText(duel, now)}
				<li class="flex flex-wrap items-center justify-between gap-2">
					<span>
						<span class="font-medium">{text.who}</span>
						<span class="text-sm text-muted-foreground"
							><span aria-hidden="true">·</span> {text.pack}</span
						>
						<span class="text-sm text-muted-foreground"
							><span aria-hidden="true">·</span> {text.state}</span
						>
					</span>
					<a
						class="inline-block py-2 text-sm text-primary underline-offset-4 hover:underline"
						href={duelPath(duel.duelId)}>Reprendre<span class="sr-only"> : {text.who}</span></a
					>
				</li>
			{/each}
		</ul>
	</section>
{/if}
