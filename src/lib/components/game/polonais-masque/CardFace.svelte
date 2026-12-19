<!--
@component
Le Polonais masqué : une carte telle que l'élève la lit. Un entier en clair ; une fraction avec sa
barre horizontale (D28), lue « 3/4 » par le lecteur d'écran ; une figure dessinée et codée (D30),
avec sa lettre (D34), lue « Figure K ».
-->
<script lang="ts">
	import {
		cardLabel,
		DRAWING_SIZE,
		figureDrawing,
		figureLetter,
		figureOf,
		fractionOf,
		type PackId
	} from '#lib/games/polonais-masque/index.ts';
	import { cn } from '#lib/utils.ts';

	interface Props {
		pack: PackId;
		card: number;
		/** La grille de la partie : elle donne sa lettre à une figure (D34). */
		grid?: readonly number[];
		/** Une figure en petit, dans une phrase (« ta figure : … ») */
		small?: boolean;
	}

	let { pack, card, grid = [], small = false }: Props = $props();

	const fraction = $derived(pack === 'fractions' ? fractionOf(card) : null);
	const drawing = $derived(pack === 'figures' ? figureDrawing(figureOf(card).points) : null);
	const letter = $derived(
		pack === 'figures' && grid.includes(card) ? figureLetter(grid, card) : null
	);
</script>

{#if drawing !== null}
	<span
		class={cn(
			'align-middle',
			small ? 'inline-flex items-center gap-1' : 'flex size-full flex-col items-start'
		)}
	>
		{#if letter === null}
			<span class="sr-only">Figure</span>
		{:else}
			<span class={cn('leading-none font-semibold', small ? 'text-base' : 'pl-0.5 text-sm')}
				><span class="sr-only">Figure&nbsp;</span>{letter}</span
			>
		{/if}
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
