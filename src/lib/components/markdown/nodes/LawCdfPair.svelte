<!--
	LawCdfPair — une loi et sa fonction de répartition côte à côte, reliées par un curseur
	=====================================================================================

	Chantier lois-post-bac, L1f-a (les deux dessins) et L1f-b (le curseur ;
	phase 0 : `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot1.md` § 6f, validée le 2026-12-06).

	- Les deux dessins côte à côte, l'un sous l'autre quand la place manque.
	- Une réglette sous les dessins, ou le doigt glissé sur l'un d'eux : en x,
	  l'aire jusqu'à x (ou les bâtons jusqu'à x en couleur) à gauche, le point
	  (x ; F(x)) et ses pointillés à droite, et la phrase
	  « F(1,2) = P(Y ⩽ 1,2) ≈ 0,885 ». Les positions et les phrases viennent de
	  la scène (`CdfScene.cursor`) : rien n'est calculé ici, sauf le contour de l'aire.
	- Départ à la médiane. Ce qui était déjà dessiné (aire d'un événement,
	  lecture d'un quantile) reste tant que le curseur n'a pas bougé ; ensuite
	  « Revenir » le remet (Q-F-3).
	- Pas de curseur dans une question ou un exercice à faire (`law-cursor.ts`,
	  Q-F-1), ni pour deux lois superposées (pas de `cursor` dans la scène, Q-F-2).

	@module components/markdown/nodes/LawCdfPair
-->
<script module lang="ts">
	/**
	 * La position du curseur de chaque ligne de l'Atelier (`LawScene.lineKey`, L1h) :
	 * la loi suit un curseur de valeur, chaque cran fait une scène neuve, le curseur
	 * de F garde son x ; `null` : à son départ. Pas réactive : lue à la création du
	 * composant seulement
	 */
	// eslint-disable-next-line svelte/prefer-svelte-reactivity -- mémoire, pas un état affiché
	const lineCursors = new Map<string, number | null>();

	/**
	 * Oublier les curseurs des lignes dont la clé commence par `prefix` : la vue de
	 * l'Atelier qui les a montrées est démontée (ses clés ne reviendront pas)
	 */
	export function forgetLineCursors(prefix: string): void {
		for (const key of lineCursors.keys()) if (key.startsWith(prefix)) lineCursors.delete(key);
	}
</script>

<script lang="ts">
	import type {
		BarScene,
		CdfScene,
		DensityScene,
		ScenePoint
	} from '#lib/ubumark/utils/stat-chart-scene.ts';
	import { Button } from '#lib/components/ui/button/index.ts';
	import type { LawHandles } from '#lib/ubumark/utils/law-handles.ts';
	import { readLawCursorOff } from '../law-cursor';
	import { handleStateFor } from '../law-handle-state.svelte';
	import LawHandlesControls from './LawHandlesControls.svelte';
	import StatChart from './StatChart.svelte';

	interface Props {
		/** Le dessin de la loi : la densité, ou les bâtons */
		lawChart: DensityScene | BarScene;
		cdfChart: CdfScene;
		/** La lettre de la variable (`Y`), pour le nom de la réglette */
		variable: string;
		/** Les poignées de l'aire (L1g, Atelier seulement) ; absentes ailleurs */
		handles?: LawHandles;
		/** La ligne de l'Atelier (L1h) : une autre scène d'elle garde poignées et curseur */
		lineKey?: string;
	}

	let { lawChart, cdfChart, variable, handles, lineKey }: Props = $props();

	/** Aimantation aux entiers : en deçà de cette part de la largeur du dessin */
	const INTEGER_MAGNET = 0.015;

	const cursorOff = readLawCursorOff();
	// Le parent refait le composant pour une autre loi (`{#key}`)
	// svelte-ignore state_referenced_locally
	const handleState = handles === undefined ? null : handleStateFor(handles, lineKey);

	let cursor = $derived(cursorOff() ? undefined : cdfChart.cursor);
	/** Rang de la position du curseur ; null : celle du départ */
	let chosen = $state<number | null>(keptCursor());
	let index = $derived(
		cursor === undefined ? 0 : Math.min(chosen ?? cursor.start, cursor.stops.length - 1)
	);
	let stop = $derived(cursor?.stops[index]);

	/**
	 * Ce que la scène dessinait déjà : une aire, une lecture de quantile, des
	 * bâtons marqués, ou l'événement des poignées (L1g)
	 */
	let drawnBefore = $derived(
		handleState !== null ||
			(lawChart.kind === 'densite'
				? lawChart.area !== null || lawChart.quantile !== undefined
				: lawChart.bars.some((bar) => bar.highlighted !== undefined || bar.mark !== undefined))
	);
	/** Le curseur se dessine-t-il ? D'emblée s'il n'y avait rien d'autre, sinon dès qu'il a bougé */
	let active = $derived(stop !== undefined && (!drawnBefore || chosen !== null));

	let shownLaw = $derived.by((): DensityScene | BarScene => {
		if (!active || stop === undefined) return handleState?.shown(lawChart) ?? lawChart;
		const x = stop.x;
		if (lawChart.kind === 'densite') {
			return { ...lawChart, area: areaUpTo(lawChart, x), quantile: undefined };
		}
		return {
			...lawChart,
			bars: lawChart.bars.map((bar) => ({
				...bar,
				highlighted: Number(bar.label.replace('−', '-').replace(',', '.')) <= x + 1e-9,
				mark: undefined
			}))
		};
	});

	let shownCdf = $derived.by((): CdfScene => {
		if (!active || stop === undefined) return cdfChart;
		return {
			...cdfChart,
			readings: [
				{ x: stop.x, level: stop.level, levelText: stop.levelText, text: `x = ${stop.xText}` }
			]
		};
	});

	/** L'aire sous la courbe de densité, du bord gauche du dessin jusqu'à x */
	function areaUpTo(density: DensityScene, x: number): ScenePoint[] | null {
		const points = density.points;
		if (points.length === 0 || x <= density.xMin) return null;
		const area: ScenePoint[] = [{ x: density.xMin, y: 0 }];
		// Courbe coupée en haut du cadre (χ²(ν), ν < 2) : l'aire longe le haut du cadre
		if (points[0].x > density.xMin) area.push({ x: density.xMin, y: points[0].y });
		for (let i = 0; i < points.length; i++) {
			const point = points[i];
			if (point.x <= x) {
				area.push(point);
				continue;
			}
			const before = points[i - 1];
			if (before !== undefined && point.x > before.x) {
				const y = before.y + ((point.y - before.y) * (x - before.x)) / (point.x - before.x);
				area.push({ x, y });
			}
			break;
		}
		area.push({ x: Math.min(x, density.xMax), y: 0 });
		return area;
	}

	/** Le rang de la position la plus proche de x, aimanté aux entiers pour une loi à densité */
	function nearest(x: number): number {
		const stops = cursor!.stops;
		const width = cdfChart.xMax - cdfChart.xMin;
		const integer = Math.round(x);
		const target =
			lawChart.kind === 'densite' && Math.abs(x - integer) < INTEGER_MAGNET * width ? integer : x;
		let best = 0;
		stops.forEach((s, i) => {
			if (Math.abs(s.x - target) < Math.abs(stops[best].x - target)) best = i;
		});
		return best;
	}

	/**
	 * Le rang de départ : celui de la position laissée par une scène d'avant de la
	 * même ligne (L1h), le plus proche ; null sans elle
	 */
	function keptCursor(): number | null {
		// Lu une fois : le parent refait le composant pour une autre scène (`{#key}`)
		const key = lineKey;
		const stops = cursorOff() ? undefined : cdfChart.cursor?.stops;
		const x = key === undefined ? undefined : lineCursors.get(key);
		if (stops === undefined || x === undefined || x === null || stops.length === 0) return null;
		let best = 0;
		stops.forEach((s, i) => {
			if (Math.abs(s.x - x) < Math.abs(stops[best].x - x)) best = i;
		});
		return best;
	}

	/** Le curseur posé au rang `rank` (null : à son départ), retenu pour la ligne (L1h) */
	function choose(rank: number | null) {
		chosen = rank;
		if (lineKey === undefined) return;
		lineCursors.set(lineKey, rank === null ? null : (cursor?.stops[rank]?.x ?? null));
	}

	function pick(x: number) {
		if (cursor === undefined) return;
		choose(nearest(x));
	}

	function slide(event: Event) {
		choose(Number((event.currentTarget as HTMLInputElement).value));
	}

	function restore() {
		choose(null);
	}
</script>

<div class="stat-cote-a-cote">
	<div>
		<StatChart
			scene={shownLaw}
			pick={cursor ? pick : undefined}
			handles={handleState && !active
				? {
						marks: handleState.marks,
						focused: handleState.focused,
						grab: (role, x) => handleState.grab(role, x)
					}
				: undefined}
		/>
	</div>
	<div><StatChart scene={shownCdf} pick={cursor ? pick : undefined} /></div>
</div>
{#if handleState && !active}
	<!-- Les poignées de l'aire (L1g) : cachées tant que le curseur a bougé (Q-F-3) -->
	<LawHandlesControls {handleState} />
{/if}
{#if cursor && stop}
	<div class="stat-curseur">
		<input
			type="range"
			min="0"
			max={cursor.stops.length - 1}
			step="1"
			value={index}
			oninput={slide}
			aria-label="Curseur : x, pour lire F(x) = P({variable} ⩽ x)"
			aria-valuetext={stop.text}
		/>
		<div class="stat-curseur-ligne">
			<p class="stat-curseur-texte">
				{#if active}{stop.text}{:else}Fais glisser le curseur pour lire F(x).{/if}
			</p>
			{#if drawnBefore && chosen !== null}
				<Button variant="ghost" size="sm" onclick={restore}>Revenir</Button>
			{/if}
		</div>
	</div>
{/if}

<style>
	/* La loi et F (L1f) : côte à côte, l'une sous l'autre quand la place manque */
	.stat-cote-a-cote {
		display: flex;
		flex-wrap: wrap;
		gap: 0.5rem 1rem;
		justify-content: center;
		align-items: flex-end;
	}

	.stat-cote-a-cote > div {
		flex: 1 1 16rem;
		min-width: 0;
	}

	.stat-curseur {
		max-width: 36rem;
		margin: 0.25rem auto 0;
	}

	.stat-curseur input {
		display: block;
		width: 100%;
		accent-color: var(--color-primary);
	}

	.stat-curseur-ligne {
		display: flex;
		flex-wrap: wrap;
		align-items: center;
		justify-content: center;
		gap: 0.25rem 0.75rem;
	}

	/* Un <p> dans <main> : `main p { font-size … !important }` — la taille vient de là */
	.stat-curseur-texte {
		margin: 0;
		text-align: center;
	}
</style>
