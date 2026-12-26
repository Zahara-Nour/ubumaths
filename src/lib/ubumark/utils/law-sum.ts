/**
 * La somme `S = X + Y` du bloc ```loi (chantier lois-post-bac, PR L1e ; phase 0 :
 * `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot1.md` § 5) : X et Y, supposées
 * indépendantes, écrites sur les deux lignes qui suivent.
 *
 * ```loi
 * S = X + Y
 * X ~ U(1 ; 6)
 * Y = 1 ; 2 ; 3 : 0,2 ; 0,5 ; 0,3
 * ```
 *
 * Une famille connue se reconnaît (B + B de même p, P + P, N + N, χ² + χ²) :
 * S suit la loi nommée, que le bloc lit comme si l'auteur l'avait écrite.
 * Deux lois finies (tableau, binomiale exacte, uniforme discrète) : la loi de S
 * par toutes les paires, en fractions exactes. Sinon : refus, avec E(S) et V(S),
 * qui se calculent toujours.
 *
 * @module ubumark/utils/law-sum
 */

import { Fraction } from '#lib/statistics/fraction.ts';
import { binomialDistribution } from '#lib/statistics/binomial.ts';
import { hypergeometricDistribution, hypergeometricTable } from '#lib/statistics/hypergeometric.ts';
import { finiteLawSum, type FiniteLaw } from '#lib/statistics/law-sum.ts';
import { twoParameterMoments } from '#lib/statistics/two-parameter-densities.ts';
import type { LawData } from '../types/stat-chart';

// =============================================================================
// Types
// =============================================================================

/** `S = X + Y` : les trois lettres */
export interface SumLine {
	variable: string;
	left: string;
	right: string;
}

export type SumResolution =
	/** S suit une loi nommée : sa ligne de tête sans la variable (`B(15 ; 0,3)`) */
	| { kind: 'family'; law: string }
	| { kind: 'finite'; law: FiniteLaw }
	| { kind: 'refused'; message: string };

/** E et V exactes ; `null` : le moment n'existe pas (Student, ν ⩽ 1 ou ν ⩽ 2) */
interface Moments {
	expectation: Fraction | null;
	variance: Fraction | null;
}

// =============================================================================
// Constantes
// =============================================================================

/** `S = X + Y` */
const SUM_LINE = /^([A-Z])\s*=\s*([A-Z])\s*\+\s*([A-Z])$/;

/** Les autres écritures d'une combinaison de variables, refusées en lot 1 : `S = X − Y`, `S = 2X + 1` */
const COMBINATION_LINE = /^[A-Z]\s*=\s*[-−+*×·/()\d\s,.]*[A-Z][-−+*×·/()\d\s,.A-Z]*$/;

/** Une loi nommée en opérande : `X ~ B(10 ; 0,3)`, `X suit B(10 ; 0,3)` */
const NAMED_OPERAND = /^([A-Z])\s*(?:~|suit\s)/;

/** Une loi donnée par un tableau en opérande, sur une ligne : `X = 1 ; 2 : 0,5 ; 0,5` */
const TABLE_OPERAND = /^([A-Z])\s*=\s*([^:=]*):([^:=]*)$/;

/** Valeurs de S au plus (phase 0, § 5) */
export const SUM_MAX_VALUES = 1000;

/** Au-delà, pas de tableau : comme une loi donnée par un tableau (`STAT_CHART_LIMITS.lawValues`) */
export const SUM_TABLE_VALUES = 12;

/** Au-delà, pas de bâtons : comme les deux lois superposées d'une approximation (L1d) */
export const SUM_CHART_VALUES = 60;

// =============================================================================
// Lecture
// =============================================================================

/** `S = X + Y`, ou null */
export function readSumLine(content: string): SumLine | null {
	const match = SUM_LINE.exec(content.trim());
	return match === null ? null : { variable: match[1], left: match[2], right: match[3] };
}

/**
 * `S = X − Y`, `S = 2X + 1`, `S = X × Y` : une combinaison de variables que le
 * lot 1 ne calcule pas (phase 0, § 5) — le message, sinon null
 */
export function combinationRefusal(content: string): string | null {
	const written = content.trim();
	if (readSumLine(written) !== null || !COMBINATION_LINE.test(written)) return null;
	return `${written.replace(/-/g, '−')} : seule la somme de deux variables aléatoires se calcule pour l’instant, par exemple S = X + Y`;
}

/**
 * Les lignes du bloc d'un opérande : `X ~ U(1 ; 6)` telle quelle, un tableau
 * sur une ligne en deux (`X = 1 ; 2` puis `P = 0,5 ; 0,5`) ; null si ce n'est
 * pas une loi
 */
export function operandLines(content: string): { variable: string; lines: string[] } | null {
	const written = content.trim();
	const named = NAMED_OPERAND.exec(written);
	if (named !== null) return { variable: named[1], lines: [written] };
	const table = TABLE_OPERAND.exec(written);
	if (table === null) return null;
	return {
		variable: table[1],
		lines: [`${table[1]} = ${table[2].trim()}`, `P = ${table[3].trim()}`]
	};
}

// =============================================================================
// Calcul
// =============================================================================

/** `0,3`, `3/10`, `30 %` : la valeur ; les paramètres ont été vérifiés par la loi */
function exact(written: string): Fraction {
	return Fraction.parse(written) ?? Fraction.ZERO;
}

/** Un nombre écrit pour le bloc : décimal exact (`4,25`), sinon fraction (`1/9`) */
export function blockNumber(value: Fraction): string {
	if (!value.isDecimal()) return value.toString();
	let places = 0;
	while (places < 40 && (value.num * 10n ** BigInt(places)) % value.den !== 0n) places++;
	const negative = value.num < 0n;
	const digits = (((negative ? -value.num : value.num) * 10n ** BigInt(places)) / value.den)
		.toString()
		.padStart(places + 1, '0');
	const shown = places === 0 ? digits : `${digits.slice(0, -places)},${digits.slice(-places)}`;
	return negative ? `-${shown}` : shown;
}

/**
 * La loi finie d'une variable, si elle en a une exacte : tableau, B(n ; p)
 * exacte, H(N ; K ; n), U(a ; b)
 */
function finiteOf(law: LawData): FiniteLaw | null {
	if (law.hypergeometric != null) {
		// L4b-H : sans cette branche, H passait pour un tableau sans probabilités (plantage)
		const { population, successes, draws } = law.hypergeometric;
		return hypergeometricTable(hypergeometricDistribution(population, successes, draws));
	}
	if (law.binomial !== null) {
		const distribution = binomialDistribution(law.binomial.n, exact(law.binomial.p));
		return {
			values: distribution.numerators.map((_, k) => new Fraction(BigInt(k))),
			probabilities: distribution.numerators.map(
				(num) => new Fraction(num, distribution.denominator)
			)
		};
	}
	if (law.uniform !== null) {
		const { a, b } = law.uniform;
		const share = new Fraction(1n, BigInt(b - a + 1));
		return {
			values: Array.from({ length: b - a + 1 }, (_, i) => new Fraction(BigInt(a + i))),
			probabilities: Array.from({ length: b - a + 1 }, () => share)
		};
	}
	if (
		law.geometric !== null ||
		law.density !== null ||
		law.poisson != null ||
		law.binomialFloat != null
	) {
		return null;
	}
	return {
		values: law.values.map(exact),
		probabilities: law.probabilities.map((p) => exact(p ?? ''))
	};
}

/** E et V d'une loi, exactes, d'après ses paramètres écrits */
function momentsOf(law: LawData): Moments {
	const one = Fraction.ONE;
	const binomial = law.binomial ?? law.binomialFloat ?? null;
	if (binomial != null) {
		const n = new Fraction(BigInt(binomial.n));
		const p = exact(binomial.p);
		return { expectation: n.mul(p), variance: n.mul(p).mul(one.sub(p)) };
	}
	if (law.geometric !== null) {
		const p = exact(law.geometric.p);
		return { expectation: one.div(p), variance: one.sub(p).div(p.mul(p)) };
	}
	if (law.poisson != null) {
		const lambda = exact(law.poisson.lambda);
		return { expectation: lambda, variance: lambda };
	}
	if (law.uniform !== null) {
		const n = BigInt(law.uniform.b - law.uniform.a + 1);
		return {
			expectation: new Fraction(BigInt(law.uniform.a + law.uniform.b), 2n),
			variance: new Fraction(n * n - 1n, 12n)
		};
	}
	if (law.density !== null) {
		const density = law.density.law;
		switch (density.family) {
			case 'uniform': {
				const a = exact(density.a);
				const b = exact(density.b);
				const width = b.sub(a);
				return {
					expectation: a.add(b).div(new Fraction(2n)),
					variance: width.mul(width).div(new Fraction(12n))
				};
			}
			case 'exponential': {
				const lambda = exact(density.lambda);
				return { expectation: one.div(lambda), variance: one.div(lambda.mul(lambda)) };
			}
			case 'normal':
				return { expectation: exact(density.mu), variance: exact(density.variance) };
			case 'student': {
				const nu = exact(density.nu);
				const two = new Fraction(2n);
				return {
					expectation: nu.greaterThan(one) ? Fraction.ZERO : null,
					variance: nu.greaterThan(two) ? nu.div(nu.sub(two)) : null
				};
			}
			case 'chi-squared': {
				const nu = exact(density.nu);
				return { expectation: nu, variance: nu.mul(new Fraction(2n)) };
			}
			// F(d₁ ; d₂), Γ(k ; λ), Bêta(a ; b) (L4b) : la somme est refusée, E et V dites
			case 'fisher':
			case 'gamma':
			case 'beta':
				return twoParameterMoments({
					family: density.family,
					first: exact(density.first),
					second: exact(density.second)
				});
		}
	}
	const finite = finiteOf(law)!;
	const expectation = finite.values.reduce(
		(total, x, i) => total.add(x.mul(finite.probabilities[i])),
		Fraction.ZERO
	);
	const square = finite.values.reduce(
		(total, x, i) => total.add(x.mul(x).mul(finite.probabilities[i])),
		Fraction.ZERO
	);
	return { expectation, variance: square.sub(expectation.mul(expectation)) };
}

/** `E(S) = E(X) + E(Y) = 8`, ou `E(S) n’existe pas` */
function momentText(letter: 'E' | 'V', sum: SumLine, x: Fraction | null, y: Fraction | null) {
	const name = `${letter}(${sum.variable})`;
	if (x === null || y === null) return `${name} n’existe pas`;
	return `${name} = ${letter}(${sum.left}) + ${letter}(${sum.right}) = ${blockNumber(x.add(y))}`;
}

/**
 * La loi de S = X + Y : une famille reconnue, la loi finie par toutes les
 * paires, ou le refus (E(S) et V(S) donnés quand même)
 */
export function resolveLawSum(sum: SumLine, x: LawData, y: LawData): SumResolution {
	// B(n ; p) + B(m ; p) = B(n + m ; p) : même p, quelle que soit son écriture (0,3 = 3/10)
	const bx = x.binomial ?? x.binomialFloat ?? null;
	const by = y.binomial ?? y.binomialFloat ?? null;
	if (bx != null && by != null && exact(bx.p).equals(exact(by.p))) {
		return { kind: 'family', law: `B(${bx.n + by.n} ; ${bx.p})` };
	}
	if (x.poisson != null && y.poisson != null) {
		const lambda = exact(x.poisson.lambda).add(exact(y.poisson.lambda));
		return { kind: 'family', law: `P(${blockNumber(lambda)})` };
	}
	const dx = x.density?.law;
	const dy = y.density?.law;
	if (dx?.family === 'normal' && dy?.family === 'normal') {
		const mu = exact(dx.mu).add(exact(dy.mu));
		const variance = exact(dx.variance).add(exact(dy.variance));
		return { kind: 'family', law: `N(${blockNumber(mu)} ; ${blockNumber(variance)})` };
	}
	if (dx?.family === 'chi-squared' && dy?.family === 'chi-squared') {
		return { kind: 'family', law: `χ²(${blockNumber(exact(dx.nu).add(exact(dy.nu)))})` };
	}
	const fx = finiteOf(x);
	const fy = finiteOf(y);
	if (fx !== null && fy !== null) {
		const outcome = finiteLawSum(fx, fy, SUM_MAX_VALUES);
		if (!outcome.ok) {
			return {
				kind: 'refused',
				message: `la loi de ${sum.variable} aurait ${outcome.count} valeurs : au plus ${SUM_MAX_VALUES}`
			};
		}
		return { kind: 'finite', law: outcome.law };
	}
	const mx = momentsOf(x);
	const my = momentsOf(y);
	return {
		kind: 'refused',
		message: `Je ne sais pas encore donner la loi de cette somme ; ${momentText('E', sum, mx.expectation, my.expectation)} et ${momentText('V', sum, mx.variance, my.variance)}`
	};
}
