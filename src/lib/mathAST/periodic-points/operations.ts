/**
 * Opérations sur les ensembles de points périodiques (ADR 0047) : réunion,
 * points communs, différence, appartenance d'un point, mise en écriture.
 * Une seule de chaque, pour le domaine et pour le solveur.
 *
 * Calcul EXACT quand les points se lisent `c + q·π` et les périodes `q·π`
 * (c, q rationnels) : deux points sont congrus modulo T = p·π quand leurs
 * parties rationnelles sont égales (π irrationnel) et que (q − q′)/p est
 * entier. Sinon, comparaison approchée à 10⁻⁹ près, si l'appelant l'a
 * demandée (`approximate`, le solveur seulement) ; faute de quoi : `null`.
 *
 * Écriture (celle du solveur, `reduceByDivision` d'origine) : la période est
 * raccourcie tant que l'ensemble des bases le permet ; dans chaque orbite
 * ainsi réunie, la base la plus proche de 0 (la positive à égalité) ; les
 * bases et les points isolés en ordre croissant. Une base recopiée sur la
 * période commune garde l'écriture de l'appelant (`PointKit.translate`).
 * Amendement du 2026-11-29 : quand une valeur de la famille s'écrit sans π
 * (`−2 + kπ`), c'est elle la base, et les bases de même décalage s'écrivent
 * de part et d'autre d'elle (`aroundPiFreeBase`).
 *
 * Garde-fous : périodes sans commune mesure → `null` ; plus de 512 points sur
 * la période commune → `null`.
 *
 * @module mathAST/periodic-points/operations
 */

import type { Rational } from '../normal/types';
import type { Period, PeriodicOptions, PeriodicPoints, PointKit } from './types';
import {
	addRational,
	divRational,
	mulRational,
	subRational,
	rationalToNumber
} from '../normal/rational';
import {
	type PiAffine,
	hasPiFreeSibling,
	isIntegerRatio,
	lcmBig,
	piAffineParts,
	piPeriodParts,
	sameRational,
	turnsToCentre
} from './exact';

// =============================================================================
// Constantes
// =============================================================================

/** Tolérance du repli approché (celle du solveur). */
const TOLERANCE = 1e-9;

/** Au-delà, des périodes trop éloignées : refus plutôt qu'un long calcul. */
export const MAX_POINTS = 512;

// =============================================================================
// Types internes
// =============================================================================

/** Un point de l'appelant, sa valeur approchée et, s'il se lit `c + q·π`, ses parties exactes. */
interface Located<P> {
	readonly point: P;
	readonly numeric: number;
	readonly exact: PiAffine | null;
}

/** Une période et, si elle se lit `q·π`, son q exact. */
interface LocatedPeriod {
	readonly period: Period;
	readonly exact: Rational | null;
}

/** Un ensemble lu : bases et isolés situés, période située (`null` sans base). */
interface LocatedSet<P> {
	readonly bases: readonly Located<P>[];
	readonly period: LocatedPeriod | null;
	readonly isolated: readonly Located<P>[];
}

/** Un ensemble lu qui a une famille (période non nulle). */
interface LocatedFamily<P> extends LocatedSet<P> {
	readonly period: LocatedPeriod;
}

function hasFamily<P>(set: LocatedSet<P>): set is LocatedFamily<P> {
	return set.period !== null;
}

/** Indécidable sans repli approché : on abandonne l'opération. */
class Undecidable extends Error {}

// =============================================================================
// Lecture
// =============================================================================

function exactNumber(parts: PiAffine): number {
	return rationalToNumber(parts.c) + rationalToNumber(parts.q) * Math.PI;
}

function locate<P>(point: P, kit: PointKit<P>): Located<P> {
	const exact = piAffineParts(kit.node(point));
	const numeric = kit.numeric(point) ?? (exact === null ? null : exactNumber(exact));
	if (numeric === null || !Number.isFinite(numeric)) throw new Undecidable();
	return { point, numeric, exact };
}

function locatePeriod(period: Period): LocatedPeriod {
	return { period, exact: piPeriodParts(period.node) };
}

function locateSet<P>(set: PeriodicPoints<P>, kit: PointKit<P>): LocatedSet<P> {
	const bases = set.bases.map((b) => locate(b, kit));
	// Des bases sans période : les jeter en silence ferait disparaître des points
	if (bases.length > 0 && set.period === null) throw new Undecidable();
	const period = bases.length > 0 && set.period !== null ? locatePeriod(set.period) : null;
	return {
		bases: period === null ? [] : bases,
		period,
		isolated: set.isolated.map((p) => locate(p, kit))
	};
}

// =============================================================================
// Comparaisons
// =============================================================================

/**
 * `a ≡ b (mod period)`, ou `a = b` sans période. Exact quand tout se lit
 * `c + q·π` ; sinon approché si permis ; sinon indécidable.
 */
function congruent<P>(
	a: Located<P>,
	b: Located<P>,
	period: LocatedPeriod | null,
	options: PeriodicOptions
): boolean {
	if (a.exact !== null && b.exact !== null) {
		const sameShift = sameRational(a.exact.c, b.exact.c);
		const dq = subRational(a.exact.q, b.exact.q);
		if (period === null) return sameShift && dq.n === 0n;
		if (period.exact !== null) return sameShift && isIntegerRatio(dq, period.exact);
	}
	if (options.approximate !== true) throw new Undecidable();
	if (period === null) return Math.abs(a.numeric - b.numeric) < TOLERANCE;
	const T = period.period.numeric;
	const r = (((a.numeric - b.numeric) % T) + T) % T;
	return r < TOLERANCE || T - r < TOLERANCE;
}

/** `a + shift`, exact si possible. */
function shifted<P>(a: Located<P>, shift: LocatedPeriod, divisor: number): Located<P> {
	const exactShift =
		a.exact !== null && shift.exact !== null
			? divRational(shift.exact, { n: BigInt(divisor), d: 1n })
			: null;
	return {
		point: a.point,
		numeric: a.numeric + shift.period.numeric / divisor,
		exact:
			a.exact !== null && exactShift !== null
				? { c: a.exact.c, q: addRational(a.exact.q, exactShift) }
				: null
	};
}

function inFamily<P>(point: Located<P>, set: LocatedSet<P>, options: PeriodicOptions): boolean {
	return set.period !== null && set.bases.some((b) => congruent(point, b, set.period, options));
}

function inSet<P>(point: Located<P>, set: LocatedSet<P>, options: PeriodicOptions): boolean {
	return (
		inFamily(point, set, options) || set.isolated.some((p) => congruent(point, p, null, options))
	);
}

// =============================================================================
// Période commune et recopie des bases
// =============================================================================

/**
 * Le plus petit multiple de la plus longue période que toutes divisent,
 * `null` s'il n'y en a pas (ou au-delà de `maxCommonMultiple`).
 */
function commonPeriod<P>(
	periods: readonly LocatedPeriod[],
	kit: PointKit<P>,
	options: PeriodicOptions
): LocatedPeriod | null {
	const longest = periods.reduce((a, b) => (b.period.numeric > a.period.numeric ? b : a));
	let multiple: number | null = null;

	const exacts = periods.flatMap((p) => (p.exact === null ? [] : [p.exact]));
	if (exacts.length === periods.length && longest.exact !== null) {
		const D = exacts.reduce((acc, r) => lcmBig(acc, r.d), 1n);
		const L = exacts.reduce((acc, r) => lcmBig(acc, (r.n * D) / r.d), 1n);
		const m = divRational({ n: L, d: D }, longest.exact);
		const asNumber = Number(m.n / m.d);
		if (options.maxCommonMultiple !== undefined && asNumber > options.maxCommonMultiple) {
			return null;
		}
		multiple = asNumber;
	} else {
		if (options.approximate !== true) throw new Undecidable();
		const bound = options.maxCommonMultiple ?? MAX_POINTS;
		for (let m = 1; m <= bound && multiple === null; m++) {
			const candidate = m * longest.period.numeric;
			const divides = periods.every((p) => {
				const ratio = candidate / p.period.numeric;
				return Math.abs(ratio - Math.round(ratio)) < TOLERANCE;
			});
			if (divides) multiple = m;
		}
		if (multiple === null) return null;
	}

	if (multiple === 1) return longest;
	return {
		period: {
			node: kit.multiplyPeriod(longest.period.node, multiple),
			numeric: multiple * longest.period.numeric
		},
		exact:
			longest.exact === null ? null : mulRational(longest.exact, { n: BigInt(multiple), d: 1n })
	};
}

/** Nombre de recopies d'une famille de période `period` sur `common`. */
function copiesOf(period: LocatedPeriod, common: LocatedPeriod): number | null {
	if (period.exact !== null && common.exact !== null) {
		const ratio = divRational(common.exact, period.exact);
		return ratio.n % ratio.d === 0n ? Number(ratio.n / ratio.d) : null;
	}
	const ratio = common.period.numeric / period.period.numeric;
	const copies = Math.round(ratio);
	return Math.abs(ratio - copies) > TOLERANCE || copies < 1 ? null : copies;
}

/**
 * Les bases de chaque famille recopiées sur la période commune
 * (`x₀ + k·T`, k = 0 … L/T − 1), dédoublonnées modulo cette période.
 */
function layOut<P>(
	families: readonly LocatedFamily<P>[],
	common: LocatedPeriod,
	kit: PointKit<P>,
	options: PeriodicOptions
): Located<P>[] | null {
	const plan: { family: LocatedFamily<P>; copies: number }[] = [];
	let total = 0;
	for (const family of families) {
		const copies = copiesOf(family.period, common);
		if (copies === null) return null;
		total += copies * family.bases.length;
		plan.push({ family, copies });
	}
	if (total > (options.maxPoints ?? MAX_POINTS)) return null;

	const points: Located<P>[] = [];
	for (const { family, copies } of plan) {
		const period = family.period;
		for (const base of family.bases) {
			for (let k = 0; k < copies; k++) {
				const numeric = base.numeric + k * period.period.numeric;
				const exact =
					base.exact !== null && period.exact !== null
						? {
								c: base.exact.c,
								q: addRational(base.exact.q, mulRational(period.exact, { n: BigInt(k), d: 1n }))
							}
						: null;
				const candidate: Located<P> = { point: base.point, numeric, exact };
				if (points.some((p) => congruent(p, candidate, common, options))) continue;
				points.push({
					point: kit.translate(base.point, k, period.period, numeric),
					numeric,
					exact
				});
			}
		}
	}
	return points;
}

// =============================================================================
// Écriture
// =============================================================================

/** Le plus proche de 0, le positif à égalité (règle du solveur). */
function closestToZero<P>(orbit: readonly Located<P>[]): Located<P> {
	return orbit.reduce((x, y) =>
		Math.abs(y.numeric) < Math.abs(x.numeric) - TOLERANCE ||
		(Math.abs(Math.abs(y.numeric) - Math.abs(x.numeric)) <= TOLERANCE && y.numeric > x.numeric)
			? y
			: x
	);
}

/**
 * Diviser la période par d tant que l'ensemble des bases est invariant par
 * translation de T/d : `{π/6, 5π/6, −π/6, −5π/6} + 2kπ` devient
 * `{−π/6, π/6} + kπ`. De chaque orbite, la base la plus proche de 0.
 */
function reduce<P>(
	bases: readonly Located<P>[],
	period: LocatedPeriod,
	kit: PointKit<P>,
	options: PeriodicOptions
): { bases: readonly Located<P>[]; period: LocatedPeriod } {
	let current = bases;
	let currentPeriod = period;
	const maxDivisions = options.maxDivisions ?? Number.POSITIVE_INFINITY;

	for (let i = 0; i < maxDivisions; i++) {
		const divisors =
			options.divisors ?? Array.from({ length: Math.max(0, current.length - 1) }, (_, j) => j + 2);
		const divisor = divisors.find((d) => {
			if (current.length % d !== 0) return false;
			return current.every((b) => {
				const moved = shifted(b, currentPeriod, d);
				return current.some((other) => congruent(other, moved, currentPeriod, options));
			});
		});
		if (divisor === undefined) break;

		const reduced: LocatedPeriod = {
			period: {
				node: kit.dividePeriod(currentPeriod.period.node, divisor),
				numeric: currentPeriod.period.numeric / divisor
			},
			exact:
				currentPeriod.exact === null
					? null
					: divRational(currentPeriod.exact, { n: BigInt(divisor), d: 1n })
		};
		const kept: Located<P>[] = [];
		for (const b of current) {
			if (kept.some((k) => congruent(k, b, reduced, options))) continue;
			kept.push(closestToZero(current.filter((o) => congruent(o, b, reduced, options))));
		}
		current = kept;
		currentPeriod = reduced;
	}

	return { bases: current, period: currentPeriod };
}

/**
 * La famille d'un décalage sans π écrite « en u, puis décalée » : la valeur
 * sans π est la base (`π − 2 + kπ` → `−2 + kπ`), les bases de même décalage de
 * part et d'autre d'elle (`{−3 ; 3π/4 − 3 ; 5π/4 − 3} + kπ` →
 * `{−3 − π/4 ; −3 ; π/4 − 3} + kπ`). En exact seulement ; les autres bases
 * gardent leur écriture.
 */
function aroundPiFreeBase<P>(
	bases: readonly Located<P>[],
	period: LocatedPeriod,
	kit: PointKit<P>
): readonly Located<P>[] {
	const p = period.exact;
	if (p === null) return bases;
	const exacts = bases.flatMap((b) => (b.exact === null ? [] : [b.exact]));
	return bases.map((base) => {
		const exact = base.exact;
		if (exact === null || !hasPiFreeSibling(exact, exacts, p)) return base;
		const turns = turnsToCentre(exact.q, p);
		if (turns === 0n) return base;
		const numeric = base.numeric - Number(turns) * period.period.numeric;
		return {
			point: kit.translate(base.point, -Number(turns), period.period, numeric),
			numeric,
			exact: { c: exact.c, q: subRational(exact.q, mulRational(p, { n: turns, d: 1n })) }
		};
	});
}

function ascending<P>(points: readonly Located<P>[]): Located<P>[] {
	return [...points].sort((a, b) => a.numeric - b.numeric);
}

/** Les points isolés distincts, hors de la famille, en ordre croissant. */
function cleanIsolated<P>(
	isolated: readonly Located<P>[],
	family: LocatedSet<P>,
	options: PeriodicOptions
): Located<P>[] {
	const kept: Located<P>[] = [];
	for (const p of isolated) {
		if (inFamily(p, family, options)) continue;
		if (kept.some((k) => congruent(k, p, null, options))) continue;
		kept.push(p);
	}
	return ascending(kept);
}

/** Mise en écriture d'une famille déjà recopiée sur `period`, et de ses isolés. */
function written<P>(
	bases: readonly Located<P>[],
	period: LocatedPeriod | null,
	isolated: readonly Located<P>[],
	kit: PointKit<P>,
	options: PeriodicOptions
): PeriodicPoints<P> {
	if (period === null || bases.length === 0) {
		const none: LocatedSet<P> = { bases: [], period: null, isolated: [] };
		return {
			bases: [],
			period: null,
			isolated: cleanIsolated(isolated, none, options).map((p) => p.point)
		};
	}
	const r = reduce(bases, period, kit, options);
	const family: LocatedSet<P> = { bases: r.bases, period: r.period, isolated: [] };
	return {
		bases: ascending(aroundPiFreeBase(r.bases, r.period, kit)).map((b) => b.point),
		period: r.period.period,
		isolated: cleanIsolated(isolated, family, options).map((p) => p.point)
	};
}

/** Les familles recopiées sur leur période commune ; `null` si elles n'en ont pas. */
function onCommonPeriod<P>(
	sets: readonly LocatedSet<P>[],
	kit: PointKit<P>,
	options: PeriodicOptions
): { period: LocatedPeriod; points: Located<P>[][] } | null {
	const families = sets.filter(hasFamily);
	if (families.length === 0) return null;
	const common = commonPeriod(
		families.map((f) => f.period),
		kit,
		options
	);
	if (common === null) return null;
	const points: Located<P>[][] = [];
	for (const set of sets) {
		if (!hasFamily(set)) {
			points.push([]);
			continue;
		}
		const laid = layOut([set], common, kit, options);
		if (laid === null) return null;
		points.push(laid);
	}
	return { period: common, points };
}

function attempt<T>(run: () => T | null): T | null {
	try {
		return run();
	} catch (error) {
		if (error instanceof Undecidable) return null;
		throw error;
	}
}

// =============================================================================
// API
// =============================================================================

/**
 * La mise en écriture d'un ensemble : période la plus courte permise, base la
 * plus proche de 0 dans chaque orbite réunie, ordre croissant, points isolés
 * distincts et hors de la famille. `null` si indécidable.
 */
export function writePeriodicPoints<P>(
	set: PeriodicPoints<P>,
	kit: PointKit<P>,
	options: PeriodicOptions = {}
): PeriodicPoints<P> | null {
	return unionPeriodicPoints([set], kit, options);
}

/**
 * La réunion d'ensembles de points : les familles sur leur période commune,
 * dédoublonnées, puis mises en écriture ; les points isolés qui ne sont pas
 * déjà dans la famille. `null` : périodes sans commune mesure, plus de 512
 * points, ou point indécidable.
 */
export function unionPeriodicPoints<P>(
	sets: readonly PeriodicPoints<P>[],
	kit: PointKit<P>,
	options: PeriodicOptions = {}
): PeriodicPoints<P> | null {
	return attempt(() => {
		const located = sets.map((s) => locateSet(s, kit));
		const isolated = located.flatMap((s) => s.isolated);
		const families = located.filter(hasFamily);
		if (families.length === 0) return written([], null, isolated, kit, options);

		const common = commonPeriod(
			families.map((f) => f.period),
			kit,
			options
		);
		if (common === null) return null;
		const bases = layOut(families, common, kit, options);
		if (bases === null) return null;
		return written(bases, common, isolated, kit, options);
	});
}

/**
 * Les points communs aux deux ensembles. Deux familles se coupent sur leur
 * période commune ; un point isolé de l'un est gardé s'il est dans l'autre.
 */
export function commonPeriodicPoints<P>(
	a: PeriodicPoints<P>,
	b: PeriodicPoints<P>,
	kit: PointKit<P>,
	options: PeriodicOptions = {}
): PeriodicPoints<P> | null {
	return attempt(() => {
		const [la, lb] = [locateSet(a, kit), locateSet(b, kit)];
		const isolated = [
			...la.isolated.filter((p) => inSet(p, lb, options)),
			...lb.isolated.filter((p) => inSet(p, la, options))
		];
		if (la.period === null || lb.period === null) {
			return written([], null, isolated, kit, options);
		}
		const laid = onCommonPeriod([la, lb], kit, options);
		if (laid === null) return null;
		const [pointsA, pointsB] = laid.points;
		const bases = pointsA.filter((p) => pointsB.some((q) => congruent(p, q, laid.period, options)));
		return written(bases, laid.period, isolated, kit, options);
	});
}

/**
 * `a` privé des points de `b`. Une famille privée d'une autre reste une
 * famille (kπ/2 privé de kπ → π/2 + kπ) ; une famille privée d'un de ses
 * points ne s'écrit pas ici : `null`.
 */
export function differencePeriodicPoints<P>(
	a: PeriodicPoints<P>,
	b: PeriodicPoints<P>,
	kit: PointKit<P>,
	options: PeriodicOptions = {}
): PeriodicPoints<P> | null {
	return attempt(() => {
		const [la, lb] = [locateSet(a, kit), locateSet(b, kit)];
		const isolated = la.isolated.filter((p) => !inSet(p, lb, options));
		if (la.period === null) return written([], null, isolated, kit, options);
		if (lb.isolated.some((p) => inFamily(p, la, options))) return null;
		if (lb.period === null) return written(la.bases, la.period, isolated, kit, options);

		const laid = onCommonPeriod([la, lb], kit, options);
		if (laid === null) return null;
		const [pointsA, pointsB] = laid.points;
		const bases = pointsA.filter(
			(p) => !pointsB.some((q) => congruent(p, q, laid.period, options))
		);
		return written(bases, laid.period, isolated, kit, options);
	});
}

/** Le point appartient-il à l'ensemble ? `null` si indécidable. */
export function containsPeriodicPoint<P>(
	set: PeriodicPoints<P>,
	point: P,
	kit: PointKit<P>,
	options: PeriodicOptions = {}
): boolean | null {
	return attempt(() => inSet(locate(point, kit), locateSet(set, kit), options));
}
