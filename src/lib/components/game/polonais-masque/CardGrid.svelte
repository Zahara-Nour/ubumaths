<!--
@component
Le Polonais masqué : la grille de recherche de l'élève. Un clic sur une carte la passe à la
trappe, un second l'en sort. En fin de partie, la grille est figée : le Polonais cherché est
montré, et les cartes passées à la trappe trop tôt sont marquées.
-->
<script lang="ts">
	import { cn } from '#lib/utils.ts';

	// ============================================================================
	// Types
	// ============================================================================

	interface Props {
		grid: readonly number[];
		trapped: ReadonlySet<number>;
		/** Fin de partie : le Polonais cherché, montré ; null pendant la partie. */
		revealed: number | null;
		/** Fin de partie : les cartes passées à la trappe trop tôt. */
		wrong: ReadonlySet<number>;
		ontoggle: (card: number) => void;
	}

	let { grid, trapped, revealed, wrong, ontoggle }: Props = $props();

	const finished = $derived(revealed !== null);

	function cardLabel(card: number): string {
		if (card === revealed) return `${card}, le Polonais`;
		if (wrong.has(card)) return `${card}, passé à la trappe trop tôt`;
		return trapped.has(card) ? `${card}, passé à la trappe` : `${card}`;
	}
</script>

<ul
	class="grid grid-cols-4 gap-2 sm:grid-cols-6"
	aria-label={finished
		? 'Ta grille en fin de partie'
		: 'Ta grille : touche un nombre pour le passer à la trappe'}
>
	{#each grid as card (card)}
		{@const isTrapped = trapped.has(card)}
		<li>
			<button
				type="button"
				class={cn(
					'flex h-14 w-full items-center justify-center rounded-lg border-2 text-xl font-semibold tabular-nums transition-colors',
					'focus-visible:ring-2 focus-visible:ring-ring focus-visible:ring-offset-2 focus-visible:outline-none',
					isTrapped
						? 'border-dashed border-muted-foreground/30 bg-muted text-muted-foreground line-through'
						: 'border-border bg-card enabled:hover:border-primary',
					card === revealed &&
						'border-solid border-primary bg-primary/10 text-foreground no-underline',
					wrong.has(card) && 'border-solid border-destructive text-destructive'
				)}
				aria-pressed={finished ? undefined : isTrapped}
				aria-label={cardLabel(card)}
				disabled={finished}
				onclick={() => ontoggle(card)}
			>
				{card}
			</button>
		</li>
	{/each}
</ul>
