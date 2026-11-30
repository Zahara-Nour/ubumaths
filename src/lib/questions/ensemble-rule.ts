/**
 * Règle `ensemble` (outil 90) — réponse jugée par appartenance à un ensemble
 * ===========================================================================
 *
 * « Donne une valeur de k telle que f(x) = k ait exactement 2 solutions » : toute
 * valeur de l'ensemble écrit par le modèle est juste. L'ensemble s'écrit comme en
 * classe, avec les variables du tirage : `]{{m}};{{M}}[ \setminus \{{{a}}\}`,
 * `]-1;0[ \cup ]2;3[`, `\{2;5\}`. Il est lu par le lecteur des réponses
 * « intervalles » (`readExpectedIntervals`) ; l'appartenance est jugée exactement
 * (`containsNode` : 1/3 n'est pas dans ]0 ; 1/3[).
 */

import type { Domain } from '#lib/mathAST/domain/types.ts';
import { containsNode, containsValue, isEmpty } from '#lib/mathAST/domain/algebra.ts';
import { numberToLatexSafe } from '#lib/mathAST/common/numeric.ts';
import { parseLatexSafe } from '#lib/mathAST/index.ts';
import { readExpectedIntervals } from '#lib/questions/intervals/interval-answer.ts';

// ============================================================================
// TYPES
// ============================================================================

export type EnsembleReading = { ok: true; domain: Domain } | { ok: false; error: string };

// ============================================================================
// CONSTANTS
// ============================================================================

const VARIABLE_MARKER_REGEX = /\{\{\s*([A-Za-z_]\w*)\s*\}\}/g;
/** Valeur qui se colle telle quelle : nombre positif sans signe ni opération */
const ATOMIC_VALUE_REGEX = /^\s*\d+([.,]\d+)?\s*$/;

// ============================================================================
// FUNCTIONS
// ============================================================================

/**
 * Remplace les `{{nom}}` par la valeur tirée, entre parenthèses si elle n'est pas
 * un nombre positif simple : `]{{m}}^2;20[` avec m = −3 donne `](-3)^2;20[`, pas
 * ]−9 ; 20[ ; `](-3);4[` se lit bien. Une variable inconnue est une erreur du modèle.
 */
function withVariables(
	text: string,
	variables: Readonly<Record<string, number | string>>
): { ok: true; text: string } | { ok: false; error: string } {
	let unknown: string | undefined;
	const resolved = text.replace(VARIABLE_MARKER_REGEX, (marker, name: string) => {
		const value = variables[name];
		if (value === undefined) {
			unknown ??= name;
			return marker;
		}
		// Jamais `3e-7` : relu 3e − 7 par le parseur LaTeX (e = constante d'Euler)
		const text = typeof value === 'number' ? numberToLatexSafe(value) : value;
		return ATOMIC_VALUE_REGEX.test(text) ? text.trim() : `(${text})`;
	});
	if (unknown) return { ok: false, error: `variable inconnue {{${unknown}}}` };
	if (resolved.includes('{{')) return { ok: false, error: 'marqueur {{…}} non résolu' };
	return { ok: true, text: resolved };
}

/** Lit l'ensemble d'une règle `ensemble` ; illisible ou vide → erreur du modèle */
export function readEnsemble(
	text: string,
	variables: Readonly<Record<string, number | string>>
): EnsembleReading {
	const resolved = withVariables(text, variables);
	if (!resolved.ok) return resolved;
	const read = readExpectedIntervals(resolved.text);
	if (!read.ok)
		return { ok: false, error: `ensemble illisible « ${resolved.text} » : ${read.error}` };
	if (isEmpty(read.domain)) return { ok: false, error: `ensemble vide « ${resolved.text} »` };
	return read;
}

/**
 * La réponse tapée est-elle dans l'ensemble ? Jugée exactement sur le LaTeX lu ;
 * si le parseur ne le lit pas (`12\ 000`), sur sa valeur `numericAnswer`, comme les
 * autres règles. `undefined` : pas un nombre lisible.
 */
export function isAnswerInEnsemble(
	answer: string,
	numericAnswer: number | undefined,
	domain: Domain
): boolean | undefined {
	if (answer.trim() === '') return undefined;
	const parsed = parseLatexSafe(answer);
	if (parsed.ast && parsed.errors.length === 0) return containsNode(domain, parsed.ast);
	return numericAnswer !== undefined && Number.isFinite(numericAnswer)
		? containsValue(domain, numericAnswer)
		: undefined;
}
