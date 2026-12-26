<!--
	TrigCircle Component
	====================

	Renders an interactive trigonometric circle with SVG.

	Features:
	- Unit circle with axes
	- Angle points with labels (MathLive)
	- Projection lines to axes
	- Arcs for equation solutions
	- Optional interactive mode (drag angle)
	- Optional cos/sin value table
	- Points nommés (`points: M = 2*pi/3`) : le nom, jamais la valeur
	- Points à placer (`placer:`) : rendu par `TrigPlacer` (le geste de l'élève),
	  qui redessine ce cercle sans `placer:`, avec ses graduations (`ticks`) et
	  les points de l'élève ou de la correction (`marks`)
	- Corrigé imprimé (`solution: oui` avec `placer:`, outil 24) : ce cercle redessiné sans
	  `placer:`, ses graduations et les points justes en vert, sans geste
	- Erreur : message situé pour le prof (`showErrors`, ou contexte posé par
	  `MarkdownRenderer`), cadre neutre « Figure indisponible » pour l'élève
	- Dark mode support via CSS variables

	@module components/markdown/nodes/TrigCircle
-->
<script lang="ts">
	import '#lib/utils/mathlive-styles.ts';
	import { resolveAuthorColor } from '#lib/theme/author-color.ts';
	import 'mathlive';
	import type {
		TrigCircleNode,
		TrigAngle,
		TrigArc,
		TrigNamedPoint
	} from '#lib/ubumark/types/trig-circle.ts';
	import {
		REMARKABLE_ANGLES,
		TRIG_DEFAULT_COLOR,
		isNamedPointAngle
	} from '#lib/ubumark/types/trig-circle.ts';
	import { TRIG_PLACER_STEPS, TRIG_RADIUS, TRIG_SVG_SIZE } from '#lib/ubumark/utils/trig-placer.ts';
	import { readAuthoringErrors } from '../authoring-errors';
	import TrigPlacer from './TrigPlacer.svelte';
	import TrigCircle from './TrigCircle.svelte';

	/** Point posé par-dessus le cercle (point à placer) : disque coloré et nom */
	interface TrigMark {
		point: TrigNamedPoint;
		/** Couleur de la palette (`bleu`, `vert`) */
		color: string;
	}

	interface Props {
		node: TrigCircleNode;
		/** Montrer le détail des erreurs (prof) ; par défaut, le contexte décide */
		showErrors?: boolean;
		/** Graduations sans étiquette sur le cercle (24 : tous les π/12) ; aucune par défaut */
		ticks?: number;
		/** Points posés par-dessus le cercle (élève, correction) */
		marks?: TrigMark[];
		class?: string;
	}

	let { node, showErrors, ticks = 0, marks = [], class: className = '' }: Props = $props();

	/** Couleur des points justes d'un cercle résolu (`solution: oui`) */
	const SOLUTION_COLOR = 'vert';

	/** Cercle résolu : le bloc sans `placer:`, les points justes posés par-dessus */
	let solvedBase = $derived<TrigCircleNode>({
		...node,
		placer: undefined,
		caseIndex: undefined,
		solved: undefined
	});
	let solvedMarks = $derived<TrigMark[]>(
		(node.placer ?? []).map((point) => ({ point, color: SOLUTION_COLOR }))
	);

	// =========================================================================
	// LAYOUT CONSTANTS
	// =========================================================================

	const SVG_SIZE = TRIG_SVG_SIZE;
	const CENTER = SVG_SIZE / 2;
	const RADIUS = TRIG_RADIUS;
	/** Demi-longueur d'une graduation du cercle, de part et d'autre du trait */
	const CIRCLE_TICK = 4;
	const POINT_RADIUS = 4;
	/** Écart entre un point du cercle et son étiquette */
	const LABEL_GAP = 8;
	const LABEL_BOX_WIDTH = 80;
	const LABEL_BOX_HEIGHT = 36;
	const AXIS_EXTENSION = 20;
	const TICK_SIZE = 5;
	const TABLE_WIDTH = 200;
	const NAME_OFFSET = 7;
	const NAME_NUDGE = 3;

	// =========================================================================
	// STATE
	// =========================================================================

	const authoring = readAuthoringErrors();

	let hoveredAngle = $state<TrigAngle | null>(null);
	let interactiveAngle = $state<number | null>(null);
	let isDragging = $state(false);

	// =========================================================================
	// COMPUTED VALUES
	// =========================================================================

	let errors = $derived(node.errors ?? []);
	let errorsVisible = $derived(showErrors ?? authoring());
	let namedPoints = $derived(node.points ?? []);
	let ariaLabel = $derived(describeCircle(namedPoints));

	let showTable = $derived(
		node.config.display === 'table' || node.config.display === 'circle+table'
	);
	let showCircle = $derived(
		node.config.display === 'circle' || node.config.display === 'circle+table'
	);

	let _totalWidth = $derived(
		showCircle && showTable ? SVG_SIZE + TABLE_WIDTH + 20 : showCircle ? SVG_SIZE : TABLE_WIDTH
	);

	// =========================================================================
	// COLOR
	// =========================================================================

	/**
	 * La couleur de l'auteur, telle qu'elle peut entrer dans `style:--primary-color`.
	 *
	 * ⚠️ JAMAIS la chaîne brute : `red; background-image: url(…)` ferait charger une
	 * ressource externe chez chaque lecteur, chat élève compris. `resolveAuthorColor`
	 * ne rend qu'une couleur de la palette (noms français ou anglais), un hexadécimal
	 * validé, ou le bleu de la palette par défaut — avec un avertissement pour
	 * l'auteur (couleur inconnue, hex peu lisible en sombre). Même résolution au PDF.
	 */
	let authorColor = $derived(resolveAuthorColor(node.config.color, TRIG_DEFAULT_COLOR));
	let primaryColor = $derived(authorColor.screen);

	// =========================================================================
	// NAMED POINTS
	// =========================================================================

	/** « Cercle trigonométrique, points M et N » : les noms, jamais les valeurs */
	function describeCircle(points: TrigNamedPoint[]): string {
		const base = 'Cercle trigonométrique';
		if (points.length === 0) return base;
		const names = points.map((p) => p.name);
		if (names.length === 1) return `${base}, point ${names[0]}`;
		return `${base}, points ${names.slice(0, -1).join(', ')} et ${names[names.length - 1]}`;
	}

	/**
	 * Nom en diagonale du point, accroché par le coin tourné vers lui : jamais
	 * centré sur un axe (même placement que le PDF, `trig-circle-typst.ts`)
	 */
	function getNamePosition(radians: number): {
		x: number;
		y: number;
		anchor: 'start' | 'end';
		baseline: 'text-after-edge' | 'hanging';
	} {
		const point = angleToPoint(radians);
		const cos = Math.cos(radians);
		const sin = Math.sin(radians);
		return {
			x: point.x + NAME_OFFSET * cos + (Math.abs(cos) <= 0.3 ? NAME_NUDGE : 0),
			y: point.y - NAME_OFFSET * sin - (Math.abs(sin) <= 0.3 ? NAME_NUDGE : 0),
			anchor: cos < -0.3 ? 'end' : 'start',
			baseline: sin < -0.3 ? 'hanging' : 'text-after-edge'
		};
	}

	// =========================================================================
	// COORDINATE UTILITIES
	// =========================================================================

	function angleToPoint(radians: number): { x: number; y: number } {
		return {
			x: CENTER + RADIUS * Math.cos(radians),
			y: CENTER - RADIUS * Math.sin(radians) // SVG y is inverted
		};
	}

	function pointToAngle(x: number, y: number): number {
		const dx = x - CENTER;
		const dy = CENTER - y; // SVG y is inverted
		let angle = Math.atan2(dy, dx);
		if (angle < 0) angle += 2 * Math.PI;
		return angle;
	}

	// =========================================================================
	// ARC PATH UTILITIES
	// =========================================================================

	function createArcPath(arc: TrigArc): string {
		const start = angleToPoint(arc.startAngle);
		const end = angleToPoint(arc.endAngle);

		// Determine if arc is large (> 180 degrees)
		let angleDiff = arc.endAngle - arc.startAngle;
		if (angleDiff < 0) angleDiff += 2 * Math.PI;
		const largeArc = angleDiff > Math.PI ? 1 : 0;

		// SVG arc: sweep direction is 0 for counterclockwise (which corresponds to increasing angle)
		// But SVG y is inverted, so we need sweep = 0 for mathematical counterclockwise
		const sweepFlag = 0;

		return `M ${start.x} ${start.y} A ${RADIUS} ${RADIUS} 0 ${largeArc} ${sweepFlag} ${end.x} ${end.y}`;
	}

	// =========================================================================
	// LABEL POSITIONING
	// =========================================================================

	/** Boîte d'une étiquette d'angle (foreignObject) et l'alignement de son texte */
	interface LabelBox {
		x: number;
		y: number;
		justify: 'flex-start' | 'center' | 'flex-end';
		align: 'flex-start' | 'center' | 'flex-end';
	}

	/**
	 * Étiquette accrochée juste à l'extérieur du point, du côté opposé au centre :
	 * la boîte part du point d'accroche (texte collé à ce côté), jamais centrée
	 * dessus, sinon elle déborde sur le cercle. Avec les axes, les quatre repères
	 * s'écartent des axes : π/2 et 3π/2 à droite de l'axe vertical (la flèche et
	 * la valeur ±1 sont dessus ou à gauche), 0 et π au-dessus de l'axe horizontal
	 * (la flèche est dessus, ±1 dessous).
	 */
	function getLabelBox(radians: number): LabelBox {
		const cos = Math.cos(radians);
		const sin = Math.sin(radians);
		const w = LABEL_BOX_WIDTH;
		const h = LABEL_BOX_HEIGHT;
		if (node.config.showAxes) {
			const quarter = Math.round(radians / (Math.PI / 2));
			if (Math.abs(radians - (quarter * Math.PI) / 2) < 1e-9) {
				const k = ((quarter % 4) + 4) % 4;
				if (k === 0) {
					return {
						x: CENTER + RADIUS + LABEL_GAP,
						y: CENTER - h - 2,
						justify: 'flex-start',
						align: 'flex-end'
					};
				}
				if (k === 2) {
					return {
						x: CENTER - RADIUS - LABEL_GAP - w,
						y: CENTER - h - 2,
						justify: 'flex-end',
						align: 'flex-end'
					};
				}
				if (k === 1) {
					return {
						x: CENTER + LABEL_GAP,
						y: CENTER - RADIUS - 2 - h,
						justify: 'flex-start',
						align: 'flex-end'
					};
				}
				return {
					x: CENTER + LABEL_GAP,
					y: CENTER + RADIUS + 2,
					justify: 'flex-start',
					align: 'flex-start'
				};
			}
		}
		const ax = CENTER + (RADIUS + LABEL_GAP) * cos;
		const ay = CENTER - (RADIUS + LABEL_GAP) * sin;
		const right = cos > 0.3;
		const left = cos < -0.3;
		const up = sin > 0.3;
		const down = sin < -0.3;
		return {
			x: right ? ax : left ? ax - w : ax - w / 2,
			y: up ? ay - h : down ? ay : ay - h / 2,
			justify: right ? 'flex-start' : left ? 'flex-end' : 'center',
			align: up ? 'flex-end' : down ? 'flex-start' : 'center'
		};
	}

	// =========================================================================
	// VALUE TABLE
	// =========================================================================

	function getCosValue(radians: number): string {
		// Try to find a remarkable angle match
		for (const [_key, value] of Object.entries(REMARKABLE_ANGLES)) {
			if (Math.abs(radians - value.radians) < 1e-10) {
				return value.cos;
			}
		}
		// Fallback to numeric
		const cos = Math.cos(radians);
		return Math.abs(cos) < 1e-10 ? '0' : cos.toFixed(4);
	}

	function getSinValue(radians: number): string {
		// Try to find a remarkable angle match
		for (const [_key, value] of Object.entries(REMARKABLE_ANGLES)) {
			if (Math.abs(radians - value.radians) < 1e-10) {
				return value.sin;
			}
		}
		// Fallback to numeric
		const sin = Math.sin(radians);
		return Math.abs(sin) < 1e-10 ? '0' : sin.toFixed(4);
	}

	// =========================================================================
	// EVENT HANDLERS
	// =========================================================================

	function handleMouseMove(event: MouseEvent) {
		if (!isDragging || node.config.mode !== 'interactive') return;

		const { x, y } = svgPoint(event);
		interactiveAngle = pointToAngle(x, y);
	}

	/**
	 * Le point de la souris en unités du dessin (viewBox SVG_SIZE × SVG_SIZE) : le
	 * cercle peut être affiché plus petit ou plus grand (diapositive réduite, deck
	 * mis à l'échelle), les coordonnées d'écran ne sont pas celles du dessin
	 */
	function svgPoint(event: MouseEvent): { x: number; y: number } {
		const svg = event.currentTarget as SVGSVGElement;
		const rect = svg.getBoundingClientRect();
		const ratioX = rect.width > 0 ? SVG_SIZE / rect.width : 1;
		const ratioY = rect.height > 0 ? SVG_SIZE / rect.height : 1;
		return {
			x: (event.clientX - rect.left) * ratioX,
			y: (event.clientY - rect.top) * ratioY
		};
	}

	function handleMouseDown(event: MouseEvent) {
		if (node.config.mode !== 'interactive') return;

		const { x, y } = svgPoint(event);

		// Check if click is near the circle
		const dx = x - CENTER;
		const dy = y - CENTER;
		const distance = Math.sqrt(dx * dx + dy * dy);

		if (Math.abs(distance - RADIUS) < 20) {
			isDragging = true;
			interactiveAngle = pointToAngle(x, y);
		}
	}

	function handleMouseUp() {
		isDragging = false;
	}

	function handleAngleHover(angle: TrigAngle) {
		hoveredAngle = angle;
	}

	function handleAngleLeave() {
		hoveredAngle = null;
	}

	// =========================================================================
	// RENDER DATA
	// =========================================================================

	/**
	 * Angle exploré à la souris, en degrés. Avec `mesures: principales`, écrit
	 * dans ]−180° ; 180°] comme les autres étiquettes ; le point ne bouge pas.
	 */
	function interactiveAngleOf(radians: number): TrigAngle {
		const shown =
			node.config.measures === 'principales' && radians > Math.PI ? radians - 2 * Math.PI : radians;
		const degrees = ((shown * 180) / Math.PI).toFixed(1);
		return { expression: `${degrees}°`, radians, latex: `${degrees}^\\circ` };
	}

	// Angles to display (including solution angles and interactive angle)
	let displayAngles = $derived.by(() => {
		const angles = [...node.angles];

		// Add solution angles for equations (not inequations)
		if (node.solution?.angles && node.solution.angles.length > 0) {
			for (const solutionAngle of node.solution.angles) {
				const exists = angles.some((a) => Math.abs(a.radians - solutionAngle.radians) < 1e-6);
				if (!exists) {
					angles.push(solutionAngle);
				}
			}
		}

		// Add interactive angle if present
		if (node.config.mode === 'interactive' && interactiveAngle !== null) {
			const exists = angles.some((a) => Math.abs(a.radians - interactiveAngle!) < 0.01);
			if (!exists) {
				angles.push(interactiveAngleOf(interactiveAngle));
			}
		}

		// Sort by radians
		angles.sort((a, b) => a.radians - b.radians);

		return angles;
	});

	// Valeurs écrites : pas celle d'un angle qui porte un point nommé (l'élève la cherche)
	let labelledAngles = $derived(
		displayAngles.filter((a) => !isNamedPointAngle(namedPoints, a.radians))
	);

	// Arcs to display (from solution)
	let displayArcs = $derived(node.solution?.arcs || []);

	// Solution angle radians (for highlighting)
	let solutionRadians = $derived(node.solution?.angles?.map((a) => a.radians) || []);

	// Check if an angle is a solution angle
	function isSolutionAngle(radians: number): boolean {
		return solutionRadians.some((r) => Math.abs(r - radians) < 1e-6);
	}

	// Table angles (for the value table)
	let tableAngles = $derived.by(() => {
		if (node.config.mode === 'interactive' && interactiveAngle !== null) {
			return [interactiveAngleOf(interactiveAngle)];
		}
		return displayAngles;
	});
</script>

{#if node.placer !== undefined && node.solved && errors.length === 0}
	<TrigCircle
		node={solvedBase}
		{showErrors}
		ticks={TRIG_PLACER_STEPS}
		marks={solvedMarks}
		class={className}
	/>
{:else if node.placer !== undefined && errors.length === 0}
	<TrigPlacer {node} {showErrors} class={className} />
{:else if errors.length > 0}
	{#if errorsVisible}
		<div
			class="trig-erreur rounded-md border border-destructive p-3 text-sm text-foreground {className}"
		>
			<p class="font-medium text-destructive">Bloc trig : figure non dessinée</p>
			<ul class="mt-1 list-disc pl-5">
				{#each errors as e, i (i)}
					<li>{e.message}</li>
				{/each}
			</ul>
		</div>
	{:else}
		<div
			class="trig-indisponible rounded-md border border-dashed border-border p-3 text-center text-sm text-muted-foreground {className}"
		>
			Figure indisponible
		</div>
	{/if}
{:else}
	<div class="trig-circle-container {className}" style:--primary-color={primaryColor}>
		{#if showCircle}
			<!-- svelte-ignore a11y_no_noninteractive_element_interactions -->
			<svg
				width={SVG_SIZE}
				height={SVG_SIZE}
				viewBox="0 0 {SVG_SIZE} {SVG_SIZE}"
				class="trig-circle-svg"
				role="img"
				aria-label={ariaLabel}
				onmousemove={handleMouseMove}
				onmousedown={handleMouseDown}
				onmouseup={handleMouseUp}
				onmouseleave={handleMouseUp}
			>
				<!-- Grid (optional) -->
				{#if node.config.showGrid}
					<g class="trig-grid">
						{#each [-0.5, 0.5] as val (val)}
							<line
								x1={CENTER + val * RADIUS}
								y1={CENTER - RADIUS - AXIS_EXTENSION}
								x2={CENTER + val * RADIUS}
								y2={CENTER + RADIUS + AXIS_EXTENSION}
								class="trig-grid-line"
							/>
							<line
								x1={CENTER - RADIUS - AXIS_EXTENSION}
								y1={CENTER - val * RADIUS}
								x2={CENTER + RADIUS + AXIS_EXTENSION}
								y2={CENTER - val * RADIUS}
								class="trig-grid-line"
							/>
						{/each}
					</g>
				{/if}

				<!-- Axes -->
				{#if node.config.showAxes}
					<g class="trig-axes">
						<!-- X axis -->
						<line
							x1={CENTER - RADIUS - AXIS_EXTENSION}
							y1={CENTER}
							x2={CENTER + RADIUS + AXIS_EXTENSION}
							y2={CENTER}
							class="trig-axis"
						/>
						<!-- X axis arrow -->
						<polygon
							points="{CENTER + RADIUS + AXIS_EXTENSION},{CENTER} {CENTER +
								RADIUS +
								AXIS_EXTENSION -
								8},{CENTER - 4} {CENTER + RADIUS + AXIS_EXTENSION - 8},{CENTER + 4}"
							class="trig-axis-arrow"
						/>

						<!-- Y axis -->
						<line
							x1={CENTER}
							y1={CENTER + RADIUS + AXIS_EXTENSION}
							x2={CENTER}
							y2={CENTER - RADIUS - AXIS_EXTENSION}
							class="trig-axis"
						/>
						<!-- Y axis arrow -->
						<polygon
							points="{CENTER},{CENTER - RADIUS - AXIS_EXTENSION} {CENTER - 4},{CENTER -
								RADIUS -
								AXIS_EXTENSION +
								8} {CENTER + 4},{CENTER - RADIUS - AXIS_EXTENSION + 8}"
							class="trig-axis-arrow"
						/>

						<!-- Axis ticks -->
						{#if node.config.showAxisValues}
							{#each [-1, 1] as val (val)}
								<!-- X axis ticks -->
								<line
									x1={CENTER + val * RADIUS}
									y1={CENTER - TICK_SIZE}
									x2={CENTER + val * RADIUS}
									y2={CENTER + TICK_SIZE}
									class="trig-axis-tick"
								/>
								<text x={CENTER + val * RADIUS} y={CENTER + TICK_SIZE + 14} class="trig-axis-label">
									{val}
								</text>

								<!-- Y axis ticks -->
								<line
									x1={CENTER - TICK_SIZE}
									y1={CENTER - val * RADIUS}
									x2={CENTER + TICK_SIZE}
									y2={CENTER - val * RADIUS}
									class="trig-axis-tick"
								/>
								<text
									x={CENTER - TICK_SIZE - 8}
									y={CENTER - val * RADIUS + 4}
									class="trig-axis-label"
								>
									{val}
								</text>
							{/each}
						{/if}
					</g>
				{/if}

				<!-- Unit circle -->
				<circle cx={CENTER} cy={CENTER} r={RADIUS} class="trig-unit-circle" />

				<!-- Graduations sans étiquette (point à placer : un cran tous les π/12) -->
				{#if ticks > 0}
					<g class="trig-ticks">
						{#each Array.from({ length: ticks }, (_, k) => (2 * Math.PI * k) / ticks) as radians (radians)}
							{@const c = Math.cos(radians)}
							{@const s = Math.sin(radians)}
							<line
								x1={CENTER + (RADIUS - CIRCLE_TICK) * c}
								y1={CENTER - (RADIUS - CIRCLE_TICK) * s}
								x2={CENTER + (RADIUS + CIRCLE_TICK) * c}
								y2={CENTER - (RADIUS + CIRCLE_TICK) * s}
								class="trig-circle-tick"
							/>
						{/each}
					</g>
				{/if}

				<!-- Solution arcs (for inequations) -->
				{#if node.config.mode === 'arc' && displayArcs.length > 0}
					<g class="trig-arcs">
						{#each displayArcs as arc, i (i)}
							<path d={createArcPath(arc)} class="trig-solution-arc" />
						{/each}
					</g>
				{/if}

				<!-- Projection lines (optional) -->
				{#if node.config.showProjections}
					<g class="trig-projections">
						{#each displayAngles as angle (angle.radians)}
							{@const point = angleToPoint(angle.radians)}
							{@const isHovered =
								hoveredAngle !== null && Math.abs(hoveredAngle.radians - angle.radians) < 1e-6}
							{@const isSolution = isSolutionAngle(angle.radians)}
							{@const isHighlighted = isHovered || isSolution}
							{@const cosVal = Math.cos(angle.radians)}
							{@const sinVal = Math.sin(angle.radians)}
							{@const eqFunc = node.config.equation?.func}
							{@const showCos = !eqFunc || eqFunc === 'cos' || eqFunc === 'tan'}
							{@const showSin = !eqFunc || eqFunc === 'sin' || eqFunc === 'tan'}

							<!-- Vertical projection to x-axis (cos value) -->
							{#if showCos}
								<line
									x1={point.x}
									y1={point.y}
									x2={point.x}
									y2={CENTER}
									class="trig-projection-line"
									class:trig-projection-highlighted={isHighlighted}
								/>
								<!-- Tick mark on x-axis -->
								<line
									x1={point.x}
									y1={CENTER - 4}
									x2={point.x}
									y2={CENTER + 4}
									class="trig-projection-tick"
									class:trig-projection-highlighted={isHighlighted}
								/>
								<!-- Cos value label -->
								{#if Math.abs(cosVal) > 0.01}
									<foreignObject
										x={point.x - 25}
										y={CENTER + 8}
										width="50"
										height="24"
										class="trig-projection-label-container"
									>
										<div
											class="trig-projection-value"
											class:trig-projection-value-highlighted={isHighlighted}
										>
											<math-span>{getCosValue(angle.radians)}</math-span>
										</div>
									</foreignObject>
								{/if}
							{/if}

							<!-- Horizontal projection to y-axis (sin value) -->
							{#if showSin}
								<line
									x1={point.x}
									y1={point.y}
									x2={CENTER}
									y2={point.y}
									class="trig-projection-line"
									class:trig-projection-highlighted={isHighlighted}
								/>
								<!-- Tick mark on y-axis -->
								<line
									x1={CENTER - 4}
									y1={point.y}
									x2={CENTER + 4}
									y2={point.y}
									class="trig-projection-tick"
									class:trig-projection-highlighted={isHighlighted}
								/>
								<!-- Sin value label -->
								{#if Math.abs(sinVal) > 0.01}
									<foreignObject
										x={CENTER - 42}
										y={point.y - 12}
										width="38"
										height="24"
										class="trig-projection-label-container"
									>
										<div
											class="trig-projection-value"
											class:trig-projection-value-highlighted={isHighlighted}
										>
											<math-span>{getSinValue(angle.radians)}</math-span>
										</div>
									</foreignObject>
								{/if}
							{/if}
						{/each}
					</g>
				{/if}

				<!-- Angle points -->
				<g class="trig-points">
					{#each displayAngles as angle (angle.radians)}
						{@const point = angleToPoint(angle.radians)}
						{@const isHovered =
							hoveredAngle !== null && Math.abs(hoveredAngle.radians - angle.radians) < 1e-6}
						{@const isInteractive =
							node.config.mode === 'interactive' &&
							interactiveAngle !== null &&
							Math.abs(angle.radians - interactiveAngle) < 0.01}
						{@const isSolution = isSolutionAngle(angle.radians)}

						<!-- Radius line (from center to point) -->
						<line
							x1={CENTER}
							y1={CENTER}
							x2={point.x}
							y2={point.y}
							class="trig-radius-line"
							class:trig-radius-highlighted={isHovered || isInteractive || isSolution}
						/>

						<!-- Invisible hit area for easier hover -->
						<!-- svelte-ignore a11y_no_static_element_interactions -->
						<circle
							cx={point.x}
							cy={point.y}
							r={12}
							class="trig-hit-area"
							onmouseenter={() => handleAngleHover(angle)}
							onmouseleave={handleAngleLeave}
						/>

						<!-- Visible point on circle -->
						<circle
							cx={point.x}
							cy={point.y}
							r={isSolution ? POINT_RADIUS + 2 : POINT_RADIUS}
							class="trig-angle-point"
							class:trig-point-highlighted={isHovered || isInteractive || isSolution}
						/>
					{/each}
				</g>

				<!-- Bornes des arcs, APRÈS les points : un point nommé à une borne exclue
			     (sin x > √2/2) recouvrait le rond vide qui la marque -->
				{#if node.config.mode === 'arc' && displayArcs.length > 0}
					<g class="trig-arc-endpoints">
						{#each displayArcs as arc, i (i)}
							{@const startPoint = angleToPoint(arc.startAngle)}
							{@const endPoint = angleToPoint(arc.endAngle)}
							<circle
								cx={startPoint.x}
								cy={startPoint.y}
								r={POINT_RADIUS}
								class="trig-arc-endpoint"
								class:trig-endpoint-open={!arc.includeStart}
								class:trig-endpoint-closed={arc.includeStart}
							/>
							<circle
								cx={endPoint.x}
								cy={endPoint.y}
								r={POINT_RADIUS}
								class="trig-arc-endpoint"
								class:trig-endpoint-open={!arc.includeEnd}
								class:trig-endpoint-closed={arc.includeEnd}
							/>
						{/each}
					</g>
				{/if}

				<!-- Angle labels -->
				{#if node.config.showLabels}
					<g class="trig-labels">
						{#each labelledAngles as angle (angle.radians)}
							{@const box = getLabelBox(angle.radians)}
							{@const isHovered =
								hoveredAngle !== null && Math.abs(hoveredAngle.radians - angle.radians) < 1e-6}
							{@const isSolution = isSolutionAngle(angle.radians)}
							<foreignObject x={box.x} y={box.y} width={LABEL_BOX_WIDTH} height={LABEL_BOX_HEIGHT}>
								<div
									class="trig-label"
									class:trig-label-highlighted={isHovered || isSolution}
									style:justify-content={box.justify}
									style:align-items={box.align}
								>
									<math-span>{angle.latex || angle.expression}</math-span>
								</div>
							</foreignObject>
						{/each}
					</g>
				{/if}

				<!-- Points nommés : affichés même avec `labels: false`, sans leur valeur -->
				{#if namedPoints.length > 0}
					<g class="trig-named-points">
						{#each namedPoints as p (p.name)}
							{@const point = angleToPoint(p.angle.radians)}
							{@const pos = getNamePosition(p.angle.radians)}
							<circle cx={point.x} cy={point.y} r={POINT_RADIUS + 1} class="trig-named-point" />
							<text
								x={pos.x}
								y={pos.y}
								text-anchor={pos.anchor}
								dominant-baseline={pos.baseline}
								class="trig-point-name"
								>{p.base}{#if p.sub}<tspan baseline-shift="sub" font-size="0.7em">{p.sub}</tspan
									>{/if}{'′'.repeat(p.primes)}</text
							>
						{/each}
					</g>
				{/if}

				<!-- Points posés par-dessus (élève, correction) : le nom, jamais la valeur -->
				{#if marks.length > 0}
					<g class="trig-marks">
						{#each marks as mark (mark.point.name)}
							{@const p = mark.point}
							{@const point = angleToPoint(p.angle.radians)}
							{@const pos = getNamePosition(p.angle.radians)}
							<circle
								cx={point.x}
								cy={point.y}
								r={POINT_RADIUS + 2}
								class="trig-mark"
								style:fill={resolveAuthorColor(mark.color, TRIG_DEFAULT_COLOR).screen}
							/>
							<text
								x={pos.x}
								y={pos.y}
								text-anchor={pos.anchor}
								dominant-baseline={pos.baseline}
								class="trig-point-name"
								>{p.base}{#if p.sub}<tspan baseline-shift="sub" font-size="0.7em">{p.sub}</tspan
									>{/if}{'′'.repeat(p.primes)}</text
							>
						{/each}
					</g>
				{/if}

				<!-- Interactive hint -->
				{#if node.config.mode === 'interactive'}
					<text x={CENTER} y={SVG_SIZE - 10} class="trig-interactive-hint">
						Cliquez et glissez sur le cercle
					</text>
				{/if}
			</svg>
		{/if}

		<!-- Value table -->
		{#if showTable}
			<div class="trig-table-container">
				<table class="trig-table">
					<thead>
						<tr>
							<th><math-span>\theta</math-span></th>
							<th><math-span>\cos\theta</math-span></th>
							<th><math-span>\sin\theta</math-span></th>
						</tr>
					</thead>
					<tbody>
						{#each tableAngles as angle (angle.radians)}
							{@const isHovered =
								hoveredAngle !== null && Math.abs(hoveredAngle.radians - angle.radians) < 1e-6}
							<tr
								class:trig-row-highlighted={isHovered}
								onmouseenter={() => handleAngleHover(angle)}
								onmouseleave={handleAngleLeave}
							>
								<td><math-span>{angle.latex || angle.expression}</math-span></td>
								<td><math-span>{getCosValue(angle.radians)}</math-span></td>
								<td><math-span>{getSinValue(angle.radians)}</math-span></td>
							</tr>
						{/each}
					</tbody>
				</table>
			</div>
		{/if}
	</div>
	{#if errorsVisible && authorColor.warning}
		<p class="trig-warning mt-1 text-xs text-warning">
			Cercle trigo — color : {authorColor.warning}
		</p>
	{/if}
{/if}

<style>
	.trig-circle-tick {
		stroke: var(--color-muted-foreground);
		stroke-width: 1;
	}

	.trig-mark {
		stroke: var(--color-background);
		stroke-width: 1.5;
	}

	/* Points nommés : le nom en italique, comme une lettre de géométrie */
	.trig-named-point {
		fill: var(--primary-color);
		stroke: var(--color-background);
		stroke-width: 1;
	}

	.trig-point-name {
		font-style: italic;
		font-size: 15px;
		fill: var(--color-foreground);
	}

	/* Container */
	.trig-circle-container {
		display: flex;
		gap: 1rem;
		align-items: flex-start;
		margin: 1rem 0;
		font-size: inherit;
	}

	/* SVG */
	.trig-circle-svg {
		display: block;
		cursor: default;
	}

	/* Grid */
	.trig-grid-line {
		stroke: var(--color-border);
		stroke-width: 0.5;
		stroke-dasharray: 2 2;
	}

	/* Axes */
	.trig-axis {
		stroke: var(--color-foreground);
		stroke-width: 1;
	}

	.trig-axis-arrow {
		fill: var(--color-foreground);
	}

	.trig-axis-tick {
		stroke: var(--color-foreground);
		stroke-width: 1;
	}

	.trig-axis-label {
		font-size: 0.75rem;
		fill: var(--color-muted-foreground);
		text-anchor: middle;
	}

	/* Unit circle */
	.trig-unit-circle {
		fill: none;
		stroke: var(--color-foreground);
		stroke-width: 1.5;
	}

	/* Solution arcs */
	.trig-solution-arc {
		fill: none;
		stroke: var(--primary-color);
		stroke-width: 4;
		stroke-linecap: round;
		opacity: 0.7;
	}

	.trig-arc-endpoint {
		stroke-width: 2;
	}

	.trig-endpoint-open {
		fill: var(--color-background);
		stroke: var(--primary-color);
	}

	.trig-endpoint-closed {
		fill: var(--primary-color);
		stroke: var(--primary-color);
	}

	/* Projection lines */
	.trig-projection-line {
		stroke: var(--color-muted-foreground);
		stroke-width: 1;
		stroke-dasharray: 4 2;
		opacity: 0.5;
		transition: opacity 0.2s ease;
		pointer-events: none;
	}

	.trig-projection-highlighted {
		stroke: var(--primary-color);
		opacity: 1;
	}

	.trig-projection-tick {
		stroke: var(--primary-color);
		stroke-width: 1.5;
		pointer-events: none;
	}

	.trig-projection-label-container {
		pointer-events: none;
	}

	.trig-projection-value {
		font-size: 0.75rem;
		color: var(--primary-color);
		text-align: center;
		display: flex;
		align-items: center;
		justify-content: center;
		height: 100%;
	}

	.trig-projection-value-highlighted {
		font-weight: 600;
	}

	/* Radius line */
	.trig-radius-line {
		stroke: var(--color-muted-foreground);
		stroke-width: 1;
		opacity: 0.3;
		transition:
			opacity 0.2s ease,
			stroke 0.2s ease;
		pointer-events: none;
	}

	.trig-radius-highlighted {
		stroke: var(--primary-color);
		opacity: 1;
	}

	/* Hit area for hover detection */
	.trig-hit-area {
		fill: transparent;
		cursor: pointer;
	}

	/* Angle points */
	.trig-angle-point {
		fill: var(--primary-color);
		stroke: var(--color-background);
		stroke-width: 2;
		pointer-events: none;
		transition: r 0.2s ease;
	}

	.trig-angle-point:hover,
	.trig-point-highlighted {
		r: 6;
	}

	/* Labels */
	.trig-labels {
		pointer-events: none;
	}

	.trig-label {
		font-size: 1rem;
		color: var(--color-foreground);
		transition: color 0.2s ease;
		display: flex;
		align-items: center;
		justify-content: center;
		height: 100%;
	}

	.trig-label-highlighted {
		color: var(--primary-color);
		font-weight: 500;
	}

	/* Interactive hint */
	.trig-interactive-hint {
		font-size: 0.7rem;
		fill: var(--color-muted-foreground);
		text-anchor: middle;
	}

	/* Table */
	.trig-table-container {
		overflow-x: auto;
	}

	.trig-table {
		border-collapse: collapse;
		font-size: 0.9rem;
	}

	.trig-table th,
	.trig-table td {
		padding: 0.5rem 0.75rem;
		border: 1px solid var(--color-border);
		text-align: center;
	}

	.trig-table th {
		background: var(--color-muted);
		font-weight: 500;
	}

	.trig-table tbody tr {
		transition: background-color 0.2s ease;
	}

	.trig-table tbody tr:hover,
	.trig-row-highlighted {
		background: color-mix(in srgb, var(--color-foreground) 8%, var(--color-muted));
	}

	/* Math elements */
	.trig-circle-container :global(math-span) {
		font-size: inherit;
	}

	/* Responsive */
	@media (max-width: 640px) {
		.trig-circle-container {
			flex-direction: column;
			align-items: center;
		}

		.trig-table {
			font-size: 0.8rem;
		}
	}
</style>
