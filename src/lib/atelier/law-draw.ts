/**
 * Atelier — tirer au hasard la loi retenue d'une variable (`.confiance X ; …`)
 *
 * Chantier lois-post-bac, PR L2h (phase 0 : `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot2.md`
 * § 6). Les cent intervalles d'une moyenne tirent leurs échantillons dans la
 * loi de X, telle que la ligne `.binomiale X 20 0,3` (ou un bloc `.loi`) l'a
 * retenue. Chaque tirage consomme UN nombre du hasard à graine (inversion) :
 *
 * - loi en tableau, binomiale, de Poisson : par les probabilités cumulées,
 *   cherchées par dichotomie (binomiale et Poisson sur la fenêtre E ± 12σ, le
 *   reste de la masse est négligeable) ;
 * - géométrique, uniforme, exponentielle, normale : par leur formule
 *   d'inversion, comme les simulations (`statistics/simulation.ts`).
 *
 * Student, khi-deux et somme de deux lois ne se tirent pas ici : refus dit.
 *
 * @module atelier/law-draw
 */

import { binomialMassFloat } from '#lib/statistics/binomial-float.ts';
import { normalQuantile } from '#lib/statistics/density.ts';
import { Fraction } from '#lib/statistics/fraction.ts';
import { poissonMass } from '#lib/statistics/poisson.ts';
import {
	hypergeometricDistribution,
	hypergeometricMoments,
	hypergeometricTable
} from '#lib/statistics/hypergeometric.ts';
import type { RandomSource } from '#lib/utils/random.ts';
import { parseStatChartContent } from '#lib/ubumark/parser/stat-chart-parser.ts';
import type { LawData } from '#lib/ubumark/types/stat-chart.ts';

// =============================================================================
// Types
// =============================================================================

/** Une loi qu'on sait tirer, et son espérance */
export interface LawDraw {
	readonly draw: (random: RandomSource) => number;
	/** μ = E(X) */
	readonly mean: number;
	/** V(X) : la courbe N(μ ; σ²/n) du théorème central limite (L3g) */
	readonly variance: number;
	/** Une loi normale : x̄ suit une loi de Student quel que soit n */
	readonly normal: boolean;
}

// =============================================================================
// Constantes
// =============================================================================

/** Demi-largeur de la fenêtre d'une loi discrète infinie ou très étendue, en σ */
const WINDOW_SIGMAS = 12;

/** Au-delà, la fenêtre d'une binomiale ou d'une Poisson ne se range plus en tableau */
const MAX_WINDOW = 200_000;

// =============================================================================
// Fonctions
// =============================================================================

/** `0,3`, `3/10`, `30 %` écrits dans une loi : la valeur (le bloc les a vérifiés) */
function lawNumber(text: string): number {
	const clean = text.replace(/−/g, '-');
	// Une loi calculée (somme, `.loi` exacte) range des fractions longues : `parseComputed` (revue)
	return (Fraction.parse(clean) ?? Fraction.parseComputed(clean))?.toNumber() ?? NaN;
}

/**
 * Un tirage par les probabilités cumulées des valeurs `values` : dichotomie sur
 * le cumul. Une somme flottante un peu sous 1 : `u` au-delà rend la dernière
 * valeur de probabilité non nulle.
 */
function cumulativeDraw(
	values: readonly number[],
	masses: readonly number[]
): (random: RandomSource) => number {
	const cumulative: number[] = [];
	let total = 0;
	for (const mass of masses) cumulative.push((total += mass));
	const last = masses.findLastIndex((mass) => mass > 0);
	return (random) => {
		// Fenêtre tronquée (binomiale, Poisson) : la masse retenue fait le total
		const u = random() * total;
		let low = 0;
		let high = cumulative.length - 1;
		while (low < high) {
			const middle = (low + high) >> 1;
			if (u < cumulative[middle]) high = middle;
			else low = middle + 1;
		}
		return values[Math.min(low, last)];
	};
}

/** La fenêtre E ± 12σ d'une loi sur les entiers, bornée par [from ; to] */
function windowDraw(
	mean: number,
	deviation: number,
	from: number,
	to: number,
	mass: (k: number) => number
): ((random: RandomSource) => number) | null {
	const low = Math.max(from, Math.floor(mean - WINDOW_SIGMAS * deviation - 5));
	const high = Math.min(to, Math.ceil(mean + WINDOW_SIGMAS * deviation + 5));
	if (high - low + 1 > MAX_WINDOW) return null;
	const values: number[] = [];
	const masses: number[] = [];
	for (let k = low; k <= high; k++) {
		values.push(k);
		masses.push(mass(k));
	}
	return cumulativeDraw(values, masses);
}

/** La loi d'une tête lue, ou le refus qui dit pourquoi */
function drawOfLaw(variable: string, law: LawData): LawDraw | string {
	const notDrawn = `La loi de ${variable} ne se tire pas encore ici : prends une loi en tableau, binomiale, hypergéométrique, géométrique, de Poisson, uniforme, exponentielle ou normale.`;
	const tooWide = `La loi de ${variable} prend trop de valeurs pour être tirée ici.`;
	if (law.sum !== undefined) {
		return `${variable} est une somme de deux lois : elle ne se tire pas encore ici. Écris sa loi en tableau (.loi ${variable} …), ou prends une autre loi.`;
	}

	const binomial = law.binomial ?? law.binomialFloat ?? null;
	if (binomial != null) {
		const { n } = binomial;
		const p = lawNumber(binomial.p);
		const mean = n * p;
		const draw = windowDraw(mean, Math.sqrt(mean * (1 - p)), 0, n, (k) =>
			binomialMassFloat(n, p, k)
		);
		return draw === null ? tooWide : { draw, mean, variance: mean * (1 - p), normal: false };
	}
	if (law.poisson != null) {
		const lambda = lawNumber(law.poisson.lambda);
		const draw = windowDraw(lambda, Math.sqrt(lambda), 0, Infinity, (k) => poissonMass(lambda, k));
		return draw === null ? tooWide : { draw, mean: lambda, variance: lambda, normal: false };
	}
	if (law.geometric !== null) {
		const p = lawNumber(law.geometric.p);
		const logQ = Math.log1p(-p);
		return {
			// P(X > k) = q^k : X = ⌈ln(1 − u)/ln(q)⌉, au moins 1 ; G(1) : toujours 1
			draw: (random) => {
				const v = 1 - random();
				return p >= 1 ? 1 : Math.max(1, Math.ceil(Math.log(v) / logQ));
			},
			mean: 1 / p,
			variance: (1 - p) / (p * p),
			normal: false
		};
	}
	if (law.hypergeometric != null) {
		// L4b-H : au plus 1 001 valeurs, toutes tirées par leurs probabilités exactes
		const { population, successes, draws } = law.hypergeometric;
		const distribution = hypergeometricDistribution(population, successes, draws);
		const table = hypergeometricTable(distribution);
		const moments = hypergeometricMoments(distribution);
		return {
			draw: cumulativeDraw(
				table.values.map((value) => value.toNumber()),
				table.probabilities.map((p) => p.toNumber())
			),
			mean: moments.expectation.toNumber(),
			variance: moments.variance.toNumber(),
			normal: false
		};
	}
	if (law.uniform !== null) {
		const { a, b } = law.uniform;
		return {
			draw: (random) => Math.min(b, a + Math.floor((b - a + 1) * random())),
			mean: (a + b) / 2,
			// Uniforme sur les entiers de a à b : ((b − a + 1)² − 1)/12
			variance: ((b - a + 1) ** 2 - 1) / 12,
			normal: false
		};
	}
	if (law.density !== null) {
		const density = law.density.law;
		switch (density.family) {
			case 'uniform': {
				const a = lawNumber(density.a);
				const b = lawNumber(density.b);
				return {
					draw: (random) => a + (b - a) * random(),
					mean: (a + b) / 2,
					variance: (b - a) ** 2 / 12,
					normal: false
				};
			}
			case 'exponential': {
				const lambda = lawNumber(density.lambda);
				// `+ 0` : −0 pour u = 0
				return {
					draw: (random) => -Math.log1p(-random()) / lambda + 0,
					mean: 1 / lambda,
					variance: 1 / (lambda * lambda),
					normal: false
				};
			}
			case 'normal': {
				const mu = lawNumber(density.mu);
				const sigma = Math.sqrt(lawNumber(density.variance));
				return {
					// u = 0 (Φ⁻¹ = −∞) ramené au plus petit flottant positif : tirage fini
					draw: (random) => {
						const u = random();
						return mu + sigma * normalQuantile(u === 0 ? Number.MIN_VALUE : u);
					},
					mean: mu,
					variance: sigma * sigma,
					normal: true
				};
			}
			default:
				return notDrawn;
		}
	}
	// Loi en tableau : valeurs et probabilités toutes connues
	if (law.values.length === 0 || law.probabilities.some((p) => p === null)) {
		return `La loi de ${variable} n’est pas entièrement connue : il faut toutes ses probabilités pour la tirer.`;
	}
	const values = law.values.map(lawNumber);
	const masses = law.probabilities.map((p) => lawNumber(p ?? ''));
	if ([...values, ...masses].some((x) => !Number.isFinite(x))) {
		return `La loi de ${variable} ne se lit pas comme une loi de nombres : on ne peut pas en faire la moyenne.`;
	}
	const mean = values.reduce((sum, x, i) => sum + x * masses[i], 0);
	// Σ p (x − μ)² plutôt que E(X²) − μ² : pas de différence de deux grands nombres
	const variance = values.reduce((sum, x, i) => sum + masses[i] * (x - mean) ** 2, 0);
	return { draw: cumulativeDraw(values, masses), mean, variance, normal: false };
}

/**
 * La loi retenue de `variable` (tête `.binomiale X 20 0,3`, etc.), prête à
 * tirer ; ou le refus qui dit pourquoi.
 */
export function lawDrawOf(variable: string, head: string): LawDraw | string {
	const law = parseStatChartContent('loi', head).spec?.law ?? null;
	if (law === null) {
		return `La loi de ${variable} ne se lit plus : écris-la de nouveau (par exemple .binomiale ${variable} 20 0,3).`;
	}
	return drawOfLaw(variable, law);
}
