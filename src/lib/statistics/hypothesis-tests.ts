/**
 * Statistiques — tests d'hypothèse : une proportion, deux proportions, une
 * moyenne (σ connu, test z), Student à un et deux échantillons (Welch ou
 * variance commune), khi-deux d'adéquation et d'indépendance
 * (chantier lois-post-bac, PR L2a ; phase 0 : `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot2.md` § 1)
 *
 * Ce module calcule seulement : la statistique, la loi qu'elle suit sous H₀,
 * la p-valeur, la valeur critique d'un seuil. Il ne conclut jamais (D2) : la
 * phrase « on rejette H₀ » est écrite par l'appelant, qui compare p au seuil.
 *
 * Deux sortes d'entrées refusées :
 * - un paramètre impossible (p₀ hors de ]0 ; 1[, 58 réussites sur 40, seuil hors
 *   de ]0 ; 1[) : `RangeError`, l'appelant l'a déjà dit à l'élève ;
 * - des données qui rendent la statistique indéfinie (valeurs toutes égales,
 *   ligne vide d'un tableau croisé) : `Outcome` en échec, message en français.
 *
 * Les p-valeurs viennent des queues précises du lot 1 (`student.ts`,
 * `chi-squared.ts`, `normalCdf`) : jamais « 1 − l'autre queue », une p-valeur
 * de 10⁻²⁰ reste juste.
 *
 * ⚠️ Pas d'import `#lib` dans ce module (cf. v1) : chemins relatifs.
 *
 * @module statistics/hypothesis-tests
 */

import { binomialMassFloat, binomialTailsFloat, BINOMIAL_FLOAT_MAX_N } from './binomial-float';
import { chiSquaredQuantile, chiSquaredTails } from './chi-squared';
import { normalCdf, normalQuantile } from './density';
import { failure, success, type Outcome } from './outcome';
import type { SampleSummary } from './sample';
import { studentQuantile, studentTails } from './student';
import type { TailPair } from './tails';

// =============================================================================
// Types
// =============================================================================

/** Le signe de H₁ : μ ≠ μ₀, μ > μ₀, μ < μ₀ (H₀ est toujours « = ») */
export type Alternative = 'two-sided' | 'greater' | 'less';

/** La loi de la statistique de test si H₀ est vraie */
export type NullLaw =
	| { readonly kind: 'normal' }
	| { readonly kind: 'student'; readonly df: number }
	| { readonly kind: 'chi-squared'; readonly df: number };

/** Ce que rend tout test */
export interface TestResult {
	readonly statistic: number;
	readonly law: NullLaw;
	/** Le khi-deux est toujours unilatéral à droite (`greater`) */
	readonly alternative: Alternative;
	readonly pValue: number;
	/** Le dénominateur de la statistique (erreur-type, D8) ; null pour le khi-deux */
	readonly standardError: number | null;
}

/** Une condition d'application rappelée sous le test (D8) */
export interface TestCondition {
	/** Ce qu'on vérifie, écrit pour l'élève : « n », « n × p₀ », « n × (1 − p₀) » */
	readonly label: string;
	readonly value: number;
	readonly minimum: number;
	readonly met: boolean;
}

export interface ProportionTestResult extends TestResult {
	readonly frequency: number;
	readonly conditions: readonly TestCondition[];
	/**
	 * p-valeur exacte, par la loi binomiale B(n ; p₀) (Q-L2-3) ; null au-delà
	 * de `BINOMIAL_FLOAT_MAX_N` tirages
	 */
	readonly exactPValue: number | null;
}

export interface TwoProportionsTestResult extends TestResult {
	readonly frequencies: readonly [number, number];
	/** Proportion commune (k₁ + k₂)/(n₁ + n₂) */
	readonly pooledFrequency: number;
	readonly conditions: readonly TestCondition[];
}

export interface TwoMeansTestResult extends TestResult {
	readonly difference: number;
	readonly equalVariances: boolean;
}

/** Un test du khi-deux, avec son tableau observé / attendu / contributions (D6) */
export interface ChiSquaredTestResult extends TestResult {
	/** Une ligne par classe (adéquation : une seule ligne), une colonne par modalité */
	readonly observed: readonly (readonly number[])[];
	readonly expected: readonly (readonly number[])[];
	/** (O − E)²/E, case par case */
	readonly contributions: readonly (readonly number[])[];
	/** Les cases dont l'effectif attendu est sous `MIN_EXPECTED_COUNT` : [ligne, colonne] */
	readonly smallExpected: readonly (readonly [number, number])[];
}

// =============================================================================
// Constantes
// =============================================================================

/** Conditions d'application du test z d'une proportion et des intervalles (phase 0 § 1, § 2) */
export const MIN_TRIALS = 30;
/** Effectif attendu minimal : n p₀, n (1 − p₀), cases du khi-deux */
export const MIN_EXPECTED_COUNT = 5;

/**
 * Deux probabilités ponctuelles « égales » pour la p-valeur exacte bilatérale :
 * écart relatif sous ce seuil (une loi symétrique donne des P(X = k) égaux en
 * mathématiques, différents au dernier chiffre en flottants). 10⁻⁷ est la
 * convention de R et de SciPy : la même p-valeur que leurs tests binomiaux.
 */
const SAME_MASS = 1e-7;

const ALL_EQUAL_TWO =
	'Les valeurs des deux échantillons sont toutes égales (s = 0) : la statistique t n’existe pas.';

/** Somme des probabilités d'une adéquation : 1 à cet écart près */
const PROBABILITY_SUM_TOLERANCE = 1e-9;

// =============================================================================
// Fonctions — loi sous H₀, p-valeur, valeur critique
// =============================================================================

/** P(S ⩽ x) et P(S > x) pour la loi de la statistique sous H₀ */
export function nullLawTails(law: NullLaw, x: number): TailPair {
	switch (law.kind) {
		case 'normal':
			return { lower: normalCdf(x), upper: normalCdf(-x) };
		case 'student':
			return studentTails(law.df, x);
		case 'chi-squared':
			return chiSquaredTails(law.df, x);
	}
}

/**
 * p-valeur : la probabilité, sous H₀, d'une statistique au moins aussi
 * éloignée que celle observée, du côté de H₁ (des deux côtés si `two-sided`,
 * loi symétrique : 2 × P(S > |s|)).
 */
export function pValueOf(law: NullLaw, alternative: Alternative, statistic: number): number {
	if (law.kind === 'chi-squared' && alternative !== 'greater') {
		throw new RangeError('le khi-deux se teste à droite seulement');
	}
	if (!Number.isFinite(statistic)) throw new RangeError(`statistique non finie : ${statistic}`);
	if (alternative === 'greater') return nullLawTails(law, statistic).upper;
	if (alternative === 'less') return nullLawTails(law, statistic).lower;
	return Math.min(1, 2 * nullLawTails(law, Math.abs(statistic)).upper);
}

/**
 * Valeur critique au seuil α : la région de rejet est |s| > c (`two-sided`,
 * c > 0), s > c (`greater`) ou s < c (`less`, c < 0 pour une loi symétrique).
 */
export function criticalValue(law: NullLaw, alternative: Alternative, alpha: number): number {
	if (!(alpha > 0 && alpha < 1)) throw new RangeError(`seuil hors de ]0 ; 1[ : ${alpha}`);
	const tail = alternative === 'two-sided' ? alpha / 2 : alpha;
	const upper = alternative !== 'less';
	switch (law.kind) {
		case 'normal':
			return upper ? -normalQuantile(tail) : normalQuantile(tail);
		case 'student':
			return studentQuantile(law.df, upper ? 'upper' : 'lower', tail);
		case 'chi-squared':
			if (alternative !== 'greater') {
				throw new RangeError('le khi-deux se teste à droite seulement');
			}
			return chiSquaredQuantile(law.df, 'upper', alpha);
	}
}

// =============================================================================
// Fonctions — proportions
// =============================================================================

function checkCount(successes: number, trials: number): void {
	if (!Number.isInteger(trials) || trials < 1) {
		throw new RangeError(`nombre de tirages entier ⩾ 1 attendu : ${trials}`);
	}
	if (!Number.isInteger(successes) || successes < 0 || successes > trials) {
		throw new RangeError(`réussites entières entre 0 et ${trials} attendues : ${successes}`);
	}
}

function condition(label: string, value: number, minimum: number): TestCondition {
	return { label, value, minimum, met: value >= minimum };
}

/** Les valeurs comptées par la p-valeur exacte : X ⩽ `below` ou X ⩾ `above` (null : côté vide) */
export interface ExactBinomialRegion {
	readonly below: number | null;
	readonly above: number | null;
}

/**
 * Les valeurs de X ~ B(n ; p₀) que compte la p-valeur exacte (L2d-bis, pour
 * les colorier) : X ⩽ `below` ou X ⩾ `above`, `null` pour un côté vide.
 * Unilatérale : une queue. Bilatérale : les j avec P(X = j) au plus égale à
 * P(X = k), c'est-à-dire la queue du côté de k plus la queue opposée à partir
 * du premier j aussi peu probable (P(X = j) décroît en s'éloignant du mode) ;
 * k aussi probable que le mode : toutes les valeurs (`below` = n).
 */
export function exactBinomialRegion(
	successes: number,
	trials: number,
	p0: number,
	alternative: Alternative
): ExactBinomialRegion {
	checkCount(successes, trials);
	if (!(p0 > 0 && p0 < 1)) throw new RangeError(`p₀ hors de ]0 ; 1[ : ${p0}`);
	if (alternative === 'greater') return { below: null, above: successes };
	if (alternative === 'less') return { below: successes, above: null };

	const observed = binomialMassFloat(trials, p0, successes);
	const limit = observed * (1 + SAME_MASS);
	const mode = Math.floor((trials + 1) * p0);
	// k aussi probable que le mode (k au mode, ou l'autre mode quand (n + 1)p₀ est entier)
	if (successes === mode || binomialMassFloat(trials, p0, mode) <= limit) {
		return { below: trials, above: null };
	}
	if (successes < mode) {
		// Plus petit j > mode avec P(X = j) ⩽ P(X = k) : dichotomie sur ]mode ; n]
		let low = mode;
		let high = trials + 1;
		while (high - low > 1) {
			const middle = Math.floor((low + high) / 2);
			if (binomialMassFloat(trials, p0, middle) <= limit) high = middle;
			else low = middle;
		}
		return { below: successes, above: high > trials ? null : high };
	}
	// k au-dessus du mode : plus grand j < mode avec P(X = j) ⩽ P(X = k)
	let low = -1;
	let high = mode;
	while (high - low > 1) {
		const middle = Math.floor((low + high) / 2);
		if (binomialMassFloat(trials, p0, middle) <= limit) low = middle;
		else high = middle;
	}
	return { below: low < 0 ? null : low, above: successes };
}

/**
 * p-valeur exacte de k réussites sur n, X ~ B(n ; p₀) : la probabilité des
 * valeurs de `exactBinomialRegion`
 */
export function exactBinomialPValue(
	successes: number,
	trials: number,
	p0: number,
	alternative: Alternative
): number {
	const { below, above } = exactBinomialRegion(successes, trials, p0, alternative);
	if (below === trials) return 1;
	const lower = below === null ? 0 : binomialTailsFloat(trials, p0, below).lower;
	const upper = above === null ? 0 : binomialTailsFloat(trials, p0, above - 1).upper;
	return Math.min(1, lower + upper);
}

/** Test d'une proportion : k réussites sur n, H₀ : p = p₀ (test z, p-valeur exacte à côté) */
export function proportionTest(
	successes: number,
	trials: number,
	p0: number,
	alternative: Alternative
): ProportionTestResult {
	checkCount(successes, trials);
	if (!(p0 > 0 && p0 < 1)) throw new RangeError(`p₀ hors de ]0 ; 1[ : ${p0}`);
	const frequency = successes / trials;
	const standardError = Math.sqrt((p0 * (1 - p0)) / trials);
	const statistic = (frequency - p0) / standardError;
	const law: NullLaw = { kind: 'normal' };
	return {
		statistic,
		law,
		alternative,
		pValue: pValueOf(law, alternative, statistic),
		standardError,
		frequency,
		conditions: [
			condition('n', trials, MIN_TRIALS),
			condition('n × p₀', trials * p0, MIN_EXPECTED_COUNT),
			condition('n × (1 − p₀)', trials * (1 - p0), MIN_EXPECTED_COUNT)
		],
		exactPValue:
			trials <= BINOMIAL_FLOAT_MAX_N
				? exactBinomialPValue(successes, trials, p0, alternative)
				: null
	};
}

/** Test de deux proportions, H₀ : p₁ = p₂ (test z à proportion commune) */
export function twoProportionsTest(
	first: { readonly successes: number; readonly trials: number },
	second: { readonly successes: number; readonly trials: number },
	alternative: Alternative
): Outcome<TwoProportionsTestResult> {
	checkCount(first.successes, first.trials);
	checkCount(second.successes, second.trials);
	const f1 = first.successes / first.trials;
	const f2 = second.successes / second.trials;
	const pooled = (first.successes + second.successes) / (first.trials + second.trials);
	if (pooled === 0 || pooled === 1) {
		return failure(
			pooled === 0
				? 'Aucune réussite dans les deux échantillons : la statistique z n’existe pas.'
				: 'Que des réussites dans les deux échantillons : la statistique z n’existe pas.'
		);
	}
	const standardError = Math.sqrt(pooled * (1 - pooled) * (1 / first.trials + 1 / second.trials));
	const statistic = (f1 - f2) / standardError;
	const law: NullLaw = { kind: 'normal' };
	return success({
		statistic,
		law,
		alternative,
		pValue: pValueOf(law, alternative, statistic),
		standardError,
		frequencies: [f1, f2],
		pooledFrequency: pooled,
		conditions: [
			condition('n₁', first.trials, MIN_TRIALS),
			condition('n₂', second.trials, MIN_TRIALS),
			condition('n₁ × f', first.trials * pooled, MIN_EXPECTED_COUNT),
			condition('n₁ × (1 − f)', first.trials * (1 - pooled), MIN_EXPECTED_COUNT),
			condition('n₂ × f', second.trials * pooled, MIN_EXPECTED_COUNT),
			condition('n₂ × (1 − f)', second.trials * (1 - pooled), MIN_EXPECTED_COUNT)
		]
	});
}

// =============================================================================
// Fonctions — moyennes
// =============================================================================

/**
 * Refuse un résumé impossible (paramètre : l'appelant l'a déjà refusé à
 * l'élève) : effectif entier ⩾ 1, moyenne finie, s fini et ⩾ 0 (NaN permis
 * pour une seule valeur). Un s nul n'est pas impossible : c'est un échec du test.
 */
function checkSummary(
	sample: Partial<SampleSummary> & Pick<SampleSummary, 'count' | 'mean'>
): void {
	if (!Number.isInteger(sample.count) || sample.count < 1) {
		throw new RangeError(`effectif entier ⩾ 1 attendu : ${sample.count}`);
	}
	if (!Number.isFinite(sample.mean)) throw new RangeError(`moyenne non finie : ${sample.mean}`);
	const deviation = sample.deviation;
	if (deviation === undefined || (sample.count === 1 && Number.isNaN(deviation))) return;
	if (!(Number.isFinite(deviation) && deviation >= 0)) {
		throw new RangeError(`écart type fini et ⩾ 0 attendu : ${deviation}`);
	}
}

/** Test z d'une moyenne, σ de la population connu, H₀ : μ = μ₀ */
export function meanZTest(
	sample: Pick<SampleSummary, 'count' | 'mean'>,
	sigma: number,
	mu0: number,
	alternative: Alternative
): TestResult {
	if (!(sigma > 0 && Number.isFinite(sigma))) throw new RangeError(`σ > 0 attendu : ${sigma}`);
	if (!Number.isFinite(mu0)) throw new RangeError(`μ₀ non fini : ${mu0}`);
	checkSummary(sample);
	const standardError = sigma / Math.sqrt(sample.count);
	const statistic = (sample.mean - mu0) / standardError;
	const law: NullLaw = { kind: 'normal' };
	return {
		statistic,
		law,
		alternative,
		pValue: pValueOf(law, alternative, statistic),
		standardError
	};
}

/** Pourquoi s ne permet pas un test de Student, s'il ne le permet pas */
function deviationProblem(sample: SampleSummary): string | null {
	checkSummary(sample);
	if (sample.count < 2) return 'Il faut au moins deux valeurs pour calculer l’écart type s.';
	if (!(sample.deviation > 0)) {
		return 'Les valeurs sont toutes égales (s = 0) : la statistique t n’existe pas.';
	}
	return null;
}

/** Test de Student à un échantillon, H₀ : μ = μ₀ ; aussi le test apparié, sur les différences */
export function studentTest(
	sample: SampleSummary,
	mu0: number,
	alternative: Alternative
): Outcome<TestResult> {
	if (!Number.isFinite(mu0)) throw new RangeError(`μ₀ non fini : ${mu0}`);
	const problem = deviationProblem(sample);
	if (problem !== null) return failure(problem);
	const standardError = sample.deviation / Math.sqrt(sample.count);
	const statistic = (sample.mean - mu0) / standardError;
	const law: NullLaw = { kind: 'student', df: sample.count - 1 };
	return success({
		statistic,
		law,
		alternative,
		pValue: pValueOf(law, alternative, statistic),
		standardError
	});
}

/**
 * Test de Student à deux échantillons, H₀ : μ₁ = μ₂. Par défaut Welch (Q-L2-2) :
 * erreur-type √(s₁²/n₁ + s₂²/n₂), ν de Welch-Satterthwaite (non entier) ;
 * `equalVariances` : variance commune, ν = n₁ + n₂ − 2.
 */
export function twoSampleStudentTest(
	first: SampleSummary,
	second: SampleSummary,
	alternative: Alternative,
	equalVariances = false
): Outcome<TwoMeansTestResult> {
	checkSummary(first);
	checkSummary(second);
	if (first.count < 2 || second.count < 2) {
		return failure('Il faut au moins deux valeurs dans chaque échantillon pour calculer s.');
	}
	// Tout se calcule sur des rapports à la plus grande valeur : aucun carré ne
	// déborde ni ne s'annule (s = 10⁻¹⁶⁰ ou 10¹⁶⁰ restent justes, revue de L2a)
	let standardError: number;
	let df: number;
	if (equalVariances) {
		df = first.count + second.count - 2;
		const scale = Math.max(first.deviation, second.deviation);
		if (scale === 0) return failure(ALL_EQUAL_TWO);
		const r1 = first.deviation / scale;
		const r2 = second.deviation / scale;
		const pooled =
			scale * Math.sqrt(((first.count - 1) * r1 * r1 + (second.count - 1) * r2 * r2) / df);
		standardError = pooled * Math.sqrt(1 / first.count + 1 / second.count);
	} else {
		// a = s/√n de chaque échantillon ; erreur-type √(a₁² + a₂²)
		const a1 = first.deviation / Math.sqrt(first.count);
		const a2 = second.deviation / Math.sqrt(second.count);
		const scale = Math.max(a1, a2);
		if (scale === 0) return failure(ALL_EQUAL_TWO);
		standardError = Math.hypot(a1, a2);
		// Welch-Satterthwaite, avec w = a₁²/(a₁² + a₂²) : ν = 1 / (w²/(n₁ − 1) + (1 − w)²/(n₂ − 1))
		const x1 = (a1 / scale) ** 2;
		const x2 = (a2 / scale) ** 2;
		// 1 − w écrit x₂/(x₁ + x₂) : pas de perte quand w est proche de 1
		const w1 = x1 / (x1 + x2);
		const w2 = x2 / (x1 + x2);
		df = 1 / ((w1 * w1) / (first.count - 1) + (w2 * w2) / (second.count - 1));
	}
	if (!(standardError > 0 && Number.isFinite(standardError))) {
		throw new RangeError(`erreur-type non finie : ${standardError}`);
	}
	const difference = first.mean - second.mean;
	const statistic = difference / standardError;
	const law: NullLaw = { kind: 'student', df };
	return success({
		statistic,
		law,
		alternative,
		pValue: pValueOf(law, alternative, statistic),
		standardError,
		difference,
		equalVariances
	});
}

// =============================================================================
// Fonctions — khi-deux
// =============================================================================

function checkCounts(counts: readonly number[]): void {
	for (const count of counts) {
		if (!Number.isInteger(count) || count < 0) {
			throw new RangeError(`effectifs entiers positifs attendus : ${count}`);
		}
	}
}

/** Le tableau du khi-deux, la statistique et ses cases trop petites */
function chiSquaredTable(
	observed: readonly (readonly number[])[],
	expected: readonly (readonly number[])[],
	df: number
): ChiSquaredTestResult {
	const contributions = observed.map((row, i) =>
		row.map((count, j) => {
			const gap = count - expected[i][j];
			return (gap * gap) / expected[i][j];
		})
	);
	const smallExpected: [number, number][] = [];
	expected.forEach((row, i) =>
		row.forEach((value, j) => {
			if (value < MIN_EXPECTED_COUNT) smallExpected.push([i, j]);
		})
	);
	let statistic = 0;
	for (const row of contributions) for (const value of row) statistic += value;
	const law: NullLaw = { kind: 'chi-squared', df };
	return {
		statistic,
		law,
		alternative: 'greater',
		pValue: pValueOf(law, 'greater', statistic),
		standardError: null,
		observed,
		expected,
		contributions,
		smallExpected
	};
}

/**
 * Khi-deux d'adéquation : effectifs observés de k classes face aux
 * probabilités de H₀ (k ⩾ 2, toutes > 0, somme 1) ; ν = k − 1.
 */
export function goodnessOfFitTest(
	observed: readonly number[],
	probabilities: readonly number[]
): Outcome<ChiSquaredTestResult> {
	if (observed.length < 2 || observed.length !== probabilities.length) {
		throw new RangeError('au moins deux classes, une probabilité par classe');
	}
	checkCounts(observed);
	let sum = 0;
	for (const probability of probabilities) {
		if (!(probability > 0)) throw new RangeError(`probabilité > 0 attendue : ${probability}`);
		sum += probability;
	}
	if (Math.abs(sum - 1) > PROBABILITY_SUM_TOLERANCE) {
		throw new RangeError(`probabilités de somme 1 attendues : ${sum}`);
	}
	let total = 0;
	for (const count of observed) total += count;
	if (total === 0) return failure('Aucune observation : le khi-deux n’existe pas.');
	const expected = probabilities.map((probability) => total * probability);
	return success(chiSquaredTable([observed], [expected], observed.length - 1));
}

/**
 * Khi-deux d'indépendance d'un tableau croisé (r ⩾ 2 lignes, c ⩾ 2 colonnes) :
 * attendu = total de la ligne × total de la colonne / total ; ν = (r − 1)(c − 1).
 */
export function independenceTest(
	table: readonly (readonly number[])[]
): Outcome<ChiSquaredTestResult> {
	const rows = table.length;
	const columns = rows === 0 ? 0 : table[0].length;
	if (rows < 2 || columns < 2 || table.some((row) => row.length !== columns)) {
		throw new RangeError(
			'tableau d’au moins deux lignes et deux colonnes, toutes de même longueur'
		);
	}
	for (const row of table) checkCounts(row);
	const rowTotals = table.map((row) => row.reduce((a, b) => a + b, 0));
	const columnTotals = table[0].map((_, j) => table.reduce((a, row) => a + row[j], 0));
	const total = rowTotals.reduce((a, b) => a + b, 0);
	if (rowTotals.some((value) => value === 0) || columnTotals.some((value) => value === 0)) {
		return failure(
			'Une ligne ou une colonne du tableau est vide : son effectif attendu est nul, le khi-deux n’existe pas.'
		);
	}
	const expected = rowTotals.map((rowTotal) =>
		columnTotals.map((columnTotal) => (rowTotal * columnTotal) / total)
	);
	return success(chiSquaredTable(table, expected, (rows - 1) * (columns - 1)));
}
