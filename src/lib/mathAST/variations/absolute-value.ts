/**
 * L'étude des variations d'une fonction avec |u| (écart V194, réponse (a) de
 * David du 2026-12-25) : |x − 2| s'étudie sur ]-∞ ; 2[ (2 − x) et sur ]2 ; +∞[
 * (x − 2), puis les deux études se recollent.
 *
 * 1. **Couper** là où un |u| s'annule (et aux valeurs interdites) : u garde un
 *    signe sur chaque morceau, `formulaUnderSigns` y écrit u ou −u.
 * 2. **Étudier** chaque morceau comme une fonction ordinaire
 *    (`computeVariations`, reçue en argument).
 * 3. **Recoller** : au point de coupure, `derivativeAt` dit si f est dérivable
 *    (x|x| en 0 : oui, f' = 0) ou non (|x − 2| en 2 : un angle).
 *
 * `null` dès qu'une étape ne se sait pas (u = 0 non résolue, une infinité de
 * coupures, f' = 0 non résolue sur un morceau) : l'appelant garde son refus.
 * Jamais une étude partielle.
 *
 * @module mathAST/variations/absolute-value
 */

import type { FunctionNode, MathNode } from '../types';
import type { Domain, Interval } from '../domain/types';
import type { ZeroInfo } from '../sign/types';
import type {
	BoundaryLimit,
	CriticalPointInfo,
	DerivativePiece,
	ExtremumInfo,
	MonotonicInterval,
	VariationOptions,
	VariationResult
} from './types';
import { getVariables, substitute } from '../eval/substitute';
import { computeNumericValue } from '../eval/numeric-value';
import { transformAST } from '../visitor';
import { toCustom } from '../custom-generator';
import { greaterThan, piecewise, relationChain, variable as variableNode } from '../factory';
import {
	closedEndpoint,
	interval,
	negInfinityEndpoint,
	openEndpoint,
	posInfinityEndpoint
} from '#lib/math/intervals/factory.ts';
import { endpointToNumber } from '#lib/math/intervals/endpoint.ts';
import { intervalSet } from '../domain/factory';
import { containsNode, containsValue, excludePoints } from '../domain/algebra';
import { findZerosWithStatus } from '../sign/helpers/zeros';
import { differentiate } from '../differentiation/differentiate';
import {
	derivativeAt,
	formulaUnderSigns,
	NotDifferentiableAt
} from '../differentiation/local-formula';
import { displayedDerivatives } from './display';
import { evaluateAtCriticalPoint, sortCriticalPoints } from './critical-points';
import { classifyGlobalExtrema, findExtrema } from './extrema';
import { mergeMonotonicIntervals } from './monotonicity';

// =============================================================================
// Types
// =============================================================================

/** Un point de coupure : u s'y annule (f définie), ou f n'y est pas définie. */
interface Cut {
	readonly value: MathNode;
	readonly approximate: number;
	readonly defined: boolean;
}

/** Un morceau étudié. */
interface Piece {
	readonly interval: Interval;
	readonly study: VariationResult;
}

type Study = (expr: MathNode, options: VariationOptions) => VariationResult;

// =============================================================================
// Constantes
// =============================================================================

/** Au-delà, une étude par morceau coûte trop (|sin x| sur ]-100 ; 100[). */
const MAX_CUTS = 12;

/** Écart relatif au-delà duquel deux pentes sont nettement différentes. */
const SLOPE_GAP = 1e-6;

/** Écart absolu sous lequel deux pentes ne diffèrent peut-être que d'un arrondi. */
const SLOPE_NOISE = 1e-13;

/** Écart sous lequel deux abscisses sont la même, relatif au-delà de 1 (e^12 se calcule à 10⁻¹¹ près). */
const SAME_ABSCISSA = 1e-10;

// =============================================================================
// Fonction principale
// =============================================================================

/**
 * L'étude de `expr` sur `domain`, morceau par morceau ; `null` sans |u| ou si
 * une étape ne se sait pas.
 *
 * @param domain - Le domaine d'étude, déjà restreint au domaine de f
 * @param study - `computeVariations` (reçue : les deux modules s'appellent)
 */
export function absoluteValueStudy(
	expr: MathNode,
	variable: string,
	domain: Domain,
	options: VariationOptions,
	study: Study
): VariationResult | null {
	const intervals = intervalsOf(domain);
	if (intervals === null) return null;
	const cuts = cutsOf(expr, variable, domain);
	if (cuts === null) return null;

	try {
		const pieces: Piece[] = [];
		for (const part of intervals.flatMap((whole) => cutInterval(whole, cuts))) {
			const piece = intervalSet([part]);
			const formula = formulaUnderSigns(expr, new Map([[variable, piece]]));
			if (formula === null || absoluteValuesOf(formula, variable).length > 0) return null;
			const result = study(formula, { ...options, variable, domain: piece });
			if (result.derivativeZerosUnresolved === true) return null;
			if (result.monotonicIntervals.some((mi) => mi.monotonicity === 'unknown')) return null;
			pieces.push({ interval: part, study: result });
		}
		if (pieces.length === 0) return null;
		// Une valeur interdite que le domaine de f avait oubliée (0 pour
		// 1/(|x² − 1| − 1)) : on recommence sur le domaine corrigé
		const missing = forbiddenValues(variable, cuts, pieces);
		if (missing === null) return null;
		if (missing.length > 0) {
			return absoluteValueStudy(
				expr,
				variable,
				without(intervals, domain, missing),
				options,
				study
			);
		}
		return joined(expr, variable, domain, cuts, pieces, options);
	} catch {
		// Un morceau ne s'étudie pas (⌊u⌋ à côté de |u|, dérivabilité non décidée)
		return null;
	}
}

// =============================================================================
// Couper
// =============================================================================

/** Les |u| dont u contient la variable, imbriqués compris. */
function absoluteValuesOf(expr: MathNode, variable: string): MathNode[] {
	const contents: MathNode[] = [];
	transformAST(expr, {
		enterFunction(node: FunctionNode) {
			if (node.name === 'abs' && node.args.length === 1 && getVariables(node.args[0]).has(variable))
				contents.push(node.args[0]);
		}
	});
	return contents;
}

/** Les intervalles d'un domaine, ou `null` (domaine périodique, conditionnel, vide). */
function intervalsOf(domain: Domain): readonly Interval[] | null {
	if (domain.kind === 'universal') return [interval(negInfinityEndpoint(), posInfinityEndpoint())];
	return domain.kind === 'interval_set' ? domain.intervals : null;
}

/**
 * Où couper, dans l'ordre : les zéros de chaque u et les valeurs interdites
 * isolées. `null` si un u = 0 n'est pas résolue exactement, si ses solutions
 * sont une infinité, ou s'il y en a trop.
 */
function cutsOf(expr: MathNode, variable: string, domain: Domain): readonly Cut[] | null {
	const contents = absoluteValuesOf(expr, variable);
	if (contents.length === 0) return null;
	const cuts: Cut[] = [];
	const push = (value: MathNode, approximate: number | undefined, defined: boolean): boolean => {
		if (approximate === undefined || !Number.isFinite(approximate)) return false;
		if (!cuts.some((cut) => sameNumber(cut.approximate, approximate))) {
			cuts.push({ value, approximate, defined });
		}
		return true;
	};
	if (domain.kind === 'interval_set') {
		for (const { value } of domain.excludedPoints ?? []) {
			if (!push(value, endpointToNumber(value), false)) return null;
		}
	}
	const bounded =
		domain.kind === 'interval_set' &&
		domain.intervals.every((i) =>
			[i.lower, i.upper].every((end) => Number.isFinite(endpointToNumber(end.value)))
		);
	for (const u of contents) {
		const { zeros, resolved, periodicFamily } = findZerosWithStatus(u, variable, domain);
		if (!resolved || (periodicFamily !== undefined && !bounded)) return null;
		for (const zero of zeros) {
			if (!zero.exact || !push(zero.value, zero.approximate, true)) return null;
		}
	}
	return cuts.length > MAX_CUTS ? null : cuts.sort((a, b) => a.approximate - b.approximate);
}

/** Un intervalle coupé aux points qui lui sont intérieurs, ouvert en chacun. */
function cutInterval(whole: Interval, cuts: readonly Cut[]): Interval[] {
	const lower = endpointToNumber(whole.lower.value);
	const upper = endpointToNumber(whole.upper.value);
	const parts: Interval[] = [];
	let start = whole.lower;
	for (const cut of cuts) {
		const { approximate: at } = cut;
		if (at <= lower || at >= upper || sameNumber(at, lower) || sameNumber(at, upper)) continue;
		parts.push(interval(start, openEndpoint(cut.value)));
		start = openEndpoint(cut.value);
	}
	parts.push(interval(start, whole.upper));
	return parts;
}

// =============================================================================
// Valeurs interdites oubliées
// =============================================================================

/**
 * Les valeurs du domaine reçu où f n'est pas définie, lues sur les morceaux :
 * leur formule n'a plus de |u|, son domaine se calcule bien. `null` si un
 * morceau perd davantage que des points isolés.
 */
function forbiddenValues(
	variable: string,
	cuts: readonly Cut[],
	pieces: readonly Piece[]
): readonly MathNode[] | null {
	const missing: MathNode[] = [];
	for (const { interval: part, study } of pieces) {
		const found = intervalsOf(study.domain);
		if (found === null || found.length === 0) return null;
		if (study.domain.kind === 'interval_set') {
			missing.push(...(study.domain.excludedPoints ?? []).map((point) => point.value));
		}
		const ends: [Interval['lower'], Interval['lower']][] = [
			[part.lower, found[0].lower],
			[part.upper, found[found.length - 1].upper]
		];
		for (const [asked, kept] of ends) {
			if (!sameAbscissa(asked.value, kept.value)) return null;
			if (asked.type === 'closed' && kept.type === 'open') missing.push(asked.value);
		}
		for (let i = 1; i < found.length; i++) {
			if (!sameAbscissa(found[i - 1].upper.value, found[i].lower.value)) return null;
			missing.push(found[i].lower.value);
		}
	}
	for (const cut of cuts) {
		if (!cut.defined) continue;
		const beside = pieces.filter(
			(p) => isAt(p.interval.lower.value, cut) || isAt(p.interval.upper.value, cut)
		);
		if (beside.length < 2 || missing.some((value) => isAt(value, cut))) continue;
		if (
			beside.some((p) => evaluateAtCriticalPoint(p.study.expression, variable, cut.value) === null)
		)
			missing.push(cut.value);
	}
	return missing;
}

/** Le domaine privé de `values` : une borne s'ouvre, un point intérieur est exclu. */
function without(
	intervals: readonly Interval[],
	domain: Domain,
	values: readonly MathNode[]
): Domain {
	const forbidden = (end: MathNode) => values.some((value) => sameAbscissa(value, end));
	const isEnd = (value: MathNode) =>
		intervals.some((i) => sameAbscissa(i.lower.value, value) || sameAbscissa(i.upper.value, value));
	const opened = intervals.map((i) =>
		interval(
			forbidden(i.lower.value) ? openEndpoint(i.lower.value) : i.lower,
			forbidden(i.upper.value) ? openEndpoint(i.upper.value) : i.upper
		)
	);
	const excluded = domain.kind === 'interval_set' ? (domain.excludedPoints ?? []) : [];
	const points = [...excluded.map(({ value }) => value), ...values.filter((v) => !isEnd(v))];
	return excludePoints(
		intervalSet(opened),
		points.sort((a, b) => endpointToNumber(a) - endpointToNumber(b))
	);
}

function sameAbscissa(a: MathNode, b: MathNode): boolean {
	const [x, y] = [endpointToNumber(a), endpointToNumber(b)];
	return sameNumber(x, y);
}

function sameNumber(x: number, y: number): boolean {
	return x === y || Math.abs(x - y) < SAME_ABSCISSA * Math.max(1, Math.abs(x), Math.abs(y));
}

// =============================================================================
// Recoller
// =============================================================================

function joined(
	expr: MathNode,
	variable: string,
	domain: Domain,
	cuts: readonly Cut[],
	pieces: readonly Piece[],
	options: VariationOptions
): VariationResult {
	const joints = cuts.filter(
		(cut) =>
			cut.defined &&
			pieces.some((p) => isAt(p.interval.lower.value, cut)) &&
			pieces.some((p) => isAt(p.interval.upper.value, cut))
	);
	const atJoints = joints.flatMap((cut) => criticalJoint(expr, variable, cut, pieces) ?? []);
	const criticalPoints = sortCriticalPoints([
		...pieces.flatMap((p) => p.study.criticalPoints),
		...atJoints
	]);

	const monotonicIntervals = mergeMonotonicIntervals(
		withStationaryJoints(
			pieces.flatMap((p) => p.study.monotonicIntervals),
			atJoints
		),
		// Jamais par-dessus une valeur interdite, ni un angle : f' > 0 ne se dit pas
		// en 0 pour |x| + 2x, où elle n'existe pas
		(value) =>
			Number.isFinite(value) &&
			(!containsValue(domain, value) ||
				atJoints.some(
					(j) => j.nature === 'derivative_undefined' && sameNumber(j.xApproximate ?? NaN, value)
				))
	);

	// Les limites aux vraies bornes, lues sur la formule du morceau voisin : en
	// un point de coupure où f est définie, rien à dire
	const boundaryLimits =
		options.includeBoundaryLimits === false
			? undefined
			: pieces.flatMap((p) =>
					(p.study.boundaryLimits ?? []).filter(
						(limit) => !joints.some((cut) => isAt(limit.point, cut))
					)
				);

	const extrema = globalExtrema(
		expr,
		variable,
		domain,
		criticalPoints,
		monotonicIntervals,
		boundaryLimits,
		(x) =>
			pieces.find((p) =>
				[p.interval.lower, p.interval.upper].some((end) => sameAbscissa(end.value, x))
			)?.study.expression ?? expr
	);
	const derivativePieces = pieces.map((p): DerivativePiece => ({
		interval: p.interval,
		derivative: displayedDerivatives(p.study.derivative, p.study.expression).final
	}));
	const warnings = [...new Set(pieces.flatMap((p) => p.study.warnings ?? []))];
	const zeros: ZeroInfo[] = pieces.flatMap((p) => p.study.derivativeSign.zeros);
	const smooth = joints.filter(
		(cut) => !atJoints.some((j) => j.nature === 'derivative_undefined' && isAt(j.x, cut))
	);
	const derivative = shownDerivative(derivativePieces, variable, smooth);

	return {
		expression: expr,
		derivative,
		variable,
		domain,
		derivativeSign: {
			expression: derivative,
			variable,
			domain,
			zeros,
			signedIntervals: pieces.flatMap((p) => p.study.derivativeSign.signedIntervals)
		},
		criticalPoints,
		monotonicIntervals,
		extrema,
		boundaryLimits,
		derivativePieces,
		...(options.verbosity !== 'result' && { steps: pieces.flatMap((p) => p.study.steps ?? []) }),
		...(warnings.length > 0 && { warnings })
	};
}

function isAt(value: MathNode, cut: Cut): boolean {
	return sameNumber(endpointToNumber(value), cut.approximate);
}

/**
 * Le point critique d'une coupure : f n'y est pas dérivable (un angle), ou f'
 * s'y annule (x|x| en 0) ; `null` si f'(a) existe et n'est pas nulle.
 *
 * @throws si on ne sait pas décider
 */
function criticalJoint(
	expr: MathNode,
	variable: string,
	cut: Cut,
	pieces: readonly Piece[]
): CriticalPointInfo | null {
	const left = pieces.find((p) => isAt(p.interval.upper.value, cut));
	const right = pieces.find((p) => isAt(p.interval.lower.value, cut));
	if (left === undefined || right === undefined) throw new Error('A cut without two pieces');
	// ⚠️ L'image se lit sur la formule d'un morceau, sans |u| : l'évaluateur
	// remplaçait |√2² − 2| par un flottant mis en fraction (e^{55…/4·10²⁸})
	const image = evaluateAtCriticalPoint(left.study.expression, variable, cut.value);
	if (image === null) throw new Error('No value at a cut');
	const critical = (nature: CriticalPointInfo['nature']): CriticalPointInfo => ({
		x: cut.value,
		xApproximate: cut.approximate,
		y: image.y,
		// Lue sur l'écriture exacte : (√10000022)² − 10000022 vaut 2·10⁻⁹ en flottants
		yApproximate: computeNumericValue(image.y) ?? image.yApproximate,
		nature,
		exact: true
	});

	// Les deux pentes d'abord : f est continue à la coupure (u s'y annule), deux
	// pentes différentes font un angle, deux pentes nulles une tangente horizontale.
	// ⚠️ `derivativeAt` lit le signe de u en flottant : pour |x² − 10000022|,
	// u(√10000022) ≠ 0, et l'angle passait pour un point dérivable
	const slopes = [left, right].map((p) => slopeAt(p.study.derivative, variable, cut.value));
	const [a, b] = slopes;
	if (a !== null && b !== null) {
		if (a === 0 && b === 0) return critical('derivative_zero');
		const gap = Math.abs(a - b);
		if (gap > SLOPE_NOISE && gap > SLOPE_GAP * Math.max(Math.abs(a), Math.abs(b))) {
			return critical('derivative_undefined');
		}
	}
	try {
		const slope = derivativeAt(expr, variable, cut.value, (formula, order) => {
			let current = formula;
			for (let k = 0; k < order; k++) {
				current = differentiate(current, { variable, simplify: true });
			}
			return current;
		});
		const value = computeNumericValue(substitute(slope, { [variable]: cut.value }));
		if (value === null || !Number.isFinite(value)) throw new Error('Undecided slope');
		return Math.abs(value) < SAME_ABSCISSA ? critical('derivative_zero') : null;
	} catch (err) {
		if (err instanceof NotDifferentiableAt) return critical('derivative_undefined');
		// Ni l'un ni l'autre : on ne conclut pas
		throw err;
	}
}

/** La pente d'un morceau à la coupure, 0 seulement si elle l'est exactement ; `null` sans valeur. */
function slopeAt(derivative: MathNode, variable: string, at: MathNode): number | null {
	const slope = evaluateAtCriticalPoint(derivative, variable, at);
	if (slope === null) return null;
	const value = computeNumericValue(slope.y) ?? slope.yApproximate ?? null;
	return value !== null && Number.isFinite(value) ? value : null;
}

/** Les morceaux, avec le point `[a ; a]` où f' s'annule à une coupure (comme x² en 0). */
function withStationaryJoints(
	intervals: readonly MonotonicInterval[],
	joints: readonly CriticalPointInfo[]
): MonotonicInterval[] {
	const result: MonotonicInterval[] = [];
	for (const mi of intervals) {
		const joint = joints.find(
			(j) =>
				j.nature === 'derivative_zero' &&
				result.length > 0 &&
				mi.interval.lower.type === 'open' &&
				sameNumber(endpointToNumber(mi.interval.lower.value), j.xApproximate ?? NaN)
		);
		if (joint !== undefined) {
			result.push({
				interval: interval(closedEndpoint(joint.x), closedEndpoint(joint.x)),
				monotonicity: 'constant',
				derivativeSign: 'zero'
			});
		}
		result.push(mi);
	}
	return result;
}

/**
 * Les extremums, avec ceux du bord d'un PALIER : |x − 1| + |x + 1| vaut 2 sur
 * tout [−1 ; 1], son minimum. `findExtrema` ne juge pas un palier (« constant »
 * n'est ni une montée ni une descente) ; ses deux bouts sont des extremums si
 * f descend avant et monte après (ou l'inverse), ou s'ils sont globaux.
 */
function globalExtrema(
	expr: MathNode,
	variable: string,
	domain: Domain,
	criticalPoints: readonly CriticalPointInfo[],
	intervals: readonly MonotonicInterval[],
	limits: readonly BoundaryLimit[] | undefined,
	formulaAt: (x: MathNode) => MathNode
): ExtremumInfo[] {
	const strict = findExtrema(expr, variable, criticalPoints, intervals, domain);
	const flat = plateauEnds(criticalPoints, intervals, domain);
	const candidates = [...strict, ...flat.map(({ extremum }) => extremum)];
	const weak = new Set(flat.filter(({ sure }) => !sure).map(({ extremum }) => extremum.x));
	return classifyGlobalExtrema(candidates, expr, variable, domain, limits, formulaAt).filter(
		(extremum) => !weak.has(extremum.x) || extremum.type.startsWith('global')
	);
}

/** Les bouts des paliers ; `sure` : un creux ou un sommet plat. */
function plateauEnds(
	criticalPoints: readonly CriticalPointInfo[],
	intervals: readonly MonotonicInterval[],
	domain: Domain
): { readonly extremum: ExtremumInfo; readonly sure: boolean }[] {
	const wide = intervals.filter(
		({ interval: i }) => endpointToNumber(i.lower.value) !== endpointToNumber(i.upper.value)
	);
	const touches = (left: MonotonicInterval | undefined, right: MonotonicInterval | undefined) =>
		left !== undefined &&
		right !== undefined &&
		containsNode(domain, right.interval.lower.value) &&
		sameAbscissa(left.interval.upper.value, right.interval.lower.value);
	const ends: { extremum: ExtremumInfo; sure: boolean }[] = [];
	wide.forEach((plateau, i) => {
		if (plateau.monotonicity !== 'constant') return;
		const before = touches(wide[i - 1], plateau) ? wide[i - 1].monotonicity : undefined;
		const after = touches(plateau, wide[i + 1]) ? wide[i + 1].monotonicity : undefined;
		const add = (at: MathNode, minimum: boolean) => {
			const critical = criticalPoints.find(
				(c) => c.xApproximate !== undefined && sameNumber(c.xApproximate, endpointToNumber(at))
			);
			if (critical?.y === undefined) return;
			ends.push({
				extremum: {
					x: critical.x,
					xApproximate: critical.xApproximate,
					y: critical.y,
					yApproximate: critical.yApproximate,
					type: minimum ? 'local_minimum' : 'local_maximum',
					exact: critical.exact
				},
				sure:
					(before === 'decreasing' && after === 'increasing') ||
					(before === 'increasing' && after === 'decreasing')
			});
		};
		if (before === 'decreasing' || before === 'increasing') {
			add(plateau.interval.lower.value, before === 'decreasing');
		}
		if (after === 'decreasing' || after === 'increasing') {
			add(plateau.interval.upper.value, after === 'increasing');
		}
	});
	return ends;
}

/**
 * f' écrite : une seule formule si tous les morceaux ont la même (ln|x| : 1/x),
 * sinon `−1 si x < 2 ; 1 si x > 2`. Deux morceaux voisins de même formule n'en
 * font qu'un. Une coupure où f est dérivable (`smooth`) va au morceau de gauche :
 * f' de x|x| vaut −2x si x ≤ 0.
 */
function shownDerivative(
	pieces: readonly DerivativePiece[],
	variable: string,
	smooth: readonly Cut[]
): MathNode {
	const groups: { value: MathNode; lower: MathNode; upper: MathNode }[] = [];
	for (const { interval: part, derivative } of pieces) {
		const last = groups.at(-1);
		if (last !== undefined && toCustom(last.value) === toCustom(derivative)) {
			last.upper = part.upper.value;
		} else {
			groups.push({ value: derivative, lower: part.lower.value, upper: part.upper.value });
		}
	}
	if (groups.length === 1) return groups[0].value;
	const x = variableNode(variable);
	return piecewise(
		groups.map(({ value, lower, upper }, i) => {
			const last = i === groups.length - 1;
			const upTo = !last && smooth.some((cut) => isAt(upper, cut)) ? '<=' : '<';
			return {
				value,
				condition: last
					? greaterThan(x, lower)
					: i === 0
						? relationChain([x, upper], [upTo])
						: relationChain([lower, x, upper], ['<', upTo])
			};
		})
	);
}
