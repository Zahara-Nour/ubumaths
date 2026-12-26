<!--
	MotifDessin — une étape d'un motif, dessinée (```motif)
	=======================================================

	Chantier `outil-motif-suivant` (outil n° 72). Dessin seul, sans geste : étapes données,
	étape attendue (`solution: oui`, corrigé, correction).

	- `jetons` : un disque par jeton, sur son carreau ; `fond` : le quadrillage.
	- `allumettes` : un trait par allumette, de point à point ; `fond` : les points.

	La grille est en « grille fine » (`MotifGrille`) : jetons, une case par jeton possible ;
	allumettes, coins aux rangées et colonnes paires, allumettes entre eux.

	@module components/markdown/nodes/MotifDessin
-->
<script lang="ts" module>
	/** Marge autour des allumettes (bouts arrondis, points du bord), en écarts entre points */
	export const MOTIF_MARGE = 0.3;
</script>

<script lang="ts">
	import type { MotifPieces } from '#lib/ubumark/types/motif.ts';

	interface Props {
		/** Grille fine : vrai = une pièce */
		cases: readonly (readonly boolean[])[];
		pieces: MotifPieces;
		/** Taille d'un carreau (écart entre deux points), en pixels */
		unit: number;
		/** Le quadrillage (jetons) ou les points (allumettes) sous les pièces */
		fond?: boolean;
		label: string;
	}

	let { cases, pieces, unit, fond = false, label }: Props = $props();

	const MARGE = MOTIF_MARGE;

	let rows = $derived(cases.length);
	let cols = $derived(cases[0]?.length ?? 0);

	/** Dessin en unités : jetons, une par carreau ; allumettes, une par écart entre points */
	let box = $derived(
		pieces === 'jetons'
			? { x: -0.05, y: -0.05, w: cols + 0.1, h: rows + 0.1 }
			: {
					x: -MARGE,
					y: -MARGE,
					w: (cols - 1) / 2 + 2 * MARGE,
					h: (rows - 1) / 2 + 2 * MARGE
				}
	);

	let jetons = $derived(
		cases.flatMap((row, y) => row.flatMap((cell, x) => (cell ? [{ x, y }] : [])))
	);

	/** Allumettes : de point à point (la rangée ou la colonne impaire est leur milieu) */
	let allumettes = $derived(
		jetons.map(({ x, y }) =>
			y % 2 === 0
				? { x1: (x - 1) / 2, y1: y / 2, x2: (x + 1) / 2, y2: y / 2 }
				: { x1: x / 2, y1: (y - 1) / 2, x2: x / 2, y2: (y + 1) / 2 }
		)
	);

	let points = $derived(
		Array.from({ length: ((rows + 1) / 2) * ((cols + 1) / 2) }, (_, k) => ({
			x: k % ((cols + 1) / 2),
			y: Math.floor(k / ((cols + 1) / 2))
		}))
	);
</script>

<svg
	xmlns="http://www.w3.org/2000/svg"
	viewBox="{box.x} {box.y} {box.w} {box.h}"
	role="img"
	aria-label={label}
	class="motif-dessin"
	style:width="{box.w * unit}px"
	style:aspect-ratio="{box.w} / {box.h}"
>
	{#if pieces === 'jetons'}
		{#if fond}
			{#each { length: rows * cols } as _, k (k)}
				<rect
					class="motif-carreau"
					x={k % cols}
					y={Math.floor(k / cols)}
					width="1"
					height="1"
					stroke-width="0.03"
				/>
			{/each}
		{/if}
		{#each jetons as { x, y } (`${x},${y}`)}
			<circle data-motif-jeton class="motif-jeton" cx={x + 0.5} cy={y + 0.5} r="0.36" />
		{/each}
	{:else}
		{#each allumettes as a (`${a.x1},${a.y1},${a.x2},${a.y2}`)}
			<line
				data-motif-allumette
				class="motif-allumette"
				x1={a.x1}
				y1={a.y1}
				x2={a.x2}
				y2={a.y2}
				stroke-width="0.14"
				stroke-linecap="round"
			/>
		{/each}
		{#if fond}
			{#each points as { x, y } (`${x},${y}`)}
				<circle data-motif-point class="motif-point" cx={x} cy={y} r="0.07" />
			{/each}
		{/if}
	{/if}
</svg>

<style>
	.motif-dessin {
		max-width: 100%;
		height: auto;
	}

	/* Habillage sur les tokens du thème (light-dark() dans app.css) */
	.motif-carreau {
		fill: var(--color-background);
		stroke: color-mix(in srgb, var(--color-foreground) 45%, var(--color-background));
	}

	/* La seule couleur d'accent : les pièces (comme les carreaux coloriés de ```cubes) */
	.motif-jeton {
		fill: var(--color-fig-orange);
		stroke: var(--color-foreground);
		stroke-width: 0.04;
	}

	.motif-allumette {
		stroke: var(--color-fig-orange);
	}

	.motif-point {
		fill: var(--color-foreground);
	}
</style>
