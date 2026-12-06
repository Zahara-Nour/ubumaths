/**
 * L'application Probabilités, lois binomiale et géométrique (K12a du chantier
 * calculatrice, décision 19 ; phase 0 K12 validée le 2026-12-06).
 *
 * Les cases (n, p, la question, le seuil) fabriquent la ligne `.binomial …` ou
 * `.geometric …` qu'un élève taperait dans Calculs ; le registre répond (ADR
 * 0049 : une seule réponse par question). Comme les autres questions posées
 * par une application (B2, Q-B2-1 (a)), la ligne va au registre en direct ;
 * les valeurs tapées dans les cases passent par la conduite (`readValue`).
 *
 * Habillage (Q-K12-1 (a)) : les valeurs que le dessin arrondit à 3 décimales
 * sont réécrites à 7 chiffres significatifs d'après les grandeurs sans arrondi
 * du registre (`dressLawLines`).
 *
 * @module calculator/probabilites
 */

import { calcTextOf } from '#lib/atelier/natural-input.ts';
import type { AngleUnit } from '#lib/mathAST/cli/core/angle-unit.ts';
import type { AnswerQuantity } from '#lib/mathAST/cli/web/types.ts';
import type { StatChartScene } from '#lib/ubumark/utils/stat-chart-scene.ts';
import { contextOf, readValue, type CalculsEngine } from './calculs';
import type { NameMemory } from './names';
import { dressLawLines, shownQuantity } from './quantities';
import type { CopyChoice } from './question';

// Types

export type LawKind = 'binomiale' | 'geometrique';

/** Les cases telles que tapées (LaTeX du champ) ; vides : rien de demandé. */
export interface ProbabilitesSettings {
	readonly law: LawKind;
	/** Binomiale seulement */
	readonly n: string;
	readonly p: string;
	/** `P(X ⩽ 4)` ; vide : aucune question */
	readonly question: string;
	/** 0,95 → le plus petit k tel que P(X ⩽ k) ⩾ 0,95 ; vide : aucun seuil */
	readonly threshold: string;
}

export type ProbabilitesField = 'n' | 'p' | 'question' | 'threshold';

/** Une ligne de réponse et ce qu'elle copie dans le champ réponse (dans une question). */
export interface LawLine {
	readonly text: string;
	readonly choices: readonly CopyChoice[];
}

export type LawOutcome =
	| { readonly kind: 'empty' }
	| { readonly kind: 'refusal'; readonly field?: ProbabilitesField; readonly message: string }
	| {
			readonly kind: 'law';
			/** « X suit B(10 ; 0,3) » */
			readonly sentence: string;
			/** E, V, σ */
			readonly moments: readonly string[];
			readonly answer: LawLine | null;
			readonly threshold: LawLine | null;
			/** Le tableau et les bâtons du registre, sans ses lignes arrondies (écrites à part) */
			readonly chart: StatChartScene;
	  };

export interface LawSettings {
	readonly engine: CalculsEngine;
	readonly memory: NameMemory;
	readonly angleUnit: AngleUnit;
}

// Constantes

export const DEFAULT_PROBABILITES: ProbabilitesSettings = {
	law: 'binomiale',
	n: '',
	p: '',
	question: '',
	threshold: ''
};

export const LAW_KINDS: readonly LawKind[] = ['binomiale', 'geometrique'];

export const LAW_LABELS: Readonly<Record<LawKind, string>> = {
	binomiale: 'Binomiale',
	geometrique: 'Géométrique'
};

/** Une case tapée : bornée comme les autres cases de la calculatrice. */
export const MAX_PROBABILITES_FIELD_LENGTH = 200;

/** La variable de l'application : toujours X (la question s'écrit avec elle). */
const VARIABLE = 'X';

const NOT_A_NUMBER = 'Écris un nombre.';
const NOT_A_PROBABILITY = 'Écris une probabilité, comme P(X ⩽ 4).';
const ONE_PROBABILITY = 'Écris une seule probabilité, comme P(X ⩽ 4).';

/** Les comparaisons du champ, écrites comme les lit le bloc ```loi */
const COMPARISONS: readonly (readonly [RegExp, string])[] = [
	[/\\leqslant|\\leq|\\le(?![a-z])|<=/g, '⩽'],
	[/\\geqslant|\\geq|\\ge(?![a-z])|>=/g, '⩾'],
	[/\\lt(?![a-z])/g, '<'],
	[/\\gt(?![a-z])/g, '>']
];

// Fonctions

/** La valeur d'une case, écrite pour la ligne du registre (`0,3`, `1/3`), ou le refus. */
function valueText(
	latex: string,
	settings: LawSettings
): { readonly text: string } | { readonly refused: string } {
	const converted = calcTextOf(latex, settings.engine.allWords);
	if (!converted.ok) return { refused: converted.message };
	const read = readValue(converted.text, settings.engine, settings.memory, settings.angleUnit);
	if (read.kind === 'refused') return { refused: read.message };
	// Ni « ; » ni espace : la ligne de la loi les lirait comme une option de plus
	if (read.kind !== 'value' || /[;\s]/.test(read.text)) return { refused: NOT_A_NUMBER };
	return { text: read.text };
}

/** La question, écrite pour le bloc ```loi (`P(X ⩽ 4)`), ou le refus. */
function questionText(
	latex: string,
	settings: LawSettings
): { readonly text: string } | { readonly refused: string } {
	const converted = calcTextOf(latex, settings.engine.allWords);
	if (!converted.ok) return { refused: converted.message };
	let text = converted.text;
	for (const [pattern, written] of COMPARISONS) text = text.replace(pattern, written);
	// Un « ; » ou un saut de ligne glisserait une option ou une ligne de plus
	if (/[;\n]/.test(text)) return { refused: ONE_PROBABILITY };
	if (!/^P\(.*\)$/.test(text.trim())) return { refused: NOT_A_PROBABILITY };
	return { text: text.trim() };
}

/** La ligne du registre : la loi, puis ses options (seuil, question), séparées par « ; ». */
function lawLine(
	settings: ProbabilitesSettings,
	values: { readonly n?: string; readonly p: string },
	options: readonly string[]
): string {
	const head =
		settings.law === 'binomiale'
			? `.binomial ${VARIABLE} ${values.n} ${values.p}`
			: `.geometric ${VARIABLE} ${values.p}`;
	return [head, ...options].join(' ; ');
}

/** Ce que copie une grandeur : sa valeur montrée, à 7 chiffres. */
function choicesOf(quantity: AnswerQuantity | undefined, label: string): CopyChoice[] {
	if (quantity === undefined) return [];
	const shown = shownQuantity(quantity);
	if (quantity.id === 'threshold') return [{ kind: 'exact', label, latex: shown.latex }];
	return shown.relation === '='
		? [{ kind: 'exact', label: 'Valeur exacte', latex: shown.latex }]
		: [{ kind: 'approx', label: 'Valeur approchée', latex: shown.latex }];
}

/**
 * La ligne du registre a échoué (`message`) : la case en cause, d'après les
 * lignes plus courtes — la loi seule, puis avec la question.
 */
function failedField(
	settings: ProbabilitesSettings,
	values: { readonly n?: string; readonly p: string },
	question: string | undefined,
	message: string,
	lawSettings: LawSettings
): ProbabilitesField {
	const context = contextOf(lawSettings.memory, lawSettings.angleUnit);
	const runs = (extra: readonly string[]) =>
		lawSettings.engine.registry.executeTyped(lawLine(settings, values, extra), context).success;
	if (!runs([])) return settings.law === 'binomiale' && /: n /.test(message) ? 'n' : 'p';
	if (question !== undefined && !runs([question])) return 'question';
	return 'threshold';
}

/**
 * La loi des cases (K12a) : le tableau, E, V, σ, la question et le seuil, ou la
 * case qui ne va pas avec la phrase du registre mot pour mot.
 */
export function runLaw(settings: ProbabilitesSettings, lawSettings: LawSettings): LawOutcome {
	const binomial = settings.law === 'binomiale';
	if ((binomial && settings.n.trim() === '') || settings.p.trim() === '') return { kind: 'empty' };

	const n = binomial ? valueText(settings.n, lawSettings) : null;
	if (n !== null && 'refused' in n) return { kind: 'refusal', field: 'n', message: n.refused };
	const p = valueText(settings.p, lawSettings);
	if ('refused' in p) return { kind: 'refusal', field: 'p', message: p.refused };
	const values = { ...(n !== null && { n: n.text }), p: p.text };

	const options: { question?: string; threshold?: string } = {};
	if (settings.question.trim() !== '') {
		const question = questionText(settings.question, lawSettings);
		if ('refused' in question) {
			return { kind: 'refusal', field: 'question', message: question.refused };
		}
		options.question = question.text;
	}
	if (settings.threshold.trim() !== '') {
		const threshold = valueText(settings.threshold, lawSettings);
		if ('refused' in threshold) {
			return { kind: 'refusal', field: 'threshold', message: threshold.refused };
		}
		options.threshold = `seuil P(${VARIABLE} ⩽ k) ⩾ ${threshold.text}`;
	}

	const line = lawLine(
		settings,
		values,
		[options.threshold, options.question].filter((option) => option !== undefined)
	);
	const context = contextOf(lawSettings.memory, lawSettings.angleUnit);
	const result = lawSettings.engine.registry.executeTyped(line, context);
	if (!result.success || result.chart === undefined) {
		const message = result.error?.message || result.output || 'Cette loi ne se calcule pas.';
		const field = failedField(settings, values, options.question, message, lawSettings);
		return { kind: 'refusal', field, message };
	}

	const quantities = result.quantities ?? [];
	const lines = dressLawLines(result.output, quantities).split('\n');
	const thresholdText = options.threshold === undefined ? undefined : lines.find(isThresholdLine);
	const answerText =
		options.question === undefined ? undefined : lines.find((entry) => entry.startsWith('P('));
	const find = (id: string) => quantities.find((quantity) => quantity.id === id);
	return {
		kind: 'law',
		sentence: lines[0],
		moments: lines.filter((entry) => /^[EVσ]\(/.test(entry)),
		answer:
			answerText === undefined
				? null
				: { text: answerText, choices: choicesOf(find('probability1'), '') },
		threshold:
			thresholdText === undefined
				? null
				: { text: thresholdText, choices: choicesOf(find('threshold'), 'k') },
		chart: { ...result.chart, indicators: [] }
	};
}

/** La ligne d'un seuil : trouvé, introuvable, ou au-delà de la recherche */
function isThresholdLine(line: string): boolean {
	return /^(plus petit|plus grand|aucun k|tous les k)/.test(line);
}
