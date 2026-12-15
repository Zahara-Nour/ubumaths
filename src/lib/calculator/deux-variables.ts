/**
 * Statistiques à deux variables (K11b du chantier calculatrice, décision 16 ;
 * phase 0 K11b-N1 à E1, Q-K11b-1 (b), Q-K11b-2 (a)).
 *
 * La grille « x | y » fabrique la ligne `.ajustement …` qu'un élève taperait
 * dans Calculs ; le registre répond (une seule réponse par question, ADR 0049),
 * prévisions comprises (V188). La calculatrice ne calcule rien : elle habille
 * comme le Résumé à une variable (décimale seule, 7 chiffres significatifs, `=`
 * quand elle tombe juste, `≈` sinon) et dessine le bloc ```nuage.
 *
 * La grille reprend celle de Statistiques (`StatRow`) : `value` = x, `count` = y.
 *
 * @module calculator/deux-variables
 */

import type { CommandWord } from '#lib/atelier/natural-input.ts';
import type { AnswerPrediction, AnswerQuantity } from '#lib/mathAST/cli/web/types.ts';
import { SecurityError } from '#lib/mathAST/parser/security.ts';
import { parseStatChartContent } from '#lib/ubumark/parser/stat-chart-parser.ts';
import type { StatChartNode } from '#lib/ubumark/types/stat-chart.ts';
import { contextOf, readValue, type CalculsEngine } from './calculs';
import { createNameMemory, type NameMemory } from './names';
import { plainDecimal, shownQuantity, type ShownValue } from './quantities';
import type { CopyChoice } from './question';
import {
	NOT_A_NUMBER,
	blockNumber,
	cellText,
	copyChoice,
	executeStats,
	isBlank,
	unreadableCell,
	type StatColumn,
	type StatRow,
	type StatsLine,
	type SummaryLine
} from './statistiques';

// Types

/** La case « Prévoir » : l'axe connu (`x` → y prévu, `y` → x prévu) et ce qui y est tapé (LaTeX). */
export interface Prediction {
	readonly axis: 'x' | 'y';
	readonly given: string;
}

/**
 * Ce que l'élève a tapé à deux variables (K11b-N2), gardé à part de la grille à
 * une variable : `open` = « Deux variables » choisi ; la grille ; la case « Prévoir ».
 */
export interface PairedSettings {
	readonly open: boolean;
	readonly rows: readonly StatRow[];
	readonly axis: Prediction['axis'];
	readonly given: string;
}

/** Ce que montre la case « Prévoir » après ↵. */
export type PredictionShown =
	| (ShownValue & {
			readonly kind: 'value';
			/** La variable prévue : `y` pour un x donné, `x` pour un y donné */
			readonly label: 'x' | 'y';
			readonly interpolation: boolean;
			readonly choices: readonly CopyChoice[];
	  })
	/** Pas de valeur (pente nulle) : la phrase du registre */
	| { readonly kind: 'sentence'; readonly sentence: string }
	/** La case ne se lit pas : le Résumé reste */
	| { readonly kind: 'refusal'; readonly message: string };

/** L'équation de la droite, et ce qu'elle copie dans la réponse. */
export interface EquationLine extends ShownValue {
	readonly choices: readonly CopyChoice[];
}

export type FitOutcome =
	| {
			readonly kind: 'fit';
			readonly equation: EquationLine;
			readonly lines: readonly SummaryLine[];
			/** `null` : la case « Prévoir » est vide */
			readonly prediction: PredictionShown | null;
			/** Le nuage, la droite et G ; `null` : une valeur que le dessin n'écrit pas */
			readonly chart: StatChartNode | null;
	  }
	| {
			readonly kind: 'refusal';
			readonly message: string;
			readonly row?: number;
			readonly column?: StatColumn;
	  };

export interface FitSettings {
	readonly engine: CalculsEngine;
}

// Constantes

/** K11b-N2 : 100 points au plus, la limite du registre et du bloc ```nuage. */
export const MAX_PAIRS = 100;

/** Les grandeurs du Résumé, dans l'ordre (décision 16 : droite, point moyen, r). */
const FIT_QUANTITIES = ['slope', 'intercept', 'meanX', 'meanY', 'correlation'] as const;

/** « Une variable », une grille vide, la case « Prévoir » vide sur x. */
export const DEFAULT_PAIRED: PairedSettings = {
	open: false,
	rows: [{ value: '', count: '' }],
	axis: 'x',
	given: ''
};

/** La case « Prévoir » : une case de la grille, au plus. */
export const MAX_GIVEN_LENGTH = 200;

const TOO_FEW = 'Entre au moins deux points.';

const MISSING: Readonly<Record<StatColumn, string>> = {
	value: 'Il manque x sur cette ligne.',
	count: 'Il manque y sur cette ligne.'
};

/** Un décimal écrit tel quel (`12.5`, `-3`) : le dessin le lit sans calcul. */
const PLAIN_NUMBER = /^-?\d+(?:\.\d+)?$/;

// Fonctions

/**
 * La ligne `.linreg …` (`.ajustement` en français) de la grille (K11b-N2). Une ligne vide est sautée ;
 * une ligne à moitié remplie marque sa case vide (K11b-E1).
 */
export function fitLineOf(rows: readonly StatRow[], words: readonly CommandWord[]): StatsLine {
	const xs: string[] = [];
	const ys: string[] = [];
	for (const [index, row] of rows.entries()) {
		if (isBlank(row.value) && isBlank(row.count)) continue;
		for (const column of ['value', 'count'] as const) {
			if (isBlank(row[column])) {
				return { ok: false, row: index, column, message: MISSING[column] };
			}
			const text = cellText(row[column], words);
			if (text === null) return { ok: false, row: index, column, message: NOT_A_NUMBER };
			(column === 'value' ? xs : ys).push(text);
		}
	}
	if (xs.length < 2) return { ok: false, message: TOO_FEW };
	return { ok: true, line: `.linreg ${xs.join(' ; ')} : ${ys.join(' ; ')}` };
}

/** Le nombre d'une case pour le dessin (`12,5`), ou `null` s'il ne s'écrit pas en décimal. */
function chartNumber(text: string, engine: CalculsEngine, memory: NameMemory): string | null {
	if (PLAIN_NUMBER.test(text)) return text.replace('.', ',');
	let reading: ReturnType<typeof readValue>;
	try {
		reading = readValue(text, engine, memory, 'rad');
	} catch (cause) {
		if (cause instanceof SecurityError) return null;
		throw cause;
	}
	if (reading.kind !== 'value') return null;
	const value = Number(plainDecimal(reading.fullDecimal ?? reading.latex).replace(',', '.'));
	return Number.isFinite(value) ? blockNumber(value) : null;
}

/** Le bloc ```nuage : les points, la droite, G et le point prévu (K11b-N3, N4). */
function chartOf(
	xs: readonly string[],
	ys: readonly string[],
	prediction: { axis: 'x' | 'y'; text: string } | null,
	engine: CalculsEngine
): StatChartNode | null {
	const memory = createNameMemory();
	const read = (texts: readonly string[]) => texts.map((text) => chartNumber(text, engine, memory));
	const x = read(xs);
	const y = read(ys);
	if ([...x, ...y].some((entry) => entry === null)) return null;
	const lines = [
		`x: ${x.join(' ; ')}`,
		`y: ${y.join(' ; ')}`,
		'ajustement: affine',
		'indicateurs: point moyen'
	];
	const given = prediction === null ? null : chartNumber(prediction.text, engine, memory);
	if (prediction !== null && given !== null) lines.push(`prévoir: ${prediction.axis} = ${given}`);
	const node = parseStatChartContent('nuage', lines.join('\n'));
	return node.spec === null ? null : node;
}

/** Un coefficient dans l'équation : `1` et `-1` devant x s'effacent. */
function slopeTerm(latex: string): string {
	if (latex === '0') return '';
	if (latex === '1') return 'x';
	if (latex === '-1') return '-x';
	return `${latex}x`;
}

/** L'équation `y ≈ 3,685714x + 7,933333` des valeurs montrées de a et b (Q-K11b-2 (a)). */
function equationOf(slope: ShownValue, intercept: ShownValue): EquationLine {
	const term = slopeTerm(slope.latex);
	const constant =
		intercept.latex === '0' && term !== ''
			? ''
			: term === '' || intercept.latex.startsWith('-')
				? intercept.latex
				: `+${intercept.latex}`;
	const right = `${term}${constant}`;
	const relation = slope.relation === '=' && intercept.relation === '=' ? '=' : '≈';
	const copied: ShownValue = { relation, latex: `y=${right}` };
	return {
		relation,
		latex: `y${relation === '=' ? '=' : '\\approx'}${right}`,
		choices: [copyChoice(copied)]
	};
}

/** La prévision rangée par le registre, habillée (K11b-N4, K11b-L1). */
function shownPrediction(prediction: AnswerPrediction): PredictionShown {
	if (prediction.result === null || prediction.interpolation === null) {
		return { kind: 'sentence', sentence: prediction.sentence };
	}
	const value = shownQuantity(prediction.result);
	return {
		kind: 'value',
		label: prediction.axis === 'x' ? 'y' : 'x',
		...value,
		interpolation: prediction.interpolation,
		choices: [copyChoice(value)]
	};
}

/** La ligne posée au registre, et sa réponse ; `null` : refusée (`SecurityError` compris). */
function ask(line: string, engine: CalculsEngine) {
	// Aucun nom dans une case (lettres refusées) : le contexte d'une mémoire vide
	const result = executeStats(line, contextOf(createNameMemory(), 'rad'), engine);
	return result === null || !result.success ? { ok: false as const, result } : { ok: true, result };
}

/** La prévision de la case : le registre la calcule avec la droite (même ligne, `; x = 8`). */
function predictionOf(
	line: string,
	prediction: Prediction,
	engine: CalculsEngine
): { shown: PredictionShown; text: string | null } {
	const text = cellText(prediction.given, engine.allWords);
	if (text === null) return { shown: { kind: 'refusal', message: NOT_A_NUMBER }, text: null };
	const answer = ask(`${line} ; ${prediction.axis} = ${text}`, engine);
	const first = answer.ok ? answer.result.predictions?.[0] : undefined;
	if (first === undefined) {
		const message = answer.result?.error?.message;
		return { shown: { kind: 'refusal', message: message || NOT_A_NUMBER }, text: null };
	}
	return { shown: shownPrediction(first), text };
}

/** Le Résumé de la grille (K11b-N3, N4), ou la case qui ne va pas / le refus du registre. */
export function runFit(
	rows: readonly StatRow[],
	settings: FitSettings,
	prediction: Prediction | null
): FitOutcome {
	const { engine } = settings;
	const built = fitLineOf(rows, engine.allWords);
	if (!built.ok) {
		const { ok: _ok, ...refusal } = built;
		return { kind: 'refusal', ...refusal };
	}
	const answer = ask(built.line, engine);
	if (!answer.ok) {
		const cell = unreadableCell(rows, engine);
		if (cell !== null) return { kind: 'refusal', ...cell, message: NOT_A_NUMBER };
		const result = answer.result;
		return {
			kind: 'refusal',
			message: result?.error?.message || result?.output || 'Ces données ne se lisent pas.'
		};
	}
	const quantities: readonly AnswerQuantity[] = answer.result.quantities ?? [];
	const byId = new Map(quantities.map((quantity) => [quantity.id, quantity]));
	const lines = FIT_QUANTITIES.flatMap((id): SummaryLine[] => {
		const quantity = byId.get(id);
		if (quantity === undefined) return [];
		const value = shownQuantity(quantity);
		return [{ id, label: quantity.label, ...value, choices: [copyChoice(value)] }];
	});
	const slope = byId.get('slope');
	const intercept = byId.get('intercept');
	if (slope === undefined || intercept === undefined) {
		return { kind: 'refusal', message: 'Ces données ne se lisent pas.' };
	}

	const forecast =
		prediction === null || isBlank(prediction.given)
			? null
			: predictionOf(built.line, prediction, engine);
	const [xs, ys] = built.line
		.slice('.linreg '.length)
		.split(' : ')
		.map((side) => side.split(' ; '));
	return {
		kind: 'fit',
		equation: equationOf(shownQuantity(slope), shownQuantity(intercept)),
		lines,
		prediction: forecast?.shown ?? null,
		chart: chartOf(
			xs,
			ys,
			prediction !== null && forecast?.text != null
				? { axis: prediction.axis, text: forecast.text }
				: null,
			engine
		)
	};
}
