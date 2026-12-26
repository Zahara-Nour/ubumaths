<!--
@component
Cache-cache : une carte telle que l'élève la lit. Un entier en clair ; une fraction avec sa
barre horizontale (D28), lue « 3/4 » par le lecteur d'écran ; une figure dessinée et codée (D30),
avec sa lettre (D34), lue « Figure K » ; une courbe tracée dans son quadrillage (D46), avec sa
lettre, lue « Courbe K ».
-->
<script lang="ts" module>
	import { curveGridLines } from '#lib/games/polonais-masque/index.ts';

	/** Le quadrillage, le même pour toutes les courbes : calculé une fois. */
	const GRID_LINES = curveGridLines();
</script>

<script lang="ts">
	import {
		cardLabel,
		cardLetter,
		CURVE_DRAWING_SIZE,
		curveDrawing,
		curveOf,
		DRAWING_SIZE,
		figureDrawing,
		figureOf,
		fractionOf,
		type PackId
	} from '#lib/games/polonais-masque/index.ts';
	import { cn } from '#lib/utils.ts';

	interface Props {
		pack: PackId;
		card: number;
		/** La grille de la partie : elle donne sa lettre à une figure ou à une courbe (D34). */
		grid?: readonly number[];
		/** Une figure ou une courbe en petit, dans une phrase (« ta figure : … ») */
		small?: boolean;
	}

	let { pack, card, grid = [], small = false }: Props = $props();

	const fraction = $derived(pack === 'fractions' ? fractionOf(card) : null);
	const drawing = $derived(pack === 'figures' ? figureDrawing(figureOf(card).points) : null);
	const curve = $derived(pack === 'courbes' ? curveDrawing(curveOf(card)) : null);
	const letter = $derived(grid.includes(card) ? cardLetter(pack, grid, card) : null);
	const spoken = $derived(pack === 'courbes' ? 'Courbe' : 'Figure');
</script>

{#snippet label()}
	{#if letter === null}
		<span class="sr-only">{spoken}</span>
	{:else}
		<span class={cn('leading-none font-semibold', small ? 'text-base' : 'pl-0.5 text-sm')}
			><span class="sr-only">{spoken}&nbsp;</span>{letter}</span
		>
	{/if}
{/snippet}

{#if curve !== null}
	<span
		class={cn(
			'align-middle',
			small ? 'inline-flex items-center gap-1' : 'flex size-full flex-col items-start'
		)}
	>
		{@render label()}
		<svg
			viewBox="0 0 {CURVE_DRAWING_SIZE} {CURVE_DRAWING_SIZE}"
			class={cn('overflow-hidden', small ? 'size-10' : 'min-h-0 w-full flex-1')}
			fill="none"
			stroke="currentColor"
			aria-hidden="true"
		>
			{#each GRID_LINES.grid as line, i (i)}
				<line {...line} stroke-width="0.6" stroke-opacity="0.2" />
			{/each}
			{#each GRID_LINES.axes as line, i (i)}
				<line {...line} stroke-width="1" stroke-opacity="0.6" />
			{/each}
			{#each curve as piece, i (i)}
				<polyline points={piece} stroke-width="3" stroke-linejoin="round" stroke-linecap="round" />
			{/each}
		</svg>
	</span>
{:else if drawing !== null}
	<span
		class={cn(
			'align-middle',
			small ? 'inline-flex items-center gap-1' : 'flex size-full flex-col items-start'
		)}
	>
		{@render label()}
		<svg
			viewBox="0 0 {DRAWING_SIZE} {DRAWING_SIZE}"
			class={small ? 'size-10' : 'min-h-0 w-full flex-1'}
			fill="none"
			stroke="currentColor"
			stroke-linejoin="round"
			aria-hidden="true"
		>
			<polygon points={drawing.outline} stroke-width="2.5" />
			{#each drawing.rightAngles as mark, i (i)}
				<polyline points={mark} stroke-width="1.5" />
			{/each}
			{#each drawing.ticks as tick, i (i)}
				<line x1={tick.x1} y1={tick.y1} x2={tick.x2} y2={tick.y2} stroke-width="1.5" />
			{/each}
		</svg>
	</span>
{:else if fraction === null}
	{cardLabel(pack, card)}
{:else}
	<span class="sr-only">{fraction.num}/{fraction.den}</span>
	<span class="inline-flex flex-col items-center align-middle leading-none" aria-hidden="true">
		<span>{fraction.num}</span>
		<span class="my-0.5 h-0.5 w-full min-w-[1.2em] bg-current"></span>
		<span>{fraction.den}</span>
	</span>
{/if}
