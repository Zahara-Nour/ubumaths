/**
 * Zéros, extremums et intersections d'une courbe, fonction par morceaux
 * comprise (V313, phase 0 validée par David le 2026-12-26).
 *
 * Le registre ne relit pas `{ … si … }` : la vue Graphe lui pose la question
 * de CHAQUE morceau, sa formule seule, entre deux coupures (comme `.solve` le
 * fait pour une fonction par morceaux de l'Atelier). Il reste la source des
 * réponses (ADR 0049). Ce module découpe, puis juge les coupures :
 *
 * - un point trouvé ENTRE deux coupures est gardé tel quel ;
 * - À une coupure a, seule compte f(a), la valeur prise (le rond plein) : zéro
 *   si f(a) = 0 ; minimum (maximum) si elle est plus basse (plus haute) que la
 *   courbe juste à gauche et juste à droite, saut ou pas (réponse A). Un saut
 *   par-dessus l'axe n'est donc pas un zéro, et un bout de courbe que f
 *   n'atteint pas (rond vide) n'est jamais marqué. f définie d'un seul côté :
 *   rien, comme au bord d'un intervalle.
 *
 * Une expression sans morceaux passe telle quelle.
 *
 * @module grapheur/piecewise-points
 */

import type { MathNode } from '#lib/mathAST/types.ts';
import type { Viewport } from './types';
import {
	CUT_PROBE,
	exactPiecewiseCuts,
	findNodes,
	isPiecewise,
	mapNode,
	type ExactCut
} from '#lib/mathAST/index.ts';
import { compile, type CompiledFn } from '#lib/mathAST/eval/compile.ts';
import { substitute } from '#lib/mathAST/eval/substitute.ts';
import { number, piecewise, subtract } from '#lib/mathAST/factory.ts';
import { withImpliedParentheses } from '#lib/mathAST/tidy/index.ts';
import { hasDecimalLiteral } from '#lib/mathAST/tidy/decimal.ts';
import { evaluatedExactly, exactCoordinate } from '#lib/mathAST/cli/commands/solve-points.ts';
import { extremaPoints, solvedPoints, type RegistryPoint } from './registry-questions';

// =============================================================================
// Types
// =============================================================================

/** À qui poser les questions d'un morceau : le registre, ou le balayage numérique. */
export interface PieceQuestions {
	/** `false` : aucune valeur exacte, même à une coupure. */
	readonly exact: boolean;
	readonly zeros: (formula: MathNode, viewport: Viewport) => readonly RegistryPoint[];
	readonly extrema: (formula: MathNode, viewport: Viewport) => readonly RegistryPoint[];
}

/** Une ou deux courbes, découpées aux mêmes coupures, dans la fenêtre. */
interface Cutting {
	/** Entre deux coupures : la fenêtre du morceau, la formule de chaque courbe. */
	readonly spans: readonly {
		readonly viewport: Viewport;
		readonly formulas: readonly MathNode[];
	}[];
	/** Aux coupures où chaque courbe a une formule. */
	readonly cuts: readonly { readonly cut: ExactCut; readonly formulas: readonly MathNode[] }[];
	/** Toutes les coupures, fenêtre ou pas. */
	readonly all: readonly number[];
	/** La largeur de la fenêtre. */
	readonly width: number;
}

// =============================================================================
// Constantes
// =============================================================================

const REGISTRY: PieceQuestions = {
	exact: true,
	zeros: (formula, viewport) => solvedPoints(formula, null, viewport),
	extrema: extremaPoints
};

/**
 * Les distances où l'on compare f(a) à ses voisines, à multiplier par l'échelle
 * de la fenêtre (`WINDOW_SHARE`), jamais par |a| : en 2020, on regardait 20 ans
 * plus loin. Les deux d'une paire doivent être d'accord. Pas plus près :
 * `(1 − cos x)/x²` n'y est plus que du bruit. La seconde paire ne sert qu'aux
 * courbes très plates (la première n'y voit aucun écart).
 */
const SIDE_PROBES = [
	[3e-4, 1e-3],
	[1e-2, 3e-2]
] as const;

/** L'échelle des sondes, en part de la largeur de la fenêtre (1 sur [−10 ; 10]) ; jamais sous 1. */
const WINDOW_SHARE = 1 / 20;

/** Écart relatif sous lequel deux valeurs sont égales. */
const NOISE = 1e-11;

// =============================================================================
// Découpage
// =============================================================================

/** L'expression contient-elle une fonction par morceaux (`2f(x) + 1` comprise) ? */
export function containsPiecewise(expression: MathNode): boolean {
	return findNodes(expression, isPiecewise).length > 0;
}

/** Les coupures des expressions, triées, sans doublon ; `null` si l'une ne se lit pas. */
function cutsOf(expressions: readonly MathNode[]): ExactCut[] | null {
	const cuts = new Map<string, ExactCut>();
	for (const node of expressions.flatMap((expression) => findNodes(expression, isPiecewise))) {
		const found = exactPiecewiseCuts(node);
		if (!found.complete) return null;
		for (const cut of found.cuts) cuts.set(cut.value.toPrecision(12), cut);
	}
	return [...cuts.values()].sort((a, b) => a.value - b.value);
}

/** La formule de l'expression en `x` : chaque fonction par morceaux remplacée par son morceau. */
function formulaAt(expression: MathNode, x: number): MathNode | null {
	if (!containsPiecewise(expression)) return expression;
	let defined = true;
	const formula = mapNode(expression, (node) => {
		if (!isPiecewise(node)) return node;
		const chosen =
			node.pieces.find((piece) => holdsAt(piece.condition, x))?.value ?? node.otherwise;
		if (chosen === undefined) defined = false;
		return chosen ?? node;
	});
	return defined ? withImpliedParentheses(formula) : null;
}

/** La condition est-elle vraie en `x` ? Lue par la même évaluation que le tracé. */
function holdsAt(condition: MathNode, x: number): boolean {
	return compile(piecewise([{ condition, value: number(1) }], number(0)))({ x }) === 1;
}

/** Les courbes découpées à leurs coupures, ou `null` si une condition ne se lit pas. */
function cutting(expressions: readonly MathNode[], viewport: Viewport): Cutting | null {
	const cuts = cutsOf(expressions);
	if (cuts === null) return null;
	const formulasAt = (x: number): MathNode[] | null => {
		const formulas = expressions.map((expression) => formulaAt(expression, x));
		return formulas.every((formula) => formula !== null) ? formulas : null;
	};
	const { xMin, xMax } = viewport;
	const inside = cuts.filter(({ value }) => value >= xMin && value <= xMax);
	const edges = [xMin, ...inside.map((cut) => cut.value), xMax];
	return {
		spans: edges.slice(1).flatMap((to, i) => {
			const from = edges[i];
			const formulas = to > from ? formulasAt((from + to) / 2) : null;
			return formulas === null
				? []
				: [{ viewport: { ...viewport, xMin: from, xMax: to }, formulas }];
		}),
		cuts: inside.flatMap((cut) => {
			const formulas = formulasAt(cut.value);
			return formulas === null ? [] : [{ cut, formulas }];
		}),
		all: cuts.map((cut) => cut.value),
		width: xMax - xMin
	};
}

/** `x` est-il sur une coupure ? Elle est jugée à part. */
function onCut(x: number, cuts: readonly number[]): boolean {
	return cuts.some((cut) => Math.abs(x - cut) <= CUT_PROBE * Math.max(1, Math.abs(cut)));
}

function byAbscissa(points: readonly RegistryPoint[]): RegistryPoint[] {
	return [...points].sort((a, b) => a.x - b.x);
}

// =============================================================================
// Coupures
// =============================================================================

/** La valeur de `formula` à la coupure, exacte si possible ; `null` sans valeur. */
function valueAtCut(
	formula: MathNode,
	{ value, bound }: ExactCut,
	exact: boolean
): { readonly value: number; readonly node?: MathNode } | null {
	if (exact) {
		const decimal = hasDecimalLiteral(formula) || hasDecimalLiteral(bound);
		const found = evaluatedExactly(
			withImpliedParentheses(substitute(formula, { x: bound }, { maxIterations: 1 })),
			decimal
		);
		if (found !== null) return { value: found.value, node: found.node };
	}
	const approached = numberAt(compile(formula), value);
	return approached === null ? null : { value: approached };
}

/** Le point (a ; f(a)) d'une coupure, coordonnées exactes quand elles existent. */
function pointAtCut(formula: MathNode, cut: ExactCut, exact: boolean): RegistryPoint | null {
	const y = valueAtCut(formula, cut, exact);
	if (y === null) return null;
	const x = exact ? exactCoordinate(cut.bound, hasDecimalLiteral(cut.bound), cut.value) : null;
	return {
		x: cut.value,
		y: y.value,
		onCut: true,
		...(x?.node && { exactX: x.node }),
		...(y.node && { exactY: y.node })
	};
}

function numberAt(compiled: CompiledFn, x: number): number | null {
	try {
		const y = compiled({ x });
		return Number.isFinite(y) ? y : null;
	} catch {
		return null;
	}
}

/**
 * La courbe juste à côté de la coupure (`side` : −1 à gauche, 1 à droite) est
 * plus haute que `y` (1), plus basse (−1), ou on ne peut pas le dire (0).
 */
function senseBeside(
	compiled: CompiledFn,
	at: number,
	side: -1 | 1,
	y: number,
	{ all: cuts, width }: Cutting
): -1 | 0 | 1 {
	// Jamais au-delà de la moitié du morceau voisin
	const room = Math.min(...cuts.filter((c) => c !== at).map((c) => Math.abs(c - at) / 2), Infinity);
	const scale = Math.min(Math.max(1, width * WINDOW_SHARE), room / SIDE_PROBES[1][1]);
	for (const pair of SIDE_PROBES) {
		const senses = pair.map((probe) => {
			const beside = numberAt(compiled, at + side * probe * scale);
			if (beside === null) return null;
			const noise = NOISE * Math.max(1, Math.abs(y), Math.abs(beside));
			return Math.abs(beside - y) <= noise ? 0 : beside > y ? 1 : -1;
		});
		const [near, far] = senses;
		if (near === null || far === null) return 0;
		if (near !== 0 || far !== 0) return near === far ? near : 0;
	}
	return 0;
}

// =============================================================================
// Questions
// =============================================================================

/** Les zéros de la courbe dans la fenêtre, triés. */
export function zerosOf(
	expression: MathNode,
	viewport: Viewport,
	ask: PieceQuestions = REGISTRY
): readonly RegistryPoint[] {
	if (!containsPiecewise(expression)) return ask.zeros(expression, viewport);
	const cut = cutting([expression], viewport);
	if (cut === null) return [];
	return byAbscissa([
		...cut.spans.flatMap(({ viewport: span, formulas: [formula] }) =>
			ask.zeros(formula, span).filter((point) => !onCut(point.x, cut.all))
		),
		...cut.cuts.flatMap(({ cut: at, formulas: [formula] }) => {
			const point = pointAtCut(formula, at, ask.exact);
			return point !== null && Math.abs(point.y) <= NOISE ? [{ ...point, y: 0 }] : [];
		})
	]);
}

/** Les extremums de la courbe dans la fenêtre, triés ; l'ordonnée n'est pas filtrée. */
export function extremaOf(
	expression: MathNode,
	viewport: Viewport,
	ask: PieceQuestions = REGISTRY
): readonly RegistryPoint[] {
	if (!containsPiecewise(expression)) return ask.extrema(expression, viewport);
	const cut = cutting([expression], viewport);
	if (cut === null) return [];
	const compiled = compile(expression);
	return byAbscissa([
		...cut.spans.flatMap(({ viewport: span, formulas: [formula] }) =>
			ask.extrema(formula, span).filter((point) => !onCut(point.x, cut.all))
		),
		...cut.cuts.flatMap(({ cut: at, formulas: [formula] }): RegistryPoint[] => {
			const point = pointAtCut(formula, at, ask.exact);
			if (point === null) return [];
			const left = senseBeside(compiled, at.value, -1, point.y, cut);
			const right = senseBeside(compiled, at.value, 1, point.y, cut);
			if (left === 0 || left !== right) return [];
			return [{ ...point, extremum: left === 1 ? 'min' : 'max' }];
		})
	]);
}

/** Les points communs de deux courbes dans la fenêtre, triés ; l'ordonnée n'est pas filtrée. */
export function crossingsOf(
	first: MathNode,
	second: MathNode,
	viewport: Viewport
): readonly RegistryPoint[] {
	if (!containsPiecewise(first) && !containsPiecewise(second)) {
		return solvedPoints(first, second, viewport);
	}
	const cut = cutting([first, second], viewport);
	if (cut === null) return [];
	return byAbscissa([
		...cut.spans.flatMap(({ viewport: span, formulas: [f, g] }) =>
			solvedPoints(f, g, span).filter((point) => !onCut(point.x, cut.all))
		),
		...cut.cuts.flatMap(({ cut: at, formulas: [f, g] }) => {
			const point = pointAtCut(f, at, true);
			const gap = valueAtCut(subtract(f, g), at, true);
			if (point === null || gap === null) return [];
			return Math.abs(gap.value) <= NOISE * Math.max(1, Math.abs(point.y)) ? [point] : [];
		})
	]);
}
