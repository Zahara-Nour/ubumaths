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
import { containsNode, isEmpty } from '#lib/mathAST/domain/algebra.ts';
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

// ============================================================================
// FUNCTIONS
// ============================================================================

/**
 * Remplace les `{{nom}}` par la valeur tirée, sans parenthèses (une borne est
 * séparée des autres par `;`). Une variable inconnue est une erreur du modèle.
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
		return String(value);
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

/** La réponse tapée (LaTeX) est-elle dans l'ensemble ? `undefined` : pas un nombre lisible */
export function isAnswerInEnsemble(answer: string, domain: Domain): boolean | undefined {
	if (answer.trim() === '') return undefined;
	const parsed = parseLatexSafe(answer);
	if (!parsed.ast || parsed.errors.length > 0) return undefined;
	return containsNode(domain, parsed.ast);
}
