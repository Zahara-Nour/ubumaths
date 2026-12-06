<script lang="ts">
	/**
	 * La lecture graphique de l'image : des pointillés de `a` sur l'axe des
	 * abscisses jusqu'à la courbe, puis jusqu'à `f(a)` sur l'axe des ordonnées,
	 * et une seule étiquette collée au point, `f(2) = 4` (David, 2026-12-06 : deux
	 * boîtes posées sur les axes, loin du point, gênaient la lecture).
	 *
	 * Deux sources (lot 3 bis de `docs/archive/wip/atelier-refonte-interface-phase0.md`) :
	 * les calculs `f(a)` de la console (`reading.at`) et le point glissant de
	 * chaque courbe (`sliders`, tenu par `GraphSVG`). Décoratif, comme tout le
	 * SVG du grapheur : ce qui se lit est dit par la console et par le curseur.
	 *
	 * @component
	 */
	import { useGrapheurStore } from '#lib/stores/grapheur-context.ts';
	import type { CoordinateTransformer } from '#lib/grapheur/viewport.ts';
	import { isExplicitFunction } from '#lib/grapheur/types.ts';
	import { curveColorValue } from '#lib/grapheur/colors.ts';
	import {
		readingAt,
		readingGeometry,
		readingNumber,
		type ReadingPoint
	} from '#lib/grapheur/image-reading.ts';
	import GraphLabel from './GraphLabel.svelte';

	let {
		transformer,
		width,
		height,
		sliders
	}: {
		transformer: CoordinateTransformer;
		width: number;
		height: number;
		/** L'abscisse du point glissant de chaque courbe lue, par identifiant. */
		sliders: ReadonlyMap<string, number>;
	} = $props();

	const grapheurStore = useGrapheurStore();

	/** Ce qu'on dessine : une entrée par lecture, avec sa courbe et sa source. */
	const drawn = $derived.by(() =>
		grapheurStore.visibleFunctions.filter(isExplicitFunction).flatMap((func) => {
			if (func.reading === undefined) return [];
			const name = func.reading.name;
			const bindings = grapheurStore.parameterBindings;
			const fromConsole = func.reading.at
				.map((at) => readingAt(func, at, bindings))
				.filter((point): point is ReadingPoint => point !== null)
				.map((point) => ({ point, source: 'console' as const }));
			const sliderAt = sliders.get(func.id);
			const slider = sliderAt === undefined ? null : readingAt(func, sliderAt, bindings);
			return [
				...fromConsole,
				...(slider === null ? [] : [{ point: slider, source: 'curseur' as const }])
			].map((entry) => ({
				...entry,
				key: `${func.id}-${entry.source}-${entry.point.at}`,
				color: curveColorValue(func.color),
				geometry: readingGeometry(entry.point, transformer, width, height),
				label: labelOf(name, entry.point)
			}));
		})
	);

	/** `f(2) = 4`, `f(1,41) ≈ 1,99` : le nom, l'abscisse, l'image, d'un seul tenant. */
	function labelOf(name: string, point: ReadingPoint): string {
		const at = readingNumber(point.at);
		const value = readingNumber(point.y);
		const relation = at.approx || value.approx ? '≈' : '=';
		return `${name}(${at.text}) ${relation} ${value.text}`;
	}
</script>

<g class="image-readings" pointer-events="none" aria-hidden="true">
	{#each drawn as reading (reading.key)}
		{@const { vertical, horizontal, point } = reading.geometry}
		<g data-source={reading.source}>
			<line
				class="lecture-verticale"
				x1={vertical.x1}
				y1={vertical.y1}
				x2={vertical.x2}
				y2={vertical.y2}
				style:stroke={reading.color}
				stroke-width="1.5"
				stroke-dasharray="4 3"
			/>
			<line
				class="lecture-horizontale"
				x1={horizontal.x1}
				y1={horizontal.y1}
				x2={horizontal.x2}
				y2={horizontal.y2}
				style:stroke={reading.color}
				stroke-width="1.5"
				stroke-dasharray="4 3"
			/>
			<circle
				class="lecture-point"
				cx={point.x}
				cy={point.y}
				r="4.5"
				style:fill={reading.color}
				stroke="white"
				stroke-width="1.5"
			/>
			<GraphLabel
				x={point.x}
				y={point.y}
				content={{ text: reading.label, latex: null }}
				accent={reading.color}
				canvasWidth={width}
				canvasHeight={height}
			/>
		</g>
	{/each}
</g>
