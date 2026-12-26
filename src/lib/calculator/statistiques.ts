/**
 * L'application Statistiques à une variable (K11a du chantier calculatrice,
 * décision 16 ; phase 0 K11a-N1 à E1 ; Q-K11-1 (a), Q-K11-2 (a)).
 *
 * La grille « Valeur | Effectif » fabrique la ligne `.stats …` qu'un élève
 * taperait dans Calculs ; le registre répond (D1, ADR 0049 : une seule réponse
 * par question). La calculatrice ne calcule rien : elle choisit les grandeurs
 * du préréglage et les habille.
 *
 * Habillage (Q-K11-1 (a), exception à la décision 14 comme les lois de la
 * décision 19) : la décimale seule, 7 chiffres significatifs, `=` quand elle
 * tombe juste, `≈` sinon. La valeur pleine vient de la fraction du registre
 * (`fraction`, C8a bis), dont on écrit les chiffres sans flottant ; à défaut
 * (écart type d'une variance non carrée), du flottant, toujours `≈`.
 *
 * @module calculator/statistiques
 */

import { calcTextOf, type CommandWord } from '#lib/atelier/natural-input.ts';
import type { AnswerQuantity } from '#lib/mathAST/cli/web/types.ts';
import { SecurityError } from '#lib/mathAST/parser/security.ts';
import { parseStatChartContent } from '#lib/ubumark/parser/stat-chart-parser.ts';
import type { StatChartNode } from '#lib/ubumark/types/stat-chart.ts';
import { contextOf, readValue, type CalculsEngine } from './calculs';
import { createNameMemory } from './names';
import { plainDecimal, shownQuantity, type ShownValue } from './quantities';
import type { Preset } from './presets';
import type { CopyChoice } from './question';

// Types

/** Une ligne de la grille : ce que le champ a écrit dans chaque case (LaTeX). */
export interface StatRow {
	readonly value: string;
	readonly count: string;
}

export type StatColumn = 'value' | 'count';

/** La case où est le curseur. */
export interface GridPosition {
	readonly row: number;
	readonly column: StatColumn;
}

/** Après une touche de la grille : les lignes, la case suivante ; `full` : 200 lignes atteintes. */
export interface GridMove {
	readonly rows: readonly StatRow[];
	readonly at: GridPosition;
	readonly full?: true;
}

/** La ligne posée au registre, ou la case qui ne va pas. */
export type StatsLine =
	| { readonly ok: true; readonly line: string }
	| {
			readonly ok: false;
			readonly message: string;
			/** La case à marquer ; absente : rien à marquer (aucune donnée) */
			readonly row?: number;
			readonly column?: StatColumn;
	  };

/** Une ligne du Résumé, et ce qu'elle copie dans la réponse (K11a-N4). */
export interface SummaryLine extends ShownValue {
	readonly id: string;
	readonly label: string;
	readonly choices: readonly CopyChoice[];
}

/** Une ligne du tableau : une valeur, son effectif, sa fréquence (en %), l'effectif cumulé. */
export interface FrequencyLine {
	readonly value: ShownValue;
	readonly count: ShownValue;
	/** En pourcentage : le signe % est écrit à côté */
	readonly frequency: ShownValue;
	readonly cumulative: ShownValue;
}

export type StatsOutcome =
	| {
			readonly kind: 'summary';
			readonly lines: readonly SummaryLine[];
			readonly table: readonly FrequencyLine[];
			/** Le diagramme en bâtons ; `null` : trop de valeurs différentes */
			readonly bars: StatChartNode | null;
			/** La boîte à moustaches (lycée) ; `null` au collège */
			readonly box: StatChartNode | null;
	  }
	| {
			readonly kind: 'refusal';
			readonly message: string;
			readonly row?: number;
			readonly column?: StatColumn;
	  };

export interface StatsSettings {
	readonly engine: CalculsEngine;
	readonly preset: Preset;
}

// Constantes

/** K11a-L1 : 200 lignes au plus. */
export const MAX_ROWS = 200;

/** Une case plus longue que cela n'est pas gardée (relue par Zod). */
export const MAX_CELL_LENGTH = 200;

/** Plus de valeurs différentes que cela : le diagramme serait illisible, on ne le dessine pas. */
export const MAX_BARS = 40;

/** Les grandeurs du Résumé, dans l'ordre (décision 16 ; ni variance ni déciles : décision 10). */
const COLLEGE_QUANTITIES = ['count', 'mean', 'median', 'min', 'max', 'range'] as const;
const LYCEE_QUANTITIES = [
	'count',
	'mean',
	'median',
	'q1',
	'q3',
	'iqr',
	'min',
	'max',
	'range',
	'deviation'
] as const;

const LABELS: Readonly<Record<string, string>> = {
	count: 'Effectif total',
	mean: 'Moyenne',
	median: 'Médiane',
	q1: 'Q1',
	q3: 'Q3',
	iqr: 'Écart interquartile',
	min: 'Minimum',
	max: 'Maximum',
	range: 'Étendue',
	deviation: 'Écart type'
};

export const NOT_A_NUMBER = 'Écris un nombre.';

/** Un nombre écrit : chiffres, virgule, opérations, parenthèses ; √ et π permis. */
const NUMBER_TEXT = /^[\d\s,.()+\-*/^{}]*$/;
const ALLOWED_WORDS = /sqrt|\\pi(?![A-Za-z])/g;

/** √ en mot, que le registre lit (`\sqrt{2}` → `sqrt(2)`) : une fraction autour se lit ensuite ; π reste `\pi`. */
const LATEX_SQRT = /\\sqrt\{([^{}]*)\}/g;

/** Une fraction que `calcTextOf` laisse en LaTeX (`\frac{-1}{3}`, `\frac{\sqrt{2}}{2}`) : sans accolade dedans. */
const LATEX_FRACTION = /\\frac\{([^{}]*)\}\{([^{}]*)\}/g;

/** Le séparateur de milliers (l'espace tapée devient `\,`, lue « 1 000 ») : « 12 500 » vaut 12500. */
const THOUSANDS = /(?<=\d)\s+(?=\d)/g;

/** Un trou de modèle laissé vide : retiré pour l'affichage et le stockage. */
export const EMPTY_HOLE = /\\placeholder\{\}/g;

// Fonctions

/** Une grille neuve : une ligne vide. */
export function emptyRows(): StatRow[] {
	return [{ value: '', count: '' }];
}

export function isBlank(cell: string): boolean {
	return cell.trim() === '';
}

/**
 * Le texte d'une case pour le registre, ou `null` si ce n'est pas un nombre écrit.
 * Ni lettre, ni « ; », ni « : » : la case ne glisse rien de plus dans la ligne
 * (`.stats`, et `.distribution` de Probabilités, K12b).
 */
export function cellText(latex: string, words: readonly CommandWord[]): string | null {
	const converted = calcTextOf(latex, words);
	if (!converted.ok) return null;
	let text = converted.text.trim().replace(THOUSANDS, '');
	// Les fractions que la lecture n'a pas réécrites, de l'intérieur vers l'extérieur
	for (let previous = ''; previous !== text;) {
		previous = text;
		text = text.replace(LATEX_SQRT, 'sqrt($1)').replace(LATEX_FRACTION, '(($1)/($2))');
	}
	if (text === '') return null;
	return NUMBER_TEXT.test(text.replace(ALLOWED_WORDS, '')) ? text : null;
}

/** La case se lit-elle comme une valeur ? Trop imbriquée (`SecurityError`) : non (L150). */
function readsAsValue(
	text: string,
	engine: CalculsEngine,
	memory: ReturnType<typeof createNameMemory>
): boolean {
	try {
		return readValue(text, engine, memory, 'rad').kind === 'value';
	} catch (cause) {
		if (cause instanceof SecurityError) return false;
		throw cause;
	}
}

/**
 * Le registre a refusé la ligne : la première case qui ne se calcule pas seule
 * (`+3`, `3-`), à marquer ; `null` : le refus porte sur la série (effectifs).
 */
export function unreadableCell(
	rows: readonly StatRow[],
	engine: CalculsEngine
): { row: number; column: StatColumn } | null {
	// Une case passe par la conduite, comme une ligne de Calculs (B2) ; sans nom
	const memory = createNameMemory();
	for (const [index, row] of rows.entries()) {
		for (const column of ['value', 'count'] as const) {
			if (isBlank(row[column])) continue;
			const text = cellText(row[column], engine.allWords);
			if (text !== null && !readsAsValue(text, engine, memory)) return { row: index, column };
		}
	}
	return null;
}

/**
 * La ligne `.stats …` de la grille (K11a-N1). Une ligne vide est sautée ;
 * la colonne Effectif entièrement vide : une liste simple (chaque ligne compte
 * 1) ; sinon chaque valeur demande son effectif.
 */
export function statsLineOf(rows: readonly StatRow[], words: readonly CommandWord[]): StatsLine {
	const filled = rows
		.map((row, index) => ({ row, index }))
		.filter(({ row }) => !isBlank(row.value) || !isBlank(row.count));
	if (filled.length === 0) return { ok: false, message: 'Entre au moins une valeur.' };
	const withCounts = filled.some(({ row }) => !isBlank(row.count));

	const values: string[] = [];
	const counts: string[] = [];
	for (const { row, index } of filled) {
		const value = cellText(row.value, words);
		if (value === null) return { ok: false, row: index, column: 'value', message: NOT_A_NUMBER };
		values.push(value);
		if (!withCounts) continue;
		const count = cellText(row.count, words);
		if (count === null) return { ok: false, row: index, column: 'count', message: NOT_A_NUMBER };
		counts.push(count);
	}
	const line = `.stats ${values.join(' ; ')}${withCounts ? ` : ${counts.join(' ; ')}` : ''}`;
	return { ok: true, line };
}

export function copyChoice(value: ShownValue): CopyChoice {
	return value.relation === '='
		? { kind: 'exact', label: 'Valeur exacte', latex: value.latex }
		: { kind: 'approx', label: 'Valeur approchée', latex: value.latex };
}

/** Un nombre du dessin, écrit pour un bloc (`11,857142857`). */
export function blockNumber(value: number): string | null {
	const written = String(Number(value.toPrecision(12)));
	return /e/i.test(written) ? null : written.replace('.', ',');
}

/** Le diagramme en bâtons (K11a-N3) : le bloc ```barres de la série. */
function barsOf(table: readonly FrequencyLine[], counts: readonly number[]): StatChartNode | null {
	if (table.length > MAX_BARS) return null;
	const lines = table.map((row, index) => {
		const count = blockNumber(counts[index]);
		return count === null ? null : `${plainDecimal(row.value.latex)} = ${count}`;
	});
	if (lines.some((entry) => entry === null)) return null;
	const node = parseStatChartContent('barres', lines.join('\n'));
	return node.spec === null ? null : node;
}

/** La boîte à moustaches (lycée, K11a-N3) : les cinq nombres du registre, rien de recalculé. */
function boxOf(quantities: readonly AnswerQuantity[]): StatChartNode | null {
	const five = ['min', 'q1', 'median', 'q3', 'max'].map((id) => {
		const quantity = quantities.find((entry) => entry.id === id);
		return quantity === undefined ? null : blockNumber(quantity.value);
	});
	if (five.some((entry) => entry === null)) return null;
	const node = parseStatChartContent('boite-a-moustaches', `= ${five.join(' ; ')}`);
	return node.spec === null ? null : node;
}

/** La ligne `.stats` posée au registre ; `null` : une case trop imbriquée (`SecurityError`, L150). */
export function executeStats(
	line: string,
	context: ReturnType<typeof contextOf>,
	engine: CalculsEngine
): ReturnType<CalculsEngine['registry']['executeTyped']> | null {
	try {
		return engine.registry.executeTyped(line, context);
	} catch (cause) {
		if (cause instanceof SecurityError) return null;
		throw cause;
	}
}

/** Le Résumé de la grille (K11a-N2 à N4), ou la case qui ne va pas / le refus du registre. */
export function runStatistics(rows: readonly StatRow[], settings: StatsSettings): StatsOutcome {
	const { engine, preset } = settings;
	const built = statsLineOf(rows, engine.allWords);
	if (!built.ok) {
		const { ok: _ok, ...refusal } = built;
		return { kind: 'refusal', ...refusal };
	}
	// Aucun nom dans une case (lettres refusées) : le contexte d'une mémoire vide
	const context = contextOf(createNameMemory(), 'rad');
	const result = executeStats(built.line, context, engine);
	if (result === null || !result.success) {
		const cell = unreadableCell(rows, engine);
		if (cell !== null) return { kind: 'refusal', ...cell, message: NOT_A_NUMBER };
		return {
			kind: 'refusal',
			message: result?.error?.message || result?.output || 'Ces données ne se lisent pas.'
		};
	}
	const quantities = result.quantities ?? [];
	const ids = preset === 'college' ? COLLEGE_QUANTITIES : LYCEE_QUANTITIES;
	const lines = ids.flatMap((id): SummaryLine[] => {
		const quantity = quantities.find((entry) => entry.id === id);
		if (quantity === undefined) return [];
		const value = shownQuantity(quantity);
		return [{ id, label: LABELS[id], ...value, choices: [copyChoice(value)] }];
	});
	const frequencyRows = result.frequencyRows ?? [];
	const table = frequencyRows.map((row) => ({
		value: shownQuantity(row.value),
		count: shownQuantity(row.count),
		frequency: shownQuantity(row.frequency, 100),
		cumulative: shownQuantity(row.cumulativeCount)
	}));
	return {
		kind: 'summary',
		lines,
		table,
		bars: barsOf(
			table,
			frequencyRows.map((row) => row.count.value)
		),
		box: preset === 'lycee' ? boxOf(quantities) : null
	};
}

/**
 * Une ligne vide de plus en bas, sauf à `maxRows` lignes (200 ; 12 pour la loi
 * d'un tableau de Probabilités, K12b).
 */
function grown(
	rows: readonly StatRow[],
	row: number,
	maxRows: number
): { rows: readonly StatRow[]; ok: boolean } {
	if (row < rows.length) return { rows, ok: true };
	if (rows.length >= maxRows) return { rows, ok: false };
	return { rows: [...rows, { value: '', count: '' }], ok: true };
}

/** « Case → » (⇥) : de la valeur à l'effectif, puis à la valeur de la ligne d'après. */
export function nextCell(rows: readonly StatRow[], at: GridPosition, maxRows = MAX_ROWS): GridMove {
	if (at.column === 'value') return { rows, at: { row: at.row, column: 'count' } };
	return nextRow(rows, at, maxRows);
}

/** « Ligne suivante » : la valeur de la ligne d'après (une ligne de plus en bas). */
export function nextRow(rows: readonly StatRow[], at: GridPosition, maxRows = MAX_ROWS): GridMove {
	const target = at.row + 1;
	const next = grown(rows, target, maxRows);
	if (!next.ok) return { rows, at, full: true };
	return { rows: next.rows, at: { row: target, column: 'value' } };
}

/** « Effacer la ligne » : retirée ; le curseur reste à sa place (remonte s'il était en bas). */
export function clearRow(rows: readonly StatRow[], at: GridPosition): GridMove {
	const left = rows.filter((_, index) => index !== at.row);
	if (left.length === 0) return { rows: emptyRows(), at: { row: 0, column: 'value' } };
	return { rows: left, at: { row: Math.min(at.row, left.length - 1), column: 'value' } };
}
