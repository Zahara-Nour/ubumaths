/**
 * L'écriture d'une fonction PAR MORCEAUX : `f(x) = x pour x < k ; x² pour x ≥ k`.
 *
 * Chantier `fonctions-par-morceaux`, PR 2 (phase 0 validée par David le
 * 2026-11-28, journal `docs/wip/fonctions-par-morceaux-progress.md`). Chaque
 * morceau est une formule suivie de « pour » et d'une condition, comme
 * `f(x) = x pour x > 2` (`interval.ts`) ; les morceaux sont séparés par « ; »
 * (David, 2026-12-01 : le séparateur de tout l'Atelier) ; la virgule reste lue
 * quand elle n'est pas entre deux chiffres ; le dernier peut s'écrire « sinon » (Q2).
 *
 * La définition rangée garde TOUTE l'écriture (`x pour x < k, x^2 pour x ≥ k`),
 * relue par `astOf` en un nœud `piecewise` : l'atelier calcule sur l'arbre, la
 * carte réaffiche ce qui a été tapé. Les refus qui demandent l'atelier
 * (conditions qui se chevauchent, formule hors de son domaine, avec les valeurs
 * du moment) vivent dans `interval.ts` (`checkPieces`).
 *
 * Texte seulement ici, plus la construction de l'arbre : la lecture d'une
 * formule est donnée par l'appelant (`parse.ts`), sans dépendance circulaire.
 *
 * Dans le registre depuis la PR C6a (registre-reference) : la lecture commune d'une
 * ligne qui définit (`definition-line.ts`) reconnaît une écriture par morceaux.
 *
 * @module mathAST/cli/core/written-pieces
 */

import type { MathNode } from '../../types';
import { logicalAnd, logicalOr, piecewise, piecewisePiece } from '../../factory';
import {
	type ReadingMode,
	intervalWord,
	isConditionWritten,
	JOIN_AS_TEXT,
	JOIN_GLUED,
	UNREADABLE_CONDITION
} from './interval-words';

// =============================================================================
// Types
// =============================================================================

/** Un morceau tel qu'écrit : sa formule, et sa condition (après « pour »). */
export interface WrittenPiece {
	readonly body: string;
	readonly condition: string;
}

/** Les morceaux lus : ceux à condition, et la formule de « sinon » (`null` sans). */
export type WrittenPieces =
	| {
			readonly ok: true;
			readonly pieces: readonly WrittenPiece[];
			readonly otherwise: string | null;
	  }
	| { readonly ok: false; readonly message: string };

// =============================================================================
// Constantes
// =============================================================================

export const PIECE_WITHOUT_CONDITION =
	'Chaque morceau a sa condition après « pour », par exemple x^2 pour x ≥ 2. Seul le dernier peut s’écrire « sinon ».';

export const OTHERWISE_LAST =
	'« sinon » s’écrit au dernier morceau : il prend tous les nombres que les autres morceaux n’ont pas pris.';

export const PIECEWISE_ONLY_FUNCTIONS = 'Seule une fonction se définit par morceaux.';

export const SEQUENCE_PIECES = 'Une suite ne s’écrit pas encore par morceaux : seule une fonction.';

/** `\begin{cases}` tapé ou collé : les morceaux s'écrivent avec « pour », que la carte relit. */
export const WRITE_WITH_POUR =
	'Écris chaque morceau avec « pour », par exemple x pour x < 2 ; x^2 pour x ≥ 2.';

export const MISSING_FORMULA = 'Il manque la formule d’un morceau, devant « pour » ou « sinon ».';

/**
 * `x pour x < 2,3x pour x ≥ 2` : la virgule entre deux chiffres est décimale
 * (règle de tout l'Atelier), jamais relue en séparateur — le refus dit « ; ».
 *
 * @param number - Le nombre lu, tel que l'élève le voit (`2,3`)
 */
export function decimalCommaBetweenPieces(number: string): string {
	return `« ${number} » est lu comme un nombre à virgule. Sépare les morceaux avec « ; », par exemple x pour x < 2 ; x^2 pour x ≥ 2.`;
}

/** « sinon » écrit en mot par MathLive ou par la carte (`\text{ sinon}`). */
const SINON_AS_TEXT = /\\(?:text|textrm|mathrm|operatorname)\s*\{\s*sinon\s*\}/g;

/** « sinon » en fin de morceau : collé à la formule en LaTeX (`x^2sinon`), un mot en texte. */
const SINON_AT_END_LATEX = /(?<!\\)sinon\s*$/;
const SINON_AT_END_TEXT = /(?<![A-Za-z\\])sinon\s*$/;

/** « pour » ou « sinon » : le mot d'un morceau (collé à la formule en LaTeX). */
const PIECE_WORD = /pour|sinon/;

/**
 * Le « ; » d'un ensemble (`[0 ; 2]`, `]0 ; +∞[`) : entre deux crochets, sans mot de morceau.
 * Limite connue (revue) : un « ; » qui sépare deux morceaux SANS « pour » entre deux crochets
 * (`[a] ; [b] pour x < 2`) est pris pour celui d'un ensemble — aucun cas d'élève, la formule
 * d'un morceau n'a pas de crochet aujourd'hui.
 */
const SET_SEMICOLON = /[[\]](?:(?!pour|sinon)[^[\];])*;(?:(?!pour|sinon)[^[\];])*[[\]]/g;

/** « sinon » tapé dans un champ MathLive, où « sin » devient le sinus dès la 3e lettre. */
const SINON_AS_SINE = /\\sin\s*o\s*n\s*$/;

// =============================================================================
// Fonctions
// =============================================================================

/**
 * Les morceaux d'une écriture par morceaux, leur refus, ou `null` : pas une
 * écriture par morceaux (une seule formule, `x pour x > 2` compris — elle
 * reste celle de `interval.ts`).
 *
 * Une écriture est par morceaux quand un séparateur de premier niveau (« ; »,
 * ou une virgule) la coupe en plusieurs parties, dont au moins une a sa
 * condition (« pour ») ou finit par « sinon ». Le séparateur d'un appel
 * (`max(1 ; 2)`), celui d'un ensemble (`[0 ; 2]`), la virgule décimale (`0,5`
 * en texte, `{,}` en LaTeX) ne coupent pas.
 *
 * Une virgule décimale n'est jamais relue en séparateur : si c'est elle qui
 * colle deux morceaux (`x pour x < 2,3x pour x ≥ 2`), le refus le dit
 * (`decimalCommaBetweenPieces`).
 */
export function piecesOf(typed: string, mode: ReadingMode): WrittenPieces | null {
	const cuts = topLevelCuts(typed, mode);
	const separators = cuts.filter((cut) => !cut.decimal);
	const strict = readParts(partsAt(typed, separators), mode);
	if (cuts.length === separators.length || isCleanReading(strict)) return strict;

	// Avec les virgules décimales pour séparateurs, davantage de morceaux, tous
	// bien écrits : c'est une virgule décimale qui les collait
	const loose = readParts(partsAt(typed, cuts), mode);
	if (loose === null || !loose.ok || pieceCount(loose) <= pieceCount(strict)) return strict;
	const glued =
		cuts.find((cut, i) => {
			if (!cut.decimal) return false;
			const start = cuts.slice(0, i).findLast((c) => !c.decimal);
			const end = cuts.slice(i + 1).find((c) => !c.decimal);
			const before = typed.slice(start === undefined ? 0 : start.index + start.length, cut.index);
			const after = typed.slice(cut.index + cut.length, end?.index ?? typed.length);
			return PIECE_WORD.test(before) && PIECE_WORD.test(after);
		}) ?? cuts.find((cut) => cut.decimal);
	if (glued === undefined) return strict;
	const integer = /\d+$/.exec(typed.slice(0, glued.index))?.[0] ?? '';
	const decimals = /^\d+/.exec(typed.slice(glued.index + glued.length))?.[0] ?? '';
	return { ok: false, message: decimalCommaBetweenPieces(`${integer},${decimals}`) };
}

/**
 * L'écriture avec ses morceaux séparés par `separator` : la virgule qui
 * séparait deux morceaux devient « ; » dans le champ de la carte. Une écriture
 * qui n'est pas par morceaux revient telle quelle.
 */
export function withPieceSeparator(typed: string, mode: ReadingMode, separator: string): string {
	const read = piecesOf(typed, mode);
	if (read === null || !read.ok) return typed;
	const separators = topLevelCuts(typed, mode).filter((cut) => !cut.decimal);
	return partsAt(typed, separators)
		.map((part) => part.trim())
		.join(separator);
}

/** Les parties lues : morceaux, « sinon », ou le refus. `null` : aucune n'est un morceau. */
function readParts(parts: readonly string[], mode: ReadingMode): WrittenPieces | null {
	if (parts.length < 2) return null;
	const sinonAtEnd = mode === 'latex' ? SINON_AT_END_LATEX : SINON_AT_END_TEXT;
	const read = parts.map((part) => {
		const text = part.replace(SINON_AS_TEXT, ' sinon ');
		if (sinonAtEnd.test(text)) {
			return { kind: 'otherwise' as const, body: text.replace(sinonAtEnd, '').trim() };
		}
		const word = intervalWord(part, mode);
		if (word !== null && isConditionWritten(word.after)) {
			return { kind: 'piece' as const, body: word.before.trim(), condition: word.after.trim() };
		}
		return { kind: 'bare' as const, body: part.trim() };
	});
	if (!read.some((r) => r.kind !== 'bare')) return null;

	const pieces: WrittenPiece[] = [];
	let otherwise: string | null = null;
	for (const [i, r] of read.entries()) {
		if (r.kind === 'bare') return { ok: false, message: PIECE_WITHOUT_CONDITION };
		if (r.body === '') return { ok: false, message: MISSING_FORMULA };
		if (r.kind === 'otherwise') {
			if (i !== read.length - 1) return { ok: false, message: OTHERWISE_LAST };
			otherwise = r.body;
		} else pieces.push({ body: r.body, condition: r.condition });
	}
	return { ok: true, pieces, otherwise };
}

/** Une lecture sans morceau resté collé : aucune condition ne contient « pour » ni « sinon ». */
function isCleanReading(read: WrittenPieces | null): boolean {
	return read !== null && read.ok && !read.pieces.some((p) => PIECE_WORD.test(p.condition));
}

function pieceCount(read: WrittenPieces | null): number {
	if (read === null || !read.ok) return 0;
	return read.pieces.length + (read.otherwise === null ? 0 : 1);
}

/**
 * Le LaTeX d'un champ MathLive avec « sinon » en mot : MathLive a fait du
 * « sin » de « sinon » le sinus (`x^2\sin on`, x² fois sinus de o·n). À la FIN
 * d'une écriture par morceaux seulement — `f(x) = 2x\sin on` seule reste un
 * sinus. Le refus éventuel est ensuite celui de `piecesOf`.
 */
export function withSinonWord(latex: string): string {
	if (!SINON_AS_SINE.test(latex) || piecesOf(latex, 'latex') === null) return latex;
	return latex.replace(SINON_AS_SINE, String.raw`\text{ sinon}`);
}

/**
 * L'arbre d'une écriture par morceaux : un nœud `piecewise`, conditions en
 * comparaisons (`x < k`, `2 ≤ x < 4`, reliées par « ou », « et »). Le refus
 * dit le morceau qui ne se lit pas.
 *
 * @param read - La lecture d'une formule ou d'une comparaison, dans le mode de la saisie
 */
export function piecewiseNodeOf(
	written: Extract<WrittenPieces, { ok: true }>,
	mode: ReadingMode,
	read: (text: string) => MathNode | null
):
	{ readonly ok: true; readonly ast: MathNode } | { readonly ok: false; readonly message: string } {
	const pieces = [];
	for (const piece of written.pieces) {
		const value = read(piece.body);
		if (value === null) return { ok: false, message: unreadablePiece(piece.body) };
		const condition = conditionNodeOf(piece.condition, mode, read);
		if (condition === null) return { ok: false, message: UNREADABLE_CONDITION };
		pieces.push(piecewisePiece(condition, value));
	}
	if (written.otherwise === null) return { ok: true, ast: piecewise(pieces) };
	const otherwise = read(written.otherwise);
	if (otherwise === null) return { ok: false, message: unreadablePiece(written.otherwise) };
	return { ok: true, ast: piecewise(pieces, otherwise) };
}

/** « Je n'ai pas su lire le morceau x^ : … » */
function unreadablePiece(body: string): string {
	return `Je n'ai pas su lire la formule « ${body} » d'un morceau.`;
}

/**
 * Une condition en arbre : chaque comparaison lue seule (`x < 0`, `2 ≤ x < 4`),
 * reliées par « ou », « et ». Un mélange des deux (`x < 0 ou x > 1 et x ≠ 3`)
 * est refusé avant, par la lecture de l'ensemble (`readInterval`). `null` si
 * une comparaison ne se lit pas.
 */
function conditionNodeOf(
	condition: string,
	mode: ReadingMode,
	read: (text: string) => MathNode | null
): MathNode | null {
	const text = condition.replace(JOIN_AS_TEXT, ' $1 ').replace(JOIN_GLUED, ' $1 ');
	const alternatives: MathNode[] = [];
	for (const alternative of text.split(/\s+ou\s+/)) {
		const all: MathNode[] = [];
		for (const part of alternative.split(/\s+et\s+/)) {
			const node = comparisonNodeOf(part, mode, read);
			if (node === null) return null;
			all.push(node);
		}
		alternatives.push(all.reduce((a, b) => logicalAnd(a, b)));
	}
	return alternatives.reduce((a, b) => logicalOr(a, b));
}

/** Une comparaison seule, ou `null`. `\lt` et `\gt` de MathLive deviennent `<`, `>`. */
function comparisonNodeOf(
	text: string,
	mode: ReadingMode,
	read: (text: string) => MathNode | null
): MathNode | null {
	const normalized =
		mode === 'latex'
			? text
					.replace(/\\lt(?![A-Za-z])/g, '<')
					.replace(/\\gt(?![A-Za-z])/g, '>')
					.replace(/\\leqslant(?![A-Za-z])|\\leq(?![A-Za-z])|≤|⩽/g, '\\le ')
					.replace(/\\geqslant(?![A-Za-z])|\\geq(?![A-Za-z])|≥|⩾/g, '\\ge ')
					.replace(/≠/g, '\\ne ')
			: text.replace(/⩽/g, '≤').replace(/⩾/g, '≥');
	if (normalized.trim() === '') return null;
	const node = read(normalized.trim());
	return node?.type === 'relation' ? node : null;
}

/** Un séparateur de premier niveau ; `decimal` : une virgule de nombre, qui ne sépare pas. */
interface Cut {
	readonly index: number;
	readonly length: number;
	readonly decimal: boolean;
}

/**
 * Les « ; » et les virgules de premier niveau d'une saisie : hors parenthèses
 * et accolades, hors d'un ensemble (`[0 ; 2]`, `]0 ; 2[`), jamais une espace
 * LaTeX (`\,`, `\;`). La virgule décimale (`0,5` en texte ; en LaTeX, MathLive
 * l'écrit `{,}`) est rendue à part : elle ne sépare pas.
 */
function topLevelCuts(typed: string, mode: ReadingMode): Cut[] {
	const inSet = new Set<number>();
	for (const match of typed.matchAll(SET_SEMICOLON)) {
		inSet.add(match.index + match[0].indexOf(';'));
	}
	const digit = (i: number) => /\d/.test(typed[i] ?? '');
	const cuts: Cut[] = [];
	let depth = 0;
	for (let i = 0; i < typed.length; i++) {
		const c = typed[i];
		if (c === '{' && depth === 0 && typed.startsWith('{,}', i) && digit(i - 1) && digit(i + 3)) {
			cuts.push({ index: i, length: 3, decimal: true });
			i += 2;
		} else if (c === '(' || c === '{') depth++;
		else if (c === ')' || c === '}') depth = Math.max(0, depth - 1);
		else if (depth !== 0 || typed[i - 1] === '\\') continue;
		else if (c === ',') {
			const decimal = mode !== 'latex' && digit(i - 1) && digit(i + 1);
			cuts.push({ index: i, length: 1, decimal });
		} else if (c === ';' && !inSet.has(i)) cuts.push({ index: i, length: 1, decimal: false });
	}
	return cuts;
}

/** La saisie coupée à ces séparateurs. */
function partsAt(typed: string, cuts: readonly Cut[]): string[] {
	const parts: string[] = [];
	let start = 0;
	for (const cut of cuts) {
		parts.push(typed.slice(start, cut.index));
		start = cut.index + cut.length;
	}
	parts.push(typed.slice(start));
	return parts;
}
