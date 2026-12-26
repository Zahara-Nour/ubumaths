<!--
	FigureBlockView — afficheur du bloc ```figure (chargé à la demande)
	===================================================================

	Interprète le script (`buildFigureScene`, interpréteur de geometry-core) et
	dessine un SVG STATIQUE à partir des primitives SVG de geometry-core
	(`figureToSvg`) : ni `GeometryCanvas` (mathlive + roughjs), ni store, ni
	interaction.

	Importé UNIQUEMENT par `FigureBlock` via `import()` : il ne doit jamais
	entrer dans le chunk des pages Markdown.

	- Repère isotrope : la largeur suit la taille, la hauteur la fenêtre.
	- Couleur par défaut = couleur du texte (`var(--color-foreground)`), posée en
	  `style:` : `var()` dans un ATTRIBUT de présentation n'est pas fiable partout.
	- `role="img"` + `aria-label` (description de l'auteur, sinon automatique) ;
	  `role="group"` quand la couche porte des boutons (`interactive`).
	- Repère (`axes:`, `grille:`) : grille puis axes SOUS les objets, marge pour
	  les flèches et graduations ; les objets restent découpés à la fenêtre.
	- Noms et textes à taille constante à l'écran (outil n° 37) : la figure réduite
	  (téléphone) les agrandit d'autant (`figureLabelScale`, `--figure-zoom`) ;
	  la couche `overlay` hérite de `--figure-zoom`. Les graduations aussi, avec
	  leurs écarts à l'axe et la marge des axes ; le repère est recalculé
	  (`withScreenScale`) pour espacer les nombres qui se toucheraient.
	- `overlay` : couche dessinée PAR-DESSUS les objets, dans la fenêtre (tracé
	  de l'élève d'un bloc ```figure-a-completer, `FigureACompleterView`).
	- Pièce déplacée (`deplacer(…)`, outil n° 70) : la pièce part de sa place
	  de départ, glisse puis tourne jusqu'à l'arrivée, une fois, quand la figure
	  entre à l'écran ; puis un bouton « Rejouer ». « Réduire les animations »
	  de l'appareil : l'image finale directement, sans bouton.

	@module components/markdown/nodes/FigureBlockView
-->
<script lang="ts">
	import type { FigureNode } from '#lib/ubumark/types/figure.ts';
	import {
		buildFigureScene,
		withLabelPositions,
		withScreenScale
	} from '#lib/ubumark/utils/figure-scene.ts';
	import {
		accentTspans,
		figureLabelScale,
		figureToSvg,
		GRID_DOT_RADIUS_PX,
		type FigureShape
	} from '#lib/ubumark/utils/figure-svg.ts';
	import { FIGURE_AXES_MARGIN_PX, FIGURE_PIXEL_WIDTH } from '#lib/ubumark/types/figure.ts';
	import { isPointElement, type LabelPosition } from '#lib/geometry-core/types/elements.ts';
	import FigureErrors from './FigureErrors.svelte';
	import { OVER_BUDGET_MESSAGE, readRenderBudget, withinBudget } from '../render-budget';
	import { readContentLocale } from '../content-locale';
	import type { FigureScene } from '#lib/ubumark/utils/figure-scene.ts';
	import type { Snippet } from 'svelte';
	import { moveTransform, type FigureMoveSvg } from '#lib/ubumark/utils/figure-moves.ts';
	import { Button } from '#lib/components/ui/button/index.ts';
	import { RotateCcw } from '@lucide/svelte';
	import { prefersReducedMotion } from 'svelte/motion';

	interface Props {
		node: FigureNode;
		errorsVisible: boolean;
		class?: string;
		/** Couche par-dessus les objets : la scène et la taille de la fenêtre, en px */
		overlay?: Snippet<[{ scene: FigureScene; width: number; height: number }]>;
		/**
		 * La couche porte des boutons (saisie) : `role="group"`, car les enfants
		 * d'un `role="img"` sont cachés aux lecteurs d'écran
		 */
		interactive?: boolean;
		/** Noms des points cachés : l'élève les pose (outil n° 86, `FigureCodesView`) */
		hidePointLabels?: boolean;
		/**
		 * Côté du nom de ces points (par nom affiché), sauf `etiquette=` de l'auteur : figure à
		 * coder, noms hors des coins (`FigureCodesView`, chantier `etiquettes-codes`)
		 */
		labelPositions?: ReadonlyMap<string, LabelPosition>;
	}

	let {
		node,
		errorsVisible,
		class: className = '',
		overlay,
		interactive = false,
		hidePointLabels = false,
		labelPositions
	}: Props = $props();

	/** Durée du déplacement d'une pièce (glissement puis rotation), en ms */
	const MOVE_DURATION_MS = 2400;

	const budget = readRenderBudget();
	/** Séparateur décimal des graduations */
	const locale = readContentLocale();

	/** Scène calculée sous le budget de temps du document ; épuisé → cadre neutre */
	let result = $derived(
		withinBudget(budget(), () => {
			const built = buildFigureScene(node, { locale: locale() });
			return built.scene && labelPositions
				? { ...built, scene: withLabelPositions(built.scene, labelPositions) }
				: built;
		}) ?? {
			scene: null,
			errors: [{ message: OVER_BUDGET_MESSAGE }],
			warnings: []
		}
	);
	/** Largeur affichée de la figure, en px (0 avant le montage, et au rendu serveur) */
	let renderedWidth = $state(0);
	/** Outil n° 37 : agrandissement des noms et graduations, la figure étant réduite à `renderedWidth` */
	let labelScale = $derived(
		figureLabelScale(
			FIGURE_PIXEL_WIDTH[node.header.size],
			renderedWidth,
			node.header.axes ? FIGURE_AXES_MARGIN_PX : 0
		)
	);
	/** Repère refait à cet agrandissement (nombres espacés), sans réinterpréter la figure */
	let scene = $derived(
		result.scene ? withScreenScale(result.scene, node.header, labelScale) : null
	);
	let svgDrawing = $derived(scene ? figureToSvg(scene, node.header.size, labelScale) : null);
	/** Outil n° 86 : sans les noms des points (les textes et les mesures restent) */
	let drawing = $derived.by(() => {
		if (!svgDrawing || !hidePointLabels || !scene) return svgDrawing;
		const pointIds = new Set(scene.elements.filter(isPointElement).map((e) => e.id));
		return {
			...svgDrawing,
			shapes: svgDrawing.shapes.filter((s) => !(s.kind === 'label' && pointIds.has(s.elementId)))
		};
	});

	/** Pièces déplacées, par id de polygone */
	let moves = $derived(
		new Map<string, FigureMoveSvg>((drawing?.moves ?? []).map((m) => [m.elementId, m]))
	);
	/**
	 * Un booléen, pas la `Map` : `drawing` se recalcule à chaque largeur (noms à taille constante),
	 * et l'attachment ne doit pas se relancer — ni rejouer — pour autant
	 */
	let hasMoves = $derived(moves.size > 0);
	/** « Réduire les animations » (suivi en direct) : l'image finale, sans lecture ni bouton */
	let reduceMotion = $derived(prefersReducedMotion.current);
	/** Avancement du déplacement, de 0 (place de départ) à 1 (arrivée) */
	let progress = $state(0);
	let shownProgress = $derived(reduceMotion ? 1 : progress);
	let playing = $state(false);
	let frameRequest = 0;

	function play() {
		cancelAnimationFrame(frameRequest);
		playing = true;
		progress = 0;
		const start = performance.now();
		const tick = (now: number) => {
			progress = Math.min(1, (now - start) / MOVE_DURATION_MS);
			if (progress < 1) frameRequest = requestAnimationFrame(tick);
			else playing = false;
		};
		frameRequest = requestAnimationFrame(tick);
	}

	/** Première lecture quand la figure entre à l'écran (corrigé qu'on fait défiler) */
	function playWhenVisible(element: HTMLElement) {
		if (!hasMoves || reduceMotion) return;
		const observer =
			typeof IntersectionObserver === 'undefined'
				? null
				: new IntersectionObserver(
						(entries) => {
							if (!entries.some((e) => e.isIntersecting)) return;
							observer?.disconnect();
							play();
						},
						{ threshold: 0.6 }
					);
		if (observer) observer.observe(element);
		else frameRequest = requestAnimationFrame(play);
		return () => {
			observer?.disconnect();
			cancelAnimationFrame(frameRequest);
			// Lecture interrompue (figure réécrite) : la pièce à l'arrivée, jamais figée en plein vol
			if (playing) {
				playing = false;
				progress = 1;
			}
		};
	}
</script>

{#snippet shapesList(shapes: FigureShape[])}
	{#each shapes as s, i (i)}
		{#if s.kind === 'line'}
			<line
				data-element={s.elementId}
				x1={s.x1}
				y1={s.y1}
				x2={s.x2}
				y2={s.y2}
				style:stroke={s.color}
				stroke-width={s.width}
				stroke-dasharray={s.dash || undefined}
			/>
		{:else if s.kind === 'circle'}
			<circle
				data-element={s.elementId}
				cx={s.cx}
				cy={s.cy}
				r={s.r}
				style:stroke={s.color}
				stroke-width={s.width}
				stroke-dasharray={s.dash || undefined}
				style:fill={s.fill ?? 'none'}
				fill-opacity={s.fill ? s.fillOpacity : undefined}
			/>
		{:else if s.kind === 'zone'}
			<path
				data-element={s.elementId}
				d={s.d}
				stroke="none"
				style:fill={s.fill}
				fill-opacity={s.fillOpacity}
			/>
		{:else if s.kind === 'path'}
			<path
				data-element={s.elementId}
				d={s.d}
				style:stroke={s.color}
				stroke-width={s.width}
				stroke-dasharray={s.dash || undefined}
				style:fill={s.fill ?? 'none'}
			/>
		{:else if s.kind === 'polygon'}
			{@const move = moves.get(s.elementId)}
			<polygon
				data-element={s.elementId}
				points={s.points}
				transform={move ? moveTransform(move, shownProgress) : undefined}
				style:stroke={s.color}
				stroke-width={s.width}
				stroke-dasharray={s.dash || undefined}
				stroke-linejoin="round"
				style:fill={s.fill ?? 'none'}
				fill-opacity={s.fill ? s.fillOpacity : undefined}
			/>
		{:else if s.kind === 'arrowhead'}
			<polygon data-element={s.elementId} points={s.points} style:fill={s.color} />
		{:else if s.kind === 'dot'}
			<!-- Forme du point (`forme=`) : mêmes proportions qu'au PDF (export-typst) -->
			{#if s.shape === 'cross'}
				{@const h = s.r * 1.25}
				<path
					data-element={s.elementId}
					class="figure-point-trait"
					d="M {s.cx - h} {s.cy - h} L {s.cx + h} {s.cy + h} M {s.cx + h} {s.cy - h} L {s.cx -
						h} {s.cy + h}"
					style:stroke={s.color}
				/>
			{:else if s.shape === 'circle'}
				<circle
					data-element={s.elementId}
					class="figure-point-trait"
					cx={s.cx}
					cy={s.cy}
					r={s.r}
					style:stroke={s.color}
					fill="none"
				/>
			{:else if s.shape === 'square'}
				{@const h = s.r * 0.875}
				<rect
					data-element={s.elementId}
					x={s.cx - h}
					y={s.cy - h}
					width={2 * h}
					height={2 * h}
					style:fill={s.color}
				/>
			{:else}
				<circle data-element={s.elementId} cx={s.cx} cy={s.cy} r={s.r} style:fill={s.color} />
			{/if}
		{:else if s.kind === 'label'}
			<text
				data-element={s.elementId}
				class="figure-etiquette"
				class:figure-nom={s.italic}
				x={s.x}
				y={s.y}
				style:fill={s.color}
				text-anchor={s.anchor}
				dominant-baseline={s.baseline === 'middle' ? 'middle' : undefined}
				>{#if s.runs}{#each accentTspans(s.runs, labelScale) as t, j (j)}<tspan
							class={t.className}
							dx={t.dx}
							dy={t.dy}>{t.text}</tspan
						>{/each}{:else}{s.text}{/if}</text
			>
		{/if}
	{/each}
{/snippet}

{#if scene && drawing}
	<figure
		class="figure-bloc {className}"
		bind:clientWidth={renderedWidth}
		{@attach playWhenVisible}
	>
		{#if drawing.frame}
			{@const m = drawing.margin ?? 0}
			{@const frame = drawing.frame}
			<!-- Repère : grille, puis axes et graduations, SOUS les objets ; marge pour les flèches -->
			<svg
				role={interactive ? 'group' : 'img'}
				aria-label={scene.ariaLabel}
				viewBox="0 0 {drawing.width + 2 * m} {drawing.height + 2 * m}"
				style:max-width="{drawing.width + 2 * FIGURE_AXES_MARGIN_PX}px"
				style:--figure-zoom={labelScale}
				class="figure-svg"
			>
				<g class="figure-repere" aria-hidden="true" transform="translate({m}, {m})">
					{#each frame.gridLines as l, i (i)}
						<line class="figure-grille" x1={l.x1} y1={l.y1} x2={l.x2} y2={l.y2} />
					{/each}
					{#each frame.gridDots as d, i (i)}
						<!-- Rayon × agrandissement : le point garde sa taille sur téléphone (outil 37) -->
						<circle
							class="figure-grille-point"
							cx={d.cx}
							cy={d.cy}
							r={GRID_DOT_RADIUS_PX * labelScale}
						/>
					{/each}
					{#each frame.axisLines as l, i (i)}
						<line class="figure-axe" x1={l.x1} y1={l.y1} x2={l.x2} y2={l.y2} />
					{/each}
					{#each frame.arrowheads as points, i (i)}
						<polygon class="figure-fleche" {points} />
					{/each}
					{#each frame.tickLines as l, i (i)}
						<line class="figure-graduation" x1={l.x1} y1={l.y1} x2={l.x2} y2={l.y2} />
					{/each}
					{#each frame.tickLabels as t, i (i)}
						<text class="figure-graduation-texte" x={t.x} y={t.y} text-anchor={t.anchor}
							>{t.text}</text
						>
					{/each}
				</g>
				<!-- Objets découpés à la fenêtre, comme sans repère -->
				<svg
					x={m}
					y={m}
					width={drawing.width}
					height={drawing.height}
					viewBox="0 0 {drawing.width} {drawing.height}"
					overflow="hidden"
				>
					{@render shapesList(drawing.shapes)}
					{@render overlay?.({
						scene,
						width: drawing.width,
						height: drawing.height
					})}
				</svg>
			</svg>
		{:else}
			<svg
				role={interactive ? 'group' : 'img'}
				aria-label={scene.ariaLabel}
				viewBox="0 0 {drawing.width} {drawing.height}"
				style:max-width="{drawing.width}px"
				style:--figure-zoom={labelScale}
				class="figure-svg"
			>
				{@render shapesList(drawing.shapes)}
				{@render overlay?.({ scene, width: drawing.width, height: drawing.height })}
			</svg>
		{/if}

		<!-- « Jouer » tant que la lecture n'a pas eu lieu : une figure trop haute pour être vue
		     aux trois cinquièmes ne se lance pas seule -->
		{#if hasMoves && !reduceMotion && !playing}
			<div class="mt-1 flex justify-center">
				<Button variant="outline" size="sm" onclick={play}>
					<RotateCcw class="size-4" aria-hidden="true" />
					{progress === 1 ? 'Rejouer' : 'Jouer'}
				</Button>
			</div>
		{/if}

		{#if errorsVisible && result.warnings.length > 0}
			<ul class="mt-1 text-xs text-warning">
				{#each result.warnings as w, i (i)}
					<li>{w.message}</li>
				{/each}
			</ul>
		{/if}
	</figure>
{:else}
	<FigureErrors errors={result.errors} {errorsVisible} class={className} />
{/if}

<style>
	.figure-bloc {
		margin: 0.5rem 0;
	}

	.figure-svg {
		display: block;
		width: 100%;
		height: auto;
		margin: 0 auto;
		overflow: hidden;
		font-family: inherit;
	}

	/* Repère : mêmes traits que ```courbe (Courbe.svelte) */
	.figure-grille-point {
		fill: var(--color-muted-foreground);
	}

	.figure-grille {
		stroke: var(--color-border);
		stroke-width: 0.75;
	}

	.figure-axe {
		stroke: var(--color-foreground);
		stroke-width: 1.1;
	}

	.figure-fleche {
		fill: var(--color-foreground);
	}

	.figure-graduation {
		stroke: var(--color-foreground);
		stroke-width: 1;
	}

	/* 10px × zoom : `screenMetrics` (figure-scene.ts) espace les nombres à cette taille */
	.figure-graduation-texte {
		fill: var(--color-foreground);
		font-size: calc(10px * var(--figure-zoom, 1));
	}

	/* Croix et cercle vide : trait de 1,5 comme au PDF (1,5 pt) */
	.figure-point-trait {
		stroke-width: 1.5;
		fill: none;
	}

	/* 13px × zoom = `labelFontPx` (figure-svg.ts) : le placement des noms en dépend */
	.figure-etiquette {
		font-size: calc(13px * var(--figure-zoom, 1));
		stroke: var(--color-background);
		stroke-width: calc(3px * var(--figure-zoom, 1));
		paint-order: stroke;
	}

	.figure-nom {
		font-style: italic;
	}

	/* `n⃗` : lettre en italique (comme en maths), flèche plus petite au-dessus */
	.figure-accent-base {
		font-style: italic;
	}

	.figure-accent {
		font-size: calc(10px * var(--figure-zoom, 1));
	}
</style>
