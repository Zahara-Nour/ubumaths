/**
 * Statistiques — intervalles de confiance d'une proportion et d'une moyenne
 * (chantier lois-post-bac, PR L2a ; phase 0 : `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot2.md` § 2)
 *
 * - proportion : f ± z √(f(1 − f)/n), z = Φ⁻¹(1 − α/2) (Q-L2-5), bornes ramenées
 *   dans [0 ; 1] ;
 * - moyenne, σ inconnu : x̄ ± t s/√n, t quantile de T(n − 1) ;
 * - moyenne, σ connu : x̄ ± z σ/√n.
 *
 * Le niveau est une probabilité de ]0 ; 1[ (0,95). Paramètre impossible :
 * `RangeError` (l'appelant l'a déjà dit à l'élève) ; données qui rendent
 * l'intervalle indéfini (s = 0) : `Outcome` en échec.
 *
 * ⚠️ Pas d'import `#lib` dans ce module (cf. v1) : chemins relatifs.
 *
 * @module statistics/confidence
 */

import { normalQuantile } from './density';
import { MIN_EXPECTED_COUNT, MIN_TRIALS, type TestCondition } from './hypothesis-tests';
import { failure, success, type Outcome } from './outcome';
import type { SampleSummary } from './sample';
import { studentQuantile } from './student';

// =============================================================================
// Types
// =============================================================================

export interface ConfidenceInterval {
	readonly low: number;
	readonly high: number;
	/** f ou x̄ : le centre de l'intervalle */
	readonly estimate: number;
	readonly standardError: number;
	/** Le quantile qui multiplie l'erreur-type (z ou t) */
	readonly critical: number;
	/** critical × standardError */
	readonly margin: number;
	/** ν de la loi de Student ; null : loi normale */
	readonly df: number | null;
}

export interface ProportionInterval extends ConfidenceInterval {
	readonly conditions: readonly TestCondition[];
	/** Une borne a été ramenée dans [0 ; 1] */
	readonly clamped: boolean;
}

// =============================================================================
// Fonctions
// =============================================================================

function checkLevel(level: number): void {
	if (!(level > 0 && level < 1)) throw new RangeError(`niveau hors de ]0 ; 1[ : ${level}`);
}

/** Effectif entier ⩾ 1 et moyenne finie (paramètre : l'appelant l'a déjà refusé) */
function checkSample(sample: Pick<SampleSummary, 'count' | 'mean'>): void {
	if (!Number.isInteger(sample.count) || sample.count < 1) {
		throw new RangeError(`effectif entier ⩾ 1 attendu : ${sample.count}`);
	}
	if (!Number.isFinite(sample.mean)) throw new RangeError(`moyenne non finie : ${sample.mean}`);
}

/** Φ⁻¹(1 − α/2), par la queue basse (précise) : −Φ⁻¹(α/2) */
export function twoSidedNormal(level: number): number {
	return -normalQuantile((1 - level) / 2);
}

function interval(
	estimate: number,
	standardError: number,
	critical: number,
	df: number | null
): ConfidenceInterval {
	const margin = critical * standardError;
	return {
		low: estimate - margin,
		high: estimate + margin,
		estimate,
		standardError,
		critical,
		margin,
		df
	};
}

/** Intervalle de confiance de p, k réussites sur n, au niveau `level` */
export function proportionInterval(
	successes: number,
	trials: number,
	level: number
): ProportionInterval {
	checkLevel(level);
	if (!Number.isInteger(trials) || trials < 1) {
		throw new RangeError(`nombre de tirages entier ⩾ 1 attendu : ${trials}`);
	}
	if (!Number.isInteger(successes) || successes < 0 || successes > trials) {
		throw new RangeError(`réussites entières entre 0 et ${trials} attendues : ${successes}`);
	}
	const frequency = successes / trials;
	const standardError = Math.sqrt((frequency * (1 - frequency)) / trials);
	const raw = interval(frequency, standardError, twoSidedNormal(level), null);
	const low = Math.max(0, raw.low);
	const high = Math.min(1, raw.high);
	const condition = (label: string, value: number, minimum: number): TestCondition => ({
		label,
		value,
		minimum,
		met: value >= minimum
	});
	return {
		...raw,
		low,
		high,
		clamped: low !== raw.low || high !== raw.high,
		conditions: [
			condition('n', trials, MIN_TRIALS),
			condition('n × f', successes, MIN_EXPECTED_COUNT),
			condition('n × (1 − f)', trials - successes, MIN_EXPECTED_COUNT)
		]
	};
}

/** Intervalle de confiance de μ, σ inconnu (Student, s de l'échantillon) */
export function meanInterval(sample: SampleSummary, level: number): Outcome<ConfidenceInterval> {
	checkLevel(level);
	checkSample(sample);
	if (sample.count >= 2 && !(Number.isFinite(sample.deviation) && sample.deviation >= 0)) {
		throw new RangeError(`écart type fini et ⩾ 0 attendu : ${sample.deviation}`);
	}
	if (sample.count < 2)
		return failure('Il faut au moins deux valeurs pour calculer l’écart type s.');
	if (!(sample.deviation > 0)) {
		return failure('Les valeurs sont toutes égales (s = 0) : l’intervalle n’a pas de sens.');
	}
	const df = sample.count - 1;
	const critical = studentQuantile(df, 'upper', (1 - level) / 2);
	return success(interval(sample.mean, sample.deviation / Math.sqrt(sample.count), critical, df));
}

/** Intervalle de confiance de μ, σ de la population connu */
export function meanIntervalKnownSigma(
	sample: Pick<SampleSummary, 'count' | 'mean'>,
	sigma: number,
	level: number
): ConfidenceInterval {
	checkLevel(level);
	if (!(sigma > 0 && Number.isFinite(sigma))) throw new RangeError(`σ > 0 attendu : ${sigma}`);
	checkSample(sample);
	return interval(sample.mean, sigma / Math.sqrt(sample.count), twoSidedNormal(level), null);
}
