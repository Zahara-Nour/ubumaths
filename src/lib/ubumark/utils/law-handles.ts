/**
 * Les poignées de l'aire d'une loi (chantier lois-post-bac, L1g ; phase 0 :
 * `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot1.md` § 6g, validée le 2026-12-06).
 *
 * Sous la ligne d'une loi suivie d'une probabilité (`.normale Y 0 1 P(1 ⩽ Y ⩽ 2)`),
 * chaque borne de la PREMIÈRE probabilité (celle de l'aire) reçoit une poignée :
 * la glisser change l'aire (ou les bâtons comptés) et la probabilité écrite sous
 * le dessin, comme si on avait tapé l'événement. Le dessin seul change (Q-G-1) :
 * la ligne tapée reste telle quelle.
 *
 * Module pur : la forme de l'événement, les positions permises, le geste
 * (aimantation, une poignée qui ne passe pas l'autre), l'événement réécrit, sa
 * probabilité, l'aire et les bâtons à montrer. Les poignées ne sont posées que
 * par les commandes de loi (`law-commands.ts`) : jamais dans une fiche, un
 * exercice ou un PDF (Q-L1-6).
 *
 * @module ubumark/utils/law-handles
 */

import { parseStatChartContent } from '#lib/ubumark/parser/stat-chart-parser.ts';
import {
	buildStatChartScene,
	type BarScene,
	type DensityScene,
	type LawScene,
	type ScenePoint
} from './stat-chart-scene';

// =============================================================================
// Types
// =============================================================================

/** L'événement de l'aire, ses bornes en nombres */
export type HandleEvent =
	/** `P(a ⩽ X < b)` */
	| {
			readonly kind: 'between';
			readonly lowOp: '⩽' | '<';
			readonly highOp: '⩽' | '<';
	  }
	/** `P(X > a)`, `P(X ⩾ a)` */
	| { readonly kind: 'above'; readonly op: '>' | '⩾' }
	/** `P(X ⩽ b)`, `P(X < b)` */
	| { readonly kind: 'below'; readonly op: '⩽' | '<' }
	/** `P(X = k)`, loi discrète */
	| { readonly kind: 'point' }
	/**
	 * `P(|X − m| ⩽ a)` : deux poignées en miroir autour de m ; `shift` : ce qui
	 * suit la variable entre les barres, tel qu'écrit (`''`, `' - 2'`, `' + 2'`)
	 */
	| {
			readonly kind: 'absolute';
			readonly center: number;
			readonly shift: string;
			readonly op: '⩽' | '<' | '>' | '⩾';
	  };

/** Les positions où une poignée s'arrête */
export type HandleStops =
	/** Loi à densité : un pas rond, de `min` à `max` ; `magnet` : l'écart d'aimantation aux entiers */
	| {
			readonly kind: 'grid';
			readonly step: number;
			readonly min: number;
			readonly max: number;
			readonly magnet: number;
	  }
	/** Loi discrète : les valeurs des bâtons dessinés */
	| { readonly kind: 'values'; readonly values: readonly number[] };

export interface LawHandles {
	/** La tête de la loi de la ligne (`Y ~ N(0 ; 1)`), pour calculer comme `P(…)` tapé */
	readonly head: string;
	readonly variable: string;
	readonly event: HandleEvent;
	/**
	 * Les nombres de l'événement, tels qu'écrits au départ : `between` [a ; b],
	 * `above` [a], `below` [b], `point` [k], `absolute` [rayon]
	 */
	readonly start: readonly number[];
	/** Pour chaque nombre de `start` : se glisse-t-il (dans le dessin) ? */
	readonly movable: readonly boolean[];
	readonly stops: HandleStops;
}

/** Une poignée dessinée : le nombre qu'elle règle (`index`), sa place, son nom */
export interface HandleMark {
	readonly index: number;
	readonly x: number;
	/** `left` / `right` : les deux poignées d'une valeur absolue */
	readonly role: 'low' | 'high' | 'point' | 'left' | 'right';
	/** « borne gauche », « borne droite », « valeur » */
	readonly name: string;
}

/** Une touche du clavier sur une poignée */
export type HandleKey = 'previous' | 'next' | 'previous-page' | 'next-page' | 'first' | 'last';

// =============================================================================
// Constantes
// =============================================================================

/** Un nombre tel que l'écrit `eventText` (`law-commands.ts`) : moins ASCII, virgule ou point */
const N = String.raw`-?\d+(?:[.,]\d+)?`;
const S = ' ?';
const BETWEEN = new RegExp(`^P\\(${S}(${N})${S}(⩽|<)${S}([A-Z])${S}(⩽|<)${S}(${N})${S}\\)$`);
const ONE_SIDE = new RegExp(`^P\\(${S}([A-Z])${S}(⩽|<|>|⩾|=)${S}(${N})${S}\\)$`);
const ABSOLUTE = new RegExp(
	`^P\\(${S}\\|${S}([A-Z])((?:${S}[-+]${S}\\d+(?:[.,]\\d+)?)?)${S}\\|${S}(⩽|<|>|⩾)${S}(${N})${S}\\)$`
);

/**
 * Aimantation aux entiers : en deçà de cette part de la largeur du dessin. Plus
 * faible que celle du curseur (1,5 %) : sur N(0 ; 1), 1,96 doit rester à portée
 * du doigt (0,4 % de 8 = 0,032).
 */
const INTEGER_MAGNET = 0.004;
/** Le pas : la puissance de 10 la plus proche du millième de la largeur (§ 6g) */
const STEP_SHARE = 1000;
/** Page haut / bas : dix pas */
const PAGE = 10;

// =============================================================================
// Fonctions — construction
// =============================================================================

/**
 * Les poignées de l'aire d'une ligne de loi, ou `undefined` : pas de dessin,
 * deux lois superposées, un événement sans poignée (conditionnelle, quantile,
 * `P(Y = 1)` d'une loi à densité), ou aucune borne dans le dessin.
 * `event` : la première probabilité de la ligne, écrite par `eventText`.
 */
export function lawHandlesFor(
	head: string,
	event: string,
	scene: LawScene
): LawHandles | undefined {
	const parsed = parseHandleEvent(event, scene.variable);
	if (parsed === null) return undefined;
	const density = scene.densityChart;
	const bars = scene.chart;
	let stops: HandleStops;
	if (density !== undefined) {
		if (density.second !== undefined || parsed.event.kind === 'point') return undefined;
		stops = gridOf(density);
	} else if (bars !== undefined) {
		if (bars.overlay !== undefined || bars.bars.some((bar) => bar.series === 1)) return undefined;
		stops = { kind: 'values', values: bars.bars.map((bar) => barValue(bar.label)) };
	} else {
		return undefined;
	}
	const movable =
		parsed.event.kind === 'absolute'
			? [radiiOf(stops, parsed.event.center).includes(parsed.start[0])]
			: parsed.start.map((x) => isStop(stops, x));
	if (!movable.some(Boolean)) return undefined;
	return {
		head,
		variable: scene.variable,
		event: parsed.event,
		start: parsed.start,
		movable,
		stops
	};
}

/** La forme de l'événement et ses nombres ; null : pas de poignée pour lui */
export function parseHandleEvent(
	text: string,
	variable: string
): { event: HandleEvent; start: number[] } | null {
	const between = BETWEEN.exec(text);
	if (between) {
		const [, low, lowOp, v, highOp, high] = between;
		if (v !== variable) return null;
		return {
			event: { kind: 'between', lowOp: lowOp as '⩽' | '<', highOp: highOp as '⩽' | '<' },
			start: [numberOf(low), numberOf(high)]
		};
	}
	const one = ONE_SIDE.exec(text);
	if (one) {
		const [, v, op, x] = one;
		if (v !== variable) return null;
		const event: HandleEvent =
			op === '='
				? { kind: 'point' }
				: op === '>' || op === '⩾'
					? { kind: 'above', op }
					: { kind: 'below', op: op as '⩽' | '<' };
		return { event, start: [numberOf(x)] };
	}
	const absolute = ABSOLUTE.exec(text);
	if (absolute) {
		const [, v, shiftText, op, radius] = absolute;
		if (v !== variable) return null;
		const shift = shiftText.replace(/\s+/g, '');
		const offset = shift === '' ? 0 : numberOf(shift.slice(1));
		const r = numberOf(radius);
		if (r < 0) return null;
		return {
			event: {
				kind: 'absolute',
				center: shift.startsWith('+') ? -offset : offset,
				shift: shift === '' ? '' : ` ${shift[0]} ${shift.slice(1)}`,
				op: op as '⩽' | '<' | '>' | '⩾'
			},
			start: [r]
		};
	}
	return null;
}

/** Les positions d'une loi à densité : le pas rond, aligné, dans le cadre du dessin */
function gridOf(density: DensityScene): HandleStops {
	const width = density.xMax - density.xMin;
	const step = 10 ** Math.round(Math.log10(width / STEP_SHARE));
	return {
		kind: 'grid',
		step,
		min: rounded(Math.ceil(density.xMin / step - 1e-9) * step),
		max: rounded(Math.floor(density.xMax / step + 1e-9) * step),
		magnet: INTEGER_MAGNET * width
	};
}

/** Les rayons permis autour de `center` : les deux poignées restent dans le dessin */
function radiiOf(stops: HandleStops, center: number): number[] {
	if (stops.kind === 'values') {
		const values = new Set(stops.values);
		return stops.values
			.filter((v) => v >= center && values.has(rounded(2 * center - v)))
			.map((v) => rounded(v - center));
	}
	const reach = Math.min(center - stops.min, stops.max - center);
	if (reach < 0) return [];
	const count = Math.floor(reach / stops.step + 1e-9);
	return Array.from({ length: count + 1 }, (_, k) => rounded(k * stops.step));
}

// =============================================================================
// Fonctions — le geste
// =============================================================================

/** Les poignées à dessiner pour ces nombres (celles qui se glissent seulement) */
export function handleMarks(handles: LawHandles, values: readonly number[]): HandleMark[] {
	const event = handles.event;
	const marks: HandleMark[] = [];
	if (event.kind === 'absolute') {
		if (!handles.movable[0]) return [];
		const r = values[0];
		marks.push(
			{ index: 0, x: rounded(event.center - r), role: 'left', name: 'borne gauche' },
			{ index: 0, x: rounded(event.center + r), role: 'right', name: 'borne droite' }
		);
		return marks;
	}
	values.forEach((x, index) => {
		if (!handles.movable[index]) return;
		const role =
			event.kind === 'point'
				? 'point'
				: event.kind === 'between'
					? index === 0
						? 'low'
						: 'high'
					: event.kind === 'above'
						? 'low'
						: 'high';
		const name = role === 'point' ? 'valeur' : role === 'low' ? 'borne gauche' : 'borne droite';
		marks.push({ index, x, role, name });
	});
	return marks;
}

/**
 * Les nombres de poignées laissées ailleurs, gardés pour une autre loi du même
 * événement (L1h : la loi suit un curseur, les poignées restent où on les a
 * mises) ; chaque nombre qui ne se glisse plus, ou sort du dessin, revient à
 * celui de l'événement écrit
 */
export function keptHandleValues(handles: LawHandles, previous: readonly number[]): number[] {
	if (previous.length !== handles.start.length) return [...handles.start];
	const event = handles.event;
	const inside = (x: number): boolean => {
		const stops = handles.stops;
		return stops.kind === 'grid'
			? x >= stops.min - 1e-9 && x <= stops.max + 1e-9
			: stops.values.includes(x);
	};
	return previous.map((x, i) => {
		if (!handles.movable[i]) return handles.start[i];
		const kept =
			event.kind === 'absolute'
				? x >= 0 && inside(rounded(event.center - x)) && inside(rounded(event.center + x))
				: inside(x);
		return kept ? x : handles.start[i];
	});
}

/**
 * La poignée `mark` glissée en x (unité de la loi) : aimantée aux entiers quand
 * on passe près (loi à densité), posée sur la position permise la plus proche,
 * arrêtée par l'autre poignée et par les bords du dessin.
 */
export function moveHandle(
	handles: LawHandles,
	values: readonly number[],
	mark: HandleMark,
	x: number
): number[] {
	return placeHandle(handles, values, mark, x, true);
}

/** Une touche sur la poignée `mark` : un pas, dix pas, ou jusqu'au bord */
export function stepHandle(
	handles: LawHandles,
	values: readonly number[],
	mark: HandleMark,
	key: HandleKey
): number[] {
	const stops = handles.stops;
	let target: number;
	if ((key === 'first' || key === 'last') && handles.event.kind === 'absolute') {
		// En miroir : vers l'extérieur, le bord du dessin ; vers l'intérieur, le centre (rayon 0)
		const outward = (mark.role === 'left') === (key === 'first');
		const edge =
			mark.role === 'left'
				? stops.kind === 'grid'
					? stops.min
					: stops.values[0]
				: stops.kind === 'grid'
					? stops.max
					: stops.values[stops.values.length - 1];
		target = outward ? edge : handles.event.center;
	} else if (key === 'first' || key === 'last') {
		target =
			stops.kind === 'grid'
				? key === 'first'
					? stops.min
					: stops.max
				: key === 'first'
					? stops.values[0]
					: stops.values[stops.values.length - 1];
	} else {
		const count = key === 'previous-page' || key === 'next-page' ? PAGE : 1;
		const direction = key === 'previous' || key === 'previous-page' ? -1 : 1;
		if (stops.kind === 'grid') {
			// Depuis une borne écrite hors du pas (1,955) : le premier pas dans le sens voulu
			const k = mark.x / stops.step;
			const from = direction > 0 ? Math.floor(k + 1e-9) : Math.ceil(k - 1e-9);
			target = rounded((from + direction * count) * stops.step);
			target = Math.min(Math.max(target, stops.min), stops.max);
		} else {
			const positions = stops.values;
			let at = positions.findIndex((v) => v >= mark.x - 1e-9);
			if (at === -1) at = positions.length - 1;
			if (direction < 0 && positions[at] > mark.x + 1e-9) at -= 1;
			const index = Math.min(Math.max(at + direction * count, 0), positions.length - 1);
			target = positions[index];
		}
	}
	return placeHandle(handles, values, mark, target, false);
}

function placeHandle(
	handles: LawHandles,
	values: readonly number[],
	mark: HandleMark,
	x: number,
	magnet: boolean
): number[] {
	const event = handles.event;
	const stops = handles.stops;
	if (event.kind === 'absolute') {
		const radii = radiiOf(stops, event.center);
		if (radii.length === 0) return [...values];
		const snapped = magnet ? magnetized(stops, x) : x;
		return [nearest(radii, Math.abs(snapped - event.center))];
	}
	let target = magnet ? magnetized(stops, x) : x;
	target = snappedToStop(stops, target);
	const next = [...values];
	if (event.kind === 'between') {
		target = mark.index === 0 ? Math.min(target, values[1]) : Math.max(target, values[0]);
	}
	next[mark.index] = target;
	return next;
}

/** Aimanté à l'entier le plus proche s'il est à moins de `magnet` (loi à densité) */
function magnetized(stops: HandleStops, x: number): number {
	if (stops.kind !== 'grid') return x;
	const integer = Math.round(x);
	return Math.abs(x - integer) < stops.magnet && integer >= stops.min && integer <= stops.max
		? integer
		: x;
}

/** La position permise la plus proche de x */
function snappedToStop(stops: HandleStops, x: number): number {
	if (stops.kind === 'values') return nearest(stops.values, x);
	const k = Math.round(x / stops.step);
	return Math.min(Math.max(rounded(k * stops.step), stops.min), stops.max);
}

function nearest(candidates: readonly number[], x: number): number {
	let best = candidates[0];
	for (const c of candidates) if (Math.abs(c - x) < Math.abs(best - x)) best = c;
	return best;
}

function isStop(stops: HandleStops, x: number): boolean {
	if (stops.kind === 'values') return stops.values.includes(x);
	return x >= stops.min - 1e-9 && x <= stops.max + 1e-9;
}

// =============================================================================
// Fonctions — ce qui s'écrit et se dessine
// =============================================================================

/** L'événement réécrit avec ces nombres, comme l'élève le taperait (`P(1,25 ⩽ Y ⩽ 2)`) */
export function handleEventText(handles: LawHandles, values: readonly number[]): string {
	const v = handles.variable;
	const event = handles.event;
	const w = (x: number) => writtenNumber(x);
	switch (event.kind) {
		case 'between':
			return `P(${w(values[0])} ${event.lowOp} ${v} ${event.highOp} ${w(values[1])})`;
		case 'above':
			return `P(${v} ${event.op} ${w(values[0])})`;
		case 'below':
			return `P(${v} ${event.op} ${w(values[0])})`;
		case 'point':
			return `P(${v} = ${w(values[0])})`;
		case 'absolute':
			return `P(|${v}${event.shift}| ${event.op} ${w(values[0])})`;
	}
}

/**
 * La ligne de la probabilité, écrite comme `P(…)` tapé seul après la loi
 * (`lawEvent`, même bloc ```loi) : « P(1,25 ⩽ Y ⩽ 2) ≈ 0,083 » ; null si le
 * bloc refuse (ne devrait pas arriver : les nombres restent dans le dessin).
 */
export function handleProbability(handles: LawHandles, values: readonly number[]): string | null {
	const event = handleEventText(handles, values);
	const node = parseStatChartContent(
		'loi',
		[handles.head, 'indicateurs: aucun', `probabilités: ${event}`].join('\n')
	);
	if (node.spec === null) return null;
	const scene = buildStatChartScene(node.spec, { locale: 'fr' });
	return scene.indicators.at(-1) ?? null;
}

/** Le nombre x appartient-il à l'événement ? (bâtons comptés) */
export function inHandleEvent(handles: LawHandles, values: readonly number[], x: number): boolean {
	const event = handles.event;
	const eps = 1e-9;
	switch (event.kind) {
		case 'between': {
			const [a, b] = values;
			const lowOk = event.lowOp === '⩽' ? x >= a - eps : x > a + eps;
			const highOk = event.highOp === '⩽' ? x <= b + eps : x < b - eps;
			return lowOk && highOk;
		}
		case 'above':
			return event.op === '⩾' ? x >= values[0] - eps : x > values[0] + eps;
		case 'below':
			return event.op === '⩽' ? x <= values[0] + eps : x < values[0] - eps;
		case 'point':
			return Math.abs(x - values[0]) < eps;
		case 'absolute': {
			const d = Math.abs(x - event.center);
			const r = values[0];
			const inside = event.op === '⩽' || event.op === '>' ? d <= r + eps : d < r - eps;
			return event.op === '⩽' || event.op === '<' ? inside : !inside;
		}
	}
}

/** Les bâtons, ceux de l'événement en couleur, les autres en gris */
export function handleBars(
	chart: BarScene,
	handles: LawHandles,
	values: readonly number[]
): BarScene {
	return {
		...chart,
		bars: chart.bars.map((bar) => ({
			...bar,
			highlighted: inHandleEvent(handles, values, barValue(bar.label)),
			mark: undefined
		}))
	};
}

/** La courbe, l'aire de l'événement à ces nombres (les deux queues pour `P(|Y| > a)`) */
export function handleDensity(
	density: DensityScene,
	handles: LawHandles,
	values: readonly number[]
): DensityScene {
	const event = handles.event;
	let pieces: [number, number][];
	switch (event.kind) {
		case 'between':
			pieces = [[values[0], values[1]]];
			break;
		case 'above':
			pieces = [[values[0], Infinity]];
			break;
		case 'below':
			pieces = [[-Infinity, values[0]]];
			break;
		case 'point':
			pieces = [];
			break;
		case 'absolute': {
			const [low, high] = [event.center - values[0], event.center + values[0]];
			pieces =
				event.op === '⩽' || event.op === '<'
					? [[low, high]]
					: [
							[-Infinity, low],
							[high, Infinity]
						];
		}
	}
	const area: ScenePoint[] = [];
	for (const [from, to] of pieces) area.push(...areaBetween(density, from, to));
	return { ...density, area: area.length > 0 ? area : null, quantile: undefined };
}

/** L'aire sous la courbe de `from` à `to`, coupée au cadre ; vide si elle est nulle */
export function areaBetween(density: DensityScene, from: number, to: number): ScenePoint[] {
	const points = density.points;
	const left = Math.max(from, density.xMin);
	const right = Math.min(to, density.xMax);
	if (points.length === 0 || !(right > left)) return [];
	// Les points posés pile sur une borne restent tous (saut de la loi uniforme)
	const area: ScenePoint[] = [{ x: left, y: 0 }];
	if (!points.some((p) => p.x === left)) area.push({ x: left, y: heightAt(density, left) });
	for (const point of points) {
		if (point.x >= left && point.x <= right) area.push(point);
	}
	if (!points.some((p) => p.x === right)) area.push({ x: right, y: heightAt(density, right) });
	area.push({ x: right, y: 0 });
	return area;
}

/** La hauteur de la courbe dessinée en x (interpolée ; haut du cadre avant une courbe coupée) */
function heightAt(density: DensityScene, x: number): number {
	const points = density.points;
	if (x < points[0].x) return points[0].y;
	for (let i = 1; i < points.length; i++) {
		const [before, point] = [points[i - 1], points[i]];
		if (x <= point.x && point.x > before.x) {
			return before.y + ((point.y - before.y) * (x - before.x)) / (point.x - before.x);
		}
	}
	return points[points.length - 1].y;
}

/** Une étiquette de bâton (« −2 », « 3 », « 1 000 ») en nombre */
export function barValue(label: string): number {
	return Number(label.replace('−', '-').replace(',', '.').replace(/\s/g, ''));
}

/** « 1,25 », « -0,5 » : ce qu'on tape (moins ASCII, virgule décimale) */
function writtenNumber(x: number): string {
	const kept = rounded(x);
	return String(kept === 0 ? 0 : kept).replace('.', ',');
}

function numberOf(text: string): number {
	return Number(text.replace(',', '.'));
}

function rounded(x: number): number {
	return Number(x.toPrecision(12));
}
