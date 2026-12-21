<!--
@component
Cache-cache : la grille de recherche de l'élève. Un clic sur une carte la passe à la
trappe, un second l'en sort. En fin de partie, la grille est figée : la carte cachée cherchée est
montré, et les cartes passées à la trappe trop tôt sont marquées.
-->
<script lang="ts">
	import { DEFAULT_PACK, PACK_WORDS, type PackId } from '#lib/games/polonais-masque/index.ts';
	import { cn } from '#lib/utils.ts';
	import CardFace from './CardFace.svelte';

	// ============================================================================
	// Types
	// ============================================================================

	interface Props {
		/** Le pack de la partie : il dit comment montrer une carte. */
		pack?: PackId;
		grid: readonly number[];
		trapped: ReadonlySet<number>;
		/** Fin de partie : la carte cachée cherchée, montrée ; null pendant la partie. */
		revealed: number | null;
		/** Fin de partie : les cartes passées à la trappe trop tôt. */
		wrong: ReadonlySet<number>;
		ontoggle: (card: number) => void;
	}

	let { pack = DEFAULT_PACK, grid, trapped, revealed, wrong, ontoggle }: Props = $props();

	const finished = $derived(revealed !== null);
	const words = $derived(PACK_WORDS[pack]);
	/** Une figure ou une courbe dessinée demande une carte plus haute qu'un nombre. */
	const base = $derived(
		cn(
			'relative flex w-full items-center justify-center rounded-lg border-2 text-xl font-semibold tabular-nums',
			pack === 'figures' || pack === 'courbes' ? 'aspect-square p-1' : 'h-14'
		)
	);

	/** Nom de la carte en fin de partie, quand la grille n'est plus que du texte. */
	function finalLabel(card: number): string {
		if (card === revealed) return 'la carte cachée';
		const passed = words.feminine ? 'passée' : 'passé';
		if (wrong.has(card)) return `${passed} à la trappe trop tôt`;
		return trapped.has(card) ? `${passed} à la trappe` : '';
	}
</script>

<ul
	class="grid grid-cols-4 gap-2 sm:grid-cols-6"
	aria-label={finished
		? 'Ta grille en fin de partie'
		: `Ta grille : touche ${words.feminine ? 'une' : 'un'} ${words.noun} pour ${words.feminine ? 'la' : 'le'} passer à la trappe`}
>
	{#each grid as card (card)}
		{@const isTrapped = trapped.has(card)}
		<li>
			{#if finished}
				<!-- Fin de partie : du texte, plus des boutons (rien à toucher, tout à lire) -->
				<div
					class={cn(
						base,
						isTrapped
							? 'border-dashed border-muted-foreground/30 bg-muted text-muted-foreground line-through'
							: 'border-border bg-card',
						card === revealed && 'border-solid border-primary bg-primary/10 text-foreground',
						wrong.has(card) && 'border-solid border-destructive text-foreground'
					)}
				>
					<CardFace {pack} {card} {grid} />
					{#if card === revealed}
						<span class="absolute top-0.5 right-1.5 text-sm no-underline" aria-hidden="true">★</span
						>
					{:else if wrong.has(card)}
						<span
							class="absolute top-0.5 right-1.5 text-sm text-foreground no-underline"
							aria-hidden="true">✗</span
						>
					{/if}
					{#if finalLabel(card) !== ''}
						<span class="sr-only">, {finalLabel(card)}</span>
					{/if}
				</div>
			{:else}
				<button
					type="button"
					class={cn(
						base,
						'transition-colors focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2 focus-visible:outline-none',
						isTrapped
							? 'border-dashed border-muted-foreground/30 bg-muted text-muted-foreground line-through'
							: 'border-border bg-card hover:border-primary'
					)}
					aria-pressed={isTrapped}
					onclick={() => ontoggle(card)}
				>
					<CardFace {pack} {card} {grid} />
				</button>
			{/if}
		</li>
	{/each}
</ul>
