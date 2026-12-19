<script lang="ts">
	/**
	 * GraphSVG Component
	 *
	 * Main SVG container that composes all graphing elements:
	 * - GridLines for background grid
	 * - AxisLines for coordinate axes
	 * - FunctionCurve for each plotted function
	 *
	 * Handles responsive sizing via ResizeObserver and coordinates
	 * all child components with the current viewport state.
	 *
	 * @component
	 */

	import type { Snippet } from 'svelte';
	import { useGrapheurStore } from '#lib/stores/grapheur-context.ts';

	// L'instance de l'atelier qui nous contient (aucun repli : grapheur-context.ts).
	const grapheurStore = useGrapheurStore();
	import { createTransformer, type CoordinateTransformer } from '#lib/grapheur/viewport.ts';
	import { pinchViewport } from '#lib/grapheur/gestes-fenetre.ts';
	import type { Viewport } from '#lib/grapheur/types.ts';
	import GridLines from './GridLines.svelte';
	import AxisLines from './AxisLines.svelte';
	import FunctionCurve from './FunctionCurve.svelte';
	import {
		derivativeCurve,
		integralUnder,
		osculatingCircleAt,
		tangentAt
	} from '#lib/grapheur/analysis.ts';
	import IntegralArea from './IntegralArea.svelte';
	import SequencePlot from './SequencePlot.svelte';
	import ScatterPlot from './ScatterPlot.svelte';
	import CurveHover from './CurveHover.svelte';
	import type { PinnedLabelTarget } from '#lib/grapheur/pinned-labels.ts';
	import IntersectionPoints from './IntersectionPoints.svelte';
	import AsymptoteLines from './AsymptoteLines.svelte';
	import SpecialPoints from './SpecialPoints.svelte';
	import { curveColorValue } from '#lib/grapheur/colors.ts';
	import { SvelteMap } from 'svelte/reactivity';
	import { isExplicitFunction } from '#lib/grapheur/types.ts';
	import { readingAt, snapReading } from '#lib/grapheur/image-reading.ts';
	import ImageReadings from './ImageReadings.svelte';
	import ReadingSliders from './ReadingSliders.svelte';

	// Props
	let {
		class: className = '',
		onSvgReady,
		analysisMarks = true,
		readingOnTouch = false,
		overlay,
		xName = 'x'
	}: {
		class?: string;
		onSvgReady?: (svg: SVGSVGElement, width: number, height: number) => void;
		/**
		 * `false` : ni asymptotes, ni points remarquables, ni intersections marqués
		 * d'office (la calculatrice, K8 : les points ne viennent que des outils).
		 */
		analysisMarks?: boolean;
		/**
		 * `true` : le point glissant n'est pas posé d'office ; toucher la courbe le
		 * pose là, toucher ailleurs le retire (la calculatrice, K8-N2 ; David,
		 * 2026-12-06). L'Atelier le pose d'office au milieu de la fenêtre.
		 */
		readingOnTouch?: boolean;
		/** Ce que l'appelant dessine par-dessus les courbes (la calculatrice : ses points). */
		overlay?: Snippet<[transformer: CoordinateTransformer, width: number, height: number]>;
		/** Le nom de l'axe horizontal (la calculatrice : n pour le nuage d'une suite) */
		xName?: string;
	} = $props();

	// ==========================================================================
	// State
	// ==========================================================================

	/** Reference to the container div for ResizeObserver */
	let containerRef: HTMLDivElement | undefined = $state();

	/** Current SVG width in pixels */
	let width = $state(800);

	/** Current SVG height in pixels */
	let height = $state(600);

	/** Reference to the SVG element for export */
	let svgRef: SVGSVGElement | undefined = $state();

	// ==========================================================================
	// Responsive Sizing
	// ==========================================================================

	/**
	 * Set up ResizeObserver to track container dimensions.
	 * Updates width/height state when container size changes.
	 */
	$effect(() => {
		if (!containerRef) return;

		const observer = new ResizeObserver((entries) => {
			const entry = entries[0];
			if (entry) {
				const rect = entry.contentRect;
				// Only update if dimensions actually changed (avoids unnecessary rerenders)
				if (rect.width !== width || rect.height !== height) {
					width = rect.width;
					height = rect.height;
				}
			}
		});

		observer.observe(containerRef);

		return () => {
			observer.disconnect();
		};
	});

	/**
	 * Notify parent when SVG element is available for export.
	 * Triggers when svgRef, width, or height change.
	 */
	$effect(() => {
		if (svgRef && onSvgReady && width > 0 && height > 0) {
			onSvgReady(svgRef, width, height);
		}
	});

	// ==========================================================================
	// Coordinate Transformer
	// ==========================================================================

	/**
	 * Create a coordinate transformer based on current viewport and SVG dimensions.
	 * This is memoized to avoid recreating the transformer on every render.
	 */
	const transformer = $derived(createTransformer(grapheurStore.viewport, width, height));

	// ==========================================================================
	// Lecture graphique de l'image (atelier, lot 3 bis de la refonte)
	// ==========================================================================

	/** Où l'élève a posé le point glissant de chaque courbe lue. */
	const movedSliders = new SvelteMap<string, number>();

	/**
	 * Le point glissant de chaque courbe dont la lecture est allumée : là où
	 * l'élève l'a posé, sinon au milieu de la fenêtre, aimanté.
	 */
	const sliders: ReadonlyMap<string, number> = $derived.by(() => {
		const { xMin, xMax } = grapheurStore.viewport;
		return new Map(
			grapheurStore.visibleFunctions
				.filter(isExplicitFunction)
				.filter((func) => func.reading !== undefined)
				.flatMap((func): [string, number][] => {
					const moved = movedSliders.get(func.id);
					if (moved !== undefined) return [[func.id, moved]];
					return readingOnTouch ? [] : [[func.id, snapReading((xMin + xMax) / 2)]];
				})
		);
	});

	/** Distance en pixels sous laquelle un toucher est « sur la courbe ». */
	const TOUCH_DISTANCE = 24;

	/**
	 * Un toucher (`readingOnTouch`) au point (`svgX`, `svgY`) : sur une courbe lue,
	 * son point glissant vient là ; ailleurs, les points glissants s'en vont.
	 */
	function touchReading(svgX: number, svgY: number): void {
		// La distance se mesure à l'abscisse touchée ; le point posé est aimanté ensuite
		const x = transformer.svgToMath(svgX, svgY).x;
		const touched = grapheurStore.visibleFunctions
			.filter(isExplicitFunction)
			.filter((func) => func.reading !== undefined)
			.find((func) => {
				const point = readingAt(func, x, grapheurStore.parameterBindings);
				if (point === null) return false;
				const onScreen = transformer.mathToSvg(point.at, point.y);
				return Math.hypot(onScreen.x - svgX, onScreen.y - svgY) <= TOUCH_DISTANCE;
			});
		movedSliders.clear();
		if (touched === undefined) return;
		// Aimanté au demi, sauf si le demi sort de la restriction (revue)
		const snapped = snapReading(x);
		const fits = readingAt(touched, snapped, grapheurStore.parameterBindings) !== null;
		movedSliders.set(touched.id, fits ? snapped : x);
	}

	// Au toucher, une courbe cachée ou supprimée perd son point : réaffichée, elle
	// ne le retrouve pas sans un nouveau toucher (revue)
	$effect(() => {
		if (!readingOnTouch) return;
		const shown = new Set(grapheurStore.visibleFunctions.map((func) => func.id));
		for (const id of [...movedSliders.keys()]) {
			if (!shown.has(id)) movedSliders.delete(id);
		}
	});

	// ==========================================================================
	// Interaction State
	// ==========================================================================

	/** Drag mode types */
	type DragMode = 'pan' | 'scale-x' | 'scale-y';

	/** Threshold in pixels for detecting axis proximity */
	const AXIS_THRESHOLD = 20;

	/** Whether user is currently dragging */
	let isDragging = $state(false);

	/** Current drag mode */
	let dragMode = $state<DragMode>('pan');

	/** Starting position of drag gesture (in screen coordinates) */
	let dragStart = $state<{ x: number; y: number } | null>(null);

	/** Viewport state at the start of drag gesture */
	let viewportStart = $state<Viewport | null>(null);

	/** Math coordinate where axis scaling is centered */
	let scaleCenter = $state<{ x: number; y: number } | null>(null);

	/** Hover mode for cursor display (when not dragging) */
	let hoverMode = $state<DragMode>('pan');

	/**
	 * Get cursor style based on current mode
	 */
	const cursorStyle = $derived.by(() => {
		if (isDragging) {
			switch (dragMode) {
				case 'scale-x':
					return 'ew-resize';
				case 'scale-y':
					return 'ns-resize';
				default:
					return 'grabbing';
			}
		}
		// Show appropriate cursor on hover
		switch (hoverMode) {
			case 'scale-x':
				return 'ew-resize';
			case 'scale-y':
				return 'ns-resize';
			default:
				return 'crosshair';
		}
	});

	// ==========================================================================
	// Axis Position Helpers
	// ==========================================================================

	/**
	 * Get the SVG Y position of the X-axis
	 */
	function getXAxisSvgY(): number {
		const vp = grapheurStore.viewport;
		if (vp.yMin > 0) return height;
		if (vp.yMax < 0) return 0;
		return transformer.mathToSvg(0, 0).y;
	}

	/**
	 * Get the SVG X position of the Y-axis
	 */
	function getYAxisSvgX(): number {
		const vp = grapheurStore.viewport;
		if (vp.xMin > 0) return 0;
		if (vp.xMax < 0) return width;
		return transformer.mathToSvg(0, 0).x;
	}

	/**
	 * Determine drag mode based on click position
	 */
	function detectDragMode(svgX: number, svgY: number): DragMode {
		const xAxisY = getXAxisSvgY();
		const yAxisX = getYAxisSvgX();

		const nearXAxis = Math.abs(svgY - xAxisY) < AXIS_THRESHOLD;
		const nearYAxis = Math.abs(svgX - yAxisX) < AXIS_THRESHOLD;

		// If near both axes (near origin), prefer pan
		if (nearXAxis && nearYAxis) return 'pan';

		// Near X-axis: scale X
		if (nearXAxis) return 'scale-x';

		// Near Y-axis: scale Y
		if (nearYAxis) return 'scale-y';

		// Otherwise: pan
		return 'pan';
	}

	// ==========================================================================
	// Interaction Handlers
	// ==========================================================================

	/**
	 * Point under the cursor, reported by CurveHover — a term of a sequence, a
	 * root, an extremum, an intersection.
	 *
	 * A click has to know what it lands on, and the detection lives there.
	 */
	let hoveredTarget = $state<PinnedLabelTarget | null>(null);

	/**
	 * Where the pointer went down, and what was under it.
	 *
	 * The graph pans under the same button: without the origin, releasing after
	 * a drag would pin a label nobody asked for. The target has to be captured
	 * here too — pressing marks the graph as interacting, which drops the
	 * analyses, so by the time the pointer is released nothing is under the
	 * cursor any more.
	 */
	let press: { x: number; y: number; target: PinnedLabelTarget | null } | null = null;

	/** Pixels of travel still counted as a click rather than a drag. */
	const CLICK_TOLERANCE = 4;

	/** Les doigts (ou le pointeur) posés sur le graphe, en coordonnées de la page. */
	// eslint-disable-next-line svelte/prefer-svelte-reactivity -- lu par les gestes seulement, rien ne s'affiche d'après lui
	const activePointers = new Map<number, { x: number; y: number; type: string }>();

	/**
	 * Le geste à deux doigts en cours : la fenêtre et la place des deux doigts
	 * quand le second s'est posé. Tout le geste se calcule depuis ce départ.
	 */
	let pinch: {
		ids: [number, number];
		viewport: Viewport;
		from: [{ x: number; y: number }, { x: number; y: number }];
	} | null = null;

	/** Un pointeur déjà levé ne se capture plus : le navigateur lève une erreur. */
	function capturePointer(target: EventTarget | null, pointerId: number): void {
		try {
			(target as Element).setPointerCapture(pointerId);
		} catch {
			// Le geste continue sans capture.
		}
	}

	function releasePointer(target: EventTarget | null, pointerId: number): void {
		try {
			(target as Element).releasePointerCapture(pointerId);
		} catch {
			// Déjà relâché.
		}
	}

	/** Un point de la page, ramené aux pixels du graphe. */
	function toSvg(point: { x: number; y: number }, rect: DOMRect): { x: number; y: number } {
		return { x: point.x - rect.left, y: point.y - rect.top };
	}

	/** Commence un déplacement depuis ce point, sur la fenêtre actuelle. */
	function startPan(clientX: number, clientY: number): void {
		dragMode = 'pan';
		isDragging = true;
		dragStart = { x: clientX, y: clientY };
		viewportStart = { ...grapheurStore.viewport };
		scaleCenter = null;
	}

	/**
	 * Un démontage pendant la molette clôt le geste : le magasin survit au
	 * graphe (changement de vue de l'atelier), et un `isInteracting` resté vrai
	 * laisserait les analyses endormies jusqu'à la fin du délai.
	 */
	$effect(() => () => grapheurStore.endBriefGesture());

	/**
	 * Handle pointer down - initiate dragging (pan or axis scale)
	 */
	function handlePointerDown(e: PointerEvent): void {
		if (e.button !== 0) return; // Left click only

		// Le premier doigt d'un nouveau geste : un doigt dont la levée s'est
		// perdue ne doit pas faire croire à un zoom à deux doigts. `isPrimary`
		// vaut par type de pointeur : la souris n'efface pas les doigts posés.
		if (e.isPrimary) {
			for (const [id, pointer] of activePointers) {
				if (pointer.type === e.pointerType) activePointers.delete(id);
			}
		}
		activePointers.set(e.pointerId, { x: e.clientX, y: e.clientY, type: e.pointerType });
		capturePointer(e.target, e.pointerId);

		// Second doigt : le glisser d'un doigt devient un zoom à deux doigts.
		if (activePointers.size === 2) {
			const [first, second] = [...activePointers.entries()];
			pinch = {
				ids: [first[0], second[0]],
				viewport: { ...grapheurStore.viewport },
				from: [first[1], second[1]]
			};
			press = null;
			isDragging = false;
			dragStart = null;
			viewportStart = null;
			grapheurStore.setInteracting(true);
			return;
		}
		// Un troisième doigt ne change rien au geste en cours.
		if (activePointers.size > 2) return;

		press = { x: e.clientX, y: e.clientY, target: hoveredTarget };

		const rect = (e.currentTarget as Element).getBoundingClientRect();
		const svgX = e.clientX - rect.left;
		const svgY = e.clientY - rect.top;

		// Determine drag mode based on position
		dragMode = detectDragMode(svgX, svgY);

		isDragging = true;
		dragStart = { x: e.clientX, y: e.clientY };
		viewportStart = { ...grapheurStore.viewport };
		scaleCenter = transformer.svgToMath(svgX, svgY);

		grapheurStore.setInteracting(true);
	}

	/**
	 * Handle pointer move - update cursor position and handle drag
	 */
	function handlePointerMove(e: PointerEvent): void {
		const rect = (e.currentTarget as Element).getBoundingClientRect();
		const svgX = e.clientX - rect.left;
		const svgY = e.clientY - rect.top;

		// Update cursor position in math coordinates
		const mathPoint = transformer.svgToMath(svgX, svgY);
		grapheurStore.setCursor(mathPoint);

		if (activePointers.has(e.pointerId)) {
			activePointers.set(e.pointerId, { x: e.clientX, y: e.clientY, type: e.pointerType });
		}
		if (pinch) {
			const a = activePointers.get(pinch.ids[0]);
			const b = activePointers.get(pinch.ids[1]);
			if (a && b) {
				grapheurStore.setViewport(
					pinchViewport(
						pinch.viewport,
						{ width, height },
						[toSvg(pinch.from[0], rect), toSvg(pinch.from[1], rect)],
						[toSvg(a, rect), toSvg(b, rect)]
					)
				);
			}
			return;
		}

		// Update hover mode for cursor display (only when not dragging)
		if (!isDragging) {
			hoverMode = detectDragMode(svgX, svgY);
		}

		// Handle dragging
		if (isDragging && dragStart && viewportStart) {
			const dx = e.clientX - dragStart.x;
			const dy = e.clientY - dragStart.y;

			if (dragMode === 'pan') {
				// Normal panning: move viewport
				const mathDx = -dx / transformer.scaleX;
				const mathDy = dy / transformer.scaleY; // Y inverted

				grapheurStore.setViewport({
					xMin: viewportStart.xMin + mathDx,
					xMax: viewportStart.xMax + mathDx,
					yMin: viewportStart.yMin + mathDy,
					yMax: viewportStart.yMax + mathDy
				});
			} else if (dragMode === 'scale-x') {
				// Scale X axis only: drag right = zoom in, drag left = zoom out
				// Scale factor based on horizontal movement
				const scaleFactor = Math.pow(1.005, -dx);
				const xCenter = scaleCenter?.x ?? (viewportStart.xMin + viewportStart.xMax) / 2;

				const newXMin = xCenter + (viewportStart.xMin - xCenter) * scaleFactor;
				const newXMax = xCenter + (viewportStart.xMax - xCenter) * scaleFactor;

				grapheurStore.setViewport({
					xMin: newXMin,
					xMax: newXMax,
					yMin: viewportStart.yMin,
					yMax: viewportStart.yMax
				});
			} else if (dragMode === 'scale-y') {
				// Scale Y axis only: drag up = zoom in, drag down = zoom out
				const scaleFactor = Math.pow(1.005, dy);
				const yCenter = scaleCenter?.y ?? (viewportStart.yMin + viewportStart.yMax) / 2;

				const newYMin = yCenter + (viewportStart.yMin - yCenter) * scaleFactor;
				const newYMax = yCenter + (viewportStart.yMax - yCenter) * scaleFactor;

				grapheurStore.setViewport({
					xMin: viewportStart.xMin,
					xMax: viewportStart.xMax,
					yMin: newYMin,
					yMax: newYMax
				});
			}
		}
	}

	/**
	 * Handle pointer up - end dragging
	 */
	function handlePointerUp(e: PointerEvent): void {
		activePointers.delete(e.pointerId);
		releasePointer(e.target, e.pointerId);

		// Un doigt du zoom se lève : celui qui reste déplace la vue depuis là où
		// le zoom l'a laissée, sans saut. Un autre doigt qui se lève n'y change rien.
		if (pinch) {
			if (!pinch.ids.includes(e.pointerId)) return;
			const other = pinch.ids.find((id) => id !== e.pointerId);
			pinch = null;
			const remaining = other === undefined ? undefined : activePointers.get(other);
			if (remaining) {
				startPan(remaining.x, remaining.y);
				return;
			}
			endGesture();
			return;
		}
		if (activePointers.size > 0) return;

		// A press that did not travel is a click: pin what it landed on, or cycle
		// the label already there. The target comes from the press, not from now:
		// pressing marks the graph as interacting, which puts the analyses to
		// sleep and leaves nothing under the cursor.
		if (press) {
			const travel = Math.hypot(e.clientX - press.x, e.clientY - press.y);
			if (travel <= CLICK_TOLERANCE && press.target) {
				grapheurStore.togglePinnedLabel(press.target);
			} else if (travel <= CLICK_TOLERANCE && readingOnTouch) {
				const rect = (e.currentTarget as Element).getBoundingClientRect();
				touchReading(press.x - rect.left, press.y - rect.top);
			}
		}
		endGesture();
	}

	/**
	 * Un geste interrompu par le navigateur (appel entrant, défilement de la
	 * page) : rien n'est épinglé, le geste s'arrête là où il en est.
	 */
	function handlePointerCancel(e: PointerEvent): void {
		activePointers.delete(e.pointerId);
		releasePointer(e.target, e.pointerId);
		if (pinch && !pinch.ids.includes(e.pointerId)) return;
		if (activePointers.size > 0 && !pinch) return;
		activePointers.clear();
		pinch = null;
		endGesture();
	}

	/** Fin de tout geste : le graphe redevient au repos, les analyses reprennent. */
	function endGesture(): void {
		press = null;
		isDragging = false;
		dragStart = null;
		viewportStart = null;
		scaleCenter = null;
		dragMode = 'pan';
		grapheurStore.setInteracting(false);
	}

	/**
	 * Handle pointer leave - clear cursor position
	 */
	function handlePointerLeave(): void {
		grapheurStore.setCursor(null);
	}

	/**
	 * Handle wheel - zoom in/out centered on cursor
	 */
	function handleWheel(e: WheelEvent): void {
		e.preventDefault();

		const rect = (e.currentTarget as Element).getBoundingClientRect();
		const svgX = e.clientX - rect.left;
		const svgY = e.clientY - rect.top;
		const mathPoint = transformer.svgToMath(svgX, svgY);

		// Zoom factor: scroll up = zoom in, scroll down = zoom out
		const factor = e.deltaY < 0 ? 0.9 : 1.1;
		// Geste bref : les analyses ne tournent qu'une fois, après le dernier cran.
		grapheurStore.briefGesture();
		grapheurStore.zoom(factor, mathPoint.x, mathPoint.y);
	}

	// ==========================================================================
	// Accessibility
	// ==========================================================================

	/**
	 * Generate accessible description of the graph.
	 */
	const graphDescription = $derived.by(() => {
		const funcs = grapheurStore.visibleFunctions;
		const { xMin, xMax, yMin, yMax } = grapheurStore.viewport;

		if (funcs.length === 0) {
			return `Graphique mathématique vide. Fenêtre de x = ${xMin} à ${xMax}, y = ${yMin} à ${yMax}.`;
		}

		const descriptions = funcs
			.map((p) => {
				// ⚠️ Les trois types sont nommés : avec l'union élargie, un `else`
				// aurait décrit un nuage comme « fonction inconnue » — le texte que
				// lit un lecteur d'écran.
				if (p.type === 'sequence') return `suite ${p.name}${p.latex ? ` : ${p.latex}` : ''}`;
				if (p.type === 'scatter') return `nuage de points ${p.label}`;
				return p.latex || 'fonction inconnue';
			})
			.join(', ');

		return `Graphique mathématique avec ${funcs.length} tracé(s) : ${descriptions}. Fenêtre de x = ${xMin} à ${xMax}, y = ${yMin} à ${yMax}.`;
	});
</script>

<!-- Le cadre porte, à côté de l'image du graphe, les curseurs de la lecture
     graphique : dans `role="img"`, ils ne seraient pas atteignables. -->
<div class="graph-frame">
	<div
		bind:this={containerRef}
		class="graph-container {className}"
		role="img"
		aria-label={graphDescription}
	>
		<svg
			bind:this={svgRef}
			viewBox="0 0 {width} {height}"
			class="graph-svg"
			preserveAspectRatio="xMidYMid meet"
			aria-hidden="true"
			onpointerdown={handlePointerDown}
			onpointermove={handlePointerMove}
			onpointerup={handlePointerUp}
			onpointercancel={handlePointerCancel}
			onpointerleave={handlePointerLeave}
			onwheel={handleWheel}
			style="touch-action: none; cursor: {cursorStyle}"
		>
			<!-- Background grid (conditional) -->
			{#if grapheurStore.showGrid}
				<GridLines viewport={grapheurStore.viewport} {transformer} {width} {height} />
			{/if}

			<!-- Coordinate axes -->
			<AxisLines viewport={grapheurStore.viewport} {transformer} {width} {height} {xName} />

			<!-- Asymptotes : AU-DESSUS des axes, en dessous des courbes.
		     Dessinées sous les axes, celles de 1/x étaient invisibles : x = 0 et
		     y = 0 SONT les axes, et un pointillé à 50 % d'opacité disparaît sous
		     un trait plein. C'est pourtant l'exemple d'asymptotes par excellence. -->
			{#if analysisMarks}
				<AsymptoteLines {transformer} {width} {height} />
			{/if}

			<!-- Function curves and sequence plots -->
			<g class="function-curves">
				{#each grapheurStore.visibleFunctions as plottable (plottable.id)}
					{#if plottable.type === 'explicit'}
						<FunctionCurve
							func={plottable}
							viewport={grapheurStore.viewport}
							{transformer}
							isInteracting={grapheurStore.isInteracting}
							bindings={grapheurStore.parameterBindings}
						/>
						<!--
						L'aire sous la courbe, tracée avant elle pour rester derrière.
					-->
						{#if plottable.integral}
							{@const area = integralUnder(
								plottable,
								plottable.integral.from,
								plottable.integral.to,
								grapheurStore.parameterBindings
							)}
							{#if area}
								<IntegralArea integral={area} {transformer} color={plottable.color} />
							{/if}
						{/if}

						<!--
						La tangente et son point de contact : le nombre dérivé se lit
						alors comme une pente, pas comme une valeur dans un tableau.
					-->
						{#if plottable.tangentAt !== null}
							{@const tangent = tangentAt(
								plottable,
								plottable.tangentAt,
								grapheurStore.parameterBindings
							)}
							{#if tangent}
								<FunctionCurve
									func={tangent.line}
									viewport={grapheurStore.viewport}
									{transformer}
									isInteracting={grapheurStore.isInteracting}
								/>
								{#if plottable.showOsculating}
									{@const circle = osculatingCircleAt(
										plottable,
										plottable.tangentAt,
										grapheurStore.parameterBindings
									)}
									{#if circle}
										{@const centre = transformer.mathToSvg(circle.centerX, circle.centerY)}
										<ellipse
											cx={centre.x}
											cy={centre.y}
											rx={circle.radius * transformer.scaleX}
											ry={circle.radius * transformer.scaleY}
											fill="none"
											style:stroke={curveColorValue(plottable.color)}
											stroke-width={1}
											stroke-dasharray="2 3"
											class="osculating-circle"
											aria-hidden="true"
										/>
									{/if}
								{/if}
								{@const contact = transformer.mathToSvg(tangent.x, tangent.y)}
								<circle
									cx={contact.x}
									cy={contact.y}
									r={5}
									style:fill={curveColorValue(plottable.color)}
									stroke="white"
									stroke-width={2}
									class="tangent-point"
									aria-hidden="true"
								/>
							{/if}
						{/if}

						<!-- La dérivée suit la fonction : elle se recalcule à chaque édition. -->
						{#if plottable.showDerivative}
							{@const derivative = derivativeCurve(plottable, grapheurStore.parameterBindings)}
							{#if derivative}
								<FunctionCurve
									func={derivative}
									viewport={grapheurStore.viewport}
									{transformer}
									isInteracting={grapheurStore.isInteracting}
								/>
							{/if}
						{/if}
					{:else if plottable.type === 'sequence'}
						<!--
						⚠️ Le type est testé EXPLICITEMENT, et non laissé à un `{:else}` :
						un nuage de points tomberait sinon dans cette branche et serait
						dessiné comme une suite, dont il n'a ni le `mode`, ni l'`ast`, ni
						le `firstIndex`.
					-->
						<SequencePlot
							sequence={plottable}
							viewport={grapheurStore.viewport}
							{transformer}
							bindings={grapheurStore.parameterBindings}
							isInteracting={grapheurStore.isInteracting}
						/>
					{:else}
						<ScatterPlot scatter={plottable} {transformer} />
					{/if}
				{/each}
			</g>

			<!-- Lecture graphique de l'image : au-dessus des courbes, sous les points -->
			<ImageReadings {transformer} {width} {height} {sliders} />

			<!-- Special points (roots, extrema) -->
			{#if analysisMarks}
				<SpecialPoints {transformer} />
			{/if}

			<!-- Curve hover point -->
			<CurveHover
				{transformer}
				{width}
				{height}
				onhoveredtargetchange={(target) => (hoveredTarget = target)}
			/>

			<!-- Intersection points -->
			{#if analysisMarks}
				<IntersectionPoints {transformer} />
			{/if}

			{@render overlay?.(transformer, width, height)}
		</svg>
	</div>
	<ReadingSliders
		{transformer}
		{width}
		{height}
		{sliders}
		onmove={(id, at) => movedSliders.set(id, at)}
	/>
</div>

<style>
	.graph-frame {
		position: relative;
		width: 100%;
		height: 100%;
	}

	.graph-container {
		width: 100%;
		height: 100%;
		min-height: 400px;
		position: relative;
		overflow: hidden;
		border-radius: 0.5rem;
		background: var(--color-graph-bg);
	}

	.graph-svg {
		width: 100%;
		height: 100%;
		display: block;
	}
</style>
