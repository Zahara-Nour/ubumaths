<!--
	Courbe — bloc ```courbe
	=======================

	Figure d'analyse STATIQUE : SVG sans store ni interaction, dessiné depuis la
	scène pure `buildCourbeScene` (la même que le PDF Typst).

	- Repère anisotrope : la fenêtre x et y de l'auteur remplit un cadre 4:3 ; avec
	  `repere: orthonormé`, le cadre prend la forme de la fenêtre.
	- Suites : un disque par terme (n ; u_n), non reliés ; ou, avec `escalier`,
	  courbe de la relation, droite y = x et escalier dans le repère (u_n ; u_{n+1}) ;
	  avec `construire N` (question), u₀ seul : l'élève construit l'escalier
	  (`CourbeConstruire`).
	- Couleurs par tokens `var(--color-*)` (clair / sombre).
	- `role="img"` + `aria-label` (description de l'auteur, sinon automatique).
	- Erreur (Q48) : message situé pour le prof (`showErrors`, ou contexte posé
	  par `MarkdownRenderer`), cadre neutre « Figure indisponible » pour l'élève.

	@module components/markdown/nodes/Courbe
-->
<script module lang="ts">
	import type { CourbeColor } from '#lib/ubumark/types/courbe.ts';

	/** Point posé par-dessus la figure (repère à points à placer) : disque coloré et nom */
	export interface CourbeMark {
		name: string;
		x: number;
		y: number;
		color: CourbeColor;
	}

	/**
	 * Trait par-dessus la figure : droite à tracer (d'un bord à l'autre de la
	 * fenêtre) ou, avec `arrow`, flèche d'un vecteur à tracer (de `from` à `to`)
	 */
	export interface CourbeTrace {
		from: { x: number; y: number };
		to: { x: number; y: number };
		color: CourbeColor;
		arrow?: boolean;
		/** Trait de construction de la correction (somme de vecteurs) */
		dashed?: boolean;
	}
</script>

<script lang="ts">
	import { COURBE_COLORS, type CourbeLabel, type CourbeNode } from '#lib/ubumark/types/courbe.ts';
	import { namedColorScreen, namedColorTable } from '#lib/theme/named-colors.ts';
	import {
		buildCourbeScene,
		COURBE_PAD,
		type ScenePoint
	} from '#lib/ubumark/utils/courbe-scene.ts';
	import { solvedOverlay } from '#lib/ubumark/utils/courbe-solution.ts';
	import {
		labelDirection,
		svgTextPlacement
	} from '#lib/geometry-core/rendering/label-placement.ts';
	import CourbePlacer from './CourbePlacer.svelte';
	import CourbeConstruire from './CourbeConstruire.svelte';
	import CourbeTracee from './CourbeTracee.svelte';
	import type { BuildCase } from './CollectionConstruire.svelte';
	import { readContentLocale } from '../content-locale';
	import { readAuthoringErrors } from '../authoring-errors';
	import { OVER_BUDGET_MESSAGE, readRenderBudget, withinBudget } from '../render-budget';

	interface Props {
		node: CourbeNode;
		/** Forcer l'affichage des erreurs d'auteur ; sinon, contexte du renderer (élève par défaut) */
		showErrors?: boolean;
		/** Points posés par-dessus la figure (repère à points à placer) */
		marks?: CourbeMark[];
		/** Droites tracées par-dessus la figure (droite à tracer), sous les points posés */
		traces?: CourbeTrace[];
		/** Repère à points à placer, dans une question : une case par point (droite à tracer : une) */
		answers?: BuildCase[];
		/** false : repère seul, sans étiquettes de points (copie corrigée) */
		showControls?: boolean;
		class?: string;
	}

	let {
		node,
		showErrors,
		marks = [],
		traces = [],
		answers,
		showControls = true,
		class: className = ''
	}: Props = $props();

	/** Marge autour du cadre, en px, pour les étiquettes */
	const PAD = COURBE_PAD;

	/** Place à droite du cadre pour les graduations de l'axe de droite (outil 115), en px */
	const RIGHT_AXIS_EXTRA = 44;

	/** Début des nombres de l'axe de droite, en px après le cadre (au-delà de la flèche de l'axe x) */
	const RIGHT_LABEL_OFFSET = 15;

	/** Décalage des rangs u_k de l'escalier sous l'axe, en px (sous les graduations) */
	const RANK_OFFSET = 26;

	/** Pointe de la flèche d'un vecteur à tracer : longueur et demi-largeur, en px */
	const ARROW_LENGTH = 11;
	const ARROW_HALF_WIDTH = 5;
	/** Écart du nom d'un vecteur donné à sa flèche, en px */
	const VECTOR_LABEL_GAP = 10;
	/** Écart du nom d'un point à son disque, et taille de ce nom (`.courbe-point-nom`), en px */
	const POINT_NAME_GAP = 5;
	const POINT_NAME_SIZE = 12;
	/** Réponse dessinée d'un corrigé (`solution: oui`) : le vert des corrections */
	const SOLUTION_COLOR = 'vert' as const;

	/** Couleurs : palette commune des figures (app.css), claire ou sombre */
	const COLOR_VAR = namedColorTable(COURBE_COLORS, namedColorScreen);

	/** Lettres calligraphiques Unicode (`\mathcal{C}` → 𝒞), trous du bloc compris */
	const SCRIPT_HOLES: Record<string, string> = {
		B: 'ℬ',
		E: 'ℰ',
		F: 'ℱ',
		H: 'ℋ',
		I: 'ℐ',
		L: 'ℒ',
		M: 'ℳ',
		R: 'ℛ'
	};

	const authoring = readAuthoringErrors();
	const locale = readContentLocale();

	let errorsVisible = $derived(showErrors ?? authoring());
	/** Budget du document (nombre de blocs, temps cumulé) partagé avec ```figure */
	const budget = readRenderBudget();
	/**
	 * Repère à points à placer ou à droite à tracer : c'est la figure dérivée de
	 * `CourbePlacer` qui compte au budget
	 */
	let toPlace = $derived(
		node.spec?.solution !== true &&
			(node.spec?.placer !== undefined ||
				node.spec?.tracer !== undefined ||
				node.spec?.vecteur !== undefined ||
				node.spec?.courbeTracee !== undefined ||
				node.spec?.construire !== undefined)
	);
	/** `solution: oui` : la réponse attendue dessinée en vert, rien à faire (V108) */
	let overlay = $derived(node.spec?.solution === true ? solvedOverlay(node.spec) : null);
	let shownMarks = $derived<CourbeMark[]>([
		...marks,
		...(overlay?.marks ?? []).map((m) => ({ ...m, color: SOLUTION_COLOR }))
	]);
	let shownTraces = $derived<CourbeTrace[]>([
		...traces,
		...(overlay?.traces ?? []).map((t) => ({ ...t, color: SOLUTION_COLOR }))
	]);
	let admitted = $derived(toPlace || (budget()?.admits(node) ?? true));
	let computed = $derived.by(() => {
		const spec = node.spec;
		if (!spec || !admitted || toPlace) return null;
		// Corrigé dessiné : le repère sans ses gestes, la réponse par-dessus
		const drawn = overlay
			? {
					...spec,
					placer: undefined,
					tracer: undefined,
					vecteur: undefined,
					courbeTracee: undefined,
					construire: undefined
				}
			: spec;
		return withinBudget(budget(), () => buildCourbeScene(drawn, { locale: locale() }));
	});
	let overBudget = $derived(node.spec !== null && computed === null);
	let scene = $derived(computed);
	let shownErrors = $derived(overBudget ? [{ message: OVER_BUDGET_MESSAGE }] : node.errors);
	let warnings = $derived([...node.warnings, ...(scene?.warnings ?? [])]);

	let axisTitles = $derived(node.spec?.axisTitles);
	let width = $derived(scene?.pixelSize.width ?? 0);
	let height = $derived(scene?.pixelSize.height ?? 0);
	/** Place à droite du cadre pour les nombres de l'axe de droite */
	let rightExtra = $derived(scene?.rightAxis ? RIGHT_AXIS_EXTRA : 0);
	/** Avec un axe de droite, l'axe de gauche prend la couleur de sa série ; sinon le trait ordinaire */
	let leftAxisColor = $derived(scene?.rightAxis ? COLOR_VAR[scene.dataColor] : undefined);
	/** Place sous le cadre pour les rangs u_k quand l'axe des abscisses est en bas */
	let bottomExtra = $derived(
		scene?.sequences.some((s) => (s.staircase?.termLabels.length ?? 0) > 0) ? RANK_OFFSET : 0
	);

	function sx(x: number): number {
		if (!scene) return 0;
		const w = scene.window;
		return PAD + ((x - w.xMin) / (w.xMax - w.xMin)) * width;
	}

	function sy(y: number): number {
		if (!scene) return 0;
		const w = scene.window;
		return PAD + ((w.yMax - y) / (w.yMax - w.yMin)) * height;
	}

	/**
	 * Pointe d'une flèche (vecteur à tracer), en px : le triangle au bout de `to`
	 * et le pied de la pointe, où s'arrête le trait (le bout arrondi du trait ne
	 * dépasse pas la pointe)
	 */
	/**
	 * Nom d'un vecteur donné : près du milieu de la flèche, à gauche du sens de
	 * parcours (comme on l'écrit à la main)
	 */
	function vectorLabelAt(from: ScenePoint, to: ScenePoint): { x: number; y: number } {
		const x1 = sx(from.x);
		const y1 = sy(from.y);
		const x2 = sx(to.x);
		const y2 = sy(to.y);
		const length = Math.hypot(x2 - x1, y2 - y1) || 1;
		return {
			x: (x1 + x2) / 2 + ((y2 - y1) / length) * VECTOR_LABEL_GAP,
			y: (y1 + y2) / 2 - ((x2 - x1) / length) * VECTOR_LABEL_GAP
		};
	}

	function arrowHead(t: Pick<CourbeTrace, 'from' | 'to'>): {
		base: { x: number; y: number };
		points: string;
	} {
		const x1 = sx(t.from.x);
		const y1 = sy(t.from.y);
		const x2 = sx(t.to.x);
		const y2 = sy(t.to.y);
		const length = Math.hypot(x2 - x1, y2 - y1);
		if (length === 0) return { base: { x: x2, y: y2 }, points: '' };
		const ux = (x2 - x1) / length;
		const uy = (y2 - y1) / length;
		const headLength = Math.min(ARROW_LENGTH, length / 2);
		const bx = x2 - ux * headLength;
		const by = y2 - uy * headLength;
		const corners = [
			[x2, y2],
			[bx - uy * ARROW_HALF_WIDTH, by + ux * ARROW_HALF_WIDTH],
			[bx + uy * ARROW_HALF_WIDTH, by - ux * ARROW_HALF_WIDTH]
		];
		return {
			base: { x: bx, y: by },
			points: corners.map(([x, y]) => `${x.toFixed(2)},${y.toFixed(2)}`).join(' ')
		};
	}

	function pointsAttr(points: ScenePoint[]): string {
		return points.map((p) => `${sx(p.x).toFixed(2)},${sy(p.y).toFixed(2)}`).join(' ');
	}

	function baseLetter(label: CourbeLabel): string {
		if (!label.calligraphic) return label.base;
		const upper = label.base.toUpperCase();
		return SCRIPT_HOLES[upper] ?? String.fromCodePoint(0x1d49c + upper.charCodeAt(0) - 65);
	}

	/** Motif des aires hachurées : un identifiant par figure de la page */
	const uid = $props.id();
	const hatchId = `courbe-hachures-${uid}`;

	function areaFill(color: CourbeColor): string {
		return `color-mix(in srgb, ${COLOR_VAR[color]} 22%, transparent)`;
	}
</script>

{#if toPlace && node.spec?.courbeTracee !== undefined}
	<CourbeTracee {node} {answers} {showErrors} class={className} />
{:else if toPlace && node.spec?.construire !== undefined}
	<CourbeConstruire {node} {answers} {showErrors} {showControls} class={className} />
{:else if toPlace}
	<CourbePlacer {node} {answers} {showErrors} {showControls} class={className} />
{:else if scene}
	<figure class="courbe-figure {className}">
		<svg
			role="img"
			aria-label={scene.ariaLabel}
			viewBox="0 0 {width + 2 * PAD + rightExtra} {height + 2 * PAD + bottomExtra}"
			style:max-width="{width + 2 * PAD + rightExtra}px"
			class="courbe-svg"
		>
			<!-- Grille -->
			<g class="courbe-grille" aria-hidden="true">
				{#each scene.grid.xs as x, i (i)}
					<line x1={sx(x)} y1={PAD} x2={sx(x)} y2={PAD + height} />
				{/each}
				{#each scene.grid.ys as y, i (i)}
					<line x1={PAD} y1={sy(y)} x2={PAD + width} y2={sy(y)} />
				{/each}
			</g>

			<!-- Aires sous la courbe -->
			{#each scene.areas as area, i (i)}
				{#if area.hatched}
					<pattern
						id="{hatchId}-{i}"
						width="7"
						height="7"
						patternUnits="userSpaceOnUse"
						patternTransform="rotate(-45)"
					>
						<line
							x1="0"
							y1="0"
							x2="0"
							y2="7"
							stroke-width="2"
							style:stroke={COLOR_VAR[area.color]}
						/>
					</pattern>
				{/if}
				<polygon
					class="courbe-aire"
					points={pointsAttr(area.polygon)}
					style:fill={area.hatched ? `url(#${hatchId}-${i})` : areaFill(area.color)}
					style:stroke={area.hatched ? COLOR_VAR[area.color] : undefined}
				/>
			{/each}

			<!-- Axes, avec une pointe de flèche à chaque extrémité positive -->
			<g class="courbe-axes" aria-hidden="true">
				<line x1={PAD} y1={sy(scene.axes.xAxisY)} x2={PAD + width + 8} y2={sy(scene.axes.xAxisY)} />
				<line
					x1={sx(scene.axes.yAxisX)}
					y1={PAD + height}
					x2={sx(scene.axes.yAxisX)}
					y2={PAD - 8}
					style:stroke={leftAxisColor}
				/>
				<polygon
					points="{PAD + width + 12},{sy(scene.axes.xAxisY)} {PAD + width + 5},{sy(
						scene.axes.xAxisY
					) - 3.5} {PAD + width + 5},{sy(scene.axes.xAxisY) + 3.5}"
				/>
				<polygon
					points="{sx(scene.axes.yAxisX)},{PAD - 12} {sx(scene.axes.yAxisX) - 3.5},{PAD - 5} {sx(
						scene.axes.yAxisX
					) + 3.5},{PAD - 5}"
					style:fill={leftAxisColor}
				/>
			</g>

			<!-- Axe de droite (`droite:`, outil 115) : bord droit du cadre, couleur de sa série -->
			{#if scene.rightAxis}
				{@const right = scene.rightAxis}
				{@const color = COLOR_VAR[right.color]}
				<g class="courbe-axe-droite" aria-hidden="true">
					<line
						x1={PAD + width}
						y1={PAD + height}
						x2={PAD + width}
						y2={PAD - 8}
						style:stroke={color}
					/>
					<polygon
						points="{PAD + width},{PAD - 12} {PAD + width - 3.5},{PAD - 5} {PAD +
							width +
							3.5},{PAD - 5}"
						style:fill={color}
					/>
					{#each right.ticks as tick, i (i)}
						<line
							x1={PAD + width - 3}
							y1={sy(tick.value)}
							x2={PAD + width + 3}
							y2={sy(tick.value)}
							style:stroke={color}
						/>
						<text
							x={PAD + width + RIGHT_LABEL_OFFSET}
							y={sy(tick.value) + 3.5}
							text-anchor="start"
							style:fill={color}>{tick.label}</text
						>
					{/each}
				</g>
				{#if axisTitles?.droite}
					<text
						class="courbe-titre-axe"
						x={PAD + width + rightExtra}
						y={PAD - 13}
						text-anchor="end"
						style:fill={color}>{axisTitles.droite}</text
					>
				{/if}
			{/if}

			<!-- Titres des axes (`axes:`), au bout de chaque axe -->
			{#if axisTitles?.x}
				<text
					class="courbe-titre-axe"
					x={PAD + width}
					y={sy(scene.axes.xAxisY) - 7}
					text-anchor="end">{axisTitles.x}</text
				>
			{/if}
			{#if axisTitles?.y}
				<!-- Axe y dans la moitié droite (fenêtre toute négative) : titre à sa gauche, sinon il sort du cadre -->
				{@const yAxisRight = sx(scene.axes.yAxisX) > PAD + width / 2}
				<text
					class="courbe-titre-axe"
					x={sx(scene.axes.yAxisX) + (yAxisRight ? -8 : 8)}
					y={PAD - 13}
					text-anchor={yAxisRight ? 'end' : 'start'}
					style:fill={leftAxisColor}>{axisTitles.y}</text
				>
			{/if}

			<!-- Graduations -->
			<g class="courbe-graduations" aria-hidden="true">
				{#each scene.ticks.x as tick, i (i)}
					<line
						x1={sx(tick.value)}
						y1={sy(scene.axes.xAxisY) - 3}
						x2={sx(tick.value)}
						y2={sy(scene.axes.xAxisY) + 3}
					/>
				{/each}
				{#each scene.ticks.y as tick, i (i)}
					<line
						x1={sx(scene.axes.yAxisX) - 3}
						y1={sy(tick.value)}
						x2={sx(scene.axes.yAxisX) + 3}
						y2={sy(tick.value)}
						style:stroke={leftAxisColor}
					/>
				{/each}
			</g>

			<!-- Asymptotes données -->
			{#each scene.asymptotes as a, i (i)}
				<line
					class="courbe-asymptote"
					x1={sx(a.from.x)}
					y1={sy(a.from.y)}
					x2={sx(a.to.x)}
					y2={sy(a.to.y)}
				/>
			{/each}

			<!-- Courbes -->
			{#each scene.curves as curve, c (c)}
				{#each curve.polylines as poly, i (i)}
					<polyline
						class="courbe-trace"
						class:pointille={curve.dashed}
						points={pointsAttr(poly)}
						style:stroke={COLOR_VAR[curve.color]}
					/>
				{/each}
			{/each}

			<!-- Courbe de données (`données:`) : ligne brisée, un disque par point -->
			{#each scene.data.polylines as poly, i (i)}
				<polyline
					class="courbe-donnees"
					points={pointsAttr(poly)}
					style:stroke={COLOR_VAR[scene.dataColor]}
				/>
			{/each}
			{#if scene.rightAxis}
				{@const right = scene.rightAxis}
				{#each right.polylines as poly, i (i)}
					<polyline
						class="courbe-donnees courbe-donnees-droite"
						points={pointsAttr(poly)}
						style:stroke={COLOR_VAR[right.color]}
					/>
				{/each}
			{/if}

			<!-- Escaliers : droite y = x, relation, rappels, escalier, rangs u_k -->
			{#each scene.sequences as seq, s (s)}
				{#if seq.staircase}
					{#each seq.staircase.diagonal as poly, i (i)}
						<polyline class="courbe-diagonale" points={pointsAttr(poly)} />
					{/each}
					{#each seq.staircase.curve as poly, i (i)}
						<polyline
							class="courbe-relation"
							points={pointsAttr(poly)}
							style:stroke={COLOR_VAR[seq.staircase.relationColor]}
						/>
					{/each}
					{#each seq.staircase.guides as g, i (i)}
						<line
							class="courbe-rappel"
							x1={sx(g.from.x)}
							y1={sy(g.from.y)}
							x2={sx(g.to.x)}
							y2={sy(g.to.y)}
							style:stroke={COLOR_VAR[seq.color]}
						/>
					{/each}
					{#each seq.staircase.steps as poly, i (i)}
						<polyline
							class="courbe-escalier"
							points={pointsAttr(poly)}
							style:stroke={COLOR_VAR[seq.color]}
						/>
					{/each}
					{#each seq.staircase.termLabels as l, i (i)}
						<text
							class="courbe-rang"
							x={sx(l.x)}
							y={sy(scene.axes.xAxisY) + RANK_OFFSET}
							text-anchor="middle"
							style:fill={COLOR_VAR[seq.color]}
							>{seq.name}<tspan class="courbe-indice" dy="3">{l.n}</tspan></text
						>
					{/each}
				{/if}
			{/each}

			<!-- Tangentes : droite en pointillés, point de contact -->
			{#each scene.tangents as t, k (k)}
				{#each t.line as poly, i (i)}
					<polyline
						class="courbe-tangente"
						points={pointsAttr(poly)}
						style:stroke={COLOR_VAR[t.color]}
					/>
				{/each}
			{/each}

			<!-- Nombres des axes, par-dessus les tracés : leur contour couleur du fond les garde lisibles -->
			<g class="courbe-nombres" aria-hidden="true">
				{#each scene.ticks.x as tick, i (i)}
					<!-- Courbe de données sous 0 : le nombre sous le cadre, le trait sur l'axe (outil 116) -->
					<text x={sx(tick.value)} y={sy(scene.axes.xLabelsY) + 13} text-anchor="middle">
						{tick.label}
					</text>
				{/each}
				{#each scene.ticks.y as tick, i (i)}
					<text
						x={sx(scene.axes.yAxisX) - 5}
						y={sy(tick.value) + 3.5}
						text-anchor="end"
						style:fill={leftAxisColor}
					>
						{tick.label}
					</text>
				{/each}
				{#if scene.originVisible}
					<text x={sx(0) - 5} y={sy(0) + 13} text-anchor="end">O</text>
				{/if}
			</g>

			<!-- Disques des tracés : après les nombres des axes, qui les couvriraient -->
			{#each scene.data.marks as p, i (i)}
				<circle
					class="courbe-donnee"
					cx={sx(p.x)}
					cy={sy(p.y)}
					r="3"
					style:fill={COLOR_VAR[scene.dataColor]}
				/>
			{/each}
			{#if scene.rightAxis}
				{@const right = scene.rightAxis}
				{#each right.marks as p, i (i)}
					<circle
						class="courbe-donnee courbe-donnee-droite"
						cx={sx(p.x)}
						cy={sy(p.y)}
						r="3"
						style:fill={COLOR_VAR[right.color]}
					/>
				{/each}
			{/if}
			{#each scene.sequences as seq, s (s)}
				{#if seq.staircase?.start}
					<!-- Escalier à construire : u₀ marqué sur l'axe -->
					<circle
						class="courbe-depart"
						cx={sx(seq.staircase.start.x)}
						cy={sy(seq.staircase.start.y)}
						r="3.5"
						style:fill={COLOR_VAR[seq.color]}
					/>
				{/if}
			{/each}
			{#each scene.tangents as t, k (k)}
				<circle
					class="courbe-contact"
					cx={sx(t.point.x)}
					cy={sy(t.point.y)}
					r="3"
					style:fill={COLOR_VAR[t.color]}
				/>
			{/each}

			<!-- Bornes du domaine : disque plein (incluse) ou vide (exclue) -->
			{#each scene.endpoints as e, i (i)}
				<circle
					class="courbe-borne"
					class:ouverte={e.open}
					cx={sx(e.x)}
					cy={sy(e.y)}
					r="3.5"
					style:stroke={COLOR_VAR[e.color]}
					style:fill={e.open ? 'var(--color-background)' : COLOR_VAR[e.color]}
				/>
			{/each}

			<!-- Termes des suites : un disque par terme, points non reliés -->
			{#each scene.sequences as seq, s (s)}
				{#each seq.terms as t, i (i)}
					<circle
						class="courbe-terme"
						cx={sx(t.x)}
						cy={sy(t.y)}
						r="3"
						style:fill={COLOR_VAR[seq.color]}
					/>
				{/each}
			{/each}

			<!-- Points nommés -->
			{#each scene.points as p, i (i)}
				{@const dir = labelDirection(p.corner)}
				{@const name = svgTextPlacement(
					sx(p.x) + dir.ux * POINT_NAME_GAP,
					sy(p.y) - dir.uy * POINT_NAME_GAP,
					dir,
					POINT_NAME_SIZE
				)}
				<circle class="courbe-point" cx={sx(p.x)} cy={sy(p.y)} r="2.75" />
				<text
					class="courbe-point-nom"
					class:contour={p.halo}
					x={name.x}
					y={name.y}
					text-anchor={name.anchor}>{p.name}</text
				>
			{/each}

			<!-- Vecteurs donnés (`vecteurs:`) : flèche, nom près du milieu -->
			{#each scene.vectors as v, i (i)}
				{@const head = arrowHead(v)}
				{@const label = vectorLabelAt(v.from, v.to)}
				<g class="courbe-fleche courbe-vecteur-donne">
					<line
						class="courbe-trace"
						x1={sx(v.from.x)}
						y1={sy(v.from.y)}
						x2={head.base.x}
						y2={head.base.y}
					/>
					<polygon points={head.points} stroke-linejoin="round" />
				</g>
				{#if v.name !== ''}
					<text
						class="courbe-point-nom courbe-vecteur-nom"
						x={label.x}
						y={label.y}
						text-anchor="middle"
						dominant-baseline="middle">{v.name}</text
					>
				{/if}
			{/each}

			<!-- Droites tracées (droite à tracer) et flèches (vecteur à tracer) -->
			{#each shownTraces as t, i (i)}
				{#if t.arrow}
					{@const head = arrowHead(t)}
					<g
						class="courbe-fleche"
						style:stroke={COLOR_VAR[t.color]}
						style:fill={COLOR_VAR[t.color]}
					>
						<line
							class="courbe-trace"
							class:pointille={t.dashed}
							x1={sx(t.from.x)}
							y1={sy(t.from.y)}
							x2={head.base.x}
							y2={head.base.y}
						/>
						<polygon points={head.points} stroke-linejoin="round" />
					</g>
				{:else}
					<line
						class="courbe-trace"
						class:pointille={t.dashed}
						x1={sx(t.from.x)}
						y1={sy(t.from.y)}
						x2={sx(t.to.x)}
						y2={sy(t.to.y)}
						style:stroke={COLOR_VAR[t.color]}
					/>
				{/if}
			{/each}

			<!-- Points posés (repère à points à placer) -->
			{#each shownMarks as m, i (i)}
				<circle
					class="courbe-pose"
					cx={sx(m.x)}
					cy={sy(m.y)}
					r="4.5"
					style:fill={COLOR_VAR[m.color]}
				/>
				{#if m.name !== ''}
					<text
						class="courbe-pose-nom"
						x={sx(m.x) + 7}
						y={sy(m.y) - 7}
						style:fill={COLOR_VAR[m.color]}>{m.name}</text
					>
				{/if}
			{/each}

			<!-- Noms des courbes -->
			{#each scene.curveLabels as l, i (i)}
				<text
					class="courbe-nom"
					x={sx(l.x) + 6}
					y={sy(l.y) + (l.below ? 14 : -6)}
					style:fill={COLOR_VAR[l.color]}
					>{baseLetter(l.label)}{#if l.label.sub}<tspan class="courbe-indice" dy="4"
							>{l.label.sub}</tspan
						>{/if}</text
				>
			{/each}
		</svg>

		{#if errorsVisible && warnings.length > 0}
			<ul class="mt-1 text-xs text-warning">
				{#each warnings as w, i (i)}
					<li>{w.message}</li>
				{/each}
			</ul>
		{/if}
	</figure>
{:else if errorsVisible}
	<div
		class="courbe-erreur rounded-md border border-destructive p-3 text-sm text-foreground {className}"
	>
		<p class="font-medium text-destructive">Bloc courbe : figure non dessinée</p>
		<ul class="mt-1 list-disc pl-5">
			{#each shownErrors as e, i (i)}
				<li>{e.message}</li>
			{/each}
		</ul>
	</div>
{:else}
	<div
		class="courbe-indisponible rounded-md border border-dashed border-border p-3 text-center text-sm text-muted-foreground {className}"
	>
		Figure indisponible
	</div>
{/if}

<style>
	.courbe-figure {
		margin: 0.5rem 0;
	}

	.courbe-svg {
		display: block;
		width: 100%;
		height: auto;
		margin: 0 auto;
		font-family: inherit;
	}

	.courbe-grille line {
		stroke: var(--color-border);
		stroke-width: 0.75;
	}

	.courbe-axes line {
		stroke: var(--color-foreground);
		stroke-width: 1.1;
	}

	.courbe-axes polygon {
		fill: var(--color-foreground);
	}

	.courbe-graduations line {
		stroke: var(--color-foreground);
		stroke-width: 1;
	}

	.courbe-nombres text {
		fill: var(--color-foreground);
		font-size: 10px;
	}

	/* Contour couleur du fond, sous le texte : interrompt les tracés qui passent dessous */
	.courbe-nombres text,
	.courbe-point-nom.contour {
		stroke: var(--color-background);
		stroke-width: 3px;
		stroke-linejoin: round;
		paint-order: stroke;
	}

	/* Axe de droite (outil 115) : couleur de sa série en ligne (style:), tailles des graduations */
	.courbe-axe-droite line {
		stroke-width: 1.1;
	}

	.courbe-axe-droite text {
		font-size: 10px;
	}

	.courbe-asymptote {
		stroke: var(--color-muted-foreground);
		stroke-width: 1.2;
		stroke-dasharray: 5 4;
	}

	.courbe-trace {
		fill: none;
		stroke-width: 2;
		stroke-linejoin: round;
		stroke-linecap: round;
	}

	.courbe-donnees {
		fill: none;
		stroke-width: 2;
		stroke-linejoin: round;
		stroke-linecap: round;
	}

	.courbe-trace.pointille {
		stroke-dasharray: 6 4;
	}

	.courbe-vecteur-donne {
		stroke: var(--color-foreground);
		fill: var(--color-foreground);
	}

	.courbe-diagonale {
		fill: none;
		stroke: var(--color-muted-foreground);
		stroke-width: 1.2;
		stroke-dasharray: 5 4;
	}

	.courbe-relation {
		fill: none;
		stroke: var(--color-foreground);
		stroke-width: 2;
		stroke-linejoin: round;
	}

	.courbe-rappel {
		stroke-width: 1;
		stroke-dasharray: 2 3;
	}

	.courbe-escalier {
		fill: none;
		stroke-width: 1.6;
		stroke-linejoin: round;
	}

	.courbe-rang {
		font-size: 11px;
		font-style: italic;
	}

	.courbe-tangente {
		fill: none;
		stroke-width: 1.4;
		stroke-dasharray: 6 4;
	}

	.courbe-borne {
		stroke-width: 1.5;
	}

	.courbe-point {
		fill: var(--color-foreground);
	}

	.courbe-point-nom {
		fill: var(--color-foreground);
		font-size: 12px;
		font-style: italic;
	}

	.courbe-titre-axe {
		fill: var(--color-foreground);
		font-size: 11px;
	}

	.courbe-trace {
		stroke-width: 2;
		stroke-linecap: round;
	}

	.courbe-pose {
		stroke: var(--color-background);
		stroke-width: 1.25;
	}

	.courbe-pose-nom {
		font-size: 13px;
		font-style: italic;
		font-weight: 600;
	}

	.courbe-nom {
		font-size: 13px;
		font-style: italic;
	}

	.courbe-indice {
		font-size: 9px;
	}
</style>
