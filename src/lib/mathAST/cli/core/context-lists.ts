/**
 * Les listes de l'appelant, lues par le registre d'après le contexte de calcul
 * (registre-reference, étape C, PR C7a).
 *
 * Une liste n'a pas d'expression : ce sont ses VALEURS que lit une commande de
 * séries (`.stats L`, `.linreg L : M`). Partout ailleurs — une ligne de calcul,
 * une commande de calcul, un calcul pris dans une série (`.stats 2L`) — une
 * liste citée comme un nombre est refusée (Q-C7-2, David, 2026-12-03).
 *
 * Deux listes de part et d'autre du « : » sont appariées par LIGNE de la grille
 * (décision P1 de David, 2026-10-15) : par rang, une case vide au milieu de
 * l'une décalait toutes les paires suivantes, en silence.
 *
 * @module mathAST/cli/core/context-lists
 */

import type { CalculationContext } from './calculation-context';

// =============================================================================
// Types
// =============================================================================

/** Une liste de l'appelant, telle que le calcul la lit. */
export interface ContextList {
	/** Ses nombres, dans l'ordre des lignes ; aucun pour une liste de mots. */
	readonly values: readonly number[];
	/** La ligne de la grille de chaque nombre, de même longueur que `values`. */
	readonly rows: readonly number[];
	/** Une liste de nombres prête : elle s'apparie (`L : M`). */
	readonly numeric: boolean;
}

/** Ce qu'il faut d'une liste pour l'apparier : ses nombres et leurs lignes. */
interface Rowed {
	readonly values: readonly number[];
	readonly rows: readonly number[];
}

export type SeriesRead =
	| {
			readonly ok: true;
			/** L'argument, chaque liste remplacée par ses nombres. */
			readonly text: string;
			/** « 1 ligne incomplète écartée », quand `L : M` en écarte. */
			readonly note: string | null;
	  }
	| { readonly ok: false; readonly message: string };

/** La commande de séries : `.stats` ou `.ajustement` (`linreg`). */
export type SeriesCommand = 'stats' | 'linreg';

// =============================================================================
// Constantes
// =============================================================================

/** `L : M` en tête de l'argument : UNE liste de chaque côté du « : ». */
const PAIR = /^\s*([A-Za-z](?:_\d+)?)\s*:\s*([A-Za-z](?:_\d+)?)(?![A-Za-z_0-9(])/;

/** Ce qui précède une liste citée seule : le début, ou un séparateur de séries. */
const ALONE_BEFORE = /(?:^|[;:])\s*$/;

/** Ce qui la suit : la fin, un séparateur, ou le mot-clé d'une prévision (`en x = 10`). */
const ALONE_AFTER = /^\s*(?:$|[;:]|en(?![A-Za-z_0-9]))/;

// =============================================================================
// Functions
// =============================================================================

function escaped(name: string): string {
	return name.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
}

/**
 * Le nom d'une liste, cité : ni une partie d'un autre nom (`L_2`, `ln`), ni
 * l'unité d'une grandeur écrite entre crochets (`3[L]`).
 */
function citations(name: string): RegExp {
	return new RegExp(`(?<![A-Za-z_\\\\[])${escaped(name)}(?![A-Za-z_0-9])`, 'g');
}

/** « L est une liste : utilise .stats L » — la phrase des cartes et de la ligne de calcul. */
export function listCitedSentence(name: string): string {
	return `${name} est une liste : utilise .stats ${name}`;
}

/**
 * Le refus d'une liste prise dans un calcul DANS une commande de séries (`.stats L + 1`) :
 * l'élève tape déjà la commande, la phrase dit d'écrire la liste seule (David,
 * 2026-12-03, V182).
 */
export function listInSeriesSentence(name: string, command: SeriesCommand): string {
	return command === 'stats'
		? `Dans .stats, écris ${name} seule : .stats ${name}`
		: `Dans .ajustement, écris ${name} seule.`;
}

/**
 * Les nombres d'une liste, écrits pour la commande qui les relit : en décimal, sans
 * exposant, 15 chiffres au plus en tout (ce que relit `.ajustement`). `String()` écrit `1e-7` (relu `1e − 7`)
 * et `0.3333333333333333` (refusé : plus de 15 chiffres), V181.
 */
function written(values: readonly number[]): string {
	return values.map(writtenNumber).join(' ; ');
}

/** Un nombre en décimal, sans exposant, 15 chiffres au plus (le zéro de `0,…` compté). */
function writtenNumber(value: number): string {
	const integerDigits = Math.max(1, Math.floor(Math.log10(Math.abs(value))) + 1);
	return value.toLocaleString('en-US', {
		maximumFractionDigits: Math.max(0, 15 - integerDigits),
		useGrouping: false
	});
}

/**
 * Une liste dont un nombre ne s'écrit pas en 15 chiffres sans le changer : plus de
 * 15 chiffres avant la virgule (`1e21`), ou si petit qu'il deviendrait 0 ou perdrait
 * ses chiffres (`1e-20`) — revue de V181. L'arrondi d'un `1/3` au 15e chiffre passe.
 */
function hasUnwritableNumber(values: readonly number[]): boolean {
	return values.some((value) => {
		if (value === 0) return false;
		const text = writtenNumber(value);
		const digits = text.replace(/[-.]/g, '').length;
		return digits > 15 || Math.abs(Number(text) - value) > 1e-12 * Math.abs(value);
	});
}

/** Le refus d'une liste que la commande ne sait pas relire (`hasUnwritableNumber`). */
function unwritableSentence(name: string, command: SeriesCommand): string {
	const shown = command === 'stats' ? '.stats' : '.ajustement';
	return `${name} contient un nombre trop grand ou trop petit pour ${shown} (15 chiffres au plus).`;
}

/** Les lignes où chaque liste a une valeur ; `dropped` = celles qui n'en ont que dans certaines. */
export function commonRows(lists: readonly Pick<Rowed, 'rows'>[]): {
	rows: number[];
	dropped: number;
} {
	const sets = lists.map((list) => new Set(list.rows));
	const all = new Set(lists.flatMap((list) => list.rows));
	const rows = [...all].filter((row) => sets.every((set) => set.has(row))).sort((a, b) => a - b);
	return { rows, dropped: all.size - rows.length };
}

/** Les nombres d'une liste sur ces lignes, dans leur ordre. */
export function valuesOn(list: Rowed, rows: readonly number[]): number[] {
	const byRow = new Map(list.rows.map((row, i) => [row, list.values[i]]));
	return rows.map((row) => byRow.get(row)!);
}

/** « L et M n’ont aucune ligne remplie en commun. » — le bouton et la commande disent la même chose. */
export function noCommonRowsSentence(a: string, b: string): string {
	return `${a} et ${b} n’ont aucune ligne remplie en commun.`;
}

/** « 1 ligne incomplète écartée », « 2 lignes incomplètes écartées ». */
export function droppedNote(count: number): string {
	return count === 1 ? '1 ligne incomplète écartée' : `${count} lignes incomplètes écartées`;
}

/**
 * Le refus d'un texte qui cite une liste comme un nombre, ou `null`. Lu dans le
 * TEXTE : l'argument d'une commande porte des mots-clés qu'aucun parseur ne lit
 * en entier. Une ligne de calcul, elle, est jugée sur son arbre (`context-calls.ts`).
 */
export function listCitedRefusal(typed: string, context: CalculationContext): string | null {
	for (const name of context.lists?.().keys() ?? []) {
		if (citations(name).test(typed)) return listCitedSentence(name);
	}
	return null;
}

/**
 * L'argument d'une commande de séries, ses listes remplacées par leurs nombres.
 *
 * `L : M` (une liste de chaque côté) : les lignes où les deux ont un nombre,
 * et la note de celles qui sont écartées. Sinon chaque liste citée SEULE entre
 * deux séparateurs est remplacée ; une liste de mots, ou sans nombre, reste
 * telle quelle (la commande dit que ce ne sont pas des nombres). Une liste
 * prise dans un calcul (`2L`, `L + 1`) est refusée.
 */
export function seriesWithLists(
	typed: string,
	context: CalculationContext,
	command: SeriesCommand
): SeriesRead {
	const lists = context.lists?.();
	if (lists === undefined || lists.size === 0) return { ok: true, text: typed, note: null };

	let text = typed;
	let note: string | null = null;
	const pair = PAIR.exec(typed);
	const [xs, ys] = [lists.get(pair?.[1] ?? ''), lists.get(pair?.[2] ?? '')];
	if (pair !== null && xs?.numeric === true && ys?.numeric === true) {
		const { rows, dropped } = commonRows([xs, ys]);
		if (rows.length === 0) return { ok: false, message: noCommonRowsSentence(pair[1], pair[2]) };
		for (const [name, list] of [
			[pair[1], xs],
			[pair[2], ys]
		] as const) {
			if (hasUnwritableNumber(valuesOn(list, rows))) {
				return { ok: false, message: unwritableSentence(name, command) };
			}
		}
		const series = `${written(valuesOn(xs, rows))} : ${written(valuesOn(ys, rows))}`;
		text = `${series}${typed.slice(pair[0].length)}`;
		if (dropped > 0) note = droppedNote(dropped);
	}

	// Une mise en forme LaTeX autour d'une liste (`L\colon M`, `\mathrm{L}`) n'est pas un
	// calcul : la commande dit elle-même que ce ne sont pas des nombres (revue de C7a)
	const formatted = typed.includes('\\');
	for (const [name, list] of lists) {
		let refused = false;
		let unwritable = false;
		text = text.replace(citations(name), (cited, offset: number, whole: string) => {
			const alone =
				ALONE_BEFORE.test(whole.slice(0, offset)) &&
				ALONE_AFTER.test(whole.slice(offset + cited.length));
			if (!alone && !formatted) refused = true;
			if (!alone || list.values.length === 0) return cited;
			if (hasUnwritableNumber(list.values)) unwritable = true;
			return written(list.values);
		});
		if (refused) return { ok: false, message: listInSeriesSentence(name, command) };
		if (unwritable) return { ok: false, message: unwritableSentence(name, command) };
	}
	return { ok: true, text, note };
}
