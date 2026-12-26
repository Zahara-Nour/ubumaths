/**
 * Le tableau de valeurs de Fonctions (chantier calculatrice, § « Tableau de
 * valeurs de Fonctions — phase 0 », validée par David le 2026-12-05).
 *
 * Rien n'est calculé ici (D1, ADR 0049 : une seule réponse par question) :
 * chaque colonne est la réponse de `.tabulate f de A à B pas S` du registre,
 * posée avec le contexte de la calculatrice, et ses lignes rangées
 * (`AnswerTabulation`) sont recopiées telles quelles : exacte, approchée du
 * registre, raison d'une case sans valeur, note d'un pas qui ne tombe pas juste.
 *
 * Une colonne par fonction visible (Q-TV-2 (a)), toutes aux bornes de la
 * première : une case vide prend la borne que le registre choisit pour elle.
 * En DEG, la question se pose comme celles de « Sur la courbe » : en radians,
 * sur les corps déjà convertis (`questionContext`).
 *
 * @module calculator/tableau
 */

import type { AngleUnit } from '#lib/mathAST/cli/core/angle-unit.ts';
import type { AnswerTabulation, TabulationCell } from '#lib/mathAST/cli/web/types.ts';
import { SecurityError } from '#lib/mathAST/parser/security.ts';
import { calcTextOf } from '#lib/atelier/natural-input.ts';
import type { CalculsEngine } from './calculs';
import { questionContext, readParameter, TRIGONOMETRY_LATEX } from './fonctions';
import { fractionDecimal } from './quantities';
import type { NameMemory } from './names';
import type { CopyChoice } from './question';

// Types

/** Les cases Début / Fin / Pas : le LaTeX du champ, `''` = la borne du registre. */
export interface TableBounds {
	readonly from: string;
	readonly to: string;
	readonly step: string;
}

export interface TableSettings {
	readonly engine: CalculsEngine;
	readonly memory: NameMemory;
	readonly angleUnit: AngleUnit;
}

/** Une image : sa valeur (exacte, et l'approchée quand l'exacte n'est pas un décimal), ou sa raison. */
export type TableImage =
	| {
			readonly kind: 'value';
			readonly exact: string;
			/** `=` : l'écriture décimale d'une fraction qui tombe juste (`-1/5 = -0,2`) */
			readonly relation?: '=' | '≈';
			readonly approx?: string;
			readonly choices: readonly CopyChoice[];
			/** La valeur en flottant, pour le dessin (le nuage de Suites, K10a) */
			readonly value: number;
	  }
	| { readonly kind: 'missing'; readonly reason: string };

export interface TableRow {
	/** L'abscisse (LaTeX) */
	readonly x: string;
	/** Une image par colonne, dans l'ordre des colonnes */
	readonly images: readonly TableImage[];
}

export type TableOutcome =
	| {
			readonly kind: 'table';
			/** Les fonctions tabulées */
			readonly columns: readonly string[];
			/** Les bornes du tableau, telles que le registre les écrit (`-5`, `π/4`, `0,5`) */
			readonly bounds: TableBounds;
			readonly rows: readonly TableRow[];
			/** Le pas ne tombe pas juste : la phrase du registre */
			readonly note: string | null;
	  }
	| { readonly kind: 'refusal'; readonly message: string }
	| { readonly kind: 'empty' };

// Constantes

const UNREADABLE = 'Le registre n’a pas su répondre.';

/** Une fonction trigonométrique dans une case : en DEG, on passe par sa valeur. */
const TRIGONOMETRY = /(?:sin|cos|tan)/;

/** Les décimales de l'approchée d'une fraction, comme celles du registre (`0,8660`). */
const TABLE_DECIMALS = 4;

/** Les mots de la ligne `.tabulate … de A à B pas S`, interdits dans une case. */
const BOUND_WORDS = /(?:^|[^A-Za-z])(?:de|pas|à)(?![A-Za-z])/i;

const LABELS: Readonly<Record<keyof TableBounds, string>> = {
	from: 'Début',
	to: 'Fin',
	step: 'Pas'
};

// Fonctions

/** Une écriture décimale du registre (`0,25`, `-3`) en LaTeX. */
function decimalLatex(text: string): string {
	return text.replace(/[.,]/, '{,}');
}

function refusal(message: string): TableOutcome {
	return { kind: 'refusal', message };
}

/**
 * Une valeur arrondie à 4 décimales (`-0,3333`) ; trop petite pour elles
 * (1/30000), en notation scientifique (`3{,}333 \times 10^{-5}`), jamais `0,0000`.
 */
function roundedLatex(value: number): string {
	if (Math.abs(value) >= 10 ** -TABLE_DECIMALS) return decimalLatex(value.toFixed(TABLE_DECIMALS));
	const [mantissa, exponent] = value.toExponential(TABLE_DECIMALS - 1).split('e');
	return `${decimalLatex(mantissa)} \\times 10^{${Number(exponent)}}`;
}

/**
 * L'écriture décimale d'une fraction du registre (`1/3`, qu'il laisse sans
 * arrondi, Q-C8c-1) : exacte par division posée quand elle tombe juste, sinon
 * arrondie comme ses autres approchées.
 */
function fractionWritten(cell: TabulationCell): { relation: '=' | '≈'; latex: string } | null {
	if (!/^-?\d+\/\d+$/.test(cell.text)) return null;
	const division = fractionDecimal(cell.text, 1n);
	if (division === null) return null;
	if (division.exact) return { relation: '=', latex: division.full };
	return { relation: '≈', latex: roundedLatex(cell.value) };
}

/** Une case d'image du registre, habillée comme une réponse de Calculs (décision 14, Q8). */
function imageOf(cell: TabulationCell, angleUnit: AngleUnit): TableImage {
	// Un terme sans écriture exacte (K10a) : l'approchée seule
	if (cell.approximateOnly === true && cell.approximate !== undefined) {
		const approx = decimalLatex(cell.approximate);
		return {
			kind: 'value',
			value: cell.value,
			exact: `\\approx ${approx}`,
			choices: [{ kind: 'approx', label: 'Valeur approchée', latex: approx }]
		};
	}
	const exact = cell.latex ?? decimalLatex(cell.text);
	const exactChoice: CopyChoice = { kind: 'exact', label: 'Valeur exacte', latex: exact };
	const fraction = fractionWritten(cell);
	if (fraction !== null) {
		const second: CopyChoice =
			fraction.relation === '='
				? { kind: 'decimal', label: 'Écriture décimale', latex: fraction.latex }
				: { kind: 'approx', label: 'Valeur approchée', latex: fraction.latex };
		return {
			kind: 'value',
			value: cell.value,
			exact,
			relation: fraction.relation,
			approx: fraction.latex,
			choices: [exactChoice, second]
		};
	}
	const approx = cell.approximate === undefined ? undefined : decimalLatex(cell.approximate);
	if (approx === undefined)
		return { kind: 'value', value: cell.value, exact, choices: [exactChoice] };
	// En DEG, une exacte qui garde cos / sin / tan ne se montre qu'en approchée (Q8)
	if (angleUnit === 'deg' && TRIGONOMETRY_LATEX.test(exact)) {
		return {
			kind: 'value',
			value: cell.value,
			exact: `\\approx ${approx}`,
			choices: [{ kind: 'approx', label: 'Valeur approchée', latex: approx }]
		};
	}
	return {
		kind: 'value',
		value: cell.value,
		exact,
		relation: '≈',
		approx,
		choices: [exactChoice, { kind: 'approx', label: 'Valeur approchée', latex: approx }]
	};
}

/** Une case tapée, en ligne pour le registre ; en DEG, un sinus passe par sa valeur. */
function boundText(
	latex: string,
	label: string,
	settings: TableSettings
): { text: string } | { refused: string } {
	const converted = calcTextOf(latex, settings.engine.allWords);
	if (!converted.ok) return { refused: converted.message };
	// Une case ne porte qu'un nombre : « 1 pas 2 » écrirait le pas dans la Fin
	if (BOUND_WORDS.test(converted.text)) return { refused: `${label} : écris un seul nombre.` };
	if (settings.angleUnit === 'rad' || !TRIGONOMETRY.test(converted.text)) {
		return { text: converted.text };
	}
	const read = readParameter(latex, label, settings);
	return 'refused' in read ? read : { text: read.text };
}

/**
 * Le tableau des fonctions `names` (celles dont l'œil est ouvert), aux bornes
 * des cases ; la phrase du registre s'il refuse.
 */
export function runTable(
	names: readonly string[],
	bounds: TableBounds,
	settings: TableSettings
): TableOutcome {
	try {
		return tabulate(names, bounds, settings);
	} catch (cause) {
		if (cause instanceof SecurityError) return refusal('Cette valeur ne se lit pas.');
		throw cause;
	}
}

function tabulate(
	names: readonly string[],
	bounds: TableBounds,
	settings: TableSettings
): TableOutcome {
	if (names.length === 0) return { kind: 'empty' };
	const context = questionContext(settings.memory, settings.angleUnit);
	const missingName = names.find(
		(name) => context.functions[name] === undefined && !context.recurrences?.has(name)
	);
	if (missingName !== undefined) return refusal(`« ${missingName} » n’est plus dans la mémoire.`);
	const ask = (line: string) => settings.engine.registry.executeTyped(line, context);

	// Les cases tapées, lues comme celles de « Sur la courbe » (DEG compris)
	const typed: Partial<Record<keyof TableBounds, string>> = {};
	for (const key of ['from', 'to', 'step'] as const) {
		if (bounds[key].trim() === '') continue;
		const read = boundText(bounds[key], LABELS[key], settings);
		if ('refused' in read) return refusal(read.refused);
		typed[key] = read.text;
	}

	// Une borne manque : celles que le registre choisit pour la première fonction
	let from = typed.from;
	let to = typed.to;
	if (from === undefined || to === undefined) {
		const defaults = ask(`.tabulate ${names[0]}`);
		if (!defaults.success || defaults.tabulation === undefined) {
			return refusal(defaults.error?.message || defaults.output || UNREADABLE);
		}
		from ??= defaults.tabulation.from;
		to ??= defaults.tabulation.to;
		// Aucune borne tapée : le pas du registre aussi (pas 1, ou 10 pas sur un grand intervalle)
		if (typed.from === undefined && typed.to === undefined) typed.step ??= defaults.tabulation.step;
	}
	const step = typed.step === undefined ? '' : ` pas ${typed.step}`;

	const columns: AnswerTabulation[] = [];
	let note: string | null = null;
	for (const name of names) {
		const result = ask(`.tabulate ${name} de ${from} à ${to}${step}`);
		if (!result.success || result.tabulation === undefined) {
			return refusal(result.error?.message || result.output || UNREADABLE);
		}
		columns.push(result.tabulation);
		if (note === null && result.tabulation.shortOf !== null) {
			note = result.output.split('\n').at(-1) ?? null;
		}
	}

	const [first] = columns;
	const rows: TableRow[] = first.rows.map((row, index) => ({
		x: row.x.latex ?? decimalLatex(row.x.text),
		images: columns.map((column) => {
			const cell = column.rows[index];
			if (cell?.image == null) {
				return { kind: 'missing', reason: cell?.missing ?? 'pas de valeur' };
			}
			return imageOf(cell.image, settings.angleUnit);
		})
	}));
	return {
		kind: 'table',
		columns: columns.map((column) => column.name),
		bounds: { from: first.from, to: first.to, step: first.step },
		rows,
		note
	};
}
