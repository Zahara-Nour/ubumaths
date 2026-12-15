/**
 * L'application Probabilités, lois binomiale et géométrique (K12a du chantier
 * calculatrice, décision 19 ; phase 0 K12 validée le 2026-12-06), et loi donnée
 * par un tableau (K12b : la grille Valeur | Probabilité, ligne `.distribution …`).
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
import { SecurityError } from '#lib/mathAST/parser/security.ts';
import { STAT_CHART_LIMITS } from '#lib/ubumark/types/stat-chart.ts';
import type { StatChartScene } from '#lib/ubumark/utils/stat-chart-scene.ts';
import { contextOf, readValue, type CalculsEngine } from './calculs';
import { createNameMemory, type NameMemory } from './names';
import { dressLawLines, shownQuantity } from './quantities';
import type { CopyChoice } from './question';
import { cellText, unreadableCell, type StatColumn, type StatRow } from './statistiques';

// Types

export type LawKind = 'binomiale' | 'geometrique' | 'tableau';

/** Les cases telles que tapées (LaTeX du champ) ; vides : rien de demandé. */
export interface ProbabilitesSettings {
	readonly law: LawKind;
	/**
	 * La grille de la loi d'un tableau (K12b) : `value` la valeur, `count` SA
	 * PROBABILITÉ (la forme des lignes de Statistiques, pour partager la grille) ;
	 * absente : une ligne vide
	 */
	readonly rows?: readonly StatRow[];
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

/**
 * La loi de la grille (K12b) : E, V, σ copiables, et la réponse à la question
 * (K12c), ou la case qui ne va pas.
 */
export type TableLawOutcome =
	| {
			readonly kind: 'refusal';
			readonly message: string;
			/** La case de la grille à marquer ; absente : le refus porte sur la loi (somme ≠ 1) */
			readonly row?: number;
			readonly column?: StatColumn;
			/** La case Question à marquer (K12c) */
			readonly field?: 'question';
	  }
	| {
			readonly kind: 'law';
			/** « X prend les valeurs 1 ; 2 ; 3 avec les probabilités 0,2 ; 0,5 ; 0,3 » */
			readonly sentence: string;
			/** E, V, σ, chacune copiable dans une question */
			readonly moments: readonly LawLine[];
			/** `P(X ⩾ 2) = 1/2 = 0,5`, copiable ; null : aucune question */
			readonly answer: LawLine | null;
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

export const LAW_KINDS: readonly LawKind[] = ['binomiale', 'geometrique', 'tableau'];

export const LAW_LABELS: Readonly<Record<LawKind, string>> = {
	binomiale: 'Binomiale',
	geometrique: 'Géométrique',
	tableau: 'Tableau'
};

/** Les lignes de la grille : autant que de valeurs dans un bloc ```loi (12). */
export const MAX_TABLE_ROWS = STAT_CHART_LIMITS.lawValues;

/** Une case tapée : bornée comme les autres cases de la calculatrice. */
export const MAX_PROBABILITES_FIELD_LENGTH = 200;

/** La variable de l'application : toujours X (la question s'écrit avec elle). */
const VARIABLE = 'X';

const NOT_A_NUMBER = 'Écris un nombre.';
const NOT_A_PROBABILITY = 'Écris une probabilité, comme P(X ⩽ 4).';
const ONE_PROBABILITY = 'Écris une seule probabilité, comme P(X ⩽ 4).';
const NO_VALUE = 'Entre au moins une valeur et sa probabilité.';

/**
 * La plus grande fraction copiée telle quelle (K12c) : dénominateur de 6 chiffres
 * au plus ; au-delà (B(10 ; 0,3), P(X = 10)), la valeur décimale seule.
 */
const MAX_COPIED_DENOMINATOR = 999_999n;

/** Une fraction du registre (`-2/9`) : groupes numérateur, dénominateur */
const QUANTITY_FRACTION = /^(-?)(\d+)\/(\d+)$/;

/** Le préfixe d'un refus du bloc sur la question (`probabilités : …`) */
const QUERY_PREFIX = /^probabilités : /;

/** Une case de probabilité en pourcentage : `25\%`, `25 %` (groupe 1 : le nombre) */
const PERCENT_CELL = /^(.*?)\s*\\?%\s*$/;

/** La grandeur rangée de chaque ligne E, V, σ de la loi d'un tableau */
const MOMENT_IDS: Readonly<Record<string, string>> = {
	E: 'expectation',
	V: 'variance',
	σ: 'deviation'
};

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

/** La fraction d'une grandeur en LaTeX (`\frac{2}{9}`), si elle est courte ; sinon null. */
function shortFraction(quantity: AnswerQuantity): string | null {
	const match = QUANTITY_FRACTION.exec(quantity.fraction ?? '');
	if (match === null || BigInt(match[3]) > MAX_COPIED_DENOMINATOR) return null;
	return `${match[1]}\\frac{${match[2]}}{${match[3]}}`;
}

/**
 * Ce que copie une grandeur : sa valeur montrée, à 7 chiffres ; une valeur qui
 * ne tombe pas juste copie aussi sa fraction, quand elle est courte (K12c :
 * E = 5/3 → `\frac{5}{3}` et 1,666667).
 */
function choicesOf(quantity: AnswerQuantity | undefined, label: string): CopyChoice[] {
	if (quantity === undefined) return [];
	const shown = shownQuantity(quantity);
	if (quantity.id === 'threshold') return [{ kind: 'exact', label, latex: shown.latex }];
	if (shown.relation === '=')
		return [{ kind: 'exact', label: 'Valeur exacte', latex: shown.latex }];
	const approx: CopyChoice = { kind: 'approx', label: 'Valeur approchée', latex: shown.latex };
	const fraction = shortFraction(quantity);
	return fraction === null
		? [approx]
		: [{ kind: 'exact', label: 'Valeur exacte', latex: fraction }, approx];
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
	// La loi d'un tableau a sa grille et son calcul (`runTableLaw`)
	if (settings.law === 'tableau') return { kind: 'empty' };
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
		// Le préfixe du bloc se lit mal sous la case Question (revue de K12a)
		return {
			kind: 'refusal',
			field,
			message: field === 'question' ? message.replace(QUERY_PREFIX, '') : message
		};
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

function isBlank(cell: string): boolean {
	return cell.trim() === '';
}

/**
 * La ligne `.distribution X v1 ; v2 : p1 ; p2` de la grille (K12b). Une ligne
 * vide est sautée ; une valeur sans probabilité (ou l'inverse) marque la case vide.
 */
function tableLine(
	rows: readonly StatRow[],
	settings: LawSettings
): { readonly line: string } | Extract<TableLawOutcome, { kind: 'refusal' }> {
	const filled = rows
		.map((row, index) => ({ row, index }))
		.filter(({ row }) => !isBlank(row.value) || !isBlank(row.count));
	if (filled.length === 0) return { kind: 'refusal', message: NO_VALUE };
	const values: string[] = [];
	const probabilities: string[] = [];
	for (const { row, index } of filled) {
		for (const column of ['value', 'count'] as const) {
			// Une probabilité en pourcentage (`25 %`), comme la commande la lit (revue)
			const percent = column === 'count' ? PERCENT_CELL.exec(row[column]) : null;
			const text = cellText(percent?.[1] ?? row[column], settings.engine.allWords);
			if (text === null) return { kind: 'refusal', row: index, column, message: NOT_A_NUMBER };
			(column === 'value' ? values : probabilities).push(percent === null ? text : `${text}%`);
		}
	}
	return { line: `.distribution ${VARIABLE} ${values.join(' ; ')} : ${probabilities.join(' ; ')}` };
}

type RegistryResult = ReturnType<CalculsEngine['registry']['executeTyped']>;

/** Une ligne de la grille au registre ; null : une case trop imbriquée (L150) */
function runTableLine(line: string, settings: LawSettings): RegistryResult | null {
	// Aucun nom dans une case (lettres refusées) : le contexte d'une mémoire vide
	const context = contextOf(createNameMemory(), 'rad');
	try {
		return settings.engine.registry.executeTyped(line, context);
	} catch (cause) {
		// Une case trop imbriquée (L150) : marquée comme dans Statistiques
		if (!(cause instanceof SecurityError)) throw cause;
		return null;
	}
}

function refusalText(result: RegistryResult | null): string {
	return result?.error?.message || result?.output || 'Cette loi ne se calcule pas.';
}

/**
 * La loi de la grille (K12b, Q-K12-2 (a)) : la ligne `.distribution …` au
 * registre, le même calcul que le bloc ```loi d'une fiche ; E, V, σ à 7 chiffres
 * (Q-K12-1 (a)), la phrase du registre mot pour mot quand il refuse. `question`
 * (K12c, LaTeX de la case) : `P(X ⩾ 2)` posée après les probabilités, calculée
 * par le bloc ; refusée, la case Question est marquée.
 */
export function runTableLaw(
	rows: readonly StatRow[],
	settings: LawSettings,
	question = ''
): TableLawOutcome {
	const built = tableLine(rows, settings);
	if (!('line' in built)) return built;
	let asked: string | null = null;
	if (question.trim() !== '') {
		const read = questionText(question, settings);
		if ('refused' in read) return { kind: 'refusal', field: 'question', message: read.refused };
		asked = read.text;
	}
	const result = runTableLine(asked === null ? built.line : `${built.line} ; ${asked}`, settings);
	if (result === null || !result.success) {
		const cell = unreadableCell(rows, settings.engine);
		if (cell !== null) return { kind: 'refusal', ...cell, message: NOT_A_NUMBER };
		// La loi seule passe : la question est en cause
		if (asked !== null && runTableLine(built.line, settings)?.success === true) {
			return {
				kind: 'refusal',
				field: 'question',
				message: refusalText(result).replace(QUERY_PREFIX, '')
			};
		}
		return { kind: 'refusal', message: refusalText(result) };
	}
	const quantities = result.quantities ?? [];
	const lines = dressLawLines(result.output, quantities).split('\n');
	const find = (id: string) => quantities.find((quantity) => quantity.id === id);
	const answerText = asked === null ? undefined : lines.find((entry) => entry.startsWith('P('));
	return {
		kind: 'law',
		sentence: lines[0],
		moments: lines
			.filter((entry) => /^[EVσ]\(/.test(entry))
			.map((text) => ({ text, choices: choicesOf(find(MOMENT_IDS[text[0]]), '') })),
		answer:
			answerText === undefined
				? null
				: { text: answerText, choices: choicesOf(find('probability1'), '') }
	};
}
