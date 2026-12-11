/**
 * Atelier — `.test`, un test d'hypothèse écrit par son hypothèse alternative H₁
 *
 * Chantier lois-post-bac, PR L2b (phase 0 : `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot2.md`
 * § 1). L'élève écrit H₁ avec son signe (Q-L2-1) : `≠` bilatéral, `>` ou `<`
 * unilatéral ; H₀ s'en déduit, toujours avec « = ». Les données suivent après
 * un `;`, le seuil est facultatif et peut être écrit n'importe où (`au seuil 5 %`).
 *
 * L2b sert trois tests : une proportion, deux proportions, une moyenne à σ
 * connu (test z). L2c ajoute Student : un échantillon (liste, ou résumé
 * `moyenne ; s ; n`), deux échantillons (Welch par défaut, Q-L2-2 ;
 * `variances égales`) et apparié (`apparié`, sur les différences, lignes
 * incomplètes écartées). L2e ajoute le khi-deux, d'adéquation et d'indépendance
 * (`chi-squared-test.ts`, qui lit les données et dresse le tableau observé /
 * attendu / contributions).
 *
 * La réponse est toujours bâtie pareil (D8) : le test et son côté, H₀ et H₁,
 * les conditions, les grandeurs et l'erreur-type, la statistique et sa loi sous
 * H₀, la p-valeur ; puis la région de rejet et la décision si un seuil est
 * donné, une lecture de la p-valeur sinon (D2). Jamais « on accepte H₀ »,
 * jamais de phrase sur le monde réel.
 *
 * Le calcul vient de `statistics/hypothesis-tests.ts` (L2a) ; ce module lit la
 * ligne et écrit la réponse, la même dans l'Atelier et dans `pnpm math`. Le
 * dessin du test (L2d, `ubumark/utils/test-scene.ts`) l'accompagne : la loi sous
 * H₀, la valeur observée, la p-valeur et la région de rejet ; seul l'Atelier le
 * montre.
 *
 * @module atelier/test-command
 */

import type { CalcHolder } from '#lib/conduite/holder.ts';
import { isList, isQualitative, type ListObject } from './types';
import { commonRows, droppedNote, noCommonRowsMessage, valuesOn } from './pairs';
import { goodnessOfFitCommand, independenceCommand } from './chi-squared-test';
import {
	criticalValue,
	exactBinomialRegion,
	MIN_TRIALS,
	meanZTest,
	proportionTest,
	studentTest,
	twoProportionsTest,
	twoSampleStudentTest,
	type Alternative,
	type NullLaw,
	type TestCondition,
	type TestResult
} from '#lib/statistics/hypothesis-tests.ts';
import { pairedDifferences, sampleSummary, type SampleSummary } from '#lib/statistics/sample.ts';
import { formatApproxValue, formatStatNumber } from '#lib/statistics/format.ts';
import { scientificNumberText, smallProbabilityText } from '#lib/statistics/probability-text.ts';
import { roundNumber } from '#lib/statistics/rounding.ts';
import type { ChiSquaredTableScene, StatChartScene } from '#lib/ubumark/utils/stat-chart-scene.ts';
import type { MosaicScene } from '#lib/ubumark/utils/mosaic-scene.ts';
import { buildExactBinomialTestScene, buildTestScene } from '#lib/ubumark/utils/test-scene.ts';

// =============================================================================
// Types
// =============================================================================

export type TestCommandResult =
	| { readonly ok: true; readonly text: string; readonly chart?: StatChartScene }
	| { readonly ok: false; readonly message: string };

export type Refusal = { readonly ok: false; readonly message: string };

/** Ce que teste H₁ : un paramètre, ou la comparaison de deux */
type Parameter = 'p' | 'μ' | 'p1' | 'μ1';

/** Un nombre lu dans la ligne, avec son écriture pour la réponse (`1/6`, `0,5`) */
export interface ReadNumber {
	readonly value: number;
	readonly written: string;
}

interface Hypothesis {
	readonly parameter: Parameter;
	readonly alternative: Alternative;
	/** La valeur de H₀ ; absente pour une comparaison (p₁ = p₂) */
	readonly value?: ReadNumber;
}

/** Un test calculé, prêt à écrire (les lignes propres au test, puis le tronc commun) */
interface WrittenTest {
	readonly title: string;
	readonly hypotheses: string;
	/** Les conditions non remplies, dites en tête (Q-L2-3) ; vide si toutes le sont */
	readonly warning: string | null;
	readonly conditions: string;
	readonly quantities: string;
	readonly statistic: string;
	readonly result: TestResult;
	/** Lignes après la p-valeur (p-valeur exacte, Q-L2-3) */
	readonly extra: readonly string[];
	/** La p-valeur exacte écrite (conditions non remplies, Q-L2-3) : elle lit et décide, seule */
	readonly exactPValue: number | null;
	/** Avec `exactPValue` : la loi B(n ; p₀) et les réussites observées, pour son dessin (L2d-bis) */
	readonly exactLaw?: {
		readonly trials: number;
		readonly successes: number;
		readonly p0: ReadNumber;
	};
	/** Un khi-deux (L2e) : son tableau observé / attendu / contributions, sous le dessin */
	readonly chiTable?: ChiSquaredTableScene;
	/** Un khi-deux d'indépendance (L2f) : la mosaïque, sous le dessin */
	readonly mosaic?: MosaicScene;
}

// =============================================================================
// Constantes
// =============================================================================

const HYPOTHESIS_USAGE = 'Écris l’hypothèse H₁, par exemple p > 0,5, μ ≠ 12 ou p1 ≠ p2.';

const NOT_EQUAL_ONLY =
	'H₁ s’écrit avec >, < ou ≠ : H₀ est toujours « = » (par exemple p > 0,5, μ ≠ 12).';

const PROPORTION_USAGE =
	'Écris les données ainsi : .test p > 0,5 ; 58 sur 100 (58 réussites sur 100 tirages).';

const TWO_PROPORTIONS_USAGE =
	'Écris les données des deux échantillons ainsi : .test p1 ≠ p2 ; 58 sur 100 ; 45 sur 110.';

const MEAN_USAGE =
	'Écris les données ainsi : une liste (.test μ ≠ 12 ; L, ou .test μ ≠ 12 ; L ; σ = 1,2 si σ est connu) ou un résumé (.test μ ≠ 12 ; moyenne 11,6 ; s 1,1 ; n 30).';

const DEVIATION_MISSING =
	'Il manque l’écart type : s, celui de l’échantillon (test de Student : .test μ ≠ 12 ; moyenne 11,6 ; s 1,1 ; n 30), ou σ, celui de la population s’il est connu (test z : … ; σ = 1,2).';

const S_OR_SIGMA =
	'Écris s (l’écart type de l’échantillon) ou σ (celui de la population, s’il est connu), pas les deux.';

const TWO_MEANS_USAGE =
	'Écris les deux listes ainsi : .test μ1 ≠ μ2 ; L ; M (ajoute ; apparié pour des données appariées, ou ; variances égales pour supposer les variances égales).';

const PAIRED_EQUAL_VARIANCES =
	'Un test apparié porte sur les différences, une seule série : « variances égales » n’a pas de sens ici. Écris ; apparié seul.';

/** Une statistique au-delà s'écrit en écriture scientifique */
const LARGE_STATISTIC = 1e6;

/** Au-delà, les différences d'un test apparié ne sont pas toutes écrites */
const MAX_SHOWN_DIFFERENCES = 20;

const ONE_LEVEL = 'Écris un seul seuil, par exemple au seuil 5 %.';

export const TOO_LARGE =
	'Ces données sont hors de portée du calcul : des nombres plus raisonnables, s’il te plaît (au plus 10¹² en valeur, 10⁹ tirages).';

/** Au-delà, une donnée n'est pas celle d'un élève et les flottants n'écrivent plus juste (revue) */
const MAX_MAGNITUDE = 1e12;
const MAX_TRIALS = 1e9;

const LEVEL_RANGE = 'Le seuil est strictement entre 0 % et 100 %, par exemple au seuil 5 %.';

/** `au seuil 5 %`, `au seuil de 1 %`, `au risque 0,05`, n'importe où dans la ligne */
const LEVEL = /(^|[\s;])au\s+(?:seuil|risque)\s+(?:de\s+)?(-?[\d.,]+)\s*(%?)/i;

/** Ce qui sépare le paramètre de sa valeur ; `<>` et `!=` avant `<` */
const SIGNS: readonly (readonly [string, Alternative | 'large'])[] = [
	['<>', 'two-sided'],
	['!=', 'two-sided'],
	['≠', 'two-sided'],
	['>=', 'large'],
	['<=', 'large'],
	['⩾', 'large'],
	['⩽', 'large'],
	['≥', 'large'],
	['≤', 'large'],
	['>', 'greater'],
	['<', 'less']
];

const SIDES: Readonly<Record<Alternative, string>> = {
	'two-sided': 'bilatéral',
	greater: 'unilatéral à droite',
	less: 'unilatéral à gauche'
};

const SYMBOLS: Readonly<Record<Alternative, string>> = {
	'two-sided': '≠',
	greater: '>',
	less: '<'
};

/** Les graphies d'un paramètre, accents et indices retirés */
const PARAMETERS: Readonly<Record<string, Parameter | 'p2' | 'μ2'>> = {
	p: 'p',
	μ: 'μ',
	mu: 'μ',
	p1: 'p1',
	p2: 'p2',
	μ1: 'μ1',
	μ2: 'μ2',
	mu1: 'μ1',
	mu2: 'μ2'
};

// =============================================================================
// Fonctions — lecture
// =============================================================================

/** Accents retirés, en minuscules : `adéquation` → `adequation` */
export function plainLower(text: string): string {
	return text.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase();
}

/** `p₁`, `p_1`, `P1` → `p1` ; `MU` → `mu` */
function parameterOf(text: string): Parameter | 'p2' | 'μ2' | undefined {
	const key = text.replace(/₁/g, '1').replace(/₂/g, '2').replace(/_/g, '').toLowerCase();
	return PARAMETERS[key];
}

/** `0,5`, `−3,2`, `1/6`, `12` ; null si ce n'est pas un nombre */
export function readNumber(text: string): ReadNumber | null {
	const clean = text.trim().replace(/−/g, '-').replace(/\s+/g, '');
	const fraction = /^(-?\d+)\/(\d+)$/.exec(clean);
	if (fraction !== null) {
		const value = Number(fraction[1]) / Number(fraction[2]);
		if (!Number.isFinite(value)) return null;
		return { value, written: clean.replace('-', '−') };
	}
	if (!/^-?(\d+([.,]\d*)?|[.,]\d+)$/.test(clean)) return null;
	const value = Number(clean.replace(',', '.'));
	return Number.isFinite(value) ? { value, written: written(value) } : null;
}

/** Un nombre lu au-delà de `MAX_MAGNITUDE` : refusé avant tout calcul */
export function tooLarge(value: number): boolean {
	return Math.abs(value) > MAX_MAGNITUDE;
}

/** Un nombre écrit à la française, vrai signe moins */
export function written(value: number): string {
	return formatStatNumber(value, 'fr');
}

/** Le seuil retiré de la ligne : α dans ]0 ; 1[, ou un refus */
function readLevel(argument: string): { rest: string; alpha: number | null } | Refusal {
	const match = LEVEL.exec(argument);
	if (match === null) return { rest: argument, alpha: null };
	// Deux seuils dans la ligne (revue) : le second ne se lirait pas en silence
	const after = argument.slice(match.index + match[0].length);
	if (LEVEL.test(after)) return { ok: false, message: ONE_LEVEL };
	const number = readNumber(match[2]);
	if (number === null) return { ok: false, message: LEVEL_RANGE };
	// `5 %` ou `0,05` ; `5` sans % se lit aussi en pourcentage
	const alpha = match[3] === '%' || number.value >= 1 ? number.value / 100 : number.value;
	if (!(alpha > 0 && alpha < 1)) return { ok: false, message: LEVEL_RANGE };
	const rest =
		argument.slice(0, match.index) + match[1] + argument.slice(match.index + match[0].length);
	return { rest, alpha };
}

/** `p > 0,5`, `μ ≠ 12`, `p1 ≠ p2` */
function readHypothesis(text: string): Hypothesis | Refusal {
	const refusal = { ok: false as const, message: HYPOTHESIS_USAGE };
	for (const [sign, alternative] of SIGNS) {
		const at = text.indexOf(sign);
		if (at === -1) continue;
		if (alternative === 'large') return { ok: false, message: NOT_EQUAL_ONLY };
		const left = parameterOf(text.slice(0, at).trim());
		const right = text.slice(at + sign.length).trim();
		if (left === undefined || right === '') return refusal;
		if (left === 'p1' || left === 'μ1') {
			const partner = parameterOf(right);
			if (partner !== (left === 'p1' ? 'p2' : 'μ2')) return refusal;
			return { parameter: left, alternative };
		}
		if (left !== 'p' && left !== 'μ') return refusal;
		const value = readNumber(right);
		if (value === null) return refusal;
		if (tooLarge(value.value)) return { ok: false, message: TOO_LARGE };
		return { parameter: left, alternative, value };
	}
	return refusal;
}

/** `58 sur 100`, `1 200 sur 6 000` */
export function readCount(text: string): { successes: number; trials: number } | null {
	const match = /^([\d\s]+?)\s*sur\s*([\d\s]+)$/.exec(text.trim());
	if (match === null) return null;
	const successes = Number(match[1].replace(/\s/g, ''));
	const trials = Number(match[2].replace(/\s/g, ''));
	return Number.isSafeInteger(successes) && Number.isSafeInteger(trials)
		? { successes, trials }
		: null;
}

/** `58 sur 40`, `0 sur 0` : le refus, ou null si les nombres vont */
export function countProblem(count: { successes: number; trials: number }): string | null {
	if (count.trials < 1) return 'Il faut au moins un tirage : par exemple 58 sur 100.';
	if (count.trials > MAX_TRIALS) return TOO_LARGE;
	if (count.successes > count.trials) {
		return `${written(count.successes)} réussites sur ${written(count.trials)} : il ne peut pas y en avoir plus que de tirages.`;
	}
	return null;
}

// =============================================================================
// Fonctions — écriture
// =============================================================================

/**
 * Une grandeur intermédiaire, à 3 chiffres significatifs et au moins 2
 * décimales : `= 0,05`, `≈ 0,0494`, `≈ 12,43`
 */
export function quantity(value: number): string {
	if (value === 0) return '= 0';
	// Minuscule (s = 10⁻²² écrit dans un résumé, revue) : en écriture scientifique, jamais « = 0 »
	if (Math.abs(value) < 1e-6) {
		return `≈ ${scientificNumberText(value, 'fr')}`;
	}
	const magnitude = Math.floor(Math.log10(Math.abs(value)));
	const places = Math.min(12, Math.max(2, 2 - magnitude));
	const rounded = roundNumber(value, places);
	const exact = Math.abs(rounded - value) <= 1e-9 * Math.max(1, Math.abs(value));
	return `${exact ? '=' : '≈'} ${written(rounded)}`;
}

/** Une valeur critique à 3 décimales : `1,645`, `1,96`, `−2,045` */
export function critical(value: number): string {
	return written(roundNumber(value, 3));
}

/** Une p-valeur : `≈ 0,055`, `≈ 0,0061`, `≈ 4,2 × 10⁻⁵`, `< 10⁻³⁰⁰`, `≈ 1` — jamais « = 0 » */
function pValueText(p: number): string {
	if (p <= 0) return '< 10⁻³⁰⁰';
	if (p >= 0.9995) return '≈ 1';
	if (p < 0.01) return `≈ ${smallProbabilityText(p, 'fr')}`;
	return `≈ ${written(roundNumber(p, 3))}`;
}

/** La valeur que montre `pValueText` (hors `< 10⁻³⁰⁰`) */
function shownPValue(p: number): number {
	if (p >= 0.9995) return 1;
	if (p < 0.01) return Number(p.toPrecision(2));
	return roundNumber(p, 3);
}

/**
 * La p-valeur d'une phrase de décision : assez de chiffres pour que la
 * comparaison écrite à α soit vraie (revue : « p ≈ 0,05 < 0,05 » se lisait faux).
 */
function comparedPValueText(p: number, alpha: number): string {
	const below = p < alpha;
	const holds = (shown: number) => (below ? shown < alpha : shown >= alpha);
	if (p <= 0 || holds(shownPValue(p))) return pValueText(p);
	for (let digits = 2; digits <= 15; digits++) {
		const shown = Number(p.toPrecision(digits));
		if (holds(shown)) return `≈ ${written(shown)}`;
	}
	return `≈ ${written(p)}`;
}

/** « 5,5 % des cas environ », « moins de 0,1 % des cas » */
function frequencyText(p: number): string {
	if (p < 0.001) return 'moins de 0,1 % des cas';
	return `${written(Number((p * 100).toPrecision(2)))} % des cas environ`;
}

/** `n = 100 ⩾ 30`, `n × p₀ = 2 < 5`, `n₁ × f ≈ 49,05 ⩾ 5` */
export function conditionText(condition: TestCondition): string {
	return `${condition.label} ${formatApproxValue(condition.value, 'fr')} ${condition.met ? '⩾' : '<'} ${condition.minimum}`;
}

function conditionsLines(
	conditions: readonly TestCondition[],
	exactGiven: boolean
): { warning: string | null; line: string } {
	const unmet = conditions.filter((c) => !c.met);
	const line = `Conditions : ${conditions.map(conditionText).join(' ; ')} : ${unmet.length === 0 ? 'remplies' : 'non remplies'}.`;
	if (unmet.length === 0) return { warning: null, line };
	const after = exactGiven
		? 'la loi normale approche mal z, la décision se prend avec la p-valeur exacte, donnée plus bas.'
		: 'la loi normale approche mal z.';
	return { warning: `Attention : ${unmet.map(conditionText).join(' ; ')} : ${after}`, line };
}

/** La statistique et sa variable aléatoire : z et Z (loi normale), t et T (Student), χ² et K */
function letters(law: NullLaw): { statistic: string; variable: string } {
	switch (law.kind) {
		case 'student':
			return { statistic: 't', variable: 'T' };
		case 'chi-squared':
			return { statistic: 'χ²', variable: 'K' };
		case 'normal':
			return { statistic: 'z', variable: 'Z' };
	}
}

/** « Z suit N(0 ; 1) », « T suit T(7) », « T suit à peu près T(ν), ν ≈ 14,6 (Welch) » */
function nullLawText(law: NullLaw): string {
	if (law.kind === 'normal') return 'Z suit N(0 ; 1)';
	if (law.kind === 'student' && Number.isInteger(law.df)) return `T suit T(${written(law.df)})`;
	if (law.kind === 'student')
		return `T suit à peu près T(ν), ν ≈ ${written(roundNumber(law.df, 1))} (Welch)`;
	return `K suit χ²(${written(law.df)})`;
}

/** `P(Z ⩾ 1,6)`, `P(T ⩽ −1,6)`, `P(|Z| ⩾ 1,6)` */
function eventText(alternative: Alternative, variable: string, statistic: string): string {
	switch (alternative) {
		case 'greater':
			return `P(${variable} ⩾ ${statistic})`;
		case 'less':
			return `P(${variable} ⩽ ${statistic})`;
		case 'two-sided':
			return `P(|${variable}| ⩾ ${statistic.replace(/^−/, '')})`;
	}
}

/** « N(0 ; 1) », « T(29) », « T(14,6) » : la loi sous H₀, pour le lecteur d'écran */
function lawName(law: NullLaw): string {
	if (law.kind === 'normal') return 'N(0 ; 1)';
	if (law.kind === 'student') return `T(${written(roundNumber(law.df, 1))})`;
	return `χ²(${written(law.df)})`;
}

/**
 * La ligne de « Ouvrir la loi » (Q-L2-6) : la loi sous H₀ et l'événement de la
 * p-valeur, pour poursuivre avec les poignées du lot 1. ν de Welch à deux
 * décimales ; une statistique en écriture scientifique : la loi seule.
 */
function openLine(law: NullLaw, alternative: Alternative, statistic: string | null): string {
	const letter = letters(law).variable;
	const command =
		law.kind === 'normal'
			? `.normale ${letter} 0 1`
			: law.kind === 'student'
				? `.student ${letter} ${written(roundNumber(law.df, 2))}`
				: `.khideux ${letter} ${written(law.df)}`;
	return statistic === null ? command : `${command} ${eventText(alternative, letter, statistic)}`;
}

/** La réponse entière, bâtie pareil pour tous les tests (D8), et son dessin (L2d) */
function answerOf(
	test: WrittenTest,
	alpha: number | null
): { readonly text: string; readonly chart?: StatChartScene } {
	const text = answerText(test, alpha);
	// Conditions non remplies (proportion) : la p-valeur EXACTE décide ; le dessin
	// de z montrerait une p-valeur dite peu fiable : les bâtons de B(n ; p₀) à la
	// place (L2d-bis, Q-L2d-1)
	if (test.exactPValue !== null) {
		if (test.exactLaw === undefined) return { text };
		const { trials, successes, p0 } = test.exactLaw;
		const chart = buildExactBinomialTestScene({
			trials,
			successes,
			p0: p0.value,
			p0Written: p0.written,
			region: exactBinomialRegion(successes, trials, p0.value, test.result.alternative),
			pValueText: pValueText(test.exactPValue)
		});
		return { text, chart };
	}
	const { result } = test;
	const letter = letters(result.law);
	const large = Math.abs(result.statistic) >= LARGE_STATISTIC;
	const shown = statisticText(result.statistic);
	let rejection: Parameters<typeof buildTestScene>[0]['rejection'] = null;
	if (alpha !== null) {
		const c = criticalValue(result.law, result.alternative, alpha);
		const bounds =
			result.alternative === 'two-sided'
				? [
						{ x: -c, text: critical(-c) },
						{ x: c, text: critical(c) }
					]
				: [{ x: c, text: critical(c) }];
		rejection = {
			bounds,
			text: `Région de rejet au seuil ${percentText(alpha)} : ${regionText(result, letter.statistic, c)}`
		};
	}
	const chart = buildTestScene({
		law: result.law,
		alternative: result.alternative,
		statistic: result.statistic,
		observedText: `${letter.statistic} ${shown}`,
		pText: `p-valeur ${pValueText(result.pValue)}`,
		rejection,
		lawName: lawName(result.law),
		variable: letter.variable,
		openLine: openLine(result.law, result.alternative, large ? null : shown.slice(2)),
		...(test.chiTable !== undefined && { chiTable: test.chiTable }),
		...(test.mosaic !== undefined && { mosaic: test.mosaic })
	});
	return { text, chart };
}

/** La statistique écrite : `≈ 2,2`, `= 1,6` ; au-delà de 10⁶, en écriture scientifique */
function statisticText(statistic: number): string {
	// Au-delà de 10⁶ (s minuscule, revue), en écriture scientifique : jamais « 2,7e+22 »
	return Math.abs(statistic) >= LARGE_STATISTIC
		? `≈ ${scientificNumberText(statistic, 'fr')}`
		: formatApproxValue(statistic, 'fr');
}

/** `5 %`, `1 %`, `0,5 %` */
export function percentText(alpha: number): string {
	return `${written(roundNumber(alpha * 100, 6))} %`;
}

/** `|t| > 2,045`, `z > 1,645`, `t < −1,699` */
function regionText(result: TestResult, statistic: string, c: number): string {
	return result.alternative === 'two-sided'
		? `|${statistic}| > ${critical(c)}`
		: `${statistic} ${result.alternative === 'greater' ? '>' : '<'} ${critical(c)}`;
}

/** La réponse entière, bâtie pareil pour tous les tests (D8) */
function answerText(test: WrittenTest, alpha: number | null): string {
	const { result } = test;
	const shownStatistic = statisticText(result.statistic);
	// Conditions non remplies (Q-L2-3) : la p-valeur EXACTE lit et décide, seule ; celle
	// de z reste écrite, dite peu fiable (David, 2026-12-07, (b) : une seule décision)
	const exact = test.exactPValue;
	const p = exact ?? result.pValue;
	const letter = letters(result.law);
	const lines = [
		...(test.warning === null ? [] : [test.warning]),
		// Le khi-deux n'a qu'un côté (la queue droite) : son titre ne le dit pas
		result.law.kind === 'chi-squared' ? test.title : `${test.title}, ${SIDES[result.alternative]}`,
		test.hypotheses,
		test.conditions,
		test.quantities,
		`Statistique : ${test.statistic} ${shownStatistic} ; sous H₀, ${nullLawText(result.law)}.`,
		`p-valeur : ${eventText(result.alternative, letter.variable, shownStatistic.slice(2))} ${pValueText(result.pValue)}${exact === null ? '' : ' (approximation peu fiable ici)'}`,
		...test.extra
	];
	if (alpha === null) {
		lines.push(
			`Lecture : si H₀ était vraie, un écart au moins aussi grand arriverait dans ${frequencyText(p)}.`
		);
		return lines.join('\n');
	}
	const percent = percentText(alpha);
	const rejected = p < alpha;
	const decision = `on ${rejected ? 'rejette' : 'ne rejette pas'} H₀.`;
	const comparison = `${comparedPValueText(p, alpha)} ${rejected ? '<' : '⩾'} ${written(alpha)} : au seuil de ${percent}, ${decision}`;
	// La région de rejet de z n'est pas écrite quand z est peu fiable
	if (exact !== null) {
		lines.push(`p exacte ${comparison}`);
		return lines.join('\n');
	}
	const c = criticalValue(result.law, result.alternative, alpha);
	const region = regionText(result, letter.statistic, c);
	lines.push(`Région de rejet au seuil ${percent} : ${region}.`, `p ${comparison}`);
	return lines.join('\n');
}

// =============================================================================
// Fonctions — les tests
// =============================================================================

function oneProportion(hypothesis: Hypothesis, data: readonly string[]): WrittenTest | Refusal {
	const p0 = hypothesis.value as ReadNumber;
	if (!(p0.value > 0 && p0.value < 1)) {
		return {
			ok: false,
			message: `p₀ = ${p0.written} : une proportion se teste strictement entre 0 et 1.`
		};
	}
	if (data.length !== 1) return { ok: false, message: PROPORTION_USAGE };
	const count = readCount(data[0]);
	if (count === null) return { ok: false, message: PROPORTION_USAGE };
	const problem = countProblem(count);
	if (problem !== null) return { ok: false, message: problem };

	const result = proportionTest(count.successes, count.trials, p0.value, hypothesis.alternative);
	const exact =
		result.conditions.some((c) => !c.met) && result.exactPValue !== null
			? result.exactPValue
			: null;
	const conditions = conditionsLines(result.conditions, exact !== null);
	return {
		title: 'Test d’une proportion',
		hypotheses: `H₀ : p = ${p0.written}    H₁ : p ${SYMBOLS[hypothesis.alternative]} ${p0.written}`,
		warning: conditions.warning,
		conditions: conditions.line,
		quantities: `f ${quantity(result.frequency)}   erreur-type √(p₀(1 − p₀)/n) ${quantity(result.standardError ?? NaN)}`,
		statistic: 'z = (f − p₀) / erreur-type',
		result,
		exactPValue: exact,
		...(exact !== null && {
			exactLaw: { trials: count.trials, successes: count.successes, p0 }
		}),
		extra:
			exact === null
				? []
				: [
						`p-valeur exacte (loi binomiale B(${written(count.trials)} ; ${p0.written})) ${pValueText(exact)}`
					]
	};
}

function twoProportions(hypothesis: Hypothesis, data: readonly string[]): WrittenTest | Refusal {
	if (data.length !== 2) return { ok: false, message: TWO_PROPORTIONS_USAGE };
	const counts = data.map(readCount);
	const [first, second] = counts;
	if (first === null || second === null) return { ok: false, message: TWO_PROPORTIONS_USAGE };
	for (const count of [first, second]) {
		const problem = countProblem(count);
		if (problem !== null) return { ok: false, message: problem };
	}
	const outcome = twoProportionsTest(first, second, hypothesis.alternative);
	if (!outcome.ok) return outcome;
	const result = outcome.value;
	const conditions = conditionsLines(result.conditions, false);
	const [f1, f2] = result.frequencies;
	return {
		title: 'Test de comparaison de deux proportions',
		hypotheses: `H₀ : p₁ = p₂    H₁ : p₁ ${SYMBOLS[hypothesis.alternative]} p₂`,
		warning: conditions.warning,
		conditions: conditions.line,
		quantities: [
			`f₁ ${quantity(f1)}`,
			`f₂ ${quantity(f2)}`,
			`proportion commune f = (k₁ + k₂)/(n₁ + n₂) ${quantity(result.pooledFrequency)}`,
			`erreur-type √(f(1 − f)(1/n₁ + 1/n₂)) ${quantity(result.standardError ?? NaN)}`
		].join('   '),
		statistic: 'z = (f₁ − f₂) / erreur-type',
		result,
		exactPValue: null,
		extra: []
	};
}

/** Une moyenne lue : d'une liste (s calculé) ou d'un résumé (s ou σ écrits) */
export interface MeanData {
	/** Le nom de la liste, null pour un résumé */
	readonly listName: string | null;
	readonly summary: SampleSummary;
	readonly sigma: ReadNumber | null;
	/** s écrit dans un résumé ; null pour une liste (s est calculé) */
	readonly s: ReadNumber | null;
}

/** La liste numérique de ce nom, ou le refus qui dit pourquoi elle ne va pas */
export function numericList(
	atelier: CalcHolder,
	name: string,
	purpose = 'un test de moyenne demande'
): ListObject | Refusal {
	const object = atelier.get(name);
	if (object === undefined || !isList(object)) {
		return { ok: false, message: `« ${name} » n’est pas une liste de l’atelier.` };
	}
	if (isQualitative(object)) {
		return {
			ok: false,
			message: `${object.name} est une liste qualitative : ${purpose} des nombres. Deux listes de mots se croisent : .croiser L M.`
		};
	}
	if (object.status !== 'ok') {
		return {
			ok: false,
			message: object.message ?? `« ${object.name} » ne peut pas être lue pour le moment.`
		};
	}
	if (object.values.length === 0) {
		return { ok: false, message: `« ${object.name} » n’a pas encore de valeurs.` };
	}
	if (object.values.some(tooLarge)) return { ok: false, message: TOO_LARGE };
	return object;
}

/** Ce que disent les refus de `meanData`, propres à la commande (`.test`, `.confiance`) */
export interface MeanWording {
	readonly usage: string;
	/** Une liste écrite avec s : la commande à écrire à la place */
	readonly listAlone: (name: string) => string;
	/** « un test de moyenne demande », pour une liste qualitative */
	readonly purpose: string;
}

const TEST_WORDING: MeanWording = {
	usage: MEAN_USAGE,
	listAlone: (name) => `.test μ ≠ 12 ; ${name}`,
	purpose: 'un test de moyenne demande'
};

/** Les données d'une moyenne : une liste, ou un résumé ; σ ou s */
export function meanData(
	atelier: CalcHolder,
	data: readonly string[],
	wording: MeanWording = TEST_WORDING
): MeanData | Refusal {
	let listName: string | null = null;
	let mean: number | null = null;
	let count: number | null = null;
	let sigma: ReadNumber | null = null;
	let s: ReadNumber | null = null;
	const seen = new Set<string>();
	for (const part of data) {
		const keyed = /^(moyenne|sigma|σ|n|s)(?:\s*=\s*|\s+)(\S.*)$/i.exec(part);
		if (keyed !== null) {
			const key = keyed[1].toLowerCase();
			const number = readNumber(keyed[2]);
			if (number === null) return { ok: false, message: wording.usage };
			if (tooLarge(number.value)) return { ok: false, message: TOO_LARGE };
			const name = key === 'sigma' ? 'σ' : key;
			if (seen.has(name)) return { ok: false, message: `${name} est écrit deux fois.` };
			seen.add(name);
			if (key === 'moyenne') mean = number.value;
			else if (key === 'n') count = number.value;
			else if (key === 's') s = number;
			else sigma = number;
			continue;
		}
		if (listName !== null || /\s/.test(part)) return { ok: false, message: wording.usage };
		listName = part;
	}
	if (s !== null && sigma !== null) return { ok: false, message: S_OR_SIGMA };

	if (listName !== null) {
		if (mean !== null || count !== null) return { ok: false, message: wording.usage };
		const list = numericList(atelier, listName, wording.purpose);
		if ('ok' in list) return list;
		if (s !== null) {
			return {
				ok: false,
				message: `${list.name} donne déjà s : écris la liste seule (${wording.listAlone(list.name)}) ou un résumé (moyenne ; s ; n).`
			};
		}
		return { listName: list.name, summary: sampleSummary(list.values), sigma, s: null };
	}
	if (mean === null || count === null) return { ok: false, message: wording.usage };
	if (!(Number.isInteger(count) && count >= 1)) {
		return { ok: false, message: `n = ${written(count)} : l’effectif est un entier ⩾ 1.` };
	}
	return { listName: null, summary: { count, mean, deviation: s?.value ?? NaN }, sigma, s };
}

/** « 8 valeurs », « 1 valeur » */
export function valuesText(count: number, noun = 'valeur'): string {
	return `${written(count)} ${noun}${count === 1 ? '' : 's'}`;
}

/** Les conditions d'un test de moyenne : la normalité rappelée sous n = 30 */
export function meanConditions(count: number, counted: string, normality: string): string {
	return count >= MIN_TRIALS
		? `Conditions : ${counted}.`
		: `Conditions : ${counted} ; ${normality}`;
}

const ONE_POPULATION_NORMAL = `le test suppose une population de loi normale, ou un échantillon assez grand (n ⩾ ${MIN_TRIALS}).`;

/** Pourquoi s ne permet pas un test de Student, écrit avec le nom de la liste */
function deviationRefusal(name: string, summary: SampleSummary): Refusal | null {
	if (summary.count < 2) {
		return {
			ok: false,
			message: `${name} n’a qu’une valeur : il en faut au moins deux pour calculer l’écart type s.`
		};
	}
	if (!(summary.deviation > 0)) {
		return {
			ok: false,
			message: `Les valeurs de ${name} sont toutes égales (s = 0) : la statistique t n’existe pas.`
		};
	}
	return null;
}

function oneMean(
	atelier: CalcHolder,
	hypothesis: Hypothesis,
	data: readonly string[]
): WrittenTest | Refusal {
	const mu0 = hypothesis.value as ReadNumber;
	if (data.length === 0) return { ok: false, message: MEAN_USAGE };
	const read = meanData(atelier, data);
	if ('ok' in read) return read;
	const hypotheses = `H₀ : μ = ${mu0.written}    H₁ : μ ${SYMBOLS[hypothesis.alternative]} ${mu0.written}`;
	const conditions = meanConditions(
		read.summary.count,
		valuesText(read.summary.count),
		ONE_POPULATION_NORMAL
	);
	if (read.sigma === null)
		return oneMeanStudent(read, mu0, hypothesis.alternative, hypotheses, conditions);

	const sigma = read.sigma;
	if (!(sigma.value > 0)) {
		return {
			ok: false,
			message: `σ = ${sigma.written} : l’écart type σ doit être strictement positif.`
		};
	}
	// s n'entre pas dans le test z (NaN pour un résumé qui ne l'écrit pas)
	const { count, mean } = read.summary;
	const result = meanZTest({ count, mean }, sigma.value, mu0.value, hypothesis.alternative);
	return {
		title: 'Test d’une moyenne, σ connu (test z)',
		hypotheses,
		warning: null,
		conditions,
		quantities: `x̄ ${quantity(read.summary.mean)}   σ ${quantity(sigma.value)}   erreur-type σ/√n ${quantity(result.standardError ?? NaN)}`,
		statistic: 'z = (x̄ − μ₀) / erreur-type',
		result,
		exactPValue: null,
		extra: []
	};
}

/** Student à un échantillon : une liste, ou un résumé avec s */
function oneMeanStudent(
	read: MeanData,
	mu0: ReadNumber,
	alternative: Alternative,
	hypotheses: string,
	conditions: string
): WrittenTest | Refusal {
	const { summary } = read;
	if (read.listName !== null) {
		const refusal = deviationRefusal(read.listName, summary);
		if (refusal !== null) return refusal;
	} else {
		const s = read.s;
		if (s === null) return { ok: false, message: DEVIATION_MISSING };
		if (s.value < 0) return { ok: false, message: `s = ${s.written} : un écart type est positif.` };
		if (summary.count < 2) {
			return { ok: false, message: 'Il faut au moins deux valeurs (n ⩾ 2) pour un écart type s.' };
		}
		if (s.value === 0) return { ok: false, message: 's = 0 : la statistique t n’existe pas.' };
	}
	const outcome = studentTest(summary, mu0.value, alternative);
	if (!outcome.ok) return outcome;
	const result = outcome.value;
	return {
		title: 'Test de Student à un échantillon',
		hypotheses,
		warning: null,
		conditions,
		quantities: `x̄ ${quantity(summary.mean)}   s ${quantity(summary.deviation)}   erreur-type s/√n ${quantity(result.standardError ?? NaN)}`,
		statistic: 't = (x̄ − μ₀) / erreur-type',
		result,
		exactPValue: null,
		extra: []
	};
}

/** Le nombre de décimales d'une valeur saisie : 12,1 → 1 ; 0 pour 1e-7 et plus petit */
function decimalsOf(value: number): number {
	const text = String(value);
	if (text.includes('e')) return 0;
	return text.split('.')[1]?.length ?? 0;
}

/**
 * Les différences sans erreur d'arrondi : 12,1 − 11,8 → 0,3 (et non 0,2999…),
 * arrondies au nombre de décimales des deux valeurs
 */
function cleanDifferences(first: readonly number[], second: readonly number[]): number[] {
	return pairedDifferences(first, second).map((difference, i) => {
		const places = Math.max(decimalsOf(first[i]), decimalsOf(second[i]));
		return places === 0 && !Number.isInteger(difference)
			? difference
			: roundNumber(difference, places);
	});
}

/** `2 ; 4 ; −1 ; …`, les `MAX_SHOWN_DIFFERENCES` premières, puis leur nombre */
function differencesText(differences: readonly number[]): string {
	const shown = differences.slice(0, MAX_SHOWN_DIFFERENCES).map(written);
	if (differences.length > MAX_SHOWN_DIFFERENCES) {
		shown.push(`… (${written(differences.length)} différences)`);
	}
	return shown.join(' ; ');
}

/** `.test μ1 ≠ μ2 ; L ; M`, avec `apparié` ou `variances égales` */
function twoMeans(
	atelier: CalcHolder,
	hypothesis: Hypothesis,
	data: readonly string[]
): WrittenTest | Refusal {
	let paired = false;
	let equalVariances = false;
	const names: string[] = [];
	for (const part of data) {
		const plain = plainLower(part).replace(/\s+/g, ' ');
		if (/^apparie(e)?s?$/.test(plain)) paired = true;
		else if (/^variances? egales?$/.test(plain)) equalVariances = true;
		else if (/\s/.test(part)) return { ok: false, message: TWO_MEANS_USAGE };
		else names.push(part);
	}
	if (names.length !== 2) return { ok: false, message: TWO_MEANS_USAGE };
	if (paired && equalVariances) return { ok: false, message: PAIRED_EQUAL_VARIANCES };
	const lists: ListObject[] = [];
	for (const name of names) {
		const list = numericList(atelier, name);
		if ('ok' in list) return list;
		lists.push(list);
	}
	const [first, second] = lists;
	const sign = SYMBOLS[hypothesis.alternative];
	const hypotheses = `H₀ : μ₁ = μ₂    H₁ : μ₁ ${sign} μ₂`;
	return paired
		? pairedTest(first, second, hypothesis.alternative, hypotheses)
		: twoSamples(first, second, hypothesis.alternative, hypotheses, equalVariances);
}

function twoSamples(
	first: ListObject,
	second: ListObject,
	alternative: Alternative,
	hypotheses: string,
	equalVariances: boolean
): WrittenTest | Refusal {
	const summaries = [sampleSummary(first.values), sampleSummary(second.values)] as const;
	for (const [index, summary] of summaries.entries()) {
		if (summary.count < 2) {
			return deviationRefusal([first, second][index].name, summary) as Refusal;
		}
	}
	const outcome = twoSampleStudentTest(summaries[0], summaries[1], alternative, equalVariances);
	if (!outcome.ok) return outcome;
	const result = outcome.value;
	const [a, b] = summaries;
	const counted = `${written(a.count)} et ${valuesText(b.count)}`;
	const small = Math.min(a.count, b.count) < MIN_TRIALS;
	const normality = small
		? ` ; le test suppose deux populations de loi normale, ou des échantillons assez grands (n ⩾ ${MIN_TRIALS} chacun)`
		: '';
	const variances = equalVariances ? ' ; il suppose aussi les deux variances égales' : '';
	const groups = `x̄₁ ${quantity(a.mean)}   s₁ ${quantity(a.deviation)}   x̄₂ ${quantity(b.mean)}   s₂ ${quantity(b.deviation)}`;
	const standardError = result.standardError ?? NaN;
	const spread = equalVariances
		? `écart type commun s ${quantity(standardError / Math.sqrt(1 / a.count + 1 / b.count))}   erreur-type s√(1/n₁ + 1/n₂) ${quantity(standardError)}`
		: `erreur-type √(s₁²/n₁ + s₂²/n₂) ${quantity(standardError)}`;
	return {
		title: equalVariances
			? 'Test de Student de comparaison de deux moyennes (variances égales)'
			: 'Test de Welch (comparaison de deux moyennes)',
		hypotheses,
		warning: null,
		conditions: `Conditions : ${counted}${normality}${variances}.`,
		quantities: `${groups}   ${spread}`,
		statistic: 't = (x̄₁ − x̄₂) / erreur-type',
		result,
		exactPValue: null,
		extra: []
	};
}

/** Student apparié : un échantillon, les différences d = L − M ligne par ligne, μ₀ = 0 */
function pairedTest(
	first: ListObject,
	second: ListObject,
	alternative: Alternative,
	hypotheses: string
): WrittenTest | Refusal {
	const common = commonRows([first, second]);
	if (common.rows.length === 0) return { ok: false, message: noCommonRowsMessage(first, second) };
	const differences = cleanDifferences(valuesOn(first, common.rows), valuesOn(second, common.rows));
	const name = `${first.name} − ${second.name}`;
	const summary = sampleSummary(differences);
	if (summary.count < 2) {
		return {
			ok: false,
			message: `${first.name} et ${second.name} n’ont qu’une paire : il en faut au moins deux pour calculer l’écart type s.`
		};
	}
	if (!(summary.deviation > 0)) {
		return {
			ok: false,
			message: `Les différences ${name} sont toutes égales (s = 0) : la statistique t n’existe pas.`
		};
	}
	const outcome = studentTest(summary, 0, alternative);
	if (!outcome.ok) return outcome;
	const result = outcome.value;
	const dropped = common.dropped > 0 ? ` (${droppedNote(common.dropped)})` : '';
	return {
		title: `Test de Student apparié (sur les différences d = ${name})`,
		hypotheses,
		warning: null,
		conditions: meanConditions(
			summary.count,
			`${valuesText(summary.count, 'paire')}${dropped}`,
			`le test suppose des différences de loi normale, ou assez de paires (n ⩾ ${MIN_TRIALS}).`
		),
		quantities: [
			`d = ${name} : ${differencesText(differences)}`,
			`d̄ ${quantity(summary.mean)}   s ${quantity(summary.deviation)}   erreur-type s/√n ${quantity(result.standardError ?? NaN)}`
		].join('\n'),
		statistic: 't = d̄ / erreur-type',
		result,
		exactPValue: null,
		extra: []
	};
}

/** `.test …` */
export function testCommand(atelier: CalcHolder, argument: string): TestCommandResult {
	const level = readLevel(argument.trim());
	if ('ok' in level) return level;
	const parts = level.rest
		.split(';')
		.map((part) => part.trim())
		.filter((part) => part !== '');
	if (parts.length === 0) return { ok: false, message: HYPOTHESIS_USAGE };
	const head = plainLower(parts[0]);
	// `adéquation ; L ; X`, et `adéquation L ; X` (le premier `;` oublié) se lisent pareil
	const chi = /^(adequation|independance)(?:\s+(\S.*))?$/.exec(head);
	if (chi !== null) {
		const kind = chi[1] as 'adequation' | 'independance';
		const first = chi[2] === undefined ? [] : [parts[0].trim().split(/\s+/).slice(1).join(' ')];
		return runChiSquared(atelier, kind, [...first, ...parts.slice(1)], level.alpha);
	}
	const hypothesis = readHypothesis(parts[0]);
	if ('ok' in hypothesis) return hypothesis;

	// Un calcul impossible qui aurait échappé aux refus (statistique infinie, σ
	// minuscule : revue) devient un refus, jamais une exception
	try {
		return runTest(atelier, hypothesis, parts.slice(1), level.alpha);
	} catch (thrown) {
		if (thrown instanceof RangeError) return { ok: false, message: TOO_LARGE };
		throw thrown;
	}
}

/** `.test adéquation ; …`, `.test indépendance ; L ; M` (L2e) */
function runChiSquared(
	atelier: CalcHolder,
	kind: 'adequation' | 'independance',
	data: readonly string[],
	alpha: number | null
): TestCommandResult {
	try {
		const read =
			kind === 'adequation'
				? goodnessOfFitCommand(atelier, data)
				: independenceCommand(atelier, data);
		if ('ok' in read) return read;
		const test: WrittenTest = {
			title: read.title,
			hypotheses: read.hypotheses,
			warning: read.warning,
			conditions: read.conditions,
			quantities: read.quantities,
			statistic: 'χ² = Σ (O − E)²/E',
			result: read.result,
			extra: [],
			exactPValue: null,
			chiTable: read.table,
			...(read.mosaic && { mosaic: read.mosaic })
		};
		return { ok: true, ...answerOf(test, alpha) };
	} catch (thrown) {
		if (thrown instanceof RangeError) return { ok: false, message: TOO_LARGE };
		throw thrown;
	}
}

function runTest(
	atelier: CalcHolder,
	hypothesis: Hypothesis,
	data: readonly string[],
	alpha: number | null
): TestCommandResult {
	let test: WrittenTest | Refusal;
	switch (hypothesis.parameter) {
		case 'p':
			test = oneProportion(hypothesis, data);
			break;
		case 'p1':
			test = twoProportions(hypothesis, data);
			break;
		case 'μ':
			test = oneMean(atelier, hypothesis, data);
			break;
		case 'μ1':
			test = twoMeans(atelier, hypothesis, data);
			break;
	}
	if ('ok' in test) return test;
	return { ok: true, ...answerOf(test, alpha) };
}
