/**
 * Les asymptotes d'une courbe y = f(x) (PR C10b-4 du chantier
 * `registre-reference`) : le calcul que la commande `.asymptotes` lit.
 *
 * Chemin exact d'abord (décisions de David, phase 0 de C10b-4) :
 * - **fraction rationnelle** : division euclidienne, le quotient EST
 *   l'asymptote (horizontale, oblique ou courbe), la même des deux côtés ;
 * - **sinon, par côté** : L = lim f (finie → horizontale) ; infinie →
 *   m = lim f(x)/x finie non nulle, puis p = lim (f(x) − m x) finie → oblique ;
 * - **verticales** : les points de `getAllDiscontinuities` et les bornes
 *   finies du domaine, gardés si une limite à gauche ou à droite est ±∞ ; une
 *   famille périodique (tan) reste une famille, ou s'énumère dans l'intervalle.
 *
 * Le moteur ne sait pas une limite (Q-C10b4-1 (a)) : l'asymptote est APPROCHÉE
 * par le sondage numérique (`asymptotes-numeric.ts`), dite comme telle. Quand
 * l'exact conclut, il fait foi : le sondage n'est jamais consulté.
 *
 * Une courbe qui SE CONFOND avec une droite au voisinage de l'infini n'a pas
 * cette droite pour asymptote (constante, polynôme, |x − 2|, V195).
 *
 * @module mathAST/analysis/asymptotes
 */

import type { MathNode } from '../types';
import type { LimitDirection } from '../limits/types';
import {
	add,
	divide,
	infinity,
	multiply,
	number,
	opposite,
	subtract,
	variable as variableNode
} from '../factory';
import { isInfinity } from '../guards';
import { visitAST } from '../visitor';
import { solve } from '../solve/solve';
import { relation } from '../factory';
import { compile } from '../eval/compile';
import { evaluate } from '../eval/evaluate';
import { exactValueToShow } from '../eval/exact-value';
import { computeNumericValue } from '../eval/numeric-value';
import { computeDomain } from '../domain/compute';
import { rationalQuotient } from '../normal/rational-quotient';
import { knownValue, safeLimit } from '../cli/core/limit-answer';
import { getAllDiscontinuities } from './singularity-warn';
import { tangentLine } from './tangent';
import {
	differsFromPolynomial,
	divergesOnSide,
	estimateLimit,
	fitAsymptoteBranch,
	fitPolynomialBranch,
	HUGE_X_VALUES,
	LARGE_X_VALUES,
	LIMIT_TOLERANCE,
	numericVerticalAsymptotes,
	PROBE_REACH
} from './asymptotes-numeric';

// =============================================================================
// Types
// =============================================================================

/** La nature d'une asymptote. */
export type AsymptoteKind = 'vertical' | 'horizontal' | 'oblique' | 'curve';

/**
 * Le côté : en −∞ (`left`), en +∞ (`right`) ou les deux (`both`) ; pour une
 * verticale, le côté où la limite est infinie.
 */
export type AsymptoteSide = 'left' | 'right' | 'both';

/** Une famille périodique de verticales : x = base + k·période, k ∈ ℤ. */
export interface AsymptoteFamily {
	readonly base: MathNode;
	readonly period: MathNode;
	readonly baseValue: number;
	readonly periodValue: number;
}

/** Une asymptote trouvée. */
export interface Asymptote {
	readonly kind: AsymptoteKind;
	readonly side: AsymptoteSide;
	/** Trouvée par le sondage numérique : ses coefficients sont des mesures. */
	readonly approached: boolean;
	/** Verticale : `[x]` ; sinon les coefficients, degré croissant (`[p, m]`). */
	readonly coefficients: readonly number[];
	/**
	 * L'écriture exacte, quand elle est connue : l'abscisse d'une verticale, le
	 * membre de droite de y = … sinon (`x + 5`).
	 */
	readonly exact?: MathNode;
	/** Une famille de verticales, sans liste (tan sans intervalle). */
	readonly family?: AsymptoteFamily;
}

/** L'intervalle de `dans` : il ne restreint que les verticales. */
export interface AsymptoteInterval {
	/**
	 * x est-il dans l'ADHÉRENCE de l'intervalle (bornes ouvertes comprises) ? Une
	 * verticale à une borne ouverte (ln x dans ]0 ; +∞[) est dans l'étude.
	 */
	readonly contains: (x: number) => boolean;
	/** Les bornes extrêmes (±∞ permis), pour énumérer une famille et balayer. */
	readonly min: number;
	readonly max: number;
}

/** Ce que rend `asymptotesOf`. */
export type AsymptoteStudy =
	| { readonly ok: true; readonly asymptotes: readonly Asymptote[] }
	/** Les discontinuités ne se calculent pas, et aucun intervalle à balayer. */
	| { readonly ok: false; readonly reason: 'verticals-unknown' };

/** Une branche à l'infini, d'un côté. */
type Branch = Omit<Asymptote, 'side'>;

// =============================================================================
// Constantes
// =============================================================================

/**
 * Au-delà de ce nombre de verticales d'une famille dans l'intervalle, la
 * famille seule est dite (garde de coût, comme `crowdedExtrema`).
 */
const MAX_LISTED_FAMILY_MEMBERS = 100;

/** Deux abscisses égales à ce près (relatif) : la même verticale. */
const SAME_ABSCISSA = 1e-9;

/**
 * Au-delà de cette taille, une abscisse exacte ne se lit plus (la formule de
 * Cardan de x³ + x + 1 = 0) : la verticale est dite approchée (revue). ∛2 et
 * e + 7 en sont loin.
 */
const MAX_EXACT_ABSCISSA_NODES = 12;

/** La sonde la plus lointaine du sondage ordinaire : 1000 × 384. */
const FAR_PROBE = 1000 * PROBE_REACH;

/** En deçà, f déborde trop tôt pour qu'un sondage plus proche dise quoi que ce soit. */
const MIN_OVERFLOW_REACH = 50;

/** Les échantillons du balayage d'un intervalle, quand les discontinuités manquent. */
const SWEEP_SAMPLES = 2000;

// =============================================================================
// Fonctions
// =============================================================================

/** f compilée : `null` hors du domaine ou hors des flottants. */
function evaluatorOf(expression: MathNode, variable: string): (x: number) => number | null {
	try {
		const compiled = compile(expression);
		return (x) => {
			try {
				const y = compiled({ [variable]: x });
				return Number.isFinite(y) ? y : null;
			} catch {
				return null;
			}
		};
	} catch {
		return () => null;
	}
}

/** La valeur d'un nœud sans inconnue, ou `null`. */
function valueOf(node: MathNode): number | null {
	try {
		const value = computeNumericValue(node);
		return value !== null && Number.isFinite(value) ? value : null;
	} catch {
		return null;
	}
}

/** Une expression sans inconnue, calculée exactement et écrite pour l'affichage, ou `null`. */
function exactShown(node: MathNode): MathNode | null {
	try {
		const result = evaluate(node, { mode: 'exact' });
		if (result.status !== 'value') return null;
		const shown = exactValueToShow(result.node, { source: node });
		return valueOf(shown) === null ? null : shown;
	} catch {
		return null;
	}
}

/** Un entier, en nœud : `-3` → opposite(3). */
function integerNode(k: number): MathNode {
	return k < 0 ? opposite(number(String(-k))) : number(String(k));
}

/** La limite connue (exacte ou infinie) de `expression` en `approach`, ou `null`. */
function limitOf(
	expression: MathNode,
	variable: string,
	approach: MathNode,
	direction: LimitDirection = 'both'
): { readonly status: 'known'; readonly value: MathNode } | { readonly status: 'unknown' } {
	const result = safeLimit(expression, variable, approach, direction);
	const value = result === null ? null : knownValue(result);
	return value === null ? { status: 'unknown' } : { status: 'known', value };
}

/** +∞ ou −∞, en nœud. */
function infinityAt(sign: 1 | -1): MathNode {
	return infinity(sign === 1 ? 'positive' : 'negative');
}

/** Le côté d'une verticale : où la limite est infinie. */
function sideOf(left: boolean, right: boolean): AsymptoteSide {
	return left && right ? 'both' : left ? 'left' : 'right';
}

/**
 * Les asymptotes de `expression` (en `variable`).
 *
 * @param interval - `dans I` : ne restreint que les verticales
 */
export function asymptotesOf(
	expression: MathNode,
	variable: string,
	interval: AsymptoteInterval | null = null
): AsymptoteStudy {
	const f = evaluatorOf(expression, variable);
	const verticals = verticalAsymptotes(expression, variable, f, interval);
	if (verticals === null) return { ok: false, reason: 'verticals-unknown' };
	return { ok: true, asymptotes: [...verticals, ...asymptotesAtInfinity(expression, variable, f)] };
}

// =============================================================================
// Verticales
// =============================================================================

/** Les verticales, triées par abscisse ; `null` si elles ne se trouvent pas. */
function verticalAsymptotes(
	expression: MathNode,
	variable: string,
	f: (x: number) => number | null,
	interval: AsymptoteInterval | null
): Asymptote[] | null {
	const discontinuities = getAllDiscontinuities(expression, variable);
	if (discontinuities === null) return sweptVerticals(f, interval);

	const found: Asymptote[] = [];
	const families = new Map<string, AsymptoteFamily & { allPoles: boolean }>();
	const candidates: {
		point: MathNode;
		value: number;
		left: MathNode | null;
		right: MathNode | null;
	}[] = [];
	for (const discontinuity of discontinuities) {
		if (discontinuity.periodic) {
			const { basePoint, period } = discontinuity.periodic;
			const baseValue = valueOf(basePoint);
			const periodValue = valueOf(period);
			if (baseValue === null || periodValue === null || periodValue === 0) continue;
			const key = `${baseValue}|${Math.abs(periodValue)}`;
			const allPoles = discontinuity.type === 'infinite' && (families.get(key)?.allPoles ?? true);
			families.set(key, {
				base: exactShown(basePoint) ?? basePoint,
				period: exactShown(period) ?? period,
				baseValue,
				periodValue: Math.abs(periodValue),
				allPoles
			});
			continue;
		}
		const value = valueOf(discontinuity.point);
		if (value === null) continue;
		candidates.push({
			point: discontinuity.point,
			value,
			left: discontinuity.leftLimit,
			right: discontinuity.rightLimit
		});
	}
	// Les bornes finies du domaine (ln x en 0 : un bord, pas un point exclu)
	for (const bound of domainBounds(expression, variable)) {
		if (candidates.some((candidate) => sameAbscissa(candidate.value, bound.value))) continue;
		candidates.push({ point: bound.point, value: bound.value, left: null, right: null });
	}

	for (const candidate of candidates) {
		if (interval !== null && !interval.contains(candidate.value)) continue;
		const left = infiniteSide(expression, variable, f, candidate, -1);
		const right = infiniteSide(expression, variable, f, candidate, 1);
		if (!left && !right) continue;
		// Un point rendu en flottant (le domaine résout parfois numériquement :
		// x³ − 2, x − e − 7) : son écriture exacte retrouvée par le solveur, sinon
		// une verticale APPROCHÉE, jamais un flottant écrit « x = 1.2599… » (revue)
		const exact = looksApproximate(candidate.point)
			? exactZero(expression, variable, candidate.value)
			: (exactShown(candidate.point) ?? candidate.point);
		found.push({
			kind: 'vertical',
			side: sideOf(left, right),
			approached: exact === null,
			coefficients: [candidate.value],
			...(exact !== null && { exact })
		});
	}

	for (const family of families.values()) {
		if (!family.allPoles) continue;
		const { allPoles: _allPoles, ...kept } = family;
		found.push(...familyVerticals(kept, interval));
	}
	return found.sort((a, b) => a.coefficients[0] - b.coefficients[0]);
}

/** La taille d'un arbre, en nœuds. */
function nodeCount(node: MathNode): number {
	let count = 0;
	visitAST(node, {
		enterNode: () => {
			count++;
		}
	});
	return count;
}

/** Un nombre à plus de 6 décimales : un flottant calculé, pas une valeur exacte. */
function looksApproximate(node: MathNode): boolean {
	let approximate = false;
	visitAST(node, {
		enterNumber: (number) => {
			if (/\.\d{7,}/.test(number.value)) approximate = true;
		}
	});
	return approximate;
}

/**
 * Les expressions dont un zéro fait une verticale : dénominateurs, bases
 * d'exposants négatifs, arguments de ln, log et √.
 */
function zeroSources(expression: MathNode): MathNode[] {
	const sources: MathNode[] = [];
	visitAST(expression, {
		enterDivision: (node) => {
			sources.push(node.denominator);
		},
		enterSuperscript: (node) => {
			const exponent = valueOf(node.superscript);
			if (exponent !== null && exponent < 0) sources.push(node.base);
		},
		enterFunction: (node) => {
			if (['ln', 'log', 'log10', 'log2', 'sqrt'].includes(node.name) && node.args.length === 1) {
				sources.push(node.args[0]);
			}
		}
	});
	return sources;
}

/**
 * L'écriture exacte d'une abscisse connue en flottant : une solution exacte
 * de « source = 0 » qui vaut `value` (∛2, e + 7), ou `null`.
 */
function exactZero(expression: MathNode, variable: string, value: number): MathNode | null {
	for (const source of zeroSources(expression)) {
		let solutions;
		try {
			solutions = solve(relation('=', source, number('0')), {
				variable,
				verbosity: 'result'
			}).solutions;
		} catch {
			continue;
		}
		for (const solution of solutions) {
			if (!solution.exact || solution.condition !== undefined) continue;
			const shown = exactShown(solution.value);
			const shownValue = shown === null ? null : valueOf(shown);
			if (
				shown !== null &&
				shownValue !== null &&
				sameAbscissa(shownValue, value) &&
				nodeCount(shown) <= MAX_EXACT_ABSCISSA_NODES
			) {
				return shown;
			}
		}
	}
	return null;
}

/** Deux abscisses confondues. */
function sameAbscissa(a: number, b: number): boolean {
	return Math.abs(a - b) <= SAME_ABSCISSA * Math.max(1, Math.abs(a));
}

/** Les bornes finies des intervalles du domaine. */
function domainBounds(
	expression: MathNode,
	variable: string
): { point: MathNode; value: number }[] {
	let domain;
	try {
		domain = computeDomain(expression, variable).domain;
	} catch {
		return [];
	}
	if (domain.kind !== 'interval_set') return [];
	const bounds: { point: MathNode; value: number }[] = [];
	for (const piece of domain.intervals) {
		for (const endpoint of [piece.lower, piece.upper]) {
			if (isInfinity(endpoint.value)) continue;
			const value = valueOf(endpoint.value);
			if (value !== null) bounds.push({ point: endpoint.value, value });
		}
	}
	return bounds;
}

/**
 * La limite de f est-elle infinie de ce côté du point (−1 à gauche, 1 à
 * droite) ? La limite de l'analyse des discontinuités, sinon celle du moteur ;
 * pas de limite calculée d'un côté où f est définie : les sondes tranchent.
 */
function infiniteSide(
	expression: MathNode,
	variable: string,
	f: (x: number) => number | null,
	candidate: { point: MathNode; value: number; left: MathNode | null; right: MathNode | null },
	side: -1 | 1
): boolean {
	const known = side === -1 ? candidate.left : candidate.right;
	if (known !== null) return isInfinity(known);
	const limit = limitOf(expression, variable, candidate.point, side === -1 ? 'left' : 'right');
	if (limit.status === 'known') return isInfinity(limit.value);
	// f non définie de ce côté : pas de branche
	const near = candidate.value + side * 1e-9 * Math.max(1, Math.abs(candidate.value));
	if (f(near) === null) return false;
	return divergesOnSide(f, candidate.value, side);
}

/**
 * Les verticales d'une famille : la famille seule sans intervalle (ou trop
 * nombreuses dedans), sinon celles de l'intervalle, exactes.
 */
function familyVerticals(family: AsymptoteFamily, interval: AsymptoteInterval | null): Asymptote[] {
	const whole: Asymptote = {
		kind: 'vertical',
		side: 'both',
		approached: false,
		coefficients: [family.baseValue],
		exact: family.base,
		family
	};
	if (interval === null) return [whole];
	const { baseValue, periodValue } = family;
	const first = Math.ceil((interval.min - baseValue) / periodValue);
	const last = Math.floor((interval.max - baseValue) / periodValue);
	if (!Number.isFinite(first) || !Number.isFinite(last)) return [whole];
	if (last - first + 1 > MAX_LISTED_FAMILY_MEMBERS) return [whole];
	const members: Asymptote[] = [];
	for (let k = first; k <= last; k++) {
		const value = baseValue + k * periodValue;
		if (!interval.contains(value)) continue;
		const node = add(family.base, multiply(integerNode(k), family.period, 'implicit'));
		members.push({
			kind: 'vertical',
			side: 'both',
			approached: false,
			coefficients: [value],
			exact: exactShown(node) ?? node
		});
	}
	return members;
}

/**
 * Les verticales du balayage de l'intervalle, approchées — quand les
 * discontinuités ne se calculent pas ; `null` sans intervalle borné.
 */
function sweptVerticals(
	f: (x: number) => number | null,
	interval: AsymptoteInterval | null
): Asymptote[] | null {
	if (interval === null || !Number.isFinite(interval.min) || !Number.isFinite(interval.max)) {
		return null;
	}
	const window = { xMin: interval.min, xMax: interval.max, yMin: -10, yMax: 10 };
	return numericVerticalAsymptotes(f, window, SWEEP_SAMPLES)
		.filter(({ x }) => interval.contains(x))
		.map(({ x }) => ({
			kind: 'vertical' as const,
			side: sideOf(divergesOnSide(f, x, -1), divergesOnSide(f, x, 1)),
			approached: true,
			coefficients: [x]
		}));
}

// =============================================================================
// Aux infinis
// =============================================================================

/** Les asymptotes en ±∞ : horizontales, obliques, courbes, dans cet ordre. */
function asymptotesAtInfinity(
	expression: MathNode,
	variable: string,
	f: (x: number) => number | null
): Asymptote[] {
	const rational = rationalAsymptote(expression, variable);
	if (rational !== null) return [rational];

	const left = branchAt(expression, variable, f, -1);
	const right = branchAt(expression, variable, f, 1);
	const found: Asymptote[] = [];
	if (left !== null && right !== null && sameBranch(left, right)) {
		found.push({ ...left, side: 'both' });
	} else {
		if (left !== null) found.push({ ...left, side: 'left' });
		if (right !== null) found.push({ ...right, side: 'right' });
	}
	const order: Readonly<Record<AsymptoteKind, number>> = {
		vertical: 0,
		horizontal: 1,
		oblique: 2,
		curve: 3
	};
	// Tri stable : −∞ avant +∞ dans une même nature
	return found.sort((a, b) => order[a.kind] - order[b.kind]);
}

/** Le degré d'un polynôme asymptote → sa nature. */
function kindOfDegree(degree: number): AsymptoteKind {
	return degree <= 0 ? 'horizontal' : degree === 1 ? 'oblique' : 'curve';
}

/** Une fraction rationnelle : le quotient de la division euclidienne, des deux côtés. */
function rationalAsymptote(expression: MathNode, variable: string): Asymptote | null {
	let found;
	try {
		found = rationalQuotient(expression, variable);
	} catch {
		return null;
	}
	if (found === null) return null;
	return {
		kind: kindOfDegree(found.coefficients.length - 1),
		side: 'both',
		approached: false,
		coefficients: found.coefficients,
		exact: found.quotient
	};
}

/** Deux branches identiques (même nature, même écriture ou mêmes coefficients). */
function sameBranch(left: Branch, right: Branch): boolean {
	if (left.kind !== right.kind || left.approached !== right.approached) return false;
	if (left.coefficients.length !== right.coefficients.length) return false;
	return left.coefficients.every(
		(c, k) =>
			Math.abs(c - right.coefficients[k]) <=
			(left.approached ? LIMIT_TOLERANCE : 1e-12) * Math.max(1, Math.abs(c))
	);
}

/** La branche d'un côté (−1 en −∞, 1 en +∞), exacte si les limites le sont. */
function branchAt(
	expression: MathNode,
	variable: string,
	f: (x: number) => number | null,
	sign: 1 | -1
): Branch | null {
	const x = variableNode(variable);
	const overflows = overflowTest(expression, variable);
	const limit = limitOf(expression, variable, infinityAt(sign));
	if (limit.status === 'unknown') return numericBranch(f, sign, 0, overflows);
	if (!isInfinity(limit.value)) {
		const value = valueOf(limit.value);
		if (value === null) return numericBranch(f, sign, 0, overflows);
		if (!differsFromPolynomial(f, [value], sign)) return null;
		return { kind: 'horizontal', approached: false, coefficients: [value], exact: limit.value };
	}

	// f → ±∞ : la pente m = lim f(x)/x
	const slope = limitOf(divide(expression, x, 'fraction'), variable, infinityAt(sign));
	if (slope.status === 'unknown') return numericBranch(f, sign, 1, overflows);
	// m infinie : une courbe asymptote, peut-être (approchée)
	if (isInfinity(slope.value)) return numericBranch(f, sign, 2, overflows);
	const m = valueOf(slope.value);
	if (m === null) return numericBranch(f, sign, 1, overflows);
	if (m === 0) return null;

	// L'ordonnée à l'origine p = lim (f(x) − m x)
	const intercept = limitOf(
		subtract(expression, multiply(slope.value, x, 'implicit')),
		variable,
		infinityAt(sign)
	);
	if (intercept.status === 'unknown') return numericBranch(f, sign, 1, overflows);
	if (isInfinity(intercept.value)) return null;
	const p = valueOf(intercept.value);
	if (p === null) return numericBranch(f, sign, 1, overflows);
	if (!differsFromPolynomial(f, [p, m], sign)) return null;
	return {
		kind: 'oblique',
		approached: false,
		coefficients: [p, m],
		exact: tangentLine(slope.value, intercept.value, variable)
	};
}

/** f déborde-t-elle des flottants en x (±∞ calculé, pas hors du domaine) ? */
function overflowTest(expression: MathNode, variable: string): (x: number) => boolean {
	try {
		const compiled = compile(expression);
		return (x) => {
			try {
				return Math.abs(compiled({ [variable]: x })) === Infinity;
			} catch {
				return false;
			}
		};
	} catch {
		return () => false;
	}
}

/**
 * La branche mesurée par le sondage, de degré au moins `minDegree` (0 :
 * horizontale permise ; 1 : oblique ou courbe ; 2 : courbe seulement).
 *
 * Revue : quand f DÉBORDE des flottants là où le sondage regarde
 * (ln(1 + e^x) : e^x = ∞ au-delà de 709), on sonde de nouveau plus près, sous
 * la plus grande abscisse où f est encore finie.
 */
function numericBranch(
	f: (x: number) => number | null,
	sign: 1 | -1,
	minDegree: 0 | 1 | 2,
	overflows: (x: number) => boolean
): Branch | null {
	const usual = measuredBranch(f, sign, minDegree, [LARGE_X_VALUES, HUGE_X_VALUES]);
	if (usual !== null || !overflows(sign * FAR_PROBE)) return usual;
	let reach: number | null = null;
	for (let x = FAR_PROBE; x >= MIN_OVERFLOW_REACH; x /= 2) {
		if (f(sign * x) !== null) {
			reach = x;
			break;
		}
	}
	if (reach === null) return null;
	const probes = [reach / 8, reach / 4, reach / 2, reach];
	return measuredBranch(f, sign, minDegree, [probes], reach / PROBE_REACH);
}

/** La branche mesurée sur ces sondes (limite) et à cette échelle (ajustement). */
function measuredBranch(
	f: (x: number) => number | null,
	sign: 1 | -1,
	minDegree: 0 | 1 | 2,
	limitProbes: readonly (readonly number[])[],
	probeScale?: number
): Branch | null {
	if (minDegree === 0) {
		let limit: number | null = null;
		for (const probes of limitProbes) {
			limit ??= estimateLimit(
				f,
				probes.map((x) => sign * x)
			);
		}
		if (limit !== null) {
			if (!differsFromPolynomial(f, [limit], sign)) return null;
			return { kind: 'horizontal', approached: true, coefficients: [limit] };
		}
	}
	if (minDegree <= 1) {
		const line = fitPolynomialBranch(f, 1, sign, probeScale);
		if (line !== null && Math.abs(line[1]) >= LIMIT_TOLERANCE) {
			if (!differsFromPolynomial(f, line, sign)) return null;
			return { kind: 'oblique', approached: true, coefficients: line };
		}
	}
	const curve = fitAsymptoteBranch(f, sign, probeScale);
	if (curve === null || curve.length < 3) return null;
	if (!differsFromPolynomial(f, curve, sign)) return null;
	return { kind: 'curve', approached: true, coefficients: curve };
}
