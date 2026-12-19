/**
 * Statistiques — approcher une loi par une autre (chantier lois-post-bac, PR
 * L1d ; phase 0 : `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot1.md` § 4, Q-L1-5 (a))
 *
 * - les paramètres que choisit l'Atelier : la loi normale de même espérance et
 *   même variance, la loi de Poisson de même espérance ;
 * - chaque loi vue par ses queues (`TailLaw`), pour calculer la même
 *   probabilité sous la loi exacte et sous celle qui l'approche ;
 * - la correction de continuité : un événement d'une loi à valeurs entières
 *   élargi d'une demi-unité de chaque côté (P(X ⩽ 25) ≈ P(Y ⩽ 25,5)).
 *
 * Pas de règle « valable si n ⩾ 30, np ⩾ 5 » : l'écart affiché est le juge
 * (phase 0, § 4).
 *
 * ⚠️ Pas d'import `#lib` dans ce module (cf. v1) : chemins relatifs.
 *
 * @module statistics/approximation
 */

import { binomialMassFloat, binomialTailsFloat } from './binomial-float';
import { chiSquaredDensity, chiSquaredTails } from './chi-squared';
import { normalCdf, normalDensity } from './density';
import { Fraction } from './fraction';
import { hypergeometricDistribution, hypergeometricTails } from './hypergeometric';
import type { EventBounds, LawEvent, TailLaw } from './law-events';
import { poissonMass, poissonTails } from './poisson';
import { studentDensity, studentTails } from './student';
import {
	twoParameterMoments,
	twoParameterSupport,
	twoParameterTails,
	type TwoParameterLaw
} from './two-parameter-densities';

// =============================================================================
// Types
// =============================================================================

/** La loi approchée, paramètres en fractions (n et les bornes de U(a ; b) entiers) */
export type SourceLaw =
	| { readonly family: 'binomial'; readonly n: number; readonly p: Fraction }
	/** H(N ; K ; n) (L4b-H) : N individus, dont K succès, n tirages sans remise */
	| {
			readonly family: 'hypergeometric';
			readonly population: number;
			readonly successes: number;
			readonly draws: number;
	  }
	| { readonly family: 'geometric'; readonly p: Fraction }
	| { readonly family: 'poisson'; readonly lambda: Fraction }
	| { readonly family: 'uniform'; readonly a: number; readonly b: number }
	| { readonly family: 'uniform-density'; readonly a: Fraction; readonly b: Fraction }
	| { readonly family: 'exponential'; readonly lambda: Fraction }
	| { readonly family: 'normal'; readonly mu: Fraction; readonly variance: Fraction }
	| { readonly family: 'student'; readonly nu: Fraction }
	| { readonly family: 'chi-squared'; readonly nu: Fraction }
	/** F(d₁ ; d₂), Γ(k ; λ), Bêta(a ; b) (L4b) : approchées par une loi normale */
	| TwoParameterLaw;

/**
 * La loi qui approche : normale, de Poisson, de Student, du khi-deux, ou
 * binomiale (une loi hypergéométrique seulement, L4b-H)
 */
export type ApproximatingLaw =
	| { readonly family: 'normal'; readonly mu: Fraction; readonly variance: Fraction }
	| { readonly family: 'binomial'; readonly n: number; readonly p: Fraction }
	| { readonly family: 'poisson'; readonly lambda: Fraction }
	| { readonly family: 'student'; readonly nu: Fraction }
	| { readonly family: 'chi-squared'; readonly nu: Fraction };

/** Des paramètres choisis, ou la raison du refus (en français, sans « Ligne N : ») */
export type Chosen<T> =
	{ readonly ok: true; readonly law: T } | { readonly ok: false; readonly message: string };

// =============================================================================
// Constantes
// =============================================================================

const TWO = new Fraction(2n);
const TWELVE = new Fraction(12n);

// =============================================================================
// Fonctions
// =============================================================================

/** Une loi à valeurs entières (binomiale, hypergéométrique, géométrique, de Poisson, uniforme discrète) */
export function isDiscreteSource(law: SourceLaw): boolean {
	return (
		law.family === 'binomial' ||
		law.family === 'hypergeometric' ||
		law.family === 'geometric' ||
		law.family === 'poisson' ||
		law.family === 'uniform'
	);
}

/**
 * E et V d'une loi ; `null` pour V(T) quand ν ⩽ 2 (et E(T) quand ν ⩽ 1),
 * qui n'existent pas
 */
export function sourceMoments(law: SourceLaw): {
	expectation: Fraction | null;
	variance: Fraction | null;
} {
	switch (law.family) {
		case 'binomial': {
			const n = new Fraction(BigInt(law.n));
			return {
				expectation: n.mul(law.p),
				variance: n.mul(law.p).mul(Fraction.ONE.sub(law.p))
			};
		}
		case 'hypergeometric': {
			// E = nK/N, V = n (K/N)(1 − K/N)(N − n)/(N − 1)
			const share = new Fraction(BigInt(law.successes), BigInt(law.population));
			const expectation = new Fraction(BigInt(law.draws)).mul(share);
			const variance =
				law.population === 1
					? Fraction.ZERO
					: expectation
							.mul(Fraction.ONE.sub(share))
							.mul(new Fraction(BigInt(law.population - law.draws), BigInt(law.population - 1)));
			return { expectation, variance };
		}
		case 'geometric':
			return {
				expectation: Fraction.ONE.div(law.p),
				variance: Fraction.ONE.sub(law.p).div(law.p.mul(law.p))
			};
		case 'poisson':
			return { expectation: law.lambda, variance: law.lambda };
		case 'uniform': {
			const count = new Fraction(BigInt(law.b - law.a + 1));
			return {
				expectation: new Fraction(BigInt(law.a + law.b), 2n),
				variance: count.mul(count).sub(Fraction.ONE).div(TWELVE)
			};
		}
		case 'uniform-density': {
			const width = law.b.sub(law.a);
			return { expectation: law.a.add(law.b).div(TWO), variance: width.mul(width).div(TWELVE) };
		}
		case 'exponential':
			return {
				expectation: Fraction.ONE.div(law.lambda),
				variance: Fraction.ONE.div(law.lambda.mul(law.lambda))
			};
		case 'normal':
			return { expectation: law.mu, variance: law.variance };
		case 'student':
			return {
				expectation: law.nu.greaterThan(Fraction.ONE) ? Fraction.ZERO : null,
				variance: law.nu.greaterThan(TWO) ? law.nu.div(law.nu.sub(TWO)) : null
			};
		case 'chi-squared':
			return { expectation: law.nu, variance: law.nu.mul(TWO) };
		case 'fisher':
		case 'gamma':
		case 'beta':
			return twoParameterMoments(law);
	}
}

/**
 * La loi normale de même espérance et même variance que `law` (`variable` :
 * sa lettre, pour les messages) ; refus si elle est déjà normale ou si sa
 * variance n'existe pas
 */
export function chooseNormal(
	law: SourceLaw,
	variable: string
): Chosen<Extract<ApproximatingLaw, { family: 'normal' }>> {
	if (law.family === 'normal') {
		return { ok: false, message: `${variable} suit déjà une loi normale` };
	}
	const { expectation, variance } = sourceMoments(law);
	if (expectation === null || variance === null) {
		// T(ν) : pas de variance pour ν ⩽ 2 ; F(d₁ ; d₂) : pour d₂ ⩽ 4 (revue L4b)
		const bound = law.family === 'fisher' ? 'd₂ ⩽ 4' : 'ν ⩽ 2';
		return {
			ok: false,
			message: `V(${variable}) n’existe pas pour ${bound} : écris la loi, par exemple approximation: N(0 ; 1)`
		};
	}
	// B(n ; 0), G(1), U(a ; a) : une seule valeur, pas de loi normale de variance nulle
	if (!variance.greaterThan(Fraction.ZERO)) {
		return { ok: false, message: `${variable} ne prend qu’une valeur : V(${variable}) = 0` };
	}
	return { ok: true, law: { family: 'normal', mu: expectation, variance } };
}

/**
 * La loi de Poisson de même espérance que `law` ; refus pour une loi à densité,
 * une loi déjà de Poisson, une espérance négative ou nulle (`shown` : E écrite
 * comme l'élève la lit, « −1 »)
 */
export function choosePoisson(
	law: SourceLaw,
	variable: string,
	shown: (value: Fraction) => string
): Chosen<Extract<ApproximatingLaw, { family: 'poisson' }>> {
	if (law.family === 'poisson') {
		return { ok: false, message: `${variable} suit déjà une loi de Poisson` };
	}
	if (!isDiscreteSource(law)) return { ok: false, message: DENSITY_TO_DISCRETE };
	const expectation = sourceMoments(law).expectation!;
	if (!expectation.greaterThan(Fraction.ZERO)) {
		return {
			ok: false,
			message: `P(λ) demande une espérance strictement positive (E(${variable}) = ${shown(expectation)})`
		};
	}
	return { ok: true, law: { family: 'poisson', lambda: expectation } };
}

/**
 * La loi binomiale B(n ; K/N) qui approche H(N ; K ; n) (Q-L4-3 (a)) : les
 * mêmes tirages faits avec remise, même espérance ; refus pour toute autre loi
 */
export function chooseBinomial(
	law: SourceLaw,
	variable: string
): Chosen<Extract<ApproximatingLaw, { family: 'binomial' }>> {
	if (law.family !== 'hypergeometric') {
		// Ne proposer que ce qui marche pour cette loi (revue L4b-H) : N refuse une loi
		// normale, P une loi de Poisson ou à densité
		const others = [
			law.family !== 'normal' ? 'N' : null,
			isDiscreteSource(law) && law.family !== 'poisson' ? 'P' : null
		].filter((name) => name !== null);
		const advice = others.length === 0 ? '' : ` : approche ${variable} par ${others.join(' ou ')}`;
		return {
			ok: false,
			message: `B(n ; p) n’approche qu’une loi hypergéométrique H(N ; K ; n)${advice}`
		};
	}
	return {
		ok: true,
		law: {
			family: 'binomial',
			n: law.draws,
			p: new Fraction(BigInt(law.successes), BigInt(law.population))
		}
	};
}

/** Une loi à densité approchée par une loi discrète : refusé */
export const DENSITY_TO_DISCRETE = 'une loi à densité ne s’approche pas par une loi discrète';

/** P(X ⩽ x) et P(X > x) d'une loi géométrique, sans 1 − p qui perdrait les petites */
function geometricTails(p: number, k: number) {
	if (k < 1) return { lower: 0, upper: 1 };
	if (p >= 1) return { lower: 1, upper: 0 };
	const log = Math.floor(k) * Math.log1p(-p);
	return { lower: -Math.expm1(log), upper: Math.exp(log) };
}

/** La loi exacte vue par ses queues, en flottants (pour l'écart, et le dessin) */
export function sourceTailLaw(law: SourceLaw): TailLaw {
	switch (law.family) {
		case 'binomial':
			return approximatingTailLaw(law);
		case 'hypergeometric': {
			const distribution = hypergeometricDistribution(law.population, law.successes, law.draws);
			return {
				tails: hypergeometricTails(distribution),
				support: { low: distribution.lowest, high: distribution.highest },
				discrete: true
			};
		}
		case 'geometric': {
			const p = law.p.toNumber();
			return {
				tails: (k) => geometricTails(p, k),
				support: { low: 1, high: p >= 1 ? 1 : Infinity },
				discrete: true
			};
		}
		case 'poisson':
			return approximatingTailLaw(law);
		case 'uniform': {
			const count = law.b - law.a + 1;
			return {
				tails: (k) => {
					const below = Math.min(Math.max(Math.floor(k) - law.a + 1, 0), count);
					return { lower: below / count, upper: (count - below) / count };
				},
				support: { low: law.a, high: law.b },
				discrete: true
			};
		}
		case 'uniform-density': {
			const [a, b] = [law.a.toNumber(), law.b.toNumber()];
			return {
				tails: (x) => {
					const below = Math.min(Math.max((x - a) / (b - a), 0), 1);
					return { lower: below, upper: Math.min(Math.max((b - x) / (b - a), 0), 1) };
				},
				support: { low: a, high: b },
				discrete: false
			};
		}
		case 'exponential': {
			const lambda = law.lambda.toNumber();
			return {
				tails: (x) =>
					x <= 0
						? { lower: 0, upper: 1 }
						: { lower: -Math.expm1(-lambda * x), upper: Math.exp(-lambda * x) },
				support: { low: 0, high: Infinity },
				discrete: false
			};
		}
		case 'fisher':
		case 'gamma':
		case 'beta':
			return {
				tails: twoParameterTails(law),
				support: twoParameterSupport(law),
				discrete: false
			};
		default:
			return approximatingTailLaw(law);
	}
}

/** La loi qui approche, vue par ses queues */
export function approximatingTailLaw(law: ApproximatingLaw): TailLaw {
	switch (law.family) {
		case 'binomial': {
			const p = law.p.toNumber();
			const support =
				p === 0
					? { low: 0, high: 0 }
					: p === 1
						? { low: law.n, high: law.n }
						: { low: 0, high: law.n };
			return { tails: (k) => binomialTailsFloat(law.n, p, k), support, discrete: true };
		}
		case 'normal': {
			const mu = law.mu.toNumber();
			const sigma = Math.sqrt(law.variance.toNumber());
			return {
				tails: (x) => ({ lower: normalCdf((x - mu) / sigma), upper: normalCdf((mu - x) / sigma) }),
				support: { low: -Infinity, high: Infinity },
				discrete: false
			};
		}
		case 'poisson': {
			const lambda = law.lambda.toNumber();
			return {
				tails: (k) => poissonTails(lambda, k),
				support: { low: 0, high: Infinity },
				discrete: true
			};
		}
		case 'student': {
			const nu = law.nu.toNumber();
			return {
				tails: (t) => studentTails(nu, t),
				support: { low: -Infinity, high: Infinity },
				discrete: false
			};
		}
		case 'chi-squared': {
			const nu = law.nu.toNumber();
			return {
				tails: (x) => chiSquaredTails(nu, x),
				support: { low: 0, high: Infinity },
				discrete: false
			};
		}
	}
}

/** La densité de la loi qui approche (la courbe du dessin) ; null pour les lois de Poisson et binomiale */
export function approximatingDensity(law: ApproximatingLaw): ((x: number) => number) | null {
	switch (law.family) {
		case 'normal': {
			const mu = law.mu.toNumber();
			const sigma = Math.sqrt(law.variance.toNumber());
			return (x) => normalDensity(mu, sigma, x);
		}
		case 'student': {
			const nu = law.nu.toNumber();
			return (t) => studentDensity(nu, t);
		}
		case 'chi-squared': {
			const nu = law.nu.toNumber();
			return (x) => (x <= 0 ? 0 : chiSquaredDensity(nu, x));
		}
		case 'poisson':
		case 'binomial':
			return null;
	}
}

/** P(Y = k) de la loi de Poisson ou binomiale qui approche (les bâtons hachurés du dessin) */
export function approximatingMass(
	law: Extract<ApproximatingLaw, { family: 'poisson' | 'binomial' }>,
	k: number
): number {
	if (law.family === 'binomial') return binomialMassFloat(law.n, law.p.toNumber(), k);
	return poissonMass(law.lambda.toNumber(), k);
}

/**
 * Un intervalle d'entiers élargi de `shift` de chaque côté ; une borne au bord
 * du support (ou absente) n'en est plus une : P(X ⩽ 25) pour B(100 ; 0,3)
 * devient P(Y ⩽ 25,5), pas P(−0,5 ⩽ Y ⩽ 25,5)
 */
function widened(bounds: EventBounds, support: TailLaw['support'], shift: number): EventBounds {
	return {
		low: bounds.low === null || bounds.low <= support.low ? null : bounds.low - shift,
		high: bounds.high === null || bounds.high >= support.high ? null : bounds.high + shift
	};
}

/**
 * Un événement d'une loi à valeurs entières lu sous une loi à densité : sans
 * correction (`shift` = 0 : P(X ⩽ 24) ≈ P(Y ⩽ 24)) ou avec la correction de
 * continuité (`shift` = 0,5 : P(X ⩽ 24) ≈ P(Y ⩽ 24,5)). Bornes entières,
 * comme la loi exacte les lit (P(X < 25) est P(X ⩽ 24))
 */
export function continuousEvent(
	event: LawEvent,
	support: TailLaw['support'],
	shift: 0 | 0.5
): LawEvent {
	// Le contraire de [l ; h] : X ⩽ l − 1 ou X ⩾ h + 1, soit le contraire de [l − 1 + shift ; h + 1 − shift]
	const inner = event.complement === true ? 1 - shift : shift;
	return {
		...widened(event, support, inner),
		...(event.condition !== undefined && { condition: widened(event.condition, support, shift) }),
		...(event.complement === true && { complement: true })
	};
}
