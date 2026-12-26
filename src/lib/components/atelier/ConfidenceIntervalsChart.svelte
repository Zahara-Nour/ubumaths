<!--
	Cent intervalles de confiance (chantier lois-post-bac, PR L2h ; phase 0 du
	lot 2 § 6) : sous `.confiance p = 0,3 ; n 50 ; 100 fois`. Les intervalles
	l'un sous l'autre, dans l'ordre des tirages ; la vraie valeur en trait
	vertical (couleur d'accent) ; ceux qui la manquent en rouge, plus épais (la
	couleur n'est pas seule à le dire). Au-delà de 200, des traits fins sans
	espace. Sous le dessin, la phrase qui compte.
-->
<script lang="ts">
	import type { ConfidenceIntervalsScene } from '#lib/ubumark/utils/stat-chart-scene.ts';

	// Types
	interface Props {
		scene: ConfidenceIntervalsScene;
	}

	// Constantes
	/** Marges du cadre, en px : l'étiquette de la vraie valeur en haut, l'axe en bas */
	const PAD = { left: 16, right: 16, top: 22, bottom: 44 } as const;
	/** En dessous, le dessin défile plutôt que de se tasser */
	const MIN_WIDTH = 260;
	const MIN_MISS_STROKE = 1.5;
	/** Écart minimal entre deux étiquettes de graduation, en px */
	const MIN_LABEL_GAP = 44;

	// Variables
	let { scene }: Props = $props();

	const uid = $props.id();

	/** La largeur de la console : le dessin s'y trace à l'échelle 1 (texte lisible au téléphone) */
	let available = $state(0);
	let width = $derived(
		available > 0
			? Math.min(scene.pixelSize.width, Math.max(MIN_WIDTH, available - PAD.left - PAD.right))
			: scene.pixelSize.width
	);
	let height = $derived(scene.pixelSize.height);
	let row = $derived(height / scene.intervals.length);
	/** Sans espace au-delà de 200 ; sinon un trait qui laisse voir la rangée suivante */
	let stroke = $derived(scene.dense ? row : Math.max(1, row * 0.6));
	/** Un raté se voit toujours : plus épais, et jamais sous 1,5 px (1 000 traits) */
	let missStroke = $derived(Math.max(MIN_MISS_STROKE, scene.dense ? row : stroke * 1.6));
	let truthX = $derived(x(scene.truth.value));
	/** Les rangs des intervalles, ceux qui ratent en dernier : dessinés par-dessus */
	let order = $derived([
		...scene.intervals.flatMap((interval, i) => (interval.contains ? [i] : [])),
		...scene.intervals.flatMap((interval, i) => (interval.contains ? [] : [i]))
	]);
	/** Les étiquettes des graduations, assez espacées pour ne pas se chevaucher */
	let labelled = $derived.by(() => {
		let last = -Infinity;
		const shown: number[] = [];
		for (const tick of scene.xTicks) {
			const at = x(tick.value);
			if (at - last < MIN_LABEL_GAP) continue;
			shown.push(tick.value);
			last = at;
		}
		return shown;
	});

	// Functions
	function x(value: number): number {
		return PAD.left + ((value - scene.xMin) / (scene.xMax - scene.xMin)) * width;
	}

	function y(index: number): number {
		return PAD.top + (index + 0.5) * row;
	}

	/** Un intervalle réduit à un point (s = 0) reste visible : 2 px au moins */
	function ends(low: number, high: number): { x1: number; x2: number } {
		const [x1, x2] = [x(low), x(high)];
		if (x2 - x1 >= 2) return { x1, x2 };
		const middle = (x1 + x2) / 2;
		return { x1: middle - 1, x2: middle + 1 };
	}
</script>

<figure class="intervalles" bind:clientWidth={available}>
	<svg
		class="dessin"
		width={width + PAD.left + PAD.right}
		height={height + PAD.top + PAD.bottom}
		viewBox="0 0 {width + PAD.left + PAD.right} {height + PAD.top + PAD.bottom}"
		role="img"
		aria-labelledby="{uid}-titre {uid}-desc"
	>
		<title id="{uid}-titre">{scene.accessibleTitle}</title>
		<desc id="{uid}-desc">{scene.description}</desc>
		<g class="graduations">
			{#each scene.xTicks as tick (tick.value)}
				<line
					class="grille"
					x1={x(tick.value)}
					x2={x(tick.value)}
					y1={PAD.top}
					y2={PAD.top + height}
				/>
				<line
					x1={x(tick.value)}
					x2={x(tick.value)}
					y1={PAD.top + height}
					y2={PAD.top + height + 4}
				/>
				{#if labelled.includes(tick.value)}
					<text x={x(tick.value)} y={PAD.top + height + 16} text-anchor="middle">{tick.label}</text>
				{/if}
			{/each}
			<line
				class="axe"
				x1={PAD.left}
				x2={PAD.left + width}
				y1={PAD.top + height}
				y2={PAD.top + height}
			/>
			<text
				class="titre-axe"
				x={PAD.left + width / 2}
				y={PAD.top + height + 36}
				text-anchor="middle">{scene.axisTitle}</text
			>
		</g>
		<g class="traits">
			{#each order as i (i)}
				{@const interval = scene.intervals[i]}
				{@const { x1, x2 } = ends(interval.low, interval.high)}
				<line
					class:rate={!interval.contains}
					{x1}
					{x2}
					y1={y(i)}
					y2={y(i)}
					stroke-width={interval.contains ? stroke : missStroke}
				/>
			{/each}
		</g>
		<line class="vraie" x1={truthX} x2={truthX} y1={PAD.top - 4} y2={PAD.top + height} />
		<text class="etiquette" x={truthX} y={PAD.top - 8} text-anchor="middle"
			>{scene.truth.label}</text
		>
	</svg>
	<figcaption class="note">{scene.reading}</figcaption>
</figure>

<style>
	.intervalles {
		overflow-x: auto;
		margin: 0.5rem 0;
	}

	.dessin {
		display: block;
		/* Tracé à la largeur de la console (`available`), à l'échelle 1 */
		max-width: none;
		margin: 0 auto;
		font-family: inherit;
	}

	.dessin text {
		fill: var(--color-foreground);
		font-size: 11px;
	}

	.graduations line {
		stroke: var(--color-foreground);
		stroke-width: 1;
	}

	.graduations .grille {
		stroke: color-mix(in oklab, var(--color-foreground) 18%, transparent);
		stroke-width: 0.75;
	}

	.dessin .titre-axe {
		font-weight: 600;
	}

	.traits line {
		stroke: color-mix(in oklab, var(--color-foreground) 55%, transparent);
		stroke-linecap: butt;
	}

	.traits line.rate {
		stroke: var(--color-destructive);
	}

	.vraie {
		stroke: var(--color-primary);
		stroke-width: 2;
	}

	.dessin .etiquette {
		font-weight: 600;
	}

	.note {
		margin: 0.25rem 0 0.5rem;
		font-size: 0.875rem;
		text-align: center;
	}
</style>
