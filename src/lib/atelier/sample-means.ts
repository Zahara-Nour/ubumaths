/**
 * Atelier — les moyennes d'échantillons de `.échantillons`, retirées à un autre n
 *
 * Chantier lois-post-bac, PR L3g (phase 0 : `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot3.md`
 * § 7, Q-L3-7 (a)). Sous l'histogramme des moyennes, un curseur n (de 1 à 100)
 * retire les N échantillons À LA MÊME GRAINE et refait l'histogramme ; un bouton
 * superpose la courbe de N(μ ; σ²/n), l'histogramme ramené à une aire de 1. On
 * voit une loi exponentielle (n = 1, très dissymétrique) prendre la forme d'une
 * cloche.
 *
 * La ligne tapée ne change pas (l'historique ne réécrit jamais une ligne passée) :
 * le dessin porte de quoi retirer (`SampleMeansData`), « Écrire » ajoute la même
 * commande au n du curseur. Au n tapé, le dessin est celui de la ligne.
 *
 * @module atelier/sample-means
 */

import { Fraction } from '#lib/statistics/fraction.ts';
import { failure, success, type Outcome } from '#lib/statistics/outcome.ts';
import { formatStatNumber } from '#lib/statistics/format.ts';
import { roundNumber } from '#lib/statistics/rounding.ts';
import { checkSampleCounts, drawSampleMeans, simulateSamples } from '#lib/statistics/simulation.ts';
import { createRandomSource } from '#lib/utils/random.ts';
import { groupNumberText } from '#lib/mathAST/digit-grouping.ts';
import { buildSampleMeansScene, withNormalCurve } from '#lib/ubumark/utils/simulation-scene.ts';
import type { HistogramScene, SampleMeansData } from '#lib/ubumark/utils/stat-chart-scene.ts';
import { lawDrawOf } from './law-draw';

// =============================================================================
// Types
// =============================================================================

export interface SampleMeans {
	readonly means: readonly number[];
	/** μ = E(X) */
	readonly mu: number;
	/** σ de la variable */
	readonly deviation: number;
	/** 2σ/√n */
	readonly margin: number;
	/** Nombre d'échantillons dont la moyenne est à moins de 2σ/√n de μ */
	readonly within: number;
}

// =============================================================================
// Constantes
// =============================================================================

/** Le curseur n va au moins jusque-là (Q-L3-7) */
const SLIDER_MAX = 100;

// =============================================================================
// Fonctions
// =============================================================================

/** 1000 → « 1000 », 10000 → « 10 000 » (BIPM) */
function grouped(value: number): string {
	return groupNumberText(String(value), ' ');
}

/** Un réel au millième, à la française */
function thousandth(value: number): string {
	return formatStatNumber(roundNumber(value, 3), 'fr');
}

/**
 * « 640 échantillons sur 1000 (64 %) ont une moyenne à moins de 0,73 de μ » :
 * la phrase de `.échantillons`, reprise sous le curseur.
 */
export function withinSentence(within: number, sampleCount: number, margin: number): string {
	// 100 % seulement si TOUS y sont (999 sur 1 000 ne s'arrondit pas à 100)
	const percent =
		within === sampleCount ? 100 : Math.min(99, Math.round((100 * within) / sampleCount));
	// 0 et 1 au singulier, en français
	const plural = within > 1;
	return `${grouped(within)} ${plural ? 'échantillons' : 'échantillon'} sur ${grouped(sampleCount)} (${percent} %) ${plural ? 'ont' : 'a'} une moyenne à moins de ${thousandth(margin)} de μ`;
}

/** Les N échantillons de taille n de la loi du dessin, à sa graine */
export function sampleMeansAt(data: SampleMeansData, n: number): Outcome<SampleMeans> {
	const invalid = checkSampleCounts(data.sampleCount, n);
	if (invalid !== null) return failure(invalid);
	const random = createRandomSource(data.seed);
	const { source } = data;

	if (source.kind === 'listes') {
		// Les mêmes fractions que la ligne (`lawFractions` : `Fraction.fromNumber`)
		const toFractions = (numbers: readonly number[]) => numbers.map((x) => Fraction.fromNumber(x));
		const xs = toFractions(source.values);
		const ps = toFractions(source.probabilities);
		if (xs.includes(null) || ps.includes(null)) {
			return failure('La loi ne se lit plus en fractions.');
		}
		const outcome = simulateSamples(
			xs as Fraction[],
			ps as Fraction[],
			data.sampleCount,
			n,
			random
		);
		if (!outcome.ok) return outcome;
		const { means, expectation, deviation, margin, within } = outcome.value;
		return success({ means, mu: expectation.toNumber(), deviation, margin, within });
	}

	const law = lawDrawOf(source.variable, source.head);
	if (typeof law === 'string') return failure(law);
	const deviation = Math.sqrt(law.variance);
	if (![law.mean, deviation].every(Number.isFinite)) {
		return failure(`La loi de ${source.variable} a des valeurs trop grandes pour être tirée ici.`);
	}
	const drawn = drawSampleMeans(law.draw, law.mean, deviation, data.sampleCount, n, random);
	return success({ ...drawn, mu: law.mean, deviation });
}

/**
 * L'histogramme des moyennes à n, avec ou sans la courbe N(μ ; σ²/n), et la
 * phrase qui dit n et combien d'échantillons sont à moins de 2σ/√n de μ.
 */
export function sampleMeansScene(
	data: SampleMeansData,
	n: number,
	curve: boolean
):
	| { readonly ok: true; readonly scene: HistogramScene; readonly caption: string }
	| { readonly ok: false; readonly message: string } {
	const outcome = sampleMeansAt(data, n);
	if (!outcome.ok) return outcome;
	const { means, mu, deviation, margin, within } = outcome.value;
	const plain: HistogramScene = {
		...buildSampleMeansScene(means, mu, margin, 'fr'),
		samples: data
	};
	const scene =
		curve && data.curve ? withNormalCurve(plain, mu, deviation / Math.sqrt(n), 'fr') : plain;
	return {
		ok: true,
		scene,
		caption: `n = ${grouped(n)} : ${withinSentence(within, data.sampleCount, margin)}`
	};
}

/** La commande au n du curseur : « Écrire » */
export function sampleMeansLine(data: SampleMeansData, n: number): string {
	return `${data.prefix} ${n}`;
}

/** Les bornes du curseur n : de 1 à 100, ou jusqu'au n tapé s'il est plus grand */
export function sampleSizeRange(data: SampleMeansData): { min: number; max: number } {
	return { min: 1, max: Math.max(SLIDER_MAX, data.sampleSize) };
}
