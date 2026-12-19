/**
 * Atelier — les tests du khi-deux de `.test` : adéquation et indépendance
 *
 * Chantier lois-post-bac, PR L2e (phase 0 : `docs/archive/wip/lois-post-bac/lois-post-bac-phase0-lot2.md`
 * § 1 et § 4). Trois écritures :
 *
 * - `.test adéquation ; L ; X` : les valeurs de la liste L, rangées dans les
 *   valeurs de la loi retenue de X (tableau, uniforme, binomiale, géométrique,
 *   Poisson) ; les valeurs au-delà de la plus grande observée sont réunies dans
 *   la dernière classe (« 5 et plus ») ;
 * - `.test adéquation ; O ; 1/4 ; 1/2 ; 1/4` : les effectifs observés O, une
 *   probabilité par classe ;
 * - `.test indépendance ; L ; M` : le tableau croisé de deux listes de mots
 *   (celui de `.croiser`, lignes incomplètes écartées et dites).
 *
 * Ce module lit les données et écrit les lignes propres au khi-deux (titre,
 * hypothèses, conditions, grandeurs) et le tableau observé / attendu /
 * contributions (D6) ; `test-command.ts` écrit le tronc commun (statistique,
 * p-valeur, décision) et le dessin. Un effectif attendu sous 5 : le test se
 * fait, l'avertissement nomme les cases (Q-L2-4) ; l'élève regroupe lui-même.
 *
 * @module atelier/chi-squared-test
 */

import type { CalcHolder } from '#lib/conduite/holder.ts';
import { isList, isQualitative, type ListObject } from './types';
import { crossCounts, crossProblem } from './cross';
import { droppedNote } from './pairs';
import {
	goodnessOfFitTest,
	independenceTest,
	MIN_EXPECTED_COUNT,
	type ChiSquaredTestResult
} from '#lib/statistics/hypothesis-tests.ts';
import { binomialMassFloat, binomialTailsFloat } from '#lib/statistics/binomial-float.ts';
import { poissonMass, poissonTails } from '#lib/statistics/poisson.ts';
import { hypergeometricDistribution, hypergeometricTable } from '#lib/statistics/hypergeometric.ts';
import { Fraction } from '#lib/statistics/fraction.ts';
import { formatStatNumber } from '#lib/statistics/format.ts';
import { roundNumber } from '#lib/statistics/rounding.ts';
import { parseStatChartContent } from '#lib/ubumark/parser/stat-chart-parser.ts';
import type { LawData } from '#lib/ubumark/types/stat-chart.ts';
import type { ChiSquaredCell, ChiSquaredTableScene } from '#lib/ubumark/utils/stat-chart-scene.ts';
import { buildMosaicScene, type MosaicScene } from '#lib/ubumark/utils/mosaic-scene.ts';

// =============================================================================
// Types
// =============================================================================

type Refusal = { readonly ok: false; readonly message: string };

/** Un khi-deux lu et calculé, ses lignes propres écrites */
export interface ChiSquaredWritten {
	readonly title: string;
	readonly hypotheses: string;
	/** Les effectifs attendus sous 5, dits en tête (Q-L2-4) ; null s'il n'y en a pas */
	readonly warning: string | null;
	readonly conditions: string;
	readonly quantities: string;
	readonly result: ChiSquaredTestResult;
	readonly table: ChiSquaredTableScene;
	/** Indépendance (L2f) : la mosaïque du tableau croisé ; absente en adéquation */
	readonly mosaic?: MosaicScene | null;
}

/** Une loi discrète prête pour l'adéquation : ses classes et leurs probabilités */
interface DiscreteLaw {
	/** Les valeurs de la loi, croissantes */
	readonly values: readonly number[];
	readonly probabilities: readonly number[];
	/**
	 * Loi qui continue au-delà de sa dernière valeur listée (géométrique,
	 * Poisson, binomiale coupée à la plus grande observée) : P(X ⩾ v), la
	 * probabilité de la dernière classe réunie ; null pour une loi finie entière
	 */
	readonly tailFrom: ((value: number) => number) | null;
}

// =============================================================================
// Constantes
// =============================================================================

const GOODNESS_USAGE =
	'Écris l’adéquation ainsi : .test adéquation ; L ; X (L la liste des valeurs observées, X une variable qui a une loi), ou .test adéquation ; O ; 1/4 ; 1/2 ; 1/4 (O les effectifs observés, une probabilité par classe).';

const INDEPENDENCE_USAGE =
	'Écris l’indépendance ainsi : .test indépendance ; L ; M (deux listes de mots, une entrée par individu).';

/** Au-delà, une adéquation n'est plus celle d'un exercice (et le tableau ne se lit plus) */
const MAX_CLASSES = 100;

/** Les cases écrites au plus dans une ligne de la réponse (le tableau les a toutes) */
const MAX_SHOWN_CLASSES = 20;

/** Effectifs attendus sous 5 nommés au plus dans l'avertissement */
const MAX_SHOWN_SMALL = 5;

const PROBABILITY_TOLERANCE = 1e-9;

// =============================================================================
// Fonctions — écriture
// =============================================================================

function written(value: number): string {
	return formatStatNumber(value, 'fr');
}

/** Un effectif attendu ou une contribution : deux chiffres après la virgule */
function twoPlaces(value: number): string {
	return written(roundNumber(value, 2));
}

/** `≈ 2,13`, `= 2` */
function approx(value: number): string {
	const rounded = roundNumber(value, 2);
	return `${Math.abs(rounded - value) <= 1e-9 * Math.max(1, Math.abs(value)) ? '=' : '≈'} ${written(rounded)}`;
}

/** `a`, `a et b`, `a ; b et c` */
function enumeration(items: readonly string[]): string {
	if (items.length <= 1) return items.join('');
	return `${items.slice(0, -1).join(' ; ')} et ${items.at(-1)}`;
}

/** `5 ; 12 ; 9`, les `MAX_SHOWN_CLASSES` premiers, puis « … » */
function shortList(items: readonly string[]): string {
	return items.length > MAX_SHOWN_CLASSES
		? `${items.slice(0, MAX_SHOWN_CLASSES).join(' ; ')} ; …`
		: items.join(' ; ');
}

/** La case de la plus grande contribution (la première en cas d'égalité) */
function largestCell(contributions: readonly (readonly number[])[]): [number, number] {
	let best: [number, number] = [0, 0];
	contributions.forEach((row, i) =>
		row.forEach((value, j) => {
			if (value > contributions[best[0]][best[1]]) best = [i, j];
		})
	);
	return best;
}

/**
 * L'avertissement des effectifs attendus sous 5, et la fin de la ligne des
 * conditions (Q-L2-4)
 */
function expectedConditions(
	result: ChiSquaredTestResult,
	regroup: string
): { warning: string | null; condition: string } {
	const small = result.smallExpected.map(([i, j]) => result.expected[i][j]);
	if (small.length === 0) {
		return {
			warning: null,
			condition: `effectifs attendus tous ⩾ ${MIN_EXPECTED_COUNT} : remplies`
		};
	}
	const one = small.length === 1;
	const named = small.slice(0, MAX_SHOWN_SMALL).map(twoPlaces);
	if (small.length > MAX_SHOWN_SMALL) named.push('…');
	return {
		warning: `Attention : ${written(small.length)} effectif${one ? '' : 's'} attendu${one ? ' est inférieur' : 's sont inférieurs'} à ${MIN_EXPECTED_COUNT} (${enumeration(named)}) ; le khi-deux est alors peu fiable. ${regroup}`,
		condition: `${written(small.length)} effectif${one ? '' : 's'} attendu${one ? '' : 's'} < ${MIN_EXPECTED_COUNT} : non remplies`
	};
}

function cellOf(
	result: ChiSquaredTestResult,
	i: number,
	j: number,
	largest: boolean
): ChiSquaredCell {
	return {
		observed: written(result.observed[i][j]),
		expected: twoPlaces(result.expected[i][j]),
		contribution: twoPlaces(result.contributions[i][j]),
		largest,
		small: result.expected[i][j] < MIN_EXPECTED_COUNT
	};
}

function cellsOf(result: ChiSquaredTestResult): ChiSquaredCell[][] {
	const [bi, bj] = largestCell(result.contributions);
	return result.observed.map((row, i) =>
		row.map((_, j) => cellOf(result, i, j, i === bi && j === bj))
	);
}

const SMALL_NOTE = `* effectif attendu inférieur à ${MIN_EXPECTED_COUNT}.`;

// =============================================================================
// Fonctions — adéquation
// =============================================================================

/** `0,25`, `1/4`, `25 %` : une probabilité écrite ; null si elle ne se lit pas */
function readProbability(text: string): { value: number; written: string } | null {
	const clean = text.trim().replace(/−/g, '-');
	const percent = /^(.*?)\s*%$/.exec(clean);
	const body = (percent === null ? clean : percent[1]).replace(/\s+/g, '');
	if (!/^-?(\d+([.,]\d*)?|[.,]\d+|\d+\/\d+)$/.test(body)) return null;
	const fraction = /^(-?\d+)\/(\d+)$/.exec(body);
	const raw = fraction ? Number(fraction[1]) / Number(fraction[2]) : Number(body.replace(',', '.'));
	const value = percent === null ? raw : raw / 100;
	if (!Number.isFinite(value)) return null;
	return {
		value,
		written: percent === null ? body.replace('.', ',') : `${body.replace('.', ',')} %`
	};
}

/** Une liste de l'atelier, ou le refus qui dit pourquoi elle ne va pas */
function listNamed(atelier: CalcHolder, name: string): ListObject | Refusal {
	const object = atelier.get(name);
	if (object === undefined || !isList(object)) {
		return { ok: false, message: `« ${name} » n’est pas une liste de l’atelier.` };
	}
	if (object.status !== 'ok') {
		return {
			ok: false,
			message: object.message ?? `« ${object.name} » ne peut pas être lue pour le moment.`
		};
	}
	return object;
}

/** Une liste de nombres non vide, ou le refus */
function numericValues(atelier: CalcHolder, name: string): ListObject | Refusal {
	const list = listNamed(atelier, name);
	if ('ok' in list) return list;
	if (isQualitative(list)) {
		return {
			ok: false,
			message: `${list.name} est une liste de mots : l’adéquation range des nombres. Deux listes de mots se testent par .test indépendance ; ${list.name} ; M.`
		};
	}
	if (list.values.length === 0) {
		return { ok: false, message: `« ${list.name} » n’a pas encore de valeurs.` };
	}
	return list;
}

/** `0,3`, `3/10`, `30 %` écrits dans une loi : la valeur (le bloc les a vérifiés) */
function lawNumber(text: string): number {
	return Fraction.parse(text.replace(/−/g, '-'))?.toNumber() ?? NaN;
}

/**
 * La loi discrète d'une tête retenue, jusqu'à la plus grande valeur observée
 * `top` pour une loi qui continue ; ou le refus qui dit pourquoi
 */
function discreteLawOf(variable: string, law: LawData, top: number): DiscreteLaw | string {
	const range = (from: number, to: number) =>
		Array.from({ length: Math.max(0, to - from + 1) }, (_, i) => from + i);
	const binomial = law.binomial ?? law.binomialFloat ?? null;
	if (binomial != null) {
		const p = lawNumber(binomial.p);
		const last = Math.min(binomial.n, Math.max(top, 0));
		const values = range(0, last);
		return {
			values,
			probabilities: values.map((k) => binomialMassFloat(binomial.n, p, k)),
			tailFrom: last < binomial.n ? (k) => binomialTailsFloat(binomial.n, p, k - 1).upper : null
		};
	}
	if (law.geometric !== null) {
		const p = lawNumber(law.geometric.p);
		const values = range(1, Math.max(top, 1));
		return {
			values,
			probabilities: values.map((k) => p * Math.pow(1 - p, k - 1)),
			tailFrom: (k) => Math.pow(1 - p, k - 1)
		};
	}
	if (law.poisson != null) {
		const lambda = lawNumber(law.poisson.lambda);
		const values = range(0, Math.max(top, 0));
		return {
			values,
			probabilities: values.map((k) => poissonMass(lambda, k)),
			tailFrom: (k) => poissonTails(lambda, k - 1).upper
		};
	}
	if (law.hypergeometric != null) {
		// L4b-H : une loi finie, ses probabilités exactes (N au plus 1 000)
		const { population, successes, draws } = law.hypergeometric;
		const table = hypergeometricTable(hypergeometricDistribution(population, successes, draws));
		if (table.values.length > MAX_CLASSES) {
			return `${variable} prend plus de ${MAX_CLASSES} valeurs : ce n’est plus un khi-deux qu’on lit. Regroupe les valeurs en classes.`;
		}
		return {
			values: table.values.map((value) => value.toNumber()),
			probabilities: table.probabilities.map((p) => p.toNumber()),
			tailFrom: null
		};
	}
	if (law.uniform !== null) {
		// Borné avant de lister les valeurs (revue : U(1 ; 10⁹))
		if (law.uniform.b - law.uniform.a + 1 > MAX_CLASSES) {
			return `${variable} prend plus de ${MAX_CLASSES} valeurs : ce n’est plus un khi-deux qu’on lit. Regroupe les valeurs en classes.`;
		}
		const values = range(law.uniform.a, law.uniform.b);
		return { values, probabilities: values.map(() => 1 / values.length), tailFrom: null };
	}
	if (law.density !== null) {
		return `${variable} suit une loi à densité : l’adéquation se teste ici à une loi discrète (tableau, uniforme, binomiale, hypergéométrique, géométrique, Poisson).`;
	}
	if (law.values.length === 0 || law.probabilities.some((p) => p === null)) {
		return `La loi de ${variable} n’est pas entièrement connue : l’adéquation demande toutes ses probabilités.`;
	}
	const pairs = law.values
		.map((value, i) => ({ value: lawNumber(value), p: lawNumber(law.probabilities[i] ?? '') }))
		.sort((a, b) => a.value - b.value);
	if (pairs.some((pair) => !Number.isFinite(pair.value) || !Number.isFinite(pair.p))) {
		return `La loi de ${variable} ne se lit pas comme une loi de nombres : l’adéquation demande des valeurs numériques.`;
	}
	return {
		values: pairs.map((pair) => pair.value),
		probabilities: pairs.map((pair) => pair.p),
		tailFrom: null
	};
}

/** La valeur de la loi égale à `value` (à l'arrondi des flottants près), sinon -1 */
function indexOfValue(values: readonly number[], value: number): number {
	return values.findIndex((v) => Math.abs(v - value) <= 1e-9 * Math.max(1, Math.abs(v)));
}

/** `.test adéquation ; L ; X` */
function goodnessToLaw(
	atelier: CalcHolder,
	listName: string,
	variable: string,
	head: string
): ChiSquaredWritten | Refusal {
	const list = numericValues(atelier, listName);
	if ('ok' in list) return list;
	const law = parseStatChartContent('loi', head).spec?.law ?? null;
	if (law === null || law.sum !== undefined) {
		return {
			ok: false,
			message: `La loi de ${variable} ne se prête pas à l’adéquation : écris une loi en tableau, uniforme, binomiale, géométrique ou de Poisson.`
		};
	}
	const observedValues = list.values;
	const top = Math.max(...observedValues);
	if (observedValues.length > 0 && Number.isInteger(top) && top > 10 * MAX_CLASSES) {
		return { ok: false, message: tooManyClasses(list.name) };
	}
	const discrete = discreteLawOf(variable, law, Number.isInteger(top) ? top : 0);
	if (typeof discrete === 'string') return { ok: false, message: discrete };

	// Les classes : les valeurs de la loi ; la dernière réunit celles d'au-delà
	const { values, tailFrom } = discrete;
	const probabilities = [...discrete.probabilities];
	if (tailFrom !== null) probabilities[probabilities.length - 1] = tailFrom(values.at(-1)!);
	const counts = values.map(() => 0);
	for (const value of observedValues) {
		const pooled = tailFrom !== null && Number.isInteger(value) && value >= values.at(-1)!;
		const index = pooled ? values.length - 1 : indexOfValue(values, value);
		if (index === -1) {
			return {
				ok: false,
				message: `${list.name} contient ${written(value)}, que ${variable} ne prend pas : l’adéquation range chaque valeur observée dans une valeur de la loi.`
			};
		}
		counts[index]++;
	}
	// Une valeur de probabilité nulle (ou trop petite pour les flottants) : sa classe n'existe pas
	const kept: number[] = [];
	// Une classe de probabilité nulle, sans observation, est retirée et dite (revue)
	const removed: string[] = [];
	for (let i = 0; i < values.length; i++) {
		if (probabilities[i] > 0) kept.push(i);
		else if (counts[i] === 0) removed.push(written(values[i]));
		else if (counts[i] > 0) {
			return {
				ok: false,
				message: `${list.name} contient ${written(values[i])}, alors que P(${variable} = ${written(values[i])}) ≈ 0 : le khi-deux ne peut pas tester une classe impossible.`
			};
		}
	}
	if (kept.length < 2) {
		return {
			ok: false,
			message: `Une seule classe : le khi-deux d’adéquation compare au moins deux classes.`
		};
	}
	if (kept.length > MAX_CLASSES) return { ok: false, message: tooManyClasses(list.name) };
	const labels = kept.map((i) =>
		tailFrom !== null && i === values.length - 1
			? `${written(values[i])} et plus`
			: written(values[i])
	);
	// Les probabilités gardées font 1 aux flottants près : ramenées à 1 exactement
	const sum = kept.reduce((a, i) => a + probabilities[i], 0);
	const outcome = goodnessOfFitTest(
		kept.map((i) => counts[i]),
		kept.map((i) => probabilities[i] / sum)
	);
	if (!outcome.ok) return outcome;
	const named = /^[A-Z] ~ (.+)$/.exec(head.split('\n')[0])?.[1];
	const lawName = named === undefined ? `de ${variable}` : `de ${variable}, ${named}`;
	return goodnessWritten(outcome.value, {
		hypotheses: `H₀ : les valeurs de ${list.name} suivent la loi ${lawName}    H₁ : elles ne la suivent pas`,
		counted: `${written(observedValues.length)} valeur${observedValues.length === 1 ? '' : 's'}`,
		labels,
		labelsWritten: true,
		removed
	});
}

function tooManyClasses(name: string): string {
	return `Plus de ${MAX_CLASSES} classes : ce n’est plus un khi-deux qu’on lit. Regroupe les valeurs de ${name} en classes.`;
}

/** `.test adéquation ; O ; 1/4 ; 1/2 ; 1/4` */
function goodnessToProbabilities(
	atelier: CalcHolder,
	listName: string,
	probabilityTexts: readonly string[]
): ChiSquaredWritten | Refusal {
	const list = numericValues(atelier, listName);
	if ('ok' in list) return list;
	const counts = list.values;
	const bad = counts.find((count) => !Number.isInteger(count) || count < 0);
	if (bad !== undefined) {
		return {
			ok: false,
			message: `${list.name} doit donner des effectifs : des entiers positifs ou nuls (${written(bad)} n’en est pas un). Pour ranger des valeurs observées dans une loi : .test adéquation ; ${list.name} ; X.`
		};
	}
	if (counts.length < 2) {
		return {
			ok: false,
			message: `${list.name} n’a qu’une classe : le khi-deux d’adéquation compare au moins deux classes.`
		};
	}
	if (counts.length > MAX_CLASSES) return { ok: false, message: tooManyClasses(list.name) };
	const probabilities: { value: number; written: string }[] = [];
	for (const text of probabilityTexts) {
		const probability = readProbability(text);
		if (probability === null) return { ok: false, message: GOODNESS_USAGE };
		if (!(probability.value > 0 && probability.value <= 1)) {
			return {
				ok: false,
				message: `${probability.written} : chaque probabilité est strictement positive et au plus 1 (une classe de probabilité nulle ne se teste pas).`
			};
		}
		probabilities.push(probability);
	}
	if (probabilities.length !== counts.length) {
		return {
			ok: false,
			message: `${list.name} a ${written(counts.length)} classes et tu donnes ${written(probabilities.length)} probabilité${probabilities.length === 1 ? '' : 's'} : il en faut une par classe.`
		};
	}
	const sum = probabilities.reduce((a, p) => a + p.value, 0);
	if (Math.abs(sum - 1) > PROBABILITY_TOLERANCE) {
		return {
			ok: false,
			message: `La somme des probabilités fait ${written(roundNumber(sum, 6))} : elle doit faire 1.`
		};
	}
	const outcome = goodnessOfFitTest(
		counts,
		probabilities.map((p) => p.value / sum)
	);
	if (!outcome.ok) return outcome;
	const total = counts.reduce((a, b) => a + b, 0);
	return goodnessWritten(outcome.value, {
		hypotheses: `H₀ : les classes de ${list.name} ont pour probabilités ${probabilities.map((p) => p.written).join(' ; ')}    H₁ : elles ne les ont pas`,
		counted: `${written(total)} observation${total === 1 ? '' : 's'}`,
		labels: counts.map((_, i) => `classe ${i + 1}`),
		labelsWritten: false
	});
}

/** Les lignes et le tableau d'une adéquation */
function goodnessWritten(
	result: ChiSquaredTestResult,
	input: {
		hypotheses: string;
		counted: string;
		labels: readonly string[];
		/** Les classes écrites dans la réponse (valeurs d'une loi) ; non : « classe 1 », … */
		labelsWritten: boolean;
		/** Valeurs de probabilité nulle, non observées : retirées des classes */
		removed?: readonly string[];
	}
): ChiSquaredWritten {
	const { warning, condition } = expectedConditions(result, 'Regroupe des classes.');
	const [, j] = largestCell(result.contributions);
	const k = input.labels.length;
	return {
		title: 'Test du khi-deux d’adéquation',
		hypotheses: input.hypotheses,
		warning,
		conditions: `Conditions : ${input.counted}, ${written(k)} classes ; ${condition}.`,
		quantities: [
			...(input.labelsWritten ? [`Classes : ${shortList(input.labels)}`] : []),
			...(input.removed !== undefined && input.removed.length > 0
				? [
						`Valeur${input.removed.length === 1 ? '' : 's'} de probabilité nulle, sans observation, retirée${input.removed.length === 1 ? '' : 's'} des classes : ${shortList(input.removed)}.`
					]
				: []),
			`Effectifs observés : ${shortList(result.observed[0].map(written))}   attendus sous H₀ : ${shortList(result.expected[0].map(twoPlaces))}`,
			`Plus grande contribution : ${input.labelsWritten ? `classe ${input.labels[j]}` : input.labels[j]}, (O − E)²/E ${approx(result.contributions[0][j])}`
		].join('\n'),
		result,
		table: {
			layout: 'classes',
			corner: null,
			columnHeaders: [...input.labels],
			rowHeaders: [],
			cells: cellsOf(result),
			legend: null,
			note: result.smallExpected.length > 0 ? SMALL_NOTE : null
		}
	};
}

/** `.test adéquation ; …` */
export function goodnessOfFitCommand(
	atelier: CalcHolder,
	data: readonly string[]
): ChiSquaredWritten | Refusal {
	if (data.length < 2 || data.some((part) => part === '')) {
		return { ok: false, message: GOODNESS_USAGE };
	}
	const [listName, ...rest] = data;
	if (/\s/.test(listName)) return { ok: false, message: GOODNESS_USAGE };
	if (rest.length === 1 && /^[A-Z]$/.test(rest[0])) {
		const head = atelier.lawOf(rest[0]);
		if (head === undefined) {
			return {
				ok: false,
				message: `${rest[0]} n’a pas de loi : écris d’abord sa loi (par exemple .binomiale ${rest[0]} 4 0,5), ou donne les probabilités des classes (.test adéquation ; ${listName} ; 1/4 ; 1/2 ; 1/4).`
			};
		}
		return goodnessToLaw(atelier, listName, rest[0], head);
	}
	return goodnessToProbabilities(atelier, listName, rest);
}

// =============================================================================
// Fonctions — indépendance
// =============================================================================

/** `.test indépendance ; L ; M` */
export function independenceCommand(
	atelier: CalcHolder,
	data: readonly string[]
): ChiSquaredWritten | Refusal {
	if (data.length !== 2 || data.some((part) => /\s/.test(part) || part === '')) {
		return { ok: false, message: INDEPENDENCE_USAGE };
	}
	if (data[0] === data[1]) {
		return { ok: false, message: 'Teste deux listes différentes : .test indépendance ; L ; M.' };
	}
	const lists: ListObject[] = [];
	for (const name of data) {
		const list = listNamed(atelier, name);
		if ('ok' in list) return list;
		lists.push(list);
	}
	// Les deux listes de nombres : la piste des moyennes ; une seule : la nommer (revue)
	const numeric = lists.filter((list) => !isQualitative(list));
	if (numeric.length === 2) {
		return {
			ok: false,
			message: `${data[0]} et ${data[1]} sont des listes de nombres : le khi-deux d’indépendance croise deux listes de mots. Pour comparer deux moyennes : .test μ1 ≠ μ2 ; ${data[0]} ; ${data[1]}.`
		};
	}
	if (numeric.length === 1) {
		return {
			ok: false,
			message: `${numeric[0].name} est une liste de nombres : le khi-deux d’indépendance croise deux listes de mots, une modalité par individu.`
		};
	}
	const [rows, columns] = lists;
	const problem = crossProblem(rows, columns);
	if (problem !== undefined) return { ok: false, message: problem };
	const cross = crossCounts(rows, columns);
	for (const [list, labels] of [
		[rows, cross.rowLabels],
		[columns, cross.columnLabels]
	] as const) {
		if (labels.length < 2) {
			return {
				ok: false,
				message: `${list.name} n’a qu’une modalité (${labels[0]}) : le khi-deux d’indépendance demande au moins deux modalités dans chaque liste.`
			};
		}
	}
	const outcome = independenceTest(cross.cells);
	if (!outcome.ok) return outcome;
	const result = outcome.value;
	const { warning, condition } = expectedConditions(result, 'Regroupe des modalités.');
	const [bi, bj] = largestCell(result.contributions);
	const dropped = cross.dropped > 0 ? ` (${droppedNote(cross.dropped)})` : '';
	return {
		title: 'Test du khi-deux d’indépendance',
		hypotheses: `H₀ : ${rows.name} et ${columns.name} sont indépendantes    H₁ : ${rows.name} et ${columns.name} ne sont pas indépendantes`,
		warning,
		conditions: `Conditions : ${written(cross.count)} individu${cross.count === 1 ? '' : 's'}${dropped} ; ${condition}.`,
		quantities: `Plus grande contribution : case (${cross.rowLabels[bi]} ; ${cross.columnLabels[bj]}), (O − E)²/E ${approx(result.contributions[bi][bj])}`,
		result,
		table: {
			layout: 'croise',
			corner: `${rows.name} \\ ${columns.name}`,
			columnHeaders: [...cross.columnLabels],
			rowHeaders: [...cross.rowLabels],
			cells: cellsOf(result),
			legend:
				'Dans chaque case : l’effectif observé, l’effectif attendu sous H₀ (entre parenthèses) et la contribution (O − E)²/E.',
			note: result.smallExpected.length > 0 ? SMALL_NOTE : null
		},
		mosaic: buildMosaicScene({
			rowsName: rows.name,
			columnsName: columns.name,
			rowLabels: cross.rowLabels,
			columnLabels: cross.columnLabels,
			cells: cross.cells
		})
	};
}
