/**
 * Statistiques — les lois à densité à deux paramètres du lot 4 : Fisher
 * F(d₁ ; d₂), gamma Γ(k ; λ), bêta Bêta(a ; b) (chantier lois-post-bac, PR L4b ;
 * phase 0 : `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot4.md` § 1).
 *
 * Une seule porte vers leur calcul (L4a : `fisher.ts`, `gamma.ts`, `beta.ts`) :
 * densité, queues, quantile, support et moments exacts. Le bloc ```loi, le
 * quantile, l'approximation et la somme passent par elle, sans `switch` en double.
 *
 * ⚠️ Pas d'import `#lib` dans ce module (cf. v1) : chemins relatifs.
 *
 * @module statistics/two-parameter-densities
 */

import { betaDensity, betaQuantile, betaTails } from './beta';
import { fisherDensity, fisherQuantile, fisherTails } from './fisher';
import { Fraction } from './fraction';
import { gammaDensity, gammaQuantile, gammaTails } from './gamma';
import type { Tail, TailPair } from './tails';

// =============================================================================
// Types
// =============================================================================

export type TwoParameterFamily = 'fisher' | 'gamma' | 'beta';

/** Une loi du lot 4, paramètres en fractions (strictement positifs : vérifiés par le bloc) */
export interface TwoParameterLaw {
	readonly family: TwoParameterFamily;
	/** d₁, k ou a */
	readonly first: Fraction;
	/** d₂, λ ou b */
	readonly second: Fraction;
}

/**
 * E et V exactes ; `null` : le moment n'existe pas (Fisher : E pour d₂ ⩽ 2,
 * V pour d₂ ⩽ 4), avec la borne de d₂ à dire
 */
export interface TwoParameterMoments {
	readonly expectation: Fraction | null;
	readonly variance: Fraction | null;
}

// =============================================================================
// Constantes
// =============================================================================

const TWO = new Fraction(2n);
const FOUR = new Fraction(4n);

/** Le nom de chaque loi et de ses paramètres, pour les refus (`F(d₁ ; d₂) : d₁ et d₂`) */
export const TWO_PARAMETER_NAMES: Readonly<
	Record<TwoParameterFamily, { readonly law: string; readonly parameters: string }>
> = {
	fisher: { law: 'F(d₁ ; d₂)', parameters: 'd₁ et d₂' },
	gamma: { law: 'Γ(k ; λ)', parameters: 'k et λ' },
	beta: { law: 'Bêta(a ; b)', parameters: 'a et b' }
};

// =============================================================================
// Fonctions
// =============================================================================

/** Une loi (du bloc, de l'approximation…) est-elle F(d₁ ; d₂), Γ(k ; λ) ou Bêta(a ; b) ? */
export function hasTwoParameters<T extends { readonly family: string }>(
	law: T
): law is Extract<T, { readonly family: TwoParameterFamily }> {
	return law.family === 'fisher' || law.family === 'gamma' || law.family === 'beta';
}

/** Une loi du bloc ```loi (paramètres tels qu'écrits, vérifiés par le parseur), en fractions */
export function twoParameterLawOf(law: {
	readonly family: TwoParameterFamily;
	readonly first: string;
	readonly second: string;
}): TwoParameterLaw {
	return {
		family: law.family,
		first: Fraction.parse(law.first) ?? Fraction.ONE,
		second: Fraction.parse(law.second) ?? Fraction.ONE
	};
}

/** Les deux paramètres en flottants */
function numbers(law: TwoParameterLaw): [number, number] {
	return [law.first.toNumber(), law.second.toNumber()];
}

/** Le support : [0 ; +∞[ pour F et Γ, [0 ; 1] pour Bêta */
export function twoParameterSupport(law: TwoParameterLaw): { low: number; high: number } {
	return { low: 0, high: law.family === 'beta' ? 1 : Infinity };
}

/** La densité en x (0 hors du support, infinie au bord quand la courbe y part de l'infini) */
export function twoParameterDensity(law: TwoParameterLaw): (x: number) => number {
	const [p, q] = numbers(law);
	switch (law.family) {
		case 'fisher':
			return (x) => fisherDensity(p, q, x);
		case 'gamma':
			return (x) => gammaDensity(p, q, x);
		case 'beta':
			return (x) => betaDensity(p, q, x);
	}
}

/** P(X ⩽ x) et P(X > x) */
export function twoParameterTails(law: TwoParameterLaw): (x: number) => TailPair {
	const [p, q] = numbers(law);
	switch (law.family) {
		case 'fisher':
			return (x) => (x <= 0 ? { lower: 0, upper: 1 } : fisherTails(p, q, x));
		case 'gamma':
			return (x) => gammaTails(p, q, x);
		case 'beta':
			return (x) => betaTails(p, q, x);
	}
}

/** x tel que P(X ⩽ x) = level (`lower`) ou P(X > x) = level (`upper`) */
export function twoParameterQuantile(law: TwoParameterLaw, tail: Tail, level: number): number {
	const [p, q] = numbers(law);
	switch (law.family) {
		case 'fisher':
			return fisherQuantile(p, q, tail, level);
		case 'gamma':
			return gammaQuantile(p, q, tail, level);
		case 'beta':
			return betaQuantile(p, q, tail, level);
	}
}

/**
 * Le bord droit du cadre de la courbe : le quantile 99,9 % ; Fisher, à queue
 * lourde, coupée à 20 fois sa médiane. Le cadre (`stat-chart-scene.ts`) et la
 * garde « collée à 0 » du bloc (`stat-chart-parser.ts`) lisent cette même borne :
 * la garde sur le seul quantile laissait passer F(0,1 ; 20), dessinée sur
 * [0 ; 0,0002] (revue L4b).
 */
export function twoParameterFrameHigh(law: TwoParameterLaw): number {
	const high = twoParameterQuantile(law, 'upper', 1e-3);
	if (law.family !== 'fisher') return high;
	return Math.min(high, 20 * twoParameterQuantile(law, 'lower', 0.5));
}

/**
 * E et V exactes : F(d₁ ; d₂) : E = d₂/(d₂ − 2) pour d₂ > 2,
 * V = 2d₂²(d₁ + d₂ − 2)/(d₁(d₂ − 2)²(d₂ − 4)) pour d₂ > 4 ; Γ(k ; λ) : k/λ et
 * k/λ² ; Bêta(a ; b) : a/(a + b) et ab/((a + b)²(a + b + 1))
 */
export function twoParameterMoments(law: TwoParameterLaw): TwoParameterMoments {
	const { first: p, second: q } = law;
	switch (law.family) {
		case 'fisher': {
			const shifted = q.sub(TWO);
			const expectation = q.greaterThan(TWO) ? q.div(shifted) : null;
			const variance = q.greaterThan(FOUR)
				? TWO.mul(q)
						.mul(q)
						.mul(p.add(q).sub(TWO))
						.div(p.mul(shifted).mul(shifted).mul(q.sub(FOUR)))
				: null;
			return { expectation, variance };
		}
		case 'gamma':
			return { expectation: p.div(q), variance: p.div(q.mul(q)) };
		case 'beta': {
			const sum = p.add(q);
			return {
				expectation: p.div(sum),
				variance: p.mul(q).div(sum.mul(sum).mul(sum.add(Fraction.ONE)))
			};
		}
	}
}

/** La loi du cours qu'est aussi une loi du lot 4 (`twoParameterAlias`) */
export type TwoParameterAlias =
	| { readonly family: 'exponential'; readonly lambda: Fraction }
	| { readonly family: 'chi-squared'; readonly nu: Fraction }
	| { readonly family: 'uniform' };

/**
 * La loi du cours qu'elle est aussi (phase 0, § 1) : Γ(1 ; λ) = E(λ),
 * Γ(ν/2 ; 1/2) = χ²(ν), Bêta(1 ; 1) = U([0 ; 1]) ; `null` sinon
 */
export function twoParameterAlias(law: TwoParameterLaw): TwoParameterAlias | null {
	const { first: p, second: q } = law;
	if (law.family === 'gamma') {
		if (p.equals(Fraction.ONE)) return { family: 'exponential', lambda: q };
		if (q.equals(new Fraction(1n, 2n))) return { family: 'chi-squared', nu: p.mul(TWO) };
	}
	if (law.family === 'beta' && p.equals(Fraction.ONE) && q.equals(Fraction.ONE)) {
		return { family: 'uniform' };
	}
	return null;
}

/**
 * La courbe part de l'infini à un bord (Fisher d₁ < 2, gamma k < 1, bêta a < 1
 * ou b < 1) : `left` en 0, `right` en 1 (bêta seule)
 */
export function twoParameterInfiniteEdges(law: TwoParameterLaw): { left: boolean; right: boolean } {
	const [p, q] = numbers(law);
	switch (law.family) {
		case 'fisher':
			return { left: p < 2, right: false };
		case 'gamma':
			return { left: p < 1, right: false };
		case 'beta':
			return { left: p < 1, right: q < 1 };
	}
}
