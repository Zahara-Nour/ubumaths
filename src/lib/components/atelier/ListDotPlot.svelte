<!--
	@component ListDotPlot

	Le diagramme en points d'une liste de nombres, sous la grille de la vue
	Données (chantier lois-post-bac, PR L3c ; phase 0 du lot 3 § 4, Q-L3-4 (a)).

	Un point par individu, empilé au-dessus de sa valeur, sur un axe gradué ;
	moyenne et médiane marquées sous l'axe par un petit triangle, nommées. Au-delà
	de 100 individus ou de 40 valeurs distinctes, la carte le dit et propose
	l'histogramme. Le calcul est dans `dot-plot.ts` ; ici, le dessin seul.
-->
<script lang="ts">
	import { useAtelier } from '#lib/atelier/context.ts';
	import { listDotPlot } from '#lib/atelier/dot-plot.ts';

	interface Props {
		/** Le nom de la liste */
		name: string;
	}

	let { name }: Props = $props();

	const atelier = useAtelier();

	/** Largeur du dessin : celle de la vue, bornée (un pixel = une unité, le texte garde sa taille) */
	const WIDTH_MIN = 300;
	const WIDTH_MAX = 640;
	/** Marge de chaque côté de l'axe : un point au bout reste entier */
	const SIDE = 28;
	/** Diamètre d'un point : le plus grand, et le plus petit encore visible */
	const DOT_MAX = 16;
	const DOT_MIN = 3;
	/** Hauteur visée pour la plus haute pile */
	const STACK_HEIGHT = 240;
	const TOP = 8;

	/** Deux décimales au plus, la virgule */
	const NUMBER_FORMAT = new Intl.NumberFormat('fr-FR', {
		maximumFractionDigits: 2,
		useGrouping: false
	});

	const plot = $derived(listDotPlot(atelier, name));

	/** La largeur mesurée de la vue ; 600 avant la première mesure */
	let measured = $state(600);
	const drawWidth = $derived(Math.min(WIDTH_MAX, Math.max(WIDTH_MIN, measured)));

	/** Le nombre écrit à deux décimales, la virgule, le vrai signe moins, jamais « −0 » */
	function written(value: number): string {
		const text = NUMBER_FORMAT.format(value);
		return text === '-0' ? '0' : text.replace('-', '−');
	}

	/**
	 * « = 15 » quand la valeur s'écrit exactement, « ≈ 13,57 » sinon. Avec une
	 * tolérance : la moyenne de 12,1 ; 12,15… vaut 12.120000000000001 (revue)
	 */
	function shown(value: number): string {
		const back = Number(NUMBER_FORMAT.format(value).replace(',', '.'));
		const exact = Math.abs(back - value) <= 1e-9 * Math.max(1, Math.abs(value));
		return `${exact ? '=' : '≈'} ${written(value)}`;
	}

	const scene = $derived.by(() => {
		if (!plot.ok) return null;
		const { axis, columns } = plot;
		const x = (value: number) =>
			SIDE + ((value - axis.min) / (axis.max - axis.min)) * (drawWidth - 2 * SIDE);

		// Le diamètre : la pile la plus haute tient dans STACK_HEIGHT, et deux
		// colonnes voisines ne se touchent pas tant qu'il reste DOT_MIN
		const tallest = Math.max(...columns.map((c) => c.count));
		const gaps = columns.slice(1).map((c, i) => x(c.value) - x(columns[i].value));
		const narrowest = gaps.length > 0 ? Math.min(...gaps) : Infinity;
		const dot = Math.max(DOT_MIN, Math.min(DOT_MAX, STACK_HEIGHT / tallest, narrowest * 0.9));

		const axisY = TOP + tallest * dot + 4;
		const points = columns.flatMap((column) =>
			Array.from({ length: column.count }, (_, k) => ({
				value: column.value,
				cx: x(column.value),
				cy: axisY - 4 - dot / 2 - k * dot,
				key: `${column.value}-${k}`
			}))
		);

		// Les triangles sous l'axe, à leur valeur ; leurs noms dans une légende
		// fixe en dessous (▲ moyenne, △ médiane) : deux repères proches restent
		// lisibles, et un nom ne déborde jamais du dessin
		const markerY = axisY + 28;
		const markers = [
			{ kind: 'moyenne', value: plot.mean, row: 0, filled: true },
			{ kind: 'médiane', value: plot.median, row: 1, filled: false }
		].map((marker) => ({
			...marker,
			px: x(marker.value),
			text: `${marker.kind} ${shown(marker.value)}`,
			legendY: markerY + 22 + marker.row * 18
		}));

		return {
			radius: (dot / 2) * 0.85,
			axisY,
			markerY,
			height: markerY + 22 + 18 + 8,
			points,
			ticks: plot.ticks.map((t) => ({ ...t, px: x(t.value) })),
			markers
		};
	});

	const description = $derived(
		plot.ok
			? `Diagramme en points de ${name} : ${plot.count} individu${plot.count > 1 ? 's' : ''}, de ${written(plot.columns[0].value)} à ${written(plot.columns[plot.columns.length - 1].value)} ; moyenne ${shown(plot.mean)} ; médiane ${shown(plot.median)}.`
			: ''
	);

	function handleHistogram() {
		atelier.toggleChart(name, null, 'histogramme');
	}
</script>

<div class="points" data-points={name} bind:clientWidth={measured}>
	{#if plot.ok && scene !== null}
		<p class="titre" aria-hidden="true">Diagramme en points de {name}</p>
		<svg
			viewBox="0 0 {drawWidth} {scene.height}"
			role="img"
			aria-label={description}
			preserveAspectRatio="xMidYMin meet"
		>
			<!-- Les individus -->
			{#each scene.points as point (point.key)}
				<circle
					class="point"
					data-valeur={point.value}
					cx={point.cx}
					cy={point.cy}
					r={scene.radius}
				/>
			{/each}

			<!-- L'axe gradué -->
			<line class="axe" x1={SIDE / 2} x2={drawWidth - SIDE / 2} y1={scene.axisY} y2={scene.axisY} />
			{#each scene.ticks as tick (tick.value)}
				<line class="axe" x1={tick.px} x2={tick.px} y1={scene.axisY} y2={scene.axisY + 4} />
				<text class="graduation" x={tick.px} y={scene.axisY + 16} text-anchor="middle"
					>{tick.label}</text
				>
			{/each}

			<!-- Moyenne et médiane, sous l'axe -->
			{#each scene.markers as marker (marker.kind)}
				<path
					class="repere"
					class:plein={marker.filled}
					d="M {marker.px} {scene.markerY - 8} l 6 9 h -12 z"
				/>
				<path
					class="repere"
					class:plein={marker.filled}
					d="M {SIDE / 2 + 6} {marker.legendY - 9} l 6 9 h -12 z"
				/>
				<text class="nom-repere" data-repere={marker.kind} x={SIDE / 2 + 18} y={marker.legendY}
					>{marker.text}</text
				>
			{/each}
		</svg>
	{:else if !plot.ok}
		<p class="probleme" role="status">{plot.message}</p>
		{#if plot.histogram}
			<button type="button" class="histo" onclick={handleHistogram}>Voir l’histogramme</button>
		{/if}
	{/if}
</div>

<style>
	.points {
		display: flex;
		flex-direction: column;
		gap: 0.5rem;
		max-width: 40rem;
	}

	.titre {
		font-size: 0.875rem;
		font-weight: 600;
	}

	svg {
		width: 100%;
		height: auto;
	}

	.point {
		fill: var(--color-primary);
	}

	.axe {
		stroke: var(--color-foreground);
		stroke-width: 1;
	}

	.graduation {
		font-size: 12px;
		fill: var(--color-foreground);
		font-variant-numeric: tabular-nums;
	}

	.repere {
		fill: var(--color-background);
		stroke: var(--color-foreground);
		stroke-width: 1.25;
	}

	.repere.plein {
		fill: var(--color-foreground);
	}

	.nom-repere {
		font-size: 12px;
		fill: var(--color-muted-foreground);
	}

	.probleme {
		color: var(--color-destructive);
		font-size: 0.875rem;
	}

	.histo {
		align-self: flex-start;
		padding: 0.25rem 0.75rem;
		border: 1px solid var(--color-border);
		border-radius: 0.375rem;
		background: var(--color-background);
		font-size: 0.875rem;
	}
</style>
