<!--
	Simulateur de moyennes : la moyenne selon la nouvelle note, une droite par méthode (phase 0,
	choix 3). Chaque point gagné fait monter la moyenne d'autant : c'est une fonction affine.
	Un point suit le curseur.
-->
<script lang="ts">
	import { formatGrade, type AffineLine } from '#lib/averages/averages.ts';

	// Types

	interface ChartLine {
		letter: string;
		color: string;
		dashed: boolean;
		line: AffineLine | null;
	}

	interface Props {
		lines: ChartLine[];
		/** Barème de la nouvelle note : l'axe horizontal va de 0 à lui */
		outOf: number;
		/** La note du curseur */
		score: number;
	}

	let { lines, outOf, score }: Props = $props();

	// Constantes

	const WIDTH = 320;
	const HEIGHT = 200;
	const LEFT = 32;
	const RIGHT = 12;
	const TOP = 10;
	const BOTTOM = 30;
	const Y_TICKS = [0, 5, 10, 15, 20];

	// Functions

	function px(x: number): number {
		return LEFT + (x / outOf) * (WIDTH - LEFT - RIGHT);
	}

	function py(y: number): number {
		return TOP + (1 - y / 20) * (HEIGHT - TOP - BOTTOM);
	}

	const xTicks = $derived([0, outOf / 2, outOf]);

	const summary = $derived(
		lines
			.filter((l) => l.line !== null)
			.map(
				(l) =>
					`${l.letter} : de ${formatGrade(l.line?.at(0) ?? 0)} avec 0 à ${formatGrade(l.line?.at(outOf) ?? 0)} avec ${formatGrade(outOf)}`
			)
			.join(' ; ')
	);
</script>

<figure class="flex flex-col gap-2">
	<svg
		viewBox="0 0 {WIDTH} {HEIGHT}"
		class="w-full max-w-xl"
		role="img"
		aria-label="Moyenne selon la nouvelle note. {summary}"
	>
		{#each Y_TICKS as tick (tick)}
			<line
				x1={LEFT}
				x2={WIDTH - RIGHT}
				y1={py(tick)}
				y2={py(tick)}
				stroke="var(--color-graph-grid-major)"
				stroke-width="1"
			/>
			<text
				x={LEFT - 6}
				y={py(tick) + 4}
				text-anchor="end"
				font-size="11"
				fill="var(--color-muted-foreground)">{tick}</text
			>
		{/each}
		{#each xTicks as tick (tick)}
			<text
				x={px(tick)}
				y={HEIGHT - BOTTOM + 16}
				text-anchor="middle"
				font-size="11"
				fill="var(--color-muted-foreground)">{formatGrade(tick)}</text
			>
		{/each}
		<text
			x={WIDTH - RIGHT}
			y={HEIGHT - 2}
			text-anchor="end"
			font-size="11"
			fill="var(--color-muted-foreground)">nouvelle note</text
		>
		<line
			x1={px(score)}
			x2={px(score)}
			y1={TOP}
			y2={HEIGHT - BOTTOM}
			stroke="var(--color-muted-foreground)"
			stroke-dasharray="3 3"
		/>
		{#each lines as item (item.letter)}
			{#if item.line}
				<line
					x1={px(0)}
					y1={py(item.line.at(0))}
					x2={px(outOf)}
					y2={py(item.line.at(outOf))}
					stroke={item.color}
					stroke-width="2.5"
					stroke-dasharray={item.dashed ? '7 5' : undefined}
					stroke-linecap="round"
				/>
				<circle cx={px(score)} cy={py(item.line.at(score))} r="4.5" fill={item.color} />
			{/if}
		{/each}
	</svg>
	<figcaption class="flex flex-wrap gap-4 text-sm text-muted-foreground">
		{#each lines as item (item.letter)}
			<span class="flex items-center gap-1.5">
				<svg width="18" height="6" aria-hidden="true"
					><line
						x1="1"
						y1="3"
						x2="17"
						y2="3"
						stroke={item.color}
						stroke-width="2.5"
						stroke-dasharray={item.dashed ? '4 3' : undefined}
					/></svg
				>
				Méthode {item.letter}
			</span>
		{/each}
	</figcaption>
</figure>
