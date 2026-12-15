/**
 * `.résoudre ÉQ1 et ÉQ2` : un système de deux équations du premier degré à
 * deux inconnues (K9b du chantier `calculatrice`, phase 0 validée par David le
 * 2026-12-06). Le solveur est `solve/linear-system.ts` ; ici, la lecture de la
 * ligne, les refus et l'écriture de la réponse.
 *
 * Réponse : un ensemble de couples, dans l'ordre alphabétique des inconnues —
 * `S = \left\{ \left( 2 \,;\, 1 \right) \right\}` (le séparateur `\,;\,` des
 * ensembles de solutions) ; une infinité, `S = \left\{ \left( x \,;\, 1 - x
 * \right),\; x \in \mathbb{R} \right\}` ; aucune, `S = \emptyset`. Des
 * inconnues autres que x et y : la réponse commence par l'ordre du couple,
 * `\text{Couples } \left( a \,;\, b \right) : S = …`.
 */

import type { CommandContext, CommandResult } from '../types';
import type { AnswerQuantity } from '../web/types';
import type { MathNode, RelationNode } from '../../types';
import { parse } from '../core/pipeline';
import { remarkableValuesInTrigonometry } from '../core/angle-radians';
import { indexVariables } from '../../eval/index-variables';
import { getVariables, substitute } from '../../eval/substitute';
import { computeNumericValue } from '../../eval/numeric-value';
import { exactValueToShow } from '../../eval/exact-value';
import { isRelation } from '../../guards';
import { variable } from '../../factory';
import { hasDecimalLiteral } from '../../tidy/decimal';
import { toLatex } from '../../latex-generator';
import { toCustom } from '../../custom-generator';
import { solveLinearSystem, type LinearSystemResult } from '../../solve/linear-system';
import { approximateDigitsOf, approximationLatex, isWrittenNumber } from '../approximation';
import { exactCoordinateQuantity } from './solve-latex';

// =============================================================================
// Les refus (code `INPUT_REFUSED` : écrits pour l'élève, montrés tels quels)
// =============================================================================

/** K9b-E1 : une équation qui n'est pas du premier degré (Q-K9b-4 (a)). */
export const SYSTEM_NOT_LINEAR_MESSAGE =
	'Je ne résous que les systèmes du premier degré (sans x², ni xy).';

/** K9b-E2 : trois équations, trois inconnues (ou aucune). */
export const SYSTEM_SIZE_MESSAGE =
	'Je ne résous que les systèmes de deux équations à deux inconnues.';

/** K9b-E3 : une inéquation dans le système. */
export const SYSTEM_INEQUALITY_MESSAGE =
	"Les systèmes d'inéquations ne sont pas encore pris en charge.";

/** K9b-E4 : `dans [a ; b]` avec un système. */
export const SYSTEM_INTERVAL_MESSAGE = "Pas d'intervalle pour un système.";

/** K9b-E6 : deux équations en une seule inconnue. */
export const SYSTEM_SINGLE_UNKNOWN_MESSAGE = 'Une seule inconnue : écris une seule équation.';

/** Une réponse qui ne vérifie pas le système : jamais montrée (garde-fou). */
const SYSTEM_UNCHECKED_MESSAGE = 'Je ne sais pas encore résoudre ce système.';

/** Les relations d'inéquation. */
const INEQUALITY_RELATIONS: ReadonlySet<string> = new Set(['<', '>', '<=', '>=']);

/** Un signe de relation dans un morceau de ligne (`=`, `<`, `\leq`, `≥`…). */
const RELATION_SIGN = /[=<>≤≥≠]|\\(?:le|ge|leq|geq|neq|ne)\b/;

/** Écart relatif toléré quand le couple trouvé est remis dans les équations. */
const CHECK_TOLERANCE = 1e-9;

// =============================================================================
// Lecture de la ligne
// =============================================================================

/**
 * Les équations d'un système tapé, séparées par le mot `et` ou par un `;`, au
 * premier niveau (hors parenthèses, crochets, accolades). `null` quand la
 * ligne n'est pas un système : un seul morceau, ou un morceau sans signe de
 * relation — `x^2 = 4 ; t` (la variable après `;`) reste une équation.
 * L'intervalle (`dans [0 ; 1]`) est déjà retiré par la lecture des mots-clés.
 */
export function systemEquations(expression: string): readonly string[] | null {
	const parts: string[] = [];
	let depth = 0;
	let start = 0;
	for (let index = 0; index < expression.length; index++) {
		const char = expression[index];
		if (char === '(' || char === '[' || char === '{') depth++;
		else if (char === ')' || char === ']' || char === '}') depth = Math.max(0, depth - 1);
		if (depth !== 0) continue;
		if (char === ';') {
			parts.push(expression.slice(start, index));
			start = index + 1;
			continue;
		}
		// `et` entre deux blancs
		if (
			/\s/.test(char) &&
			expression.slice(index + 1, index + 3) === 'et' &&
			/\s/.test(expression[index + 3] ?? '')
		) {
			parts.push(expression.slice(start, index));
			start = index + 3;
			index += 2;
		}
	}
	parts.push(expression.slice(start));
	const trimmed = parts.map((part) => part.trim());
	if (trimmed.length < 2) return null;
	if (!trimmed.every((part) => part !== '' && RELATION_SIGN.test(part))) return null;
	return trimmed;
}

// =============================================================================
// Résolution
// =============================================================================

function refused(message: string): CommandResult {
	return { success: false, output: '', error: { code: 'INPUT_REFUSED', message } };
}

/**
 * Le système `equations` (textes en langue interne), résolu ; `interval` est
 * l'intervalle tapé après `dans`, refusé pour un système.
 */
export function solveSystem(
	equations: readonly string[],
	interval: string | null,
	ctx: CommandContext
): CommandResult {
	if (equations.length !== 2) return refused(SYSTEM_SIZE_MESSAGE);
	if (interval !== null) return refused(SYSTEM_INTERVAL_MESSAGE);

	const parserOptions = ctx.evalState
		? { evalState: ctx.evalState, expandFunctions: true }
		: undefined;
	const values = Object.fromEntries(ctx.evalState?.bindings ?? []);
	const relations: RelationNode[] = [];
	for (const text of equations) {
		const read = parse(text.replace(/<-/g, '< -'), parserOptions);
		if (read.errors.length > 0 || read.ast === undefined) {
			return {
				success: false,
				output: '',
				error: { code: 'PARSE_ERROR', message: read.errors[0]?.message ?? 'Failed to parse' }
			};
		}
		const indexed = indexVariables(remarkableValuesInTrigonometry(read.ast)).node;
		if (!isRelation(indexed)) return refused(SYSTEM_SIZE_MESSAGE);
		if (INEQUALITY_RELATIONS.has(indexed.relation)) return refused(SYSTEM_INEQUALITY_MESSAGE);
		if (indexed.relation !== '=') {
			return {
				success: false,
				output: '',
				error: { code: 'PARSE_ERROR', message: "L'entrée doit être une équation (ex: 2x + 3 = 0)" }
			};
		}
		// Une lettre qui a une valeur (`a = 5`) est un nombre (K9b-N4)
		const given = substitute(indexed, values);
		relations.push(isRelation(given) ? given : indexed);
	}
	const [first, second] = relations;

	const letters = [...new Set([...getVariables(first), ...getVariables(second)])].sort();
	if (letters.length === 1) return refused(SYSTEM_SINGLE_UNKNOWN_MESSAGE);
	if (letters.length !== 2) return refused(SYSTEM_SIZE_MESSAGE);
	const unknowns: readonly [string, string] = [letters[0], letters[1]];

	const result = solveLinearSystem([first, second], unknowns);
	if (result.kind === 'not-linear') return refused(SYSTEM_NOT_LINEAR_MESSAGE);
	if (result.kind === 'unique' && !satisfies([first, second], unknowns, result.couple)) {
		return {
			success: false,
			output: '',
			error: { code: 'EQUATION_UNSOLVED', message: SYSTEM_UNCHECKED_MESSAGE }
		};
	}
	const decimal = hasDecimalLiteral(first) || hasDecimalLiteral(second);
	return systemAnswer(result, unknowns, decimal);
}

/** Le couple remis dans les deux équations : chaque membre de gauche égale celui de droite. */
function satisfies(
	equations: readonly RelationNode[],
	unknowns: readonly [string, string],
	couple: readonly [MathNode, MathNode]
): boolean {
	const bindings = { [unknowns[0]]: couple[0], [unknowns[1]]: couple[1] };
	return equations.every((equation) => {
		const left = computeNumericValue(substitute(equation.left, bindings));
		const right = computeNumericValue(substitute(equation.right, bindings));
		if (left === null || right === null) return false;
		return Math.abs(left - right) <= CHECK_TOLERANCE * (1 + Math.abs(left) + Math.abs(right));
	});
}

// =============================================================================
// Écriture de la réponse
// =============================================================================

/** Un couple en LaTeX et en texte. */
interface Written {
	readonly latex: string;
	readonly text: string;
}

function coupleWritten(first: Written, second: Written): Written {
	return {
		latex: `\\left( ${first.latex} \\,;\\, ${second.latex} \\right)`,
		text: `(${first.text} ; ${second.text})`
	};
}

/** Une coordonnée : une valeur exacte, ou l'expression d'une infinité (`1 - x`). */
function coordinateWritten(node: MathNode, decimal: boolean): Written {
	const shown = getVariables(node).size === 0 ? exactValueToShow(node, { decimal }) : node;
	return { latex: toLatex(shown), text: toCustom(shown) };
}

function letterWritten(name: string): Written {
	return { latex: toLatex(variable(name)), text: name };
}

/** L'ensemble des couples solutions, en LaTeX et en texte. */
function setWritten(
	result: Exclude<LinearSystemResult, { kind: 'not-linear' }>,
	decimal: boolean
): Written {
	switch (result.kind) {
		case 'unique': {
			const couple = coupleWritten(
				coordinateWritten(result.couple[0], decimal),
				coordinateWritten(result.couple[1], decimal)
			);
			return {
				latex: `S = \\left\\{ ${couple.latex} \\right\\}`,
				text: `S = {${couple.text}}`
			};
		}
		case 'line': {
			const couple = coupleWritten(
				coordinateWritten(result.couple[0], decimal),
				coordinateWritten(result.couple[1], decimal)
			);
			const free = letterWritten(result.free);
			return {
				latex: `S = \\left\\{ ${couple.latex},\\; ${free.latex} \\in \\mathbb{R} \\right\\}`,
				text: `S = {${couple.text}, ${free.text} ∈ ℝ}`
			};
		}
		case 'none':
			return { latex: 'S = \\emptyset', text: 'S = ∅' };
		case 'plane':
			return { latex: 'S = \\mathbb{R}^2', text: 'S = ℝ²' };
	}
}

/**
 * La valeur approchée d'un couple exact non décimal, pour le bouton ≈ (4
 * décimales, comme les solutions d'une équation) ; `null` pour un couple de
 * nombres déjà écrits.
 */
function approximateCoupleLatex(
	couple: readonly [MathNode, MathNode],
	decimal: boolean
): string | null {
	// Les coordonnées telles que la réponse les écrit : `0,5` tapé reste `0,5`
	if (couple.every((node) => isWrittenNumber(exactValueToShow(node, { decimal })))) return null;
	const digits = couple.map((node) => approximateDigitsOf(node));
	const [first, second] = digits;
	if (first === null || second === null) return null;
	const relation = first.exact && second.exact ? '=' : '\\approx';
	return `S ${relation} \\left\\{ \\left( ${approximationLatex(first)} \\,;\\, ${approximationLatex(second)} \\right) \\right\\}`;
}

/** La réponse : l'ensemble, l'ordre du couple si les lettres ne sont pas x et y, les coordonnées rangées. */
function systemAnswer(
	result: Exclude<LinearSystemResult, { kind: 'not-linear' }>,
	unknowns: readonly [string, string],
	decimal: boolean
): CommandResult {
	const set = setWritten(result, decimal);
	const usual = unknowns[0] === 'x' && unknowns[1] === 'y';
	const order = coupleWritten(letterWritten(unknowns[0]), letterWritten(unknowns[1]));
	const latex = usual ? set.latex : `\\text{Couples } ${order.latex} : ${set.latex}`;
	const text = usual ? set.text : `Couples ${order.text} : ${set.text}`;
	if (result.kind !== 'unique') return { success: true, output: text, latex };

	const quantities = coordinateQuantities(result.couple, unknowns);
	const approximateLatex = approximateCoupleLatex(result.couple, decimal);
	return {
		success: true,
		output: text,
		latex,
		...(approximateLatex !== null && { approximateLatex }),
		...(quantities !== null && { quantities })
	};
}

/** Les coordonnées rangées : `solution1` (la première inconnue), `solution2`. */
function coordinateQuantities(
	couple: readonly [MathNode, MathNode],
	unknowns: readonly [string, string]
): AnswerQuantity[] | null {
	const first = exactCoordinateQuantity(couple[0], 'solution1', unknowns[0]);
	const second = exactCoordinateQuantity(couple[1], 'solution2', unknowns[1]);
	return first === null || second === null ? null : [first, second];
}
