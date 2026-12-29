<!--
	StatChart — blocs statistiques (```barres, ```circulaire… ```boite-a-moustaches)
	=================================================================================

	Diagramme statistique : SVG sans store, dessiné depuis la scène pure
	`buildStatChartScene` (la même que le PDF Typst). Seule interaction : le
	curseur qui relie une loi et sa fonction de répartition (`LawCdfPair`,
	L1f-b), qui reçoit par `pick` l'abscisse touchée sur un dessin.

	- Barres : axe vertical depuis 0, graduations, noms inclinés si besoin.
	- Circulaire : secteurs (polygones de la scène) + légende HTML à côté (Q18).
	- Couleurs par tokens `var(--color-*)` (clair / sombre).
	- Accessibilité : `role="img"`, `<title>` et `<desc>` reliés par
	  `aria-labelledby` / `aria-describedby` ; la description énumère les données.
	- Erreur (Q48) : message situé pour le prof, cadre neutre « Figure
	  indisponible » pour l'élève.
	- Diagramme en barres à construire (`placer:`) : `BarresPlacer.svelte`.

	@module components/markdown/nodes/StatChart
-->
<script lang="ts">
	import { COURBE_COLORS } from '#lib/ubumark/types/courbe.ts';
	import { PIE_COLOR_SEQUENCE, type StatChartNode } from '#lib/ubumark/types/stat-chart.ts';
	import { namedColorScreen, namedColorTable } from '#lib/theme/named-colors.ts';
	import {
		PIE_MARKER_PX,
		asSticks,
		buildStatChartScene,
		type BarScene,
		type BoxPlotScene,
		type SceneLayer,
		type ScatterTarget,
		type ScenePoint,
		type StatChartScene
	} from '#lib/ubumark/utils/stat-chart-scene.ts';
	import {
		BAR_LABEL_CHAR_PX,
		fitBarScene,
		fitClassFrame
	} from '#lib/ubumark/utils/stat-chart-fit.ts';
	import { boxPlotSceneOf } from '#lib/ubumark/utils/boxplot-scene.ts';
	import { readContentLocale } from '../content-locale';
	import { STAT_TEXT } from '#lib/ubumark/utils/stat-chart-text.ts';
	import StatChart from './StatChart.svelte';
	import BarresPlacer from './BarresPlacer.svelte';
	import BoxPlotChart from './BoxPlotChart.svelte';
	import BoxPlotPlacer from './BoxPlotPlacer.svelte';
	import LawCdfPair from './LawCdfPair.svelte';
	import LawHandlesView from './LawHandlesView.svelte';
	import { barValue, type HandleMark } from '#lib/ubumark/utils/law-handles.ts';
	import { readAuthoringErrors } from '../authoring-errors';
	import { OVER_BUDGET_MESSAGE, readRenderBudget, withinBudget } from '../render-budget';

	interface Props {
		/** Le bloc ubumark ; absent quand une scène est donnée (atelier) */
		node?: StatChartNode;
		/**
		 * Une scène déjà construite (simulations de l'atelier, Q80) : dessinée
		 * telle quelle, sans bloc ni erreur d'auteur
		 */
		scene?: StatChartScene;
		/** Forcer l'affichage des erreurs d'auteur ; sinon, contexte du renderer (élève par défaut) */
		showErrors?: boolean;
		class?: string;
		/**
		 * Le curseur d'une loi (L1f-b) : l'abscisse touchée ou glissée sur le
		 * dessin, dans l'unité de la loi (bâtons : la valeur du bâton touché)
		 */
		pick?: (x: number) => void;
		/** Diagramme en barres dessiné en bâtons fins (calculatrice, V241) */
		sticks?: boolean;
		/**
		 * Les poignées de l'aire (L1g, Atelier seulement) : où les dessiner,
		 * laquelle a le focus du clavier, et le geste — `grab(role, x)` à chaque
		 * mouvement d'une poignée prise au doigt ou à la souris
		 */
		handles?: {
			marks: readonly HandleMark[];
			focused: HandleMark['role'] | null;
			grab: (role: HandleMark['role'], x: number) => void;
		};
		/**
		 * Les points d'un nuage qu'on déplace (L3e, Atelier seulement, sous
		 * `.ajustement`) et les poignées de la droite à la main (L3f) : celui qui a
		 * le focus du clavier, et le geste — `grab(cible, x, y)` à chaque mouvement
		 * d'un point ou d'une poignée pris, dans l'unité des axes
		 */
		points?: {
			focused: ScatterTarget | null;
			grab: (target: ScatterTarget, x: number, y: number) => void;
		};
	}

	let {
		node,
		scene: given,
		showErrors,
		class: className = '',
		pick,
		sticks = false,
		handles,
		points
	}: Props = $props();

	/** Marges autour d'un cadre, en px (celles des barres : `stat-chart-fit.ts`) */
	const PAD_RIGHT = 12;
	const PAD_TOP = 26;
	/** Bas : noms à plat, puis titre de l'axe horizontal */
	const PAD_BOTTOM_FLAT = 26;
	const AXIS_TITLE_PX = 18;

	const FAILED_MESSAGE = 'Le calcul du diagramme a échoué : il n’a pas été dessiné';

	/** Marge gauche d'un histogramme ou d'un polygone (graduations jusqu'à « 100 ») */
	const CLASS_PAD_LEFT = 44;

	/** Largeur d'un caractère de graduation du nuage, majorée (chiffres et espaces de milliers) */
	const SCATTER_TICK_CHAR_PX = 7;

	/** Les repères extérieurs sont à 1,2 rayon du centre : marge en part du rayon, plus le repère */
	const PIE_PAD_RATIO = 0.22;

	/** Couleur des barres : palette commune des figures (app.css), claire ou sombre */
	const COLOR_VAR = namedColorTable(COURBE_COLORS, namedColorScreen);

	/** Couleurs des secteurs : même ordre que le PDF (`PIE_COLOR_SEQUENCE`) */
	const PIE_COLORS = PIE_COLOR_SEQUENCE.map(namedColorScreen);

	const uid = $props.id();
	/** Motif des hachures de la seconde série (Q117) */
	const hatchId = `${uid}-hachures`;
	/** Motif de la région de rejet d'un test (L2d) */
	const rejectionId = `${uid}-rejet`;
	/** Motif de la couche k d'un diagramme en barres empilées (outil 114) */
	const layerPatternId = (k: number) => `${uid}-couche-${k}`;
	const titleId = `${uid}-titre`;
	const captionId = `${uid}-legende-tableau`;
	const descId = `${uid}-description`;

	const authoring = readAuthoringErrors();
	const locale = readContentLocale();
	/** Budget du document (nombre de blocs, temps cumulé) partagé avec ```figure et ```courbe */
	const budget = readRenderBudget();

	let errorsVisible = $derived(showErrors ?? authoring());
	let admitted = $derived(node === undefined ? true : (budget()?.admits(node) ?? true));
	/**
	 * Une exception de la scène ne doit jamais remonter : elle cassait le rendu
	 * de TOUTE la page (revue du lot 3). Le bloc tombe en erreur, comme une
	 * faute d'auteur.
	 */
	let computed = $derived.by((): { scene: StatChartScene | null; failed: boolean } => {
		if (given !== undefined) return { scene: given, failed: false };
		const spec = node?.spec;
		if (!spec || !admitted) return { scene: null, failed: false };
		try {
			const built = withinBudget(budget(), () =>
				buildStatChartScene(spec, { locale: locale(), labelCharPx: BAR_LABEL_CHAR_PX })
			);
			return { scene: built, failed: false };
		} catch {
			return { scene: null, failed: true };
		}
	});
	let scene = $derived(computed.scene);
	let overBudget = $derived(
		node !== undefined && node.spec !== null && scene === null && !computed.failed
	);
	let shownErrors = $derived(
		computed.failed
			? [{ message: FAILED_MESSAGE }]
			: overBudget
				? [{ message: OVER_BUDGET_MESSAGE }]
				: (node?.errors ?? [])
	);

	/** Les barres de `taille:` ; dessinées : `bars`, à la largeur disponible */
	let naturalBars = $derived(scene?.kind === 'barres' ? scene : null);
	let pie = $derived(scene?.kind === 'circulaire' ? scene : null);
	let histogram = $derived(scene?.kind === 'histogramme' ? scene : null);
	let cumulative = $derived(scene?.kind === 'frequences-cumulees' ? scene : null);
	let crossTable = $derived(scene?.kind === 'tableau-croise' ? scene : null);
	let law = $derived(scene?.kind === 'loi' ? scene : null);
	/** F dessinée à côté de la loi : pas quand l'Atelier l'a repliée (`cdfHidden`, L1f-b) */
	let cdfShown = $derived(law?.cdfChart !== undefined && law.cdfHidden !== true);
	let simulation = $derived(scene?.kind === 'simulation' ? scene : null);
	let comparison = $derived(scene?.kind === 'comparaison' ? scene : null);
	let frequencyTable = $derived(scene?.kind === 'effectifs' ? scene : null);
	let mean = $derived(scene?.kind === 'moyenne-selon-n' ? scene : null);
	let density = $derived(scene?.kind === 'densite' ? scene : null);
	let cdf = $derived(scene?.kind === 'repartition' ? scene : null);
	let scatter = $derived(scene?.kind === 'nuage' ? scene : null);
	let boxPlot = $derived(scene?.kind === 'boite-a-moustaches' ? scene : null);
	/** Histogramme, polygone, moyenne selon n, densité, nuage : abscisses continues, axe vertical gradué */
	let classChart = $derived(histogram ?? cumulative ?? mean ?? density ?? cdf ?? scatter);
	/** Haut de l'axe vertical : carreaux / effectif (histogramme), 100 % (polygone), moyenne, densité, nuage */
	let classYMax = $derived(
		histogram
			? histogram.yMax
			: mean
				? mean.yMax
				: density
					? density.yMax
					: cdf
						? cdf.yMax
						: scatter
							? scatter.yMax
							: 100
	);
	/** Bas de l'axe vertical : 0, sauf la moyenne selon n et le nuage (axes adaptés aux données) */
	let classYMin = $derived(mean ? mean.yMin : scatter ? scatter.yMin : 0);
	/**
	 * Marge gauche : fixe, sauf le nuage, dont les ordonnées peuvent être
	 * longues (« 1 550 000 ») — la plus longue graduation, puis l'écart à l'axe
	 */
	let classPadLeft = $derived(
		scatter
			? Math.max(
					CLASS_PAD_LEFT,
					Math.max(...scatter.ticks.map((t) => t.label.length)) * SCATTER_TICK_CHAR_PX + 10
				)
			: CLASS_PAD_LEFT
	);
	let classPadBottom = $derived(PAD_BOTTOM_FLAT + (classChart?.axisTitles.x ? AXIS_TITLE_PX : 0));

	/** Place disponible pour un cadre de classes, mesurée une fois le composant monté */
	let classMeasured = $state<DOMRectReadOnly>();
	/**
	 * Polygone des fréquences cumulées à la largeur disponible (écart V288, choix
	 * A de David) : sur un petit téléphone, il ne défile plus de côté
	 */
	let classFit = $derived(
		cumulative
			? fitClassFrame(
					cumulative.pixelSize.width,
					classPadLeft,
					cumulative.xTicks,
					classMeasured?.width
				)
			: null
	);
	let classPadRight = $derived(classFit?.padRight ?? PAD_RIGHT);
	/** Étiquettes des bornes écrites (polygone serré : pas toutes) ; null = toutes */
	let classLabelled = $derived(classFit?.labelled ?? null);

	let plotWidth = $derived(classFit?.plotWidth ?? scene?.pixelSize.width ?? 0);
	let plotHeight = $derived(scene?.pixelSize.height ?? 0);

	/** Place disponible pour les barres, mesurée une fois le composant monté */
	let barsMeasured = $state<DOMRectReadOnly>();
	let barsAvailable = $derived(barsMeasured?.width);
	/**
	 * Barres à la largeur disponible (écart E46) : le dessin est recalculé, jamais
	 * rétréci. Scène donnée sans sa spec (loi) : dessinée telle quelle dans le
	 * cadre resserré.
	 */
	let barFit = $derived(
		naturalBars
			? fitBarScene(naturalBars, barsAvailable, node?.spec ? rebuildBars : undefined)
			: null
	);
	/** Bâtons fins (V241) : après le recalcul à la largeur, qui repart de la spec */
	let bars = $derived(barFit && sticks ? asSticks(barFit.scene) : (barFit?.scene ?? null));

	/** La scène de ce bloc pour un cadre de cette largeur (barres, boîtes) */
	function rebuild(width: number): StatChartScene | null {
		const spec = node?.spec;
		if (!spec) return null;
		try {
			return buildStatChartScene(spec, {
				locale: locale(),
				plotWidth: width,
				labelCharPx: BAR_LABEL_CHAR_PX
			});
		} catch {
			return null;
		}
	}

	function rebuildBars(width: number): BarScene {
		const built = rebuild(width);
		return built?.kind === 'barres' ? built : naturalBars!;
	}

	function rebuildBoxPlot(width: number): BoxPlotScene {
		const built = rebuild(width);
		return built?.kind === 'boite-a-moustaches' ? built : boxPlot!;
	}

	/** Les boîtes de `.comparer`, redessinées à la largeur de l'écran (L3d) */
	function rebuildComparisonBoxes(width: number): BoxPlotScene {
		return boxPlotSceneOf(comparison!.boxes!.boxes, locale(), width);
	}

	/** Abscisse d'écran d'une position en catégories */
	function sx(x: number): number {
		return barFit ? barFit.padLeft + (x / barFit.scene.labels.length) * barFit.plotWidth : 0;
	}

	/** Ordonnée d'écran d'une valeur */
	function sy(value: number): number {
		return barFit ? barFit.padTop + (1 - value / barFit.scene.yMax) * barFit.plotHeight : 0;
	}

	/** Remplissage d'une couche empilée : sa teinte pleine, ou son motif */
	function layerFill(layer: SceneLayer, k: number): string {
		return layer.motif === 'plein' ? COLOR_VAR[layer.color] : `url(#${layerPatternId(k)})`;
	}

	/** Abscisse d'écran, dans l'unité des classes */
	function cx(x: number): number {
		if (!classChart) return 0;
		return classPadLeft + ((x - classChart.xMin) / (classChart.xMax - classChart.xMin)) * plotWidth;
	}

	/** Ordonnée d'écran, de 0 à `classYMax` */
	function cy(value: number): number {
		return PAD_TOP + (1 - (value - classYMin) / (classYMax - classYMin || 1)) * plotHeight;
	}

	/** Le doigt ou la souris est-il posé sur le dessin (curseur, L1f-b) ? */
	let picking = false;
	/** La poignée prise (L1g), ou null */
	let grabbed: HandleMark['role'] | null = null;
	/** Une poignée se prend à moins de cette distance, en pixels d'écran (un carré de 44 px) */
	const HANDLE_REACH_PX = 22;
	/** Le dessin se saisit-il (curseur ou poignées) ? */
	let seizable = $derived(
		pick !== undefined || (handles?.marks.length ?? 0) > 0 || (points !== undefined && !!scatter)
	);
	/** Le point du nuage ou la poignée de la droite à la main pris (L3e, L3f), ou null */
	let grabbedPoint = $state<ScatterTarget | null>(null);
	/** Le cadre du nuage, où les carrés des écarts sont coupés (L3f) */
	const frameClipId = `${uid}-cadre`;

	/** Ce point ou cette poignée est-il actif (focus du clavier, ou pris) ? */
	function isActive(kind: ScatterTarget['kind'], index: number): boolean {
		const on = (t: ScatterTarget | null | undefined) => t?.kind === kind && t.index === index;
		return on(points?.focused) || on(grabbedPoint);
	}

	/**
	 * Le carré d'un écart (L3f), en pixels : côté = l'écart vertical à l'écran,
	 * à droite du point, à gauche s'il sortirait du cadre
	 */
	function squareRect(square: { x: number; y: number; fitted: number }) {
		const px = cx(square.x);
		const top = Math.min(cy(square.y), cy(square.fitted));
		const side = Math.abs(cy(square.y) - cy(square.fitted));
		const right = classPadLeft + plotWidth;
		return { x: px + side > right ? px - side : px, y: top, side };
	}

	/** Un point de l'écran en unités du dessin (x et y), et la portée d'une prise */
	function viewXY(
		svg: SVGSVGElement,
		clientX: number,
		clientY: number
	): { x: number; y: number; reach: number } | null {
		const rect = svg.getBoundingClientRect();
		const viewWidth = svg.viewBox.baseVal.width;
		if (rect.width === 0 || viewWidth === 0) return null;
		const scale = viewWidth / rect.width;
		return {
			x: (clientX - rect.left) * scale,
			y: (clientY - rect.top) * scale,
			reach: HANDLE_REACH_PX * scale
		};
	}

	/**
	 * Le point du nuage ou la poignée de la droite à la main (L3f) le plus proche
	 * de ce point de l'écran, s'il est à portée (L3e)
	 */
	function pointAt(svg: SVGSVGElement, clientX: number, clientY: number): ScatterTarget | null {
		const view = viewXY(svg, clientX, clientY);
		if (view === null || !scatter) return null;
		let best: { target: ScatterTarget; distance: number } | null = null;
		const consider = (target: ScatterTarget, p: ScenePoint) => {
			const distance = Math.hypot(cx(p.x) - view.x, cy(p.y) - view.y);
			if (distance <= view.reach && (best === null || distance < best.distance)) {
				best = { target, distance };
			}
		};
		scatter.points.forEach((p, index) => consider({ kind: 'point', index }, p));
		scatter.hand?.handles.forEach((p, index) => consider({ kind: 'hand', index }, p));
		return (best as { target: ScatterTarget } | null)?.target ?? null;
	}

	/**
	 * Un doigt posé sur un point du nuage ne fait pas défiler la page (L3e) :
	 * `touch-action` n'est pas lu sur un cercle SVG (mesuré dans Chrome), il faut
	 * un `touchstart` non passif — ailleurs sur le dessin, la page défile
	 */
	function holdPointsStill(svg: SVGSVGElement) {
		// Lu ici : l'attache se rejoue si `points` arrive ; aucun écouteur sur les autres dessins
		if (!points) return;
		const listener = (event: TouchEvent) => {
			if (!points || !scatter || event.touches.length !== 1) return;
			const touch = event.touches[0];
			if (pointAt(svg, touch.clientX, touch.clientY) !== null) event.preventDefault();
		};
		svg.addEventListener('touchstart', listener, { passive: false });
		return () => svg.removeEventListener('touchstart', listener);
	}

	/** Le pointeur dans l'unité des axes du nuage */
	function scatterXY(event: PointerEvent): { x: number; y: number } | null {
		const view = viewXY(event.currentTarget as SVGSVGElement, event.clientX, event.clientY);
		if (view === null || !scatter) return null;
		return {
			x: scatter.xMin + ((view.x - classPadLeft) / plotWidth) * (scatter.xMax - scatter.xMin),
			y: scatter.yMin + (1 - (view.y - PAD_TOP) / plotHeight) * (scatter.yMax - scatter.yMin)
		};
	}

	/** L'abscisse d'écran d'une poignée : sur l'axe continu, ou au centre de son bâton */
	function handleScreenX(x: number): number | null {
		if (barFit) {
			const bar = barFit.scene.bars.find((b) => barValue(b.label) === x);
			return bar ? sx((bar.left + bar.right) / 2) : null;
		}
		return classChart ? cx(x) : null;
	}

	/**
	 * L'abscisse du pointeur et la portée d'une poignée, en unités du dessin
	 * (un dessin réduit, au téléphone, garde une prise de 44 px à l'écran)
	 */
	function viewX(event: PointerEvent): { x: number; reach: number } | null {
		const svg = event.currentTarget as SVGSVGElement;
		const rect = svg.getBoundingClientRect();
		const viewWidth = svg.viewBox.baseVal.width;
		if (rect.width === 0 || viewWidth === 0) return null;
		const scale = viewWidth / rect.width;
		return { x: (event.clientX - rect.left) * scale, reach: HANDLE_REACH_PX * scale };
	}

	/** La poignée la plus proche du pointeur, si elle est à portée */
	function handleUnder(event: PointerEvent): HandleMark['role'] | null {
		const view = viewX(event);
		if (view === null || !handles) return null;
		const { x: vx, reach } = view;
		let best: { role: HandleMark['role']; distance: number } | null = null;
		for (const mark of handles.marks) {
			const x = handleScreenX(mark.x);
			if (x === null) continue;
			const distance = Math.abs(x - vx);
			if (distance <= reach && (best === null || distance < best.distance)) {
				best = { role: mark.role, distance };
			}
		}
		return best?.role ?? null;
	}

	/** L'abscisse de la loi sous le pointeur, ou null hors des bâtons */
	function pickedX(event: PointerEvent): number | null {
		const svg = event.currentTarget as SVGSVGElement;
		const rect = svg.getBoundingClientRect();
		const viewWidth = svg.viewBox.baseVal.width;
		if (rect.width === 0 || viewWidth === 0) return null;
		const vx = ((event.clientX - rect.left) * viewWidth) / rect.width;
		if (barFit) {
			const position = ((vx - barFit.padLeft) / barFit.plotWidth) * barFit.scene.labels.length;
			const bar = barFit.scene.bars.find((b) => position >= b.left && position < b.right);
			const value = bar ? Number(bar.label.replace('−', '-').replace(',', '.')) : NaN;
			return Number.isFinite(value) ? value : null;
		}
		if (!classChart) return null;
		const ratio = Math.min(Math.max((vx - classPadLeft) / plotWidth, 0), 1);
		return classChart.xMin + ratio * (classChart.xMax - classChart.xMin);
	}

	function pointerDown(event: PointerEvent) {
		// Un point du nuage (L3e) : il se prend ; ailleurs, rien
		if (points && scatter) {
			grabbedPoint = pointAt(event.currentTarget as SVGSVGElement, event.clientX, event.clientY);
			if (grabbedPoint === null) return;
			event.preventDefault();
			picking = true;
			(event.currentTarget as SVGSVGElement).setPointerCapture?.(event.pointerId);
			return;
		}
		// Près d'une poignée : elle se prend ; ailleurs, le curseur (L1g, § 6g)
		grabbed = handleUnder(event);
		if (grabbed === null && !pick) return;
		event.preventDefault();
		picking = true;
		(event.currentTarget as SVGSVGElement).setPointerCapture?.(event.pointerId);
		pointerMove(event);
	}

	function pointerMove(event: PointerEvent) {
		if (!picking) return;
		if (grabbedPoint !== null) {
			const at = scatterXY(event);
			if (at !== null) points?.grab(grabbedPoint, at.x, at.y);
			return;
		}
		const x = pickedX(event);
		if (x === null) return;
		if (grabbed !== null) handles?.grab(grabbed, x);
		else pick?.(x);
	}

	function pointerUp() {
		picking = false;
		grabbed = null;
		grabbedPoint = null;
	}

	let pieRadius = $derived(plotWidth / 2);
	let piePad = $derived(pieRadius * PIE_PAD_RATIO + PIE_MARKER_PX + 2);
	/**
	 * Demi-disque (outil 88) : rien sous le diamètre ; en bas, la place d'un repère
	 * extérieur posé sur le diamètre (centre à y = 0, jamais dessous)
	 */
	let pieViewHeight = $derived(
		pie?.half ? piePad + pieRadius + PIE_MARKER_PX + 2 : plotWidth + 2 * piePad
	);

	/** Point du repère de la scène (rayon 1, y vers le haut) → écran */
	function pieX(p: ScenePoint): number {
		return piePad + pieRadius + p.x * pieRadius;
	}

	function pieY(p: ScenePoint): number {
		return piePad + pieRadius - p.y * pieRadius;
	}

	function piePoints(points: ScenePoint[]): string {
		return points.map((p) => `${pieX(p).toFixed(2)},${pieY(p).toFixed(2)}`).join(' ');
	}

	/** Le trait d'une flèche d'écran, raccourci au départ de `gap` pixels (L1c) */
	function arrowLine(x1: number, y1: number, x2: number, y2: number, gap: number) {
		const length = Math.hypot(x2 - x1, y2 - y1) || 1;
		const [ux, uy] = [(x2 - x1) / length, (y2 - y1) / length];
		return { x1: x1 + ux * gap, y1: y1 + uy * gap, x2, y2 };
	}

	/** La pointe d'une flèche d'écran arrivant en (x2, y2), en points de polygone */
	function arrowHead(x1: number, y1: number, x2: number, y2: number): string {
		const length = Math.hypot(x2 - x1, y2 - y1) || 1;
		const [ux, uy] = [(x2 - x1) / length, (y2 - y1) / length];
		const [bx, by] = [x2 - ux * 7, y2 - uy * 7];
		return `${x2},${y2} ${bx - uy * 3.5},${by + ux * 3.5} ${bx + uy * 3.5},${by - ux * 3.5}`;
	}
</script>

{#if node?.spec?.toPlace && scene}
	<!-- Diagramme à construire hors question (aperçu, cours) : le geste, rien de jugé -->
	<BarresPlacer {node} class={className} />
{:else if node?.spec?.boxPlot?.toPlace && scene}
	<!-- Boîte à moustaches à construire hors question : le geste, rien de jugé -->
	<BoxPlotPlacer {node} class={className} />
{:else if scene}
	<figure class="stat-figure {className}">
		<!-- Un tableau porte son titre dans <caption> : pas de figcaption en plus -->
		{#if scene.title && !crossTable && !law && !simulation && !comparison && !frequencyTable}
			<figcaption class="stat-titre">{scene.title}</figcaption>
		{/if}

		<!-- `série:` (Q106) : la série brute, sous le titre, avant la figure -->
		{#if scene.series}
			<p class="stat-serie">{scene.series}</p>
		{/if}

		{#if scene.seriesOnly}
			<!-- `série: seule` : l'énoncé, sans la figure -->
		{:else if frequencyTable}
			<!-- Tableau d'effectifs (Q125-Q129) : à l'horizontale, une ligne des valeurs
			     puis une par grandeur ; à la verticale au-delà de 12 valeurs -->
			<!-- svelte-ignore a11y_no_noninteractive_tabindex -->
			<div class="stat-tableau-defilement" role="region" aria-labelledby={captionId} tabindex="0">
				<table class="stat-tableau">
					<caption id={captionId} class:stat-titre={frequencyTable.title !== null}
						>{frequencyTable.caption}</caption
					>
					{#if frequencyTable.vertical}
						<thead>
							<tr>
								<th scope="col">{frequencyTable.valueHeader}</th>
								{#each frequencyTable.rows as row, i (i)}
									<th scope="col">{row.header}</th>
								{/each}
							</tr>
						</thead>
						<tbody>
							{#each frequencyTable.columns as column, i (i)}
								<tr>
									<th scope="row">{column}</th>
									{#each frequencyTable.rows as row, j (j)}
										<td class:stat-case-vide={row.hidden[i]}
											>{#if row.hidden[i]}<span class="sr-only">{frequencyTable.hiddenLabel}</span
												>{:else if row.cells[i] === ''}<span class="sr-only"
													>{frequencyTable.emptyLabel}</span
												>{:else}{row.cells[i]}{/if}</td
										>
									{/each}
								</tr>
							{/each}
						</tbody>
					{:else}
						<tbody>
							<tr>
								<th scope="row">{frequencyTable.valueHeader}</th>
								{#each frequencyTable.columns as column, i (i)}
									<th scope="col">{column}</th>
								{/each}
							</tr>
							{#each frequencyTable.rows as row, i (i)}
								<tr>
									<th scope="row">{row.header}</th>
									{#each row.cells as cell, j (j)}
										<td class:stat-case-vide={row.hidden[j]}
											>{#if row.hidden[j]}<span class="sr-only">{frequencyTable.hiddenLabel}</span
												>{:else if cell === ''}<span class="sr-only"
													>{frequencyTable.emptyLabel}</span
												>{:else}{cell}{/if}</td
										>
									{/each}
								</tr>
							{/each}
						</tbody>
					{/if}
				</table>
			</div>
		{:else if comparison}
			<!-- `.comparer` (v2 lot 5, Q112) : une ligne par indicateur, une colonne
			     par série ; un trait plus marqué ouvre chaque groupe -->
			<!-- svelte-ignore a11y_no_noninteractive_tabindex -->
			<div class="stat-tableau-defilement" role="region" aria-labelledby={captionId} tabindex="0">
				<table class="stat-tableau">
					<!-- La ligne d'historique le dit déjà : lu, pas répété à l'écran -->
					<caption id={captionId} class="sr-only">{comparison.accessibleTitle}</caption>
					<thead>
						<tr>
							<td></td>
							{#each comparison.columns as column, i (i)}
								<th scope="col">{column}</th>
							{/each}
						</tr>
					</thead>
					<tbody>
						{#each comparison.rows as row, i (i)}
							<tr class:stat-groupe={row.groupStart}>
								<th scope="row">{row.header}</th>
								{#each row.cells as value, j (j)}
									<td class="whitespace-nowrap">{value}</td>
								{/each}
							</tr>
						{/each}
					</tbody>
				</table>
			</div>
			{#if comparison.boxes}
				<!-- `.comparer` (lois-post-bac L3d) : les boîtes des séries sur un même
				     axe, sous le tableau ; toujours aucune phrase de conclusion (Q112) -->
				<div class="stat-comparaison-boites">
					<BoxPlotChart
						scene={comparison.boxes}
						rebuild={rebuildComparisonBoxes}
						{titleId}
						{descId}
					/>
				</div>
			{/if}
		{:else if simulation}
			<!-- Simulation (v2, lot 3) : une ligne par valeur ; le titre de l'auteur
			     et la légende des tirages dans <caption> -->
			<!-- svelte-ignore a11y_no_noninteractive_tabindex -->
			<div class="stat-tableau-defilement" role="region" aria-labelledby={captionId} tabindex="0">
				<table class="stat-tableau">
					<caption id={captionId}
						>{#if simulation.title}<span class="stat-titre block">{simulation.title}</span
							>{/if}<span>{simulation.caption}</span></caption
					>
					<thead>
						<tr>
							<th scope="col"><i>{simulation.variable.toLowerCase()}</i><sub>i</sub></th>
							<th scope="col">{simulation.headers.count}</th>
							<th scope="col">{simulation.headers.frequency}</th>
							<th scope="col">{simulation.headers.probability}</th>
						</tr>
					</thead>
					<tbody>
						{#each simulation.rows as row, i (i)}
							<tr>
								<th scope="row">{row.value}</th>
								<td>{row.count}</td>
								<td>{row.frequency}</td>
								<td>{row.probability}</td>
							</tr>
						{/each}
					</tbody>
				</table>
			</div>
		{:else if law}
			{#if law.tableHidden}
				<!-- Loi binomiale de plus de 30 valeurs (Q138) : le nom de la loi, puis les lignes -->
				<p class="stat-titre">{law.title ?? law.accessibleTitle}</p>
			{:else if law.vertical}
				<!-- Loi binomiale trop large pour une ligne : une ligne par valeur k -->
				<!-- svelte-ignore a11y_no_noninteractive_tabindex -->
				<div class="stat-tableau-defilement" role="region" aria-labelledby={captionId} tabindex="0">
					<table class="stat-tableau">
						<caption id={captionId} class:stat-titre={law.title !== null}
							>{law.title ?? law.accessibleTitle}</caption
						>
						<thead>
							<tr>
								<th scope="col"><i>{law.variable.toLowerCase()}</i><sub>i</sub></th>
								<th scope="col"
									>P({law.variable} = <i>{law.variable.toLowerCase()}</i><sub>i</sub>)</th
								>
							</tr>
						</thead>
						<tbody>
							{#each law.values as value, i (i)}
								<tr>
									<th scope="row">{value}</th>
									<td class:stat-case-vide={law.probabilities[i].hidden}
										>{#if law.probabilities[i].hidden}<span class="sr-only">{law.hiddenLabel}</span
											>{:else}{law.probabilities[i].text}{/if}</td
									>
								</tr>
							{/each}
						</tbody>
					</table>
				</div>
			{:else}
				<!-- Loi d'une variable aléatoire (lot 6) : même tableau accessible que
				     le tableau croisé, deux lignes `gᵢ` / `P(G = gᵢ)` -->
				<!-- svelte-ignore a11y_no_noninteractive_tabindex -->
				<div class="stat-tableau-defilement" role="region" aria-labelledby={captionId} tabindex="0">
					<table class="stat-tableau">
						<caption id={captionId} class:stat-titre={law.title !== null}
							>{law.title ?? law.accessibleTitle}</caption
						>
						<tbody>
							<tr>
								<th scope="row"><i>{law.variable.toLowerCase()}</i><sub>i</sub></th>
								{#each law.values as value, i (i)}
									<td>{value}</td>
								{/each}
							</tr>
							<tr>
								<th scope="row"
									>P({law.variable} = <i>{law.variable.toLowerCase()}</i><sub>i</sub>)</th
								>
								{#each law.probabilities as cell, i (i)}
									<td class:stat-case-vide={cell.hidden}
										>{#if cell.hidden}<span class="sr-only">{law.hiddenLabel}</span
											>{:else}{cell.text}{/if}</td
									>
								{/each}
							</tr>
						</tbody>
					</table>
				</div>
			{/if}
			{#if cdfShown && law.cdfChart && (law.densityChart || law.chart)}
				<!-- `répartition: oui` (L1f) : la loi et sa fonction de répartition côte à côte,
				     l'une sous l'autre quand la place manque (téléphone), et le curseur
				     qui les relie (L1f-b) -->
				<!-- Une autre loi (aperçu en direct) : le curseur repart de la médiane -->
				{#key law.cdfChart}
					<LawCdfPair
						lawChart={(law.densityChart ?? law.chart)!}
						cdfChart={law.cdfChart}
						variable={law.variable}
						handles={law.handles}
						lineKey={law.lineKey}
					/>
				{/key}
				{#if law.chartNote}
					<div class="stat-mention">{law.chartNote}</div>
				{/if}
			{:else if law.handles && (law.densityChart || law.chart)}
				<!-- L'Atelier (L1g) : l'aire et ses poignées -->
				{#key law.handles}
					<LawHandlesView
						lawChart={(law.densityChart ?? law.chart)!}
						handles={law.handles}
						lineKey={law.lineKey}
					/>
				{/key}
				{#if law.chartNote}
					<div class="stat-mention">{law.chartNote}</div>
				{/if}
			{:else if law.densityChart}
				<!-- Loi à densité : la courbe et l'aire hachurée (manche 13, PR b) -->
				<StatChart scene={law.densityChart} />
				{#if law.chartNote}
					<!-- χ²(ν), ν < 2 : la courbe part de l'infini, coupée en haut du cadre (L1b) -->
					<div class="stat-mention">{law.chartNote}</div>
				{/if}
			{/if}
			{#if law.chart && !cdfShown && !law.handles}
				<!-- `diagramme: oui` : les bâtons de la loi -->
				<StatChart scene={law.chart} />
				{#if law.chartNote}
					<!-- Loi géométrique : bâtons coupés au dernier k du tableau. Un <div>,
					     pas un <p> : `main p { font-size … !important }` annulerait la taille -->
					<div class="stat-mention">{law.chartNote}</div>
				{/if}
			{/if}
			{#if !law.chart && !law.densityChart && law.chartNote}
				<!-- Approximation sans dessin (trop de valeurs) : la mention seule (L1d-bis) -->
				<div class="stat-mention">{law.chartNote}</div>
			{/if}
		{:else if crossTable}
			<!-- Zone de défilement focalisable : sans élément focalisable dedans, un
			     tableau qui déborde ne défile pas au clavier (Safari macOS ; WCAG 2.1.1,
			     audit a11y du lot 4). `tabindex` sur une région est le motif recommandé. -->
			<!-- svelte-ignore a11y_no_noninteractive_tabindex -->
			<div class="stat-tableau-defilement" role="region" aria-labelledby={captionId} tabindex="0">
				<table class="stat-tableau">
					<caption
						id={captionId}
						class:stat-titre={crossTable.title !== null}
						class:sr-only={crossTable.title === null}
						>{crossTable.title ?? crossTable.accessibleTitle}</caption
					>
					<thead>
						<tr>
							<!-- Coin : `Sexe \ Régime` est lu « lignes : Sexe, colonnes : Régime » -->
							<td class="stat-coin"
								>{#if crossTable.corner !== null}<span aria-hidden="true">{crossTable.corner}</span
									><span class="sr-only">{crossTable.cornerSpoken}</span>{/if}</td
							>
							{#each crossTable.columnHeaders as header, i (i)}
								<th scope="col">{header}</th>
							{/each}
						</tr>
					</thead>
					<tbody>
						{#each crossTable.rows as row, i (i)}
							<tr>
								<th scope="row">{row.header}</th>
								{#each row.cells as cell, j (j)}
									<!-- Case à compléter : vide à l'écran, annoncée au lecteur d'écran -->
									<td class:stat-case-vide={cell.hidden}
										>{#if cell.hidden}<span class="sr-only">{crossTable.hiddenLabel}</span
											>{:else if cell.srText !== null}<span aria-hidden="true">{cell.text}</span
											><span class="sr-only">{cell.srText}</span>{:else}{cell.text}{/if}</td
									>
								{/each}
							</tr>
						{/each}
					</tbody>
				</table>
			</div>
		{:else if boxPlot}
			<!-- Boîtes à moustaches : composant à part, mêmes title / desc reliés -->
			<BoxPlotChart
				scene={boxPlot}
				rebuild={node?.spec ? rebuildBoxPlot : undefined}
				{titleId}
				{descId}
			/>
		{:else if bars && barFit}
			{@const padLeft = barFit.padLeft}
			{@const padTop = barFit.padTop}
			{@const plotWidth = barFit.plotWidth}
			<div class="stat-mesure" bind:contentRect={barsMeasured}>
				<svg
					role="img"
					aria-labelledby={titleId}
					aria-describedby={descId}
					viewBox="0 0 {barFit.viewWidth} {barFit.viewHeight}"
					style:max-width="{barFit.viewWidth}px"
					style:min-width={barsMeasured ? `${barFit.viewWidth}px` : undefined}
					style:height={barsMeasured ? `${barFit.viewHeight}px` : undefined}
					class="stat-svg stat-barres"
					class:stat-saisissable={seizable}
					onpointerdown={seizable ? pointerDown : undefined}
					onpointermove={seizable ? pointerMove : undefined}
					onpointerup={seizable ? pointerUp : undefined}
					onpointercancel={seizable ? pointerUp : undefined}
				>
					<title id={titleId}>{scene.accessibleTitle}</title>
					<desc id={descId}>{scene.description}</desc>

					{#if bars.secondColor}
						<!-- Seconde série : hachures diagonales (Q117), lisibles sans la couleur -->
						<defs>
							<pattern
								id={hatchId}
								width="6"
								height="6"
								patternUnits="userSpaceOnUse"
								patternTransform="rotate(45)"
							>
								<line
									x1="0"
									y1="0"
									x2="0"
									y2="6"
									stroke-width="2.5"
									style:stroke={COLOR_VAR[bars.secondColor]}
								/>
							</pattern>
						</defs>
					{/if}
					{#if bars.layers}
						<!-- Barres empilées (outil 114) : un motif par couche, dans sa teinte -->
						<defs>
							{#each bars.layers as layer, k (k)}
								{#if layer.motif !== 'plein'}
									<pattern
										id={layerPatternId(k)}
										width="6"
										height="6"
										patternUnits="userSpaceOnUse"
										patternTransform={layer.motif === 'obliques' ? 'rotate(45)' : undefined}
									>
										{#if layer.motif === 'horizontales'}
											<line
												x1="0"
												y1="3"
												x2="6"
												y2="3"
												stroke-width="1.5"
												style:stroke={COLOR_VAR[layer.color]}
											/>
										{:else if layer.motif === 'obliques'}
											<line
												x1="0"
												y1="0"
												x2="0"
												y2="6"
												stroke-width="2.5"
												style:stroke={COLOR_VAR[layer.color]}
											/>
										{:else}
											<path
												d="M0,0 L6,6 M6,0 L0,6"
												stroke-width="1.2"
												style:stroke={COLOR_VAR[layer.color]}
											/>
										{/if}
									</pattern>
								{/if}
							{/each}
						</defs>
					{/if}

					<!-- Graduations -->
					<g class="stat-graduations" aria-hidden="true">
						{#each bars.ticks as tick, i (i)}
							<line
								class="stat-grille"
								x1={padLeft}
								y1={sy(tick.value)}
								x2={padLeft + plotWidth}
								y2={sy(tick.value)}
							/>
							<line x1={padLeft - 4} y1={sy(tick.value)} x2={padLeft} y2={sy(tick.value)} />
							<text x={padLeft - 6} y={sy(tick.value)} text-anchor="end" dominant-baseline="middle"
								>{tick.label}</text
							>
						{/each}
					</g>

					<!-- Barres -->
					{#if bars.layers}
						{@const layers = bars.layers}
						<!-- Barres empilées : un rectangle par morceau, de son bas à son haut -->
						{#each bars.bars as bar, i (i)}
							{@const k = bar.layer ?? 0}
							{@const base = bar.base ?? 0}
							<rect
								class="stat-couche"
								x={sx(bar.left)}
								y={sy(base + bar.value)}
								width={sx(bar.right) - sx(bar.left)}
								height={sy(base) - sy(base + bar.value)}
								style:fill={layerFill(layers[k], k)}
								style:stroke={COLOR_VAR[layers[k].color]}
							/>
						{/each}
						{#if bars.showValues}
							<!-- Après tous les morceaux : aucune valeur cachée par le morceau du dessus -->
							{#each bars.bars.filter((b) => b.valueLabel !== '') as bar, i (i)}
								{@const base = bar.base ?? 0}
								<text
									class="stat-valeur stat-valeur-couche"
									x={(sx(bar.left) + sx(bar.right)) / 2}
									y={(sy(base) + sy(base + bar.value)) / 2}
									text-anchor="middle"
									dominant-baseline="middle">{bar.valueLabel}</text
								>
							{/each}
						{/if}
					{/if}
					{#each bars.layers ? [] : bars.bars as bar, i (i)}
						<rect
							class="stat-barre"
							x={sx(bar.left)}
							y={sy(bar.value)}
							width={sx(bar.right) - sx(bar.left)}
							height={sy(0) - sy(bar.value)}
							class:stat-barre-hachuree={bar.series === 1}
							class:stat-rectangle-hors={bar.highlighted === false}
							class:stat-barre-solution={bar.solved}
							style:fill={bar.series === 1
								? `url(#${hatchId})`
								: bar.solved
									? COLOR_VAR.vert
									: bar.highlighted === false
										? 'var(--color-muted-foreground)'
										: COLOR_VAR[bars.color]}
							style:stroke={bar.series === 1 && bars.secondColor
								? COLOR_VAR[bars.secondColor]
								: undefined}
						/>
						{#if bars.showValues}
							<text
								class="stat-valeur"
								class:stat-valeur-serree={bars.legend !== null}
								x={(sx(bar.left) + sx(bar.right)) / 2}
								y={sy(bar.value) - 4}
								text-anchor="middle">{bar.valueLabel}</text
							>
						{/if}
						{#if bar.mark}
							<!-- Quantile (L1c), valeur observée d'un test exact (L2d-bis) : la flèche sur le bâton de k -->
							{@const mx = (sx(bar.left) + sx(bar.right)) / 2}
							{@const tip = Math.max(sy(bar.value) - (bars.showValues ? 14 : 3), 30)}
							<g class="stat-quantile">
								<line x1={mx} y1={tip - 16} x2={mx} y2={tip - 6} />
								<polygon points={arrowHead(mx, tip - 16, mx, tip)} />
								<text x={mx} y={tip - 20} text-anchor="middle">{bar.mark}</text>
							</g>
						{/if}
					{/each}

					{#if bars.overlay}
						<!-- Une loi approchée par une loi à densité (L1d) : la courbe par-dessus les bâtons -->
						<polyline
							class="stat-polygone"
							points={bars.overlay.points
								.map((p) => `${sx(p.x).toFixed(2)},${sy(p.y).toFixed(2)}`)
								.join(' ')}
							style:stroke={COLOR_VAR[bars.overlay.color]}
						/>
					{/if}

					<!-- Noms des catégories -->
					<g class="stat-categories" aria-hidden="true">
						{#each bars.labels as label, i (i)}
							{@const cx = sx(label.center)}
							{#if bars.rotateLabels}
								<text
									x={cx}
									y={sy(0) + 10}
									text-anchor="end"
									transform="rotate(-45 {cx} {sy(0) + 10})">{label.text}</text
								>
							{:else}
								<text x={cx} y={sy(0) + 16} text-anchor="middle">{label.text}</text>
							{/if}
						{/each}
					</g>

					<!-- Axes -->
					<g class="stat-axes" aria-hidden="true">
						<line x1={padLeft} y1={sy(0)} x2={padLeft + plotWidth} y2={sy(0)} />
						<line x1={padLeft} y1={sy(0)} x2={padLeft} y2={padTop - 10} />
						<polygon
							points="{padLeft},{padTop - 14} {padLeft - 3.5},{padTop - 7} {padLeft + 3.5},{padTop -
								7}"
						/>
						<!-- Au-dessus de la valeur écrite sur une première barre haute (12 px) -->
						<text class="stat-titre-axe" x={padLeft + 6} y={padTop - 21}>{bars.axisTitles.y}</text>
						{#if bars.axisTitles.x}
							<text
								class="stat-titre-axe"
								x={padLeft + plotWidth / 2}
								y={barFit.viewHeight - 4}
								text-anchor="middle">{bars.axisTitles.x}</text
							>
						{/if}
					</g>
					{#if handles}
						{@render handleGlyphs(padTop, sy(0))}
					{/if}
				</svg>
			</div>
			{#if bars.layers}
				<!-- Légende des couches (outil 114) : la teinte et le motif de chacune -->
				<ul class="stat-legende-series">
					{#each bars.layers as layer, k (k)}
						<li>
							<svg width="12" height="12" aria-hidden="true">
								<rect
									x="0.5"
									y="0.5"
									width="11"
									height="11"
									style:fill={layerFill(layer, k)}
									style:stroke={COLOR_VAR[layer.color]}
								/>
							</svg>
							{layer.name}
						</li>
					{/each}
				</ul>
			{/if}
			{#if bars.legend && bars.secondColor}
				<!-- Légende des deux séries (Q117) : la couleur, puis les hachures -->
				<ul class="stat-legende-series">
					{#each bars.legend as name, i (i)}
						<li>
							<svg width="12" height="12" aria-hidden="true">
								<rect
									x="0.5"
									y="0.5"
									width="11"
									height="11"
									style:fill={i === 0 ? COLOR_VAR[bars.color] : `url(#${hatchId})`}
									style:stroke={i === 0 ? 'none' : COLOR_VAR[bars.secondColor]}
								/>
							</svg>
							{name}
						</li>
					{/each}
				</ul>
			{/if}
			{#if bars.overlay}
				<!-- Légende des deux lois (L1d) : les bâtons, puis la courbe -->
				<ul class="stat-legende-series">
					<li>
						<svg width="12" height="12" aria-hidden="true">
							<rect x="0.5" y="0.5" width="11" height="11" style:fill={COLOR_VAR[bars.color]} />
						</svg>
						{bars.overlay.legend[0]}
					</li>
					<li>
						<svg width="18" height="8" aria-hidden="true">
							<line
								x1="0"
								y1="4"
								x2="18"
								y2="4"
								stroke-width="2"
								style:stroke={COLOR_VAR[bars.overlay.color]}
							/>
						</svg>
						{bars.overlay.legend[1]}
					</li>
				</ul>
			{/if}
			{#if bars.test}
				<!-- Test exact d'une proportion (L2d-bis) : les bâtons de la p-valeur exacte -->
				<ul class="stat-legende-series">
					<li>
						<svg width="12" height="12" aria-hidden="true">
							<rect x="0.5" y="0.5" width="11" height="11" style:fill={COLOR_VAR[bars.color]} />
						</svg>
						{bars.test.pText}
					</li>
				</ul>
				{#if bars.test.note}
					<div class="stat-mention">{bars.test.note}</div>
				{/if}
			{/if}
			{#if bars.indicatorTable}
				<!-- Indicateurs des deux séries (Q118) : le tableau de `.comparer` -->
				<StatChart scene={bars.indicatorTable} />
			{/if}
		{:else if classChart}
			{#if histogram?.seriesName}
				<!-- Deux séries (lot 5 PR c) : le nom au-dessus de chaque histogramme -->
				<div class="stat-nom-serie">{histogram.seriesName}</div>
			{/if}
			<div class="stat-mesure" bind:contentRect={classMeasured}>
				<svg
					role="img"
					aria-labelledby={titleId}
					aria-describedby={descId}
					viewBox="0 0 {classPadLeft + plotWidth + classPadRight} {PAD_TOP +
						plotHeight +
						classPadBottom}"
					style:max-width="{classPadLeft + plotWidth + classPadRight}px"
					style:min-width={classFit && classMeasured ? `${classFit.viewWidth}px` : undefined}
					style:height={classFit && classMeasured
						? `${PAD_TOP + plotHeight + classPadBottom}px`
						: undefined}
					class="stat-svg"
					class:stat-saisissable={seizable}
					onpointerdown={seizable ? pointerDown : undefined}
					onpointermove={seizable ? pointerMove : undefined}
					onpointerup={seizable ? pointerUp : undefined}
					onpointercancel={seizable ? pointerUp : undefined}
					{@attach holdPointsStill}
				>
					<title id={titleId}>{scene.accessibleTitle}</title>
					<desc id={descId}>{scene.description}</desc>

					{#if histogram?.hatched}
						<!-- Seconde série : hachures diagonales (Q117), lisibles sans la couleur -->
						<defs>
							<pattern
								id={hatchId}
								width="6"
								height="6"
								patternUnits="userSpaceOnUse"
								patternTransform="rotate(45)"
							>
								<line
									x1="0"
									y1="0"
									x2="0"
									y2="6"
									stroke-width="2.5"
									style:stroke={COLOR_VAR[histogram.hatchColor ?? 'orange']}
								/>
							</pattern>
						</defs>
					{/if}

					<!-- Graduations verticales, ou quadrillage d'un histogramme à carreaux -->
					<g class="stat-graduations" aria-hidden="true">
						{#if histogram?.mode !== 'carreaux'}
							{#each classChart.ticks as tick, i (i)}
								<line
									class="stat-grille"
									x1={cx(classChart.xMin)}
									y1={cy(tick.value)}
									x2={cx(classChart.xMax)}
									y2={cy(tick.value)}
								/>
								<line
									x1={classPadLeft - 4}
									y1={cy(tick.value)}
									x2={classPadLeft}
									y2={cy(tick.value)}
								/>
								<text
									x={classPadLeft - 6}
									y={cy(tick.value)}
									text-anchor="end"
									dominant-baseline="middle">{tick.label}</text
								>
							{/each}
						{/if}
					</g>

					{#if histogram}
						{#each histogram.rects as rect, i (i)}
							<rect
								class="stat-rectangle"
								x={cx(rect.lower)}
								y={cy(rect.height)}
								width={cx(rect.upper) - cx(rect.lower)}
								height={cy(0) - cy(rect.height)}
								class:stat-rectangle-hors={rect.highlighted === false}
								class:stat-rectangle-hachure={histogram.hatched === true}
								class:stat-rectangle-sous-courbe={histogram.densityCurve !== undefined}
								style:fill={histogram.hatched
									? `url(#${hatchId})`
									: rect.highlighted === false
										? 'var(--color-muted-foreground)'
										: COLOR_VAR[histogram.color]}
								style:stroke={histogram.hatched
									? COLOR_VAR[histogram.hatchColor ?? 'orange']
									: undefined}
							/>
							<!-- Au-dessus, pas dedans : un rectangle bas ou nul le cachait, et le
						     texte clair sur rouge ou bleu sombre manquait de contraste (audit a11y) -->
							{#if histogram.showValues}
								<text
									class="stat-valeur"
									x={(cx(rect.lower) + cx(rect.upper)) / 2}
									y={cy(rect.height) - 4}
									text-anchor="middle">{rect.valueLabel}</text
								>
							{/if}
						{/each}
						{#if histogram.densityCurve}
							<!-- Tirages d'une loi à densité (manche 14) : la courbe de la loi par-dessus -->
							<polyline
								class="stat-polygone stat-densite"
								points={histogram.densityCurve.points
									.map((p) => `${cx(p.x).toFixed(2)},${cy(p.y).toFixed(2)}`)
									.join(' ')}
								style:stroke={COLOR_VAR[histogram.densityCurve.color]}
							/>
						{/if}
					{/if}

					<!-- Quadrillage du mode carreaux : APRÈS les rectangles, pour compter dedans -->
					{#if histogram?.mode === 'carreaux'}
						<g class="stat-quadrillage" aria-hidden="true">
							{#each histogram.grid.xs as x, i (i)}
								<line x1={cx(x)} y1={cy(0)} x2={cx(x)} y2={cy(classYMax)} />
							{/each}
							{#each histogram.grid.ys as y, i (i)}
								<line x1={cx(classChart.xMin)} y1={cy(y)} x2={cx(classChart.xMax)} y2={cy(y)} />
							{/each}
						</g>
					{/if}
					{#if cumulative}
						<polyline
							class="stat-polygone"
							points={cumulative.points
								.map((p) => `${cx(p.x).toFixed(2)},${cy(p.y).toFixed(2)}`)
								.join(' ')}
							style:stroke={COLOR_VAR[cumulative.color]}
						/>
						{#each cumulative.points as p, i (i)}
							<circle
								class="stat-sommet"
								cx={cx(p.x)}
								cy={cy(p.y)}
								r="2.5"
								style:fill={COLOR_VAR[cumulative.color]}
							/>
						{/each}
						<!-- Étiquette au début du pointillé, du côté libre : au-dessus si le
					     polygone croît (il passe dessous à gauche), en dessous s'il décroît -->
						{#if cumulative.second}
							{@const second = cumulative.second}
							<!-- Second polygone (lot 5 PR c) : pointillés, autre teinte -->
							<polyline
								class="stat-polygone stat-polygone-second"
								points={second.points
									.map((p) => `${cx(p.x).toFixed(2)},${cy(p.y).toFixed(2)}`)
									.join(' ')}
								style:stroke={COLOR_VAR[second.color]}
							/>
							{#each second.points as p, i (i)}
								<circle
									class="stat-sommet"
									cx={cx(p.x)}
									cy={cy(p.y)}
									r="2.5"
									style:fill={COLOR_VAR[second.color]}
								/>
							{/each}
							<!-- Ses lectures, étiquetées de l'autre côté du trait -->
							{#each second.readings as reading, i (i)}
								<g class="stat-lecture">
									<polyline
										points="{cx(cumulative.xMin)},{cy(reading.percent)} {cx(reading.x)},{cy(
											reading.percent
										)} {cx(reading.x)},{cy(0)}"
										style:stroke={COLOR_VAR[second.color]}
									/>
									<text
										x={cx(reading.x) + 4}
										y={cy(reading.percent) + (cumulative.direction === 'croissantes' ? 12 : -4)}
										style:fill={COLOR_VAR[second.color]}>{reading.text}</text
									>
								</g>
							{/each}
						{/if}
						{#each cumulative.readings as reading, i (i)}
							<g class="stat-lecture">
								<polyline
									points="{cx(cumulative.xMin)},{cy(reading.percent)} {cx(reading.x)},{cy(
										reading.percent
									)} {cx(reading.x)},{cy(0)}"
								/>
								<text
									x={cx(cumulative.xMin) + 4}
									y={cy(reading.percent) + (cumulative.direction === 'croissantes' ? -4 : 12)}
									>{reading.text}</text
								>
							</g>
						{/each}
					{/if}

					{#if density}
						<!-- Loi à densité : l'aire de la probabilité hachurée, puis la courbe -->
						{#if density.area}
							<defs>
								<pattern
									id={hatchId}
									width="6"
									height="6"
									patternUnits="userSpaceOnUse"
									patternTransform="rotate(45)"
								>
									<line
										x1="0"
										y1="0"
										x2="0"
										y2="6"
										stroke-width="2"
										style:stroke={COLOR_VAR[density.color]}
									/>
								</pattern>
							</defs>
							<polygon
								class="stat-aire"
								points={density.area
									.map((p) => `${cx(p.x).toFixed(2)},${cy(p.y).toFixed(2)}`)
									.join(' ')}
								style:fill="url(#{hatchId})"
								style:stroke={COLOR_VAR[density.color]}
							/>
						{/if}
						{#if density.test}
							<!-- Le dessin d'un test (L2d) : la p-valeur coloriée, la région de rejet
						     hachurée légèrement par-dessus, sous la courbe -->
							{@const test = density.test}
							{#if test.pArea}
								<polygon
									class="stat-test-p"
									points={test.pArea
										.map((p) => `${cx(p.x).toFixed(2)},${cy(p.y).toFixed(2)}`)
										.join(' ')}
								/>
							{/if}
							{#if test.rejection}
								<!-- Toujours défini avec un seuil : la légende s'en sert, même sans zone dans le cadre -->
								<defs>
									<pattern
										id={rejectionId}
										width="6"
										height="6"
										patternUnits="userSpaceOnUse"
										patternTransform="rotate(-45)"
									>
										<line class="stat-test-hachure" x1="3" y1="0" x2="3" y2="6" />
									</pattern>
								</defs>
							{/if}
							{#if test.rejection?.area}
								<polygon
									points={test.rejection.area
										.map((p) => `${cx(p.x).toFixed(2)},${cy(p.y).toFixed(2)}`)
										.join(' ')}
									style:fill="url(#{rejectionId})"
									style:stroke="none"
								/>
							{/if}
						{/if}
						<polyline
							class="stat-polygone stat-densite"
							points={density.points
								.map((p) => `${cx(p.x).toFixed(2)},${cy(p.y).toFixed(2)}`)
								.join(' ')}
							style:stroke={COLOR_VAR[density.color]}
						/>
						{#if density.second}
							<!-- Une loi approchée par une autre (L1d) : la seconde courbe en pointillés -->
							<polyline
								class="stat-polygone stat-polygone-second"
								points={density.second.points
									.map((p) => `${cx(p.x).toFixed(2)},${cy(p.y).toFixed(2)}`)
									.join(' ')}
								style:stroke={COLOR_VAR[density.second.color]}
							/>
						{/if}
						{#if density.quantile}
							<!-- Quantile (L1c) : la probabilité dans l'aire, une flèche vers chaque valeur -->
							{@const q = density.quantile}
							{@const from = { x: cx(q.probability.x), y: cy(q.probability.y) }}
							<g class="stat-quantile">
								{#each q.marks as mark, i (i)}
									{@const to = { x: cx(mark.x), y: cy(0) }}
									{@const shaft = arrowLine(from.x, from.y, to.x, to.y, 9)}
									<line x1={shaft.x1} y1={shaft.y1} x2={shaft.x2} y2={shaft.y2} />
									<polygon points={arrowHead(from.x, from.y, to.x, to.y)} />
									<text
										x={to.x + (mark.side === 'right' ? 5 : -5)}
										y={to.y - 6}
										text-anchor={mark.side === 'right' ? 'start' : 'end'}>{mark.text}</text
									>
								{/each}
								<text x={from.x} y={from.y} text-anchor="middle" dominant-baseline="middle"
									>{q.probability.text}</text
								>
							</g>
						{/if}
						{#if density.test}
							<!-- Les bornes de rejet en pointillé, la valeur observée en trait plein ;
						     hors du cadre, une flèche au bord (phase 0 du lot 2 § 3) -->
							{@const test = density.test}
							{@const middle = cy(density.yMax * 0.55)}
							<g class="stat-test" aria-hidden="true">
								{#each test.rejection?.bounds ?? [] as bound, i (i)}
									{#if bound.beyond === null}
										<line
											class="stat-test-borne"
											x1={cx(bound.x)}
											y1={cy(0)}
											x2={cx(bound.x)}
											y2={PAD_TOP}
										/>
										<!-- Du côté intérieur de la borne : la valeur observée, rejetée, est au-delà -->
										<text
											x={cx(bound.x) + (bound.x >= 0 ? -4 : 4)}
											y={middle}
											text-anchor={bound.x >= 0 ? 'end' : 'start'}>{bound.text}</text
										>
									{:else}
										<text
											x={cx(bound.beyond === 'right' ? density.xMax : density.xMin)}
											y={middle}
											text-anchor={bound.beyond === 'right' ? 'end' : 'start'}
											>{bound.beyond === 'right' ? `${bound.text} →` : `← ${bound.text}`}</text
										>
									{/if}
								{/each}
								{#if test.observed.beyond === null}
									<line
										class="stat-test-observee"
										x1={cx(test.observed.x)}
										y1={cy(0)}
										x2={cx(test.observed.x)}
										y2={PAD_TOP}
									/>
									<text
										class="stat-test-valeur"
										x={cx(test.observed.x)}
										y={PAD_TOP - 8}
										text-anchor="middle">{test.observed.text}</text
									>
								{:else}
									<text
										class="stat-test-valeur"
										x={cx(test.observed.beyond === 'right' ? density.xMax : density.xMin)}
										y={PAD_TOP - 8}
										text-anchor={test.observed.beyond === 'right' ? 'end' : 'start'}
										>{test.observed.beyond === 'right'
											? `${test.observed.text} →`
											: `← ${test.observed.text}`}</text
									>
								{/if}
							</g>
						{/if}
						{#if handles}
							{@render handleGlyphs(PAD_TOP, cy(0))}
						{/if}
					{/if}

					{#if cdf}
						<!-- Fonction de répartition (L1f) : la courbe, ou l'escalier (point plein
					     à gauche de chaque palier, ouvert à droite) -->
						{#if cdf.points}
							<polyline
								class="stat-polygone stat-densite"
								points={cdf.points
									.map((p) => `${cx(p.x).toFixed(2)},${cy(p.y).toFixed(2)}`)
									.join(' ')}
								style:stroke={COLOR_VAR[cdf.color]}
							/>
						{/if}
						{#if cdf.steps}
							<g class="stat-paliers">
								{#each cdf.steps as step, i (i)}
									<line
										x1={cx(step.from)}
										y1={cy(step.y)}
										x2={cx(step.to)}
										y2={cy(step.y)}
										style:stroke={COLOR_VAR[cdf.color]}
									/>
									{#if step.from > cdf.xMin}
										<circle
											cx={cx(step.from)}
											cy={cy(step.y)}
											r="3"
											style:fill={COLOR_VAR[cdf.color]}
										/>
									{/if}
									{#if step.to < cdf.xMax}
										<circle
											class="stat-point-ouvert"
											cx={cx(step.to)}
											cy={cy(step.y)}
											r="3"
											style:stroke={COLOR_VAR[cdf.color]}
										/>
									{/if}
								{/each}
							</g>
						{/if}
						{#each cdf.readings ?? [] as reading, i (i)}
							<!-- Dans la moitié droite du cadre, l'écriture passe à gauche de a (sinon elle sort) -->
							{@const right = reading.x > (cdf.xMin + cdf.xMax) / 2}
							<!-- Quantile lu sur F (§ 6e) : de p sur l'axe vertical à la courbe, puis jusqu'à a -->
							<g class="stat-lecture stat-quantile">
								<polyline
									points="{cx(cdf.xMin)},{cy(reading.level)} {cx(reading.x)},{cy(
										reading.level
									)} {cx(reading.x)},{cy(0)}"
								/>
								<text x={cx(cdf.xMin) + 4} y={cy(reading.level) - 4}>{reading.levelText}</text>
								<text
									x={cx(reading.x) + (right ? -5 : 5)}
									y={cy(0) - 6}
									text-anchor={right ? 'end' : 'start'}>{reading.text}</text
								>
							</g>
						{/each}
					{/if}

					{#if mean}
						<!-- Moyenne des tirages selon n (Q81), et la droite y = E(X) s'il y en a une -->
						{#if mean.reference}
							<line
								class="stat-reference"
								x1={cx(mean.xMin)}
								y1={cy(mean.reference.value)}
								x2={cx(mean.xMax)}
								y2={cy(mean.reference.value)}
							/>
							<text
								class="stat-reference-texte"
								x={cx(mean.xMax)}
								y={cy(mean.reference.value) - 4}
								text-anchor="end">{mean.reference.label}</text
							>
						{/if}
						<polyline
							class="stat-polygone"
							points={mean.points
								.map((p) => `${cx(p.x).toFixed(2)},${cy(p.y).toFixed(2)}`)
								.join(' ')}
							style:stroke={COLOR_VAR[mean.color]}
						/>
					{/if}

					{#if scatter}
						<!-- Nuage (manche 15) : pointillés des prévisions vers les deux axes, comme
					     les lectures du polygone, puis la droite, les points (croix), G -->
						{#each scatter.predictions as p, i (i)}
							<g class="stat-lecture">
								<polyline
									points="{cx(scatter.xMin)},{cy(p.y)} {cx(p.x)},{cy(p.y)} {cx(p.x)},{cy(
										scatter.yMin
									)}"
								/>
							</g>
						{/each}
						{#each scatter.curve ?? [] as segment, i (i)}
							<!-- Changement de variable (PR b) : la relation retrouvée, morceau par morceau -->
							<polyline
								class="stat-polygone stat-courbe-nuage"
								points={segment.map((p) => `${cx(p.x).toFixed(2)},${cy(p.y).toFixed(2)}`).join(' ')}
								style:stroke={COLOR_VAR[scatter.color]}
							/>
						{/each}
						{#if scatter.squares}
							<!-- Carrés des écarts (L3f) : un par point, coupés au cadre -->
							<defs>
								<clipPath id={frameClipId}>
									<rect x={classPadLeft} y={PAD_TOP} width={plotWidth} height={plotHeight} />
								</clipPath>
							</defs>
							<g class="stat-carres" clip-path="url(#{frameClipId})" aria-hidden="true">
								{#each scatter.squares as square, i (i)}
									{@const r = squareRect(square)}
									<rect class="stat-carre" x={r.x} y={r.y} width={r.side} height={r.side} />
								{/each}
							</g>
						{/if}
						{#if scatter.line}
							<line
								class="stat-droite"
								x1={cx(scatter.line[0].x)}
								y1={cy(scatter.line[0].y)}
								x2={cx(scatter.line[1].x)}
								y2={cy(scatter.line[1].y)}
								style:stroke={COLOR_VAR[scatter.color]}
							/>
						{/if}
						{#each scatter.points as p, i (i)}
							<g class="stat-nuage-point" style:stroke={COLOR_VAR[scatter.color]}>
								<line x1={cx(p.x) - 3.5} y1={cy(p.y) - 3.5} x2={cx(p.x) + 3.5} y2={cy(p.y) + 3.5} />
								<line x1={cx(p.x) - 3.5} y1={cy(p.y) + 3.5} x2={cx(p.x) + 3.5} y2={cy(p.y) - 3.5} />
							</g>
						{/each}
						{#if points}
							<!-- Les prises des points (L3e) : invisibles, un halo au focus du clavier
						     ou sous le doigt ; le geste ne fait pas défiler la page -->
							<g class="stat-nuage-prises" aria-hidden="true">
								{#each scatter.points as p, i (i)}
									<circle
										class="stat-nuage-prise"
										class:stat-nuage-prise-active={isActive('point', i)}
										cx={cx(p.x)}
										cy={cy(p.y)}
										r="9"
									/>
								{/each}
							</g>
						{/if}
						{#if scatter.hand}
							<!-- Droite à la main (L3f) : en pointillés d'accent, deux poignées qu'on monte ou descend -->
							{#if scatter.hand.line}
								<line
									class="stat-droite-main"
									x1={cx(scatter.hand.line[0].x)}
									y1={cy(scatter.hand.line[0].y)}
									x2={cx(scatter.hand.line[1].x)}
									y2={cy(scatter.hand.line[1].y)}
								/>
							{/if}
							<g aria-hidden="true">
								{#each scatter.hand.handles as handle, i (i)}
									<g class="stat-poignee-main" class:stat-poignee-focus={isActive('hand', i)}>
										<circle class="stat-poignee-halo" cx={cx(handle.x)} cy={cy(handle.y)} r="10" />
										<circle cx={cx(handle.x)} cy={cy(handle.y)} r="5" />
									</g>
								{/each}
							</g>
						{/if}
						{#if scatter.mean}
							<g class="stat-point-moyen">
								<circle cx={cx(scatter.mean.x)} cy={cy(scatter.mean.y)} r="3.5" />
								<text x={cx(scatter.mean.x) - 5} y={cy(scatter.mean.y) - 6} text-anchor="end"
									>G</text
								>
							</g>
						{/if}
					{/if}

					<!-- Bornes des classes et axes -->
					<g class="stat-axes" aria-hidden="true">
						{#each classChart.xTicks as tick, i (i)}
							<line
								x1={cx(tick.value)}
								y1={cy(classYMin)}
								x2={cx(tick.value)}
								y2={cy(classYMin) + 4}
							/>
							<!-- « 10 000 » au bord droit d'une courbe selon n : aligné à droite, sinon coupé -->
							{#if classLabelled === null || classLabelled[i]}
								<text
									x={cx(tick.value)}
									y={cy(classYMin) + 16}
									text-anchor={mean && tick.value === mean.xMax ? 'end' : 'middle'}
									>{tick.label}</text
								>
							{/if}
						{/each}
						<line
							x1={classPadLeft}
							y1={cy(classYMin)}
							x2={classPadLeft + plotWidth}
							y2={cy(classYMin)}
						/>
						<line x1={classPadLeft} y1={cy(classYMin)} x2={classPadLeft} y2={PAD_TOP - 10} />
						<polygon
							points="{classPadLeft},{PAD_TOP - 14} {classPadLeft - 3.5},{PAD_TOP -
								7} {classPadLeft + 3.5},{PAD_TOP - 7}"
						/>
						{#if classChart.axisTitles.y}
							<text class="stat-titre-axe" x={classPadLeft + 6} y={PAD_TOP - 12}
								>{classChart.axisTitles.y}</text
							>
						{/if}
						{#if classChart.axisTitles.x}
							<text
								class="stat-titre-axe"
								x={classPadLeft + plotWidth / 2}
								y={PAD_TOP + plotHeight + classPadBottom - 4}
								text-anchor="middle">{classChart.axisTitles.x}</text
							>
						{/if}
					</g>
				</svg>
			</div>
			{#if histogram?.carreau}
				<p class="stat-legende-aire">
					<span class="stat-carreau" aria-hidden="true"></span>{histogram.carreau.legend}
				</p>
			{/if}
			{#if density?.legend && density.second}
				<!-- Légende des deux lois (L1d) : trait plein, puis pointillés -->
				<ul class="stat-legende-series">
					{#each density.legend as name, i (i)}
						<li>
							<svg width="18" height="8" aria-hidden="true">
								<line
									x1="0"
									y1="4"
									x2="18"
									y2="4"
									stroke-width="2"
									stroke-dasharray={i === 0 ? undefined : '4 3'}
									style:stroke={COLOR_VAR[i === 0 ? density.color : density.second.color]}
								/>
							</svg>
							{name}
						</li>
					{/each}
				</ul>
			{/if}
			{#if density?.test}
				<!-- Légende du test (L2d) : la p-valeur coloriée, la région de rejet hachurée -->
				<ul class="stat-legende-series">
					<li>
						<svg width="18" height="12" aria-hidden="true">
							<rect class="stat-test-p" x="0" y="0" width="18" height="12" />
						</svg>
						{density.test.pText}
					</li>
					{#if density.test.rejection}
						<li>
							<svg width="18" height="12" aria-hidden="true">
								<rect
									x="0.5"
									y="0.5"
									width="17"
									height="11"
									class="stat-test-cadre"
									style:fill="url(#{rejectionId})"
								/>
							</svg>
							{density.test.rejection.text}
						</li>
					{/if}
				</ul>
			{/if}
			{#if cumulative?.legend && cumulative.second}
				<!-- Légende des deux polygones : trait plein, puis pointillés -->
				<ul class="stat-legende-series">
					{#each cumulative.legend as name, i (i)}
						<li>
							<svg width="18" height="8" aria-hidden="true">
								<line
									x1="0"
									y1="4"
									x2="18"
									y2="4"
									stroke-width="2"
									stroke-dasharray={i === 0 ? undefined : '4 3'}
									style:stroke={COLOR_VAR[i === 0 ? cumulative.color : cumulative.second.color]}
								/>
							</svg>
							{name}
						</li>
					{/each}
				</ul>
			{/if}
			{#if histogram?.second}
				<!-- Le second histogramme : mêmes classes, même échelle (lot 5 PR c) -->
				<StatChart scene={histogram.second} />
			{/if}
			{#if histogram?.indicatorTable || cumulative?.indicatorTable}
				<StatChart scene={(histogram?.indicatorTable ?? cumulative?.indicatorTable)!} />
			{/if}
		{:else if pie}
			<div class="stat-circulaire">
				<svg
					role="img"
					aria-labelledby={titleId}
					aria-describedby={descId}
					viewBox="0 0 {plotWidth + 2 * piePad} {pieViewHeight}"
					style:max-width="{plotWidth + 2 * piePad}px"
					class="stat-svg stat-disque"
				>
					<title id={titleId}>{scene.accessibleTitle}</title>
					<desc id={descId}>{scene.description}</desc>
					{#each pie.sectors as sector, i (i)}
						<polygon
							class="stat-secteur"
							points={piePoints(sector.polygon)}
							style:fill={PIE_COLORS[sector.colorIndex]}
						/>
					{/each}
					<!-- Repères numérotés (Q23) : le lien secteur → légende ne dépend pas de la couleur -->
					{#each pie.sectors as sector, i (i)}
						<g class="stat-repere">
							{#if sector.leader}
								<polyline points={piePoints(sector.leader)} />
							{/if}
							<circle
								cx={pieX(sector.markerPosition)}
								cy={pieY(sector.markerPosition)}
								r={PIE_MARKER_PX}
							/>
							<text
								x={pieX(sector.markerPosition)}
								y={pieY(sector.markerPosition)}
								text-anchor="middle"
								dominant-baseline="central">{sector.marker}</text
							>
						</g>
					{/each}
				</svg>

				<ul class="stat-legende">
					{#each pie.legend as item, i (i)}
						<li>
							<span
								class="stat-pastille"
								aria-hidden="true"
								style:background-color={PIE_COLORS[item.colorIndex]}
							></span><span class="stat-numero">{item.marker}</span>
							{#if item.fraction}
								<!-- Outil 44 : la part en étage, lue « 1/5 » par les lecteurs d'écran -->
								<span
									>{item.label} —
									<span class="sr-only">{item.fraction.num}/{item.fraction.den}</span><span
										class="stat-fraction"
										aria-hidden="true"
										><span>{item.fraction.num}</span><span class="stat-fraction-den"
											>{item.fraction.den}</span
										></span
									></span
								>
							{:else}
								{item.text}
							{/if}
						</li>
					{/each}
				</ul>
			</div>
		{/if}

		<!-- Une liste : « · » n'est ni lu ni marqué d'une pause par les lecteurs d'écran -->
		{#if scene.indicators.length > 0}
			<ul class="stat-indicateurs">
				{#each scene.indicators as indicator, i (i)}
					{@const parts = scene.indicatorParts?.[i]}
					{#if parts}
						<!-- Lois à densité : de vrais exposants (e<sup>−1</sup>), lus « e puissance −1 » -->
						<li>
							<span aria-hidden="true"
								>{#each parts.segments as segment, j (j)}{#if segment.exponent}<sup
											>{segment.text}</sup
										>{:else}{segment.text}{/if}{/each}</span
							><span class="sr-only">{parts.spoken}</span>
						</li>
					{:else}
						<li>{indicator}</li>
					{/if}
				{/each}
			</ul>
		{/if}

		{#if errorsVisible && node && node.warnings.length > 0}
			<!-- Texte en couleur de premier plan : `text-warning` ne fait que 3:1 (audit a11y) -->
			<ul class="mt-1 border-l-2 border-warning pl-2 text-xs text-foreground">
				{#each node.warnings as w, i (i)}
					<li>{w.message}</li>
				{/each}
			</ul>
		{/if}
	</figure>
{:else if errorsVisible}
	<div
		class="stat-erreur rounded-md border border-destructive p-3 text-sm text-foreground {className}"
	>
		<!-- Texte en couleur de premier plan : `text-destructive` ne fait que 3,3:1 (audit a11y) -->
		<p class="font-medium">Bloc {node?.kind} : diagramme non dessiné</p>
		<ul class="mt-1 list-disc pl-5">
			{#each shownErrors as e, i (i)}
				<li>{e.message}</li>
			{/each}
		</ul>
	</div>
{:else}
	<div
		class="stat-indisponible rounded-md border border-dashed border-border p-3 text-center text-sm text-muted-foreground {className}"
	>
		{STAT_TEXT[locale()].unavailable}
	</div>
{/if}

<!-- Les poignées de l'aire (L1g) : un trait vertical, une pastille sur l'axe ; le
     clavier passe par les réglettes de `LawHandlesView` (le focus s'y voit ici) -->
{#snippet handleGlyphs(top: number, axis: number)}
	<g class="stat-poignees" aria-hidden="true">
		{#each handles?.marks ?? [] as mark (mark.role)}
			{@const x = handleScreenX(mark.x)}
			{#if x !== null}
				<g class="stat-poignee" class:stat-poignee-focus={handles?.focused === mark.role}>
					<line x1={x} y1={top} x2={x} y2={axis} />
					<circle class="stat-poignee-halo" cx={x} cy={axis} r="10" />
					<circle cx={x} cy={axis} r="6" />
				</g>
			{/if}
		{/each}
	</g>
{/snippet}

<style>
	/* Les poignées de l'aire (L1g) : la couleur d'accent, un halo au focus du clavier */
	.stat-poignee line {
		stroke: var(--color-primary);
		stroke-width: 1.5;
	}

	.stat-poignee circle {
		fill: var(--color-primary);
		stroke: var(--color-background);
		stroke-width: 2;
		cursor: ew-resize;
	}

	/* Les points qu'on déplace (L3e) : la prise, un halo d'accent quand elle est active */
	.stat-nuage-prise {
		fill: transparent;
		stroke: none;
		cursor: grab;
	}

	.stat-nuage-prise-active {
		stroke: var(--color-primary);
		stroke-width: 2;
		cursor: grabbing;
	}

	/* Carrés des écarts et droite à la main (L3f) : la couleur d'accent, légère */
	.stat-carre {
		fill: color-mix(in oklab, var(--color-primary) 14%, transparent);
		stroke: color-mix(in oklab, var(--color-primary) 55%, transparent);
		stroke-width: 1;
	}

	.stat-droite-main {
		stroke: var(--color-primary);
		stroke-width: 2;
		stroke-dasharray: 6 4;
	}

	.stat-poignee-main circle {
		fill: var(--color-primary);
		stroke: var(--color-background);
		stroke-width: 2;
		cursor: ns-resize;
	}

	.stat-poignee-main .stat-poignee-halo,
	.stat-poignee .stat-poignee-halo {
		fill: transparent;
		stroke: none;
	}

	.stat-poignee-main.stat-poignee-focus .stat-poignee-halo,
	.stat-poignee-focus .stat-poignee-halo {
		stroke: var(--color-primary);
		stroke-width: 2;
	}

	.stat-figure {
		overflow-x: auto;
		margin: 0.5rem 0;
	}

	.stat-titre {
		text-align: center;
		font-weight: 600;
		margin-bottom: 0.25rem;
	}

	.stat-svg {
		display: block;
		width: 100%;
		/* En dessous, le texte du SVG (11 px) deviendrait illisible : défiler plutôt */
		min-width: 300px;
		height: auto;
		margin: 0 auto;
		font-family: inherit;
	}

	.stat-svg text {
		fill: var(--color-foreground);
		font-size: 11px;
	}

	/* Mesure la place disponible : jamais élargie par le dessin */
	.stat-mesure {
		width: 100%;
	}

	/* Barres : dessin à l'échelle 1 (`fitBarScene`), 12 px à l'écran (écart E46) */
	.stat-svg.stat-barres text,
	.stat-svg.stat-barres .stat-graduations text,
	.stat-svg.stat-barres .stat-titre-axe {
		font-size: 12px;
	}

	.stat-graduations line {
		stroke: var(--color-foreground);
		stroke-width: 1;
	}

	.stat-graduations .stat-grille {
		/* `--color-border` : 1,3:1, quasi invisible (audit a11y) */
		stroke: color-mix(in oklab, var(--color-foreground) 30%, transparent);
		stroke-width: 0.75;
	}

	.stat-graduations text {
		font-size: 10px;
	}

	.stat-axes line {
		stroke: var(--color-foreground);
		stroke-width: 1.1;
	}

	.stat-axes polygon {
		fill: var(--color-foreground);
	}

	.stat-svg .stat-titre-axe {
		font-size: 11px;
		font-weight: 600;
	}

	.stat-secteur {
		stroke: var(--color-background);
		stroke-width: 1;
	}

	.stat-circulaire {
		display: flex;
		flex-wrap: wrap;
		align-items: center;
		justify-content: center;
		gap: 1rem;
	}

	.stat-disque {
		width: auto;
		/* Pas de texte à graduer, seulement des repères : il peut rétrécir (disque dans un choix, sur téléphone) */
		min-width: 0;
		flex: 0 1 auto;
		margin: 0;
	}

	.stat-legende {
		list-style: none;
		margin: 0;
		padding: 0;
		font-size: 0.875rem;
	}

	.stat-legende li {
		display: flex;
		align-items: center;
		gap: 0.4rem;
	}

	/* Fraction en étage de la légende (outil 44) */
	.stat-fraction {
		display: inline-flex;
		flex-direction: column;
		align-items: center;
		vertical-align: middle;
		line-height: 1.1;
		font-size: 0.8rem;
	}

	.stat-fraction-den {
		border-top: 1px solid currentColor;
		padding: 0 0.15em;
	}

	/* Bordure couleur du fond, comme les secteurs : sépare deux classes de même
	   couleur au moins à 3:1 dans les deux thèmes (audit a11y) */
	.stat-tableau-defilement {
		overflow-x: auto;
	}

	/* Les boîtes de `.comparer`, détachées du tableau */
	.stat-comparaison-boites {
		margin-top: 0.75rem;
	}

	.stat-tableau-defilement:focus-visible {
		outline: 2px solid var(--color-ring);
		outline-offset: 2px;
	}

	.stat-tableau {
		margin: 0 auto;
		border-collapse: collapse;
		font-size: 0.875rem;
	}

	.stat-tableau th,
	.stat-tableau td {
		border: 1px solid var(--color-foreground);
		padding: 0.3rem 0.6rem;
		text-align: center;
		font-variant-numeric: tabular-nums;
	}

	.stat-tableau .stat-coin {
		font-style: italic;
	}

	/* Assez de place pour écrire une réponse (`min-width` n'a pas d'effet défini
	   sur une case de tableau), et repérable même sans bordure visible */
	.stat-tableau .stat-case-vide {
		width: 3.5rem;
		background: var(--color-muted);
	}

	.stat-rectangle {
		stroke: var(--color-background);
		stroke-width: 1.5;
	}

	/* Mode carreaux : le quadrillage est la seule échelle, il passe DEVANT les
	   rectangles pour qu'on y compte les carreaux, et doit atteindre ~3:1 */
	.stat-quadrillage line {
		stroke: color-mix(in oklab, var(--color-foreground) 50%, transparent);
		stroke-width: 0.75;
	}

	/* Classes hors de μ ± 2σ/√n (Q82) : grises, sans transparence — à 0,45 elles
	   tombaient sous 3:1 de contraste (WCAG 1.4.11, revue) */
	.stat-rectangle-hors {
		opacity: 1;
	}

	/* Tirages d'une loi à densité : rectangles clairs, la courbe en couleur pleine se lit dessus */
	.stat-rectangle-sous-courbe {
		fill-opacity: 0.4;
	}

	.stat-reference {
		stroke: var(--color-foreground);
		stroke-width: 1;
		stroke-dasharray: 5 4;
	}

	.stat-svg .stat-reference-texte {
		font-size: 11px;
		fill: var(--color-foreground);
	}

	.stat-polygone {
		fill: none;
		stroke-width: 2;
		stroke-linejoin: round;
	}

	/* 1,5 px : sinon confondu avec la ligne de grille qu'il recouvre (audit a11y) */
	.stat-droite {
		stroke-width: 1.5;
	}

	.stat-nuage-point line {
		stroke-width: 1.5;
	}

	.stat-point-moyen circle {
		fill: var(--color-foreground);
	}

	.stat-svg .stat-point-moyen text {
		font-weight: 700;
		fill: var(--color-foreground);
		paint-order: stroke;
		stroke: var(--color-background);
		stroke-width: 3px;
	}

	.stat-lecture polyline {
		fill: none;
		stroke: var(--color-foreground);
		stroke-width: 1.5;
		stroke-dasharray: 4 3;
	}

	/* Quantile (L1c) : flèches et écritures en couleur du texte, halo du fond */
	.stat-quantile line {
		stroke: var(--color-foreground);
		stroke-width: 1.5;
	}

	.stat-quantile polygon {
		fill: var(--color-foreground);
	}

	.stat-svg .stat-quantile text {
		font-weight: 600;
		fill: var(--color-foreground);
		paint-order: stroke;
		stroke: var(--color-background);
		stroke-width: 3px;
	}

	/* Halo couleur du fond : l'étiquette reste lisible sur la grille ou le polygone */
	.stat-svg .stat-lecture text {
		paint-order: stroke;
		stroke: var(--color-background);
		stroke-width: 3px;
	}

	/* `.comparer` : un trait plus marqué ouvre chaque groupe d'indicateurs (Q112) */
	.stat-tableau .stat-groupe th,
	.stat-tableau .stat-groupe td {
		border-top-width: 3px;
	}

	/* Deux barres par bande : des valeurs plus petites, comme dans le PDF (revue) */
	.stat-svg.stat-barres .stat-valeur-serree {
		font-size: 8px;
	}

	/* Barres empilées : un liseré par morceau, la valeur lisible sur les hachures */
	.stat-couche {
		stroke-width: 1;
	}

	.stat-svg.stat-barres .stat-valeur-couche {
		paint-order: stroke;
		stroke: var(--color-background);
		stroke-width: 3px;
		stroke-linejoin: round;
	}

	.stat-nom-serie {
		text-align: center;
		font-weight: 600;
		font-size: 0.875rem;
		margin: 0.5rem 0 0;
	}

	.stat-polygone-second {
		stroke-dasharray: 6 4;
	}

	.stat-legende-series {
		display: flex;
		flex-wrap: wrap;
		justify-content: center;
		gap: 1rem;
		margin: 0.25rem 0 0;
		padding: 0;
		list-style: none;
		font-size: 0.875rem;
	}

	.stat-legende-series li {
		display: flex;
		align-items: center;
		gap: 0.35rem;
	}

	.stat-aire {
		stroke-width: 0.75;
	}

	/* Le dessin d'un test (L2d) : la p-valeur dans la couleur d'accent, la région de
	   rejet hachurée légèrement dans la couleur du texte (pas une seconde couleur) */
	.stat-test-p {
		fill: var(--color-primary);
		fill-opacity: 0.35;
		stroke: none;
	}

	.stat-test-hachure {
		stroke: var(--color-foreground);
		stroke-opacity: 0.45;
		stroke-width: 1;
	}

	.stat-test-cadre {
		stroke: var(--color-foreground);
		stroke-opacity: 0.45;
		stroke-width: 1;
	}

	.stat-test-borne {
		stroke: var(--color-foreground);
		stroke-width: 1.25;
		stroke-dasharray: 4 3;
	}

	.stat-test-observee {
		stroke: var(--color-primary);
		stroke-width: 2;
	}

	.stat-svg .stat-test text {
		font-size: 11px;
		fill: var(--color-foreground);
		paint-order: stroke;
		stroke: var(--color-background);
		stroke-width: 3px;
	}

	.stat-svg .stat-test .stat-test-valeur {
		font-weight: 700;
	}

	/* Curseur (L1f-b) : glisser à l'horizontale sur le dessin ; la page défile encore à la verticale */
	/* Un dessin qu'on glisse (curseur, poignées) : le geste ne sélectionne pas le texte des graduations */
	.stat-saisissable {
		touch-action: pan-y;
		cursor: crosshair;
		user-select: none;
		-webkit-user-select: none;
	}

	.stat-paliers line {
		stroke-width: 2;
	}

	.stat-point-ouvert {
		fill: var(--color-background);
		stroke-width: 1.5;
	}

	.stat-mention {
		margin: 0.25rem 0 0;
		font-size: 0.875rem;
		font-style: italic;
		text-align: center;
	}

	.stat-serie {
		margin-bottom: 0.5rem;
		overflow-wrap: anywhere;
		/* Deux séries : une ligne chacune */
		white-space: pre-line;
	}

	.stat-legende-aire,
	.stat-indicateurs {
		display: flex;
		flex-wrap: wrap;
		justify-content: center;
		align-items: center;
		gap: 0.4rem;
		margin: 0.25rem 0 0;
		padding: 0;
		list-style: none;
		font-size: 0.875rem;
		text-align: center;
	}

	/* Séparateur visuel seulement : texte de remplacement vide pour les lecteurs d'écran */
	.stat-indicateurs li + li::before {
		content: '·' / '';
		margin-right: 0.4rem;
	}

	.stat-carreau {
		display: inline-block;
		width: 0.75rem;
		height: 0.75rem;
		border: 1px solid var(--color-foreground);
	}

	.stat-repere circle {
		fill: var(--color-background);
		stroke: var(--color-foreground);
		stroke-width: 1;
	}

	.stat-repere polyline {
		fill: none;
		stroke: var(--color-foreground);
		stroke-width: 1;
	}

	.stat-svg .stat-repere text {
		font-size: 11px;
		font-weight: 700;
	}

	.stat-numero {
		font-weight: 700;
	}

	.stat-pastille {
		display: inline-block;
		width: 0.75rem;
		height: 0.75rem;
		border-radius: 2px;
		flex: none;
	}
</style>
