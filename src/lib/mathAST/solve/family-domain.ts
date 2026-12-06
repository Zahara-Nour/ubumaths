/**
 * Une famille périodique de solutions coupée par le domaine
 *
 * Les solutions d'un produit ou d'un quotient nul sont celles des facteurs,
 * à condition que l'expression soit définie : `√(x − 2) cos x = 0` ne garde
 * de π/2 + kπ que les membres ≥ 2 (V147), `tan(x − 1) sin(2x − 2) = 0` perd
 * les membres où tan n'est pas définie (V148), `sin x / x = 0` perd 0 (V149).
 *
 * Le domaine se lit en « coupes » : une borne inférieure (un seul intervalle
 * [L ; +∞[ ou ]L ; +∞[), des familles retirées (valeurs interdites de tan,
 * zéros périodiques d'un dénominateur), des points retirés. Ce qui ne se lit
 * pas ainsi (deux intervalles, borne supérieure, domaine non calculé) rend
 * `null` : l'appelant n'écrit pas de famille.
 *
 * @module mathAST/solve/family-domain
 */

import type { MathNode } from '../types';
import type { Domain } from '../domain/types';
import type {
	FamilyIntegers,
	PeriodicSolutionFamily,
	RestrictedSolutionFamily,
	Solution
} from './types';
import { computeDomain } from '../domain/compute';
import { computeNumericValue } from '../eval/numeric-value';
import { isInfinity } from '../guards';
import { periodicMember } from '../common/periodic-member';
import { differencePeriodicFamily, mergePeriodicFamilies } from './periodic';

// =============================================================================
// Types
// =============================================================================

/** Une borne inférieure du domaine : x ≥ value, ou x > value (`strict`). */
export interface LowerBound {
	readonly value: number;
	readonly strict: boolean;
}

/** Ce que le domaine retire d'une famille. */
export interface FamilyCuts {
	/** Borne inférieure (`null` : aucune) */
	readonly lower: LowerBound | null;
	/** Familles de points où l'expression n'est pas définie */
	readonly removedFamilies: readonly PeriodicSolutionFamily[];
	/** Points isolés où l'expression n'est pas définie */
	readonly removedPoints: readonly Solution[];
}

/**
 * La famille sur le domaine : entière (`whole`, peut-être privée de familles
 * entières : 1 + kπ/2 privé de 1 + π/2 + kπ → 1 + kπ), ou restreinte à des
 * rangs ℕ, ℕ*, ℤ* (`restricted`).
 */
export type FamilyOnDomain =
	| { readonly kind: 'whole'; readonly family: PeriodicSolutionFamily }
	| { readonly kind: 'restricted'; readonly family: RestrictedSolutionFamily };

// =============================================================================
// Constantes
// =============================================================================

/** Écart sous lequel deux valeurs sont tenues pour égales. */
const EPS = 1e-9;

/** Aucune coupe : l'expression est définie sur ℝ. */
export const NO_CUTS: FamilyCuts = { lower: null, removedFamilies: [], removedPoints: [] };

// =============================================================================
// Lire le domaine
// =============================================================================

/** Une valeur du domaine, solution exacte du solveur. */
function solutionOf(value: MathNode): Solution | null {
	const approximate = computeNumericValue(value);
	if (approximate === null || !Number.isFinite(approximate)) return null;
	return { value, approximate, exact: true };
}

/**
 * Les coupes d'un domaine, ou `null` s'il ne se lit pas en coupes : ℝ,
 * ℝ privé de familles et de points, un seul intervalle non majoré (avec des
 * points exclus).
 */
export function cutsOfDomain(domain: Domain): FamilyCuts | null {
	switch (domain.kind) {
		case 'universal':
			return NO_CUTS;
		case 'periodic_exclusion': {
			const bases = domain.basePoints.map(solutionOf);
			const points = domain.isolatedPoints.map(solutionOf);
			const period = computeNumericValue(domain.period);
			if (bases.some((b) => b === null) || points.some((p) => p === null)) return null;
			if (period === null || !Number.isFinite(period) || period <= 0) return null;
			return {
				lower: null,
				removedFamilies: [
					{
						baseSolutions: bases.filter((b) => b !== null),
						period: domain.period,
						periodNumeric: period
					}
				],
				removedPoints: points.filter((p) => p !== null)
			};
		}
		case 'interval_set': {
			if (domain.intervals.length !== 1) return null;
			const [only] = domain.intervals;
			if (!isInfinity(only.upper.value)) return null;
			const points = domain.excludedPoints.map((p) => solutionOf(p.value));
			if (points.some((p) => p === null)) return null;
			const removedPoints = points.filter((p) => p !== null);
			if (isInfinity(only.lower.value)) return { lower: null, removedFamilies: [], removedPoints };
			const value = computeNumericValue(only.lower.value);
			if (value === null || !Number.isFinite(value)) return null;
			return {
				lower: { value, strict: only.lower.type === 'open' },
				removedFamilies: [],
				removedPoints
			};
		}
		default:
			return null;
	}
}

/** Les coupes du domaine d'une expression, ou `null` (domaine non calculé, illisible). */
export function cutsOfExpression(expression: MathNode, variable: string): FamilyCuts | null {
	try {
		const result = computeDomain(expression, variable);
		if (result.unresolved !== undefined) return null;
		return cutsOfDomain(result.domain);
	} catch {
		return null;
	}
}

/** Les coupes réunies : la plus grande borne inférieure, tout ce qui est retiré. */
export function combineCuts(cuts: readonly FamilyCuts[]): FamilyCuts {
	let lower: LowerBound | null = null;
	for (const cut of cuts) {
		if (cut.lower === null) continue;
		if (
			lower === null ||
			cut.lower.value > lower.value + EPS ||
			(Math.abs(cut.lower.value - lower.value) <= EPS && cut.lower.strict)
		) {
			lower = cut.lower;
		}
	}
	return {
		lower,
		removedFamilies: cuts.flatMap((c) => c.removedFamilies),
		removedPoints: cuts.flatMap((c) => c.removedPoints)
	};
}

// =============================================================================
// Couper la famille
// =============================================================================

/** La valeur approchée d'une solution, `null` sans valeur finie. */
function valueOf(solution: Solution): number | null {
	const value = solution.approximate ?? computeNumericValue(solution.value);
	return value !== null && Number.isFinite(value) ? value : null;
}

/** Le rang j tel que value = base + j·period, ou `null` si ce n'est pas un membre. */
function rankOf(value: number, base: number, period: number): number | null {
	const j = Math.round((value - base) / period);
	return Math.abs(base + j * period - value) <= EPS * Math.max(1, Math.abs(value)) ? j : null;
}

/** La valeur est-elle dans la borne ? */
function aboveLower(value: number, lower: LowerBound | null): boolean {
	if (lower === null) return true;
	const tolerance = EPS * Math.max(1, Math.abs(lower.value));
	return lower.strict ? value > lower.value + tolerance : value >= lower.value - tolerance;
}

/** La valeur est-elle membre d'une des familles retirées, ou un des points retirés ? */
function isRemoved(value: number, cuts: FamilyCuts): boolean {
	const members = cuts.removedFamilies.some((family) =>
		family.baseSolutions.some((base) => {
			const b = valueOf(base);
			return b === null || rankOf(value, b, family.periodNumeric) !== null;
		})
	);
	if (members) return true;
	return cuts.removedPoints.some((point) => {
		const p = valueOf(point);
		return p === null || Math.abs(p - value) <= EPS * Math.max(1, Math.abs(value));
	});
}

/**
 * La famille sur le domaine décrit par `cuts`, ou `null` quand elle ne
 * s'écrit pas : reste vide ou non écrit par la brique, plusieurs bases
 * coupées, rang retiré ailleurs qu'au bord (`sin x / (x − π)` : kπ privé de
 * π), plusieurs points retirés de la famille.
 *
 * Restreinte : la base garde son écriture et le rang commence à 0 (ℕ) ou 1
 * (ℕ*) ; au-delà, la base devient le premier membre (ℕ). Sans borne, un seul
 * membre retiré, celui de la base : ℤ*.
 */
export function familyOnCuts(
	family: PeriodicSolutionFamily,
	cuts: FamilyCuts
): FamilyOnDomain | null {
	// 1. Les familles retirées (leurs points isolés sont des points retirés)
	let rest: PeriodicSolutionFamily | null = family;
	for (const removed of cuts.removedFamilies) {
		if (rest === null) return null;
		rest = differencePeriodicFamily(
			rest,
			{
				baseSolutions: removed.baseSolutions,
				period: removed.period,
				periodNumeric: removed.periodNumeric
			},
			[]
		);
	}
	if (rest === null) return null;

	// 2. Les points isolés de la famille hors du domaine
	const isolated = (rest.isolatedSolutions ?? []).filter((solution) => {
		const value = valueOf(solution);
		return value !== null && aboveLower(value, cuts.lower) && !isRemoved(value, cuts);
	});

	// 3. Les points retirés qui sont des membres de la famille
	const shortest = mergePeriodicFamilies([{ ...rest, isolatedSolutions: [] }]) ?? rest;
	const bases = shortest.baseSolutions;
	const period = shortest.periodNumeric;
	const memberRanks = (base: number): number[] =>
		cuts.removedPoints.flatMap((point) => {
			const value = valueOf(point);
			// Un point sans valeur : on ne sait pas s'il est membre, on le compte
			// (rang NaN, jamais un rang écrit), comme `isRemoved`
			if (value === null) return [Number.NaN];
			const rank = rankOf(value, base, period);
			return rank === null ? [] : [rank];
		});
	const touched = bases.some((base) => {
		const b = valueOf(base);
		return b === null || memberRanks(b).length > 0;
	});

	if (cuts.lower === null && !touched) {
		// L'écriture reçue (ou celle de la brique après une différence) reste
		const kept: PeriodicSolutionFamily = {
			baseSolutions: rest.baseSolutions,
			period: rest.period,
			periodNumeric: rest.periodNumeric,
			...(isolated.length > 0 ? { isolatedSolutions: isolated } : {})
		};
		return { kind: 'whole', family: kept };
	}

	// 4. Restreinte : une seule base
	if (bases.length !== 1) return null;
	const [baseSolution] = bases;
	const base = valueOf(baseSolution);
	if (base === null || !Number.isFinite(period) || period <= 0) return null;
	const ranks = [...new Set(memberRanks(base))].sort((a, b) => a - b);
	if (ranks.some((rank) => Number.isNaN(rank))) return null;
	const withIsolated = (restricted: Omit<RestrictedSolutionFamily, 'isolatedSolutions'>) => ({
		kind: 'restricted' as const,
		family: { ...restricted, ...(isolated.length > 0 ? { isolatedSolutions: isolated } : {}) }
	});

	if (cuts.lower === null) {
		if (ranks.length !== 1 || ranks[0] !== 0) return null;
		return withIsolated({
			base: baseSolution,
			period: shortest.period,
			periodNumeric: period,
			integers: 'ℤ*'
		});
	}

	// Le premier rang dans le domaine, puis ceux retirés au bord
	let first = Math.ceil((cuts.lower.value - base) / period - EPS);
	while (!aboveLower(base + first * period, cuts.lower)) first++;
	const remaining = ranks.filter((rank) => rank >= first);
	for (const rank of remaining) {
		if (rank !== first) return null;
		first++;
	}

	if (first === 0 || first === 1) {
		const integers: FamilyIntegers = first === 0 ? 'ℕ' : 'ℕ*';
		return withIsolated({
			base: baseSolution,
			period: shortest.period,
			periodNumeric: period,
			integers
		});
	}
	const value = periodicMember(baseSolution.value, first, shortest.period);
	return withIsolated({
		base: { value, approximate: base + first * period, exact: baseSolution.exact },
		period: shortest.period,
		periodNumeric: period,
		integers: 'ℕ'
	});
}

/**
 * Les premiers membres d'une famille restreinte, pour `solutions` (une liste
 * d'une période, comme pour une famille entière) : la base (ℕ), le membre de
 * rang 1 (ℕ*), ceux de rangs ±1 (ℤ*), et les points isolés.
 */
export function firstMembers(family: RestrictedSolutionFamily): Solution[] {
	const base = valueOf(family.base) ?? Number.NaN;
	const member = (k: number): Solution =>
		k === 0
			? family.base
			: {
					value: periodicMember(family.base.value, k, family.period),
					approximate: base + k * family.periodNumeric,
					exact: family.base.exact
				};
	const ranks = family.integers === 'ℕ' ? [0] : family.integers === 'ℕ*' ? [1] : [-1, 1];
	const members = [...(family.isolatedSolutions ?? []), ...ranks.map(member)];
	return members.sort((a, b) => (valueOf(a) ?? 0) - (valueOf(b) ?? 0));
}
