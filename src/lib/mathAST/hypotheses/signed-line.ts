/**
 * `avec` fixe le signe de |u| (écart V151, décision de David du 2026-12-07) :
 * `.simplifier sqrt(x^2) avec x ≥ 0` → x, `.dériver abs(x) avec x > 0` → 1.
 *
 * La ligne d'une commande sous hypothèse se calcule sur l'écriture où |u| (et
 * √(u²)) est remplacée par u ou −u quand l'hypothèse fixe le signe de u
 * (`formulaUnderSigns`). Sans hypothèse, ou sans |u| de signe connu, rien ne
 * change. Partagé par la conduite de l'Atelier et le registre, qui doivent
 * répondre la même chose.
 *
 * @module mathAST/hypotheses/signed-line
 */

import type { MathNode } from '../types';
import type { Hypotheses } from './index';
import { formulaUnderSigns } from '../differentiation/local-formula';
import { toCustom } from '../custom-generator';
import { readCommandArguments } from '../cli/core/variable-argument';

// =============================================================================
// Types
// =============================================================================

/** La ligne à calculer, l'expression tapée et celle qu'on calcule à sa place. */
export interface SignedLine {
	readonly line: string;
	readonly typed: string;
	readonly used: string;
}

// =============================================================================
// Constantes
// =============================================================================

/** Les commandes dont l'hypothèse fixe le signe de |u|. */
const SIGN_COMMANDS: ReadonlySet<string> = new Set(['simplify', 'diff']);

/** `.simplifier sqrt(x^2)` → `sqrt(x^2)` : l'argument d'une commande. */
const COMMAND_ARGUMENT = /^\.\S+\s*(.*)$/s;

/** Le début d'une réponse de `.dériver` : `d/dx(`, `d/dt(`. */
const DERIVATIVE_HEAD = /^d\/d[A-Za-z]\(/;

// =============================================================================
// Fonctions
// =============================================================================

/**
 * La ligne `line` (sans son hypothèse) à calculer à la place, |u| remplacée ;
 * `null` si rien ne change. `command` : le nom interne (`simplify`, `diff`) ;
 * `read` : la lecture de l'expression par l'appelant (ses noms de fonctions).
 */
export function lineUnderSigns(
	line: string,
	command: string | undefined,
	hypotheses: Hypotheses,
	read: (expression: string) => MathNode | null
): SignedLine | null {
	if (command === undefined || !SIGN_COMMANDS.has(command)) return null;
	const argument = COMMAND_ARGUMENT.exec(line)?.[1];
	if (argument === undefined) return null;
	// `.dériver abs(t) pour t` : l'expression, sans la variable tapée
	const typedArguments = command === 'diff' ? readCommandArguments('diff', argument) : null;
	const typed = typedArguments?.ok === true ? typedArguments.args.expression : argument;
	if (typed === '' || !line.includes(typed)) return null;
	const ast = read(typed);
	if (ast === null) return null;
	const rewritten = formulaUnderSigns(ast, hypotheses);
	if (rewritten === null) return null;
	const used = toCustom(rewritten);
	return { line: line.replace(typed, used), typed, used };
}

/**
 * La réponse calculée sur l'écriture remplacée dit l'expression TAPÉE :
 * `d/dx(abs(x)) = 1`, jamais `d/dx(x) = 1`.
 */
export function outputWithTypedExpression(output: string, signed: SignedLine): string {
	const head = DERIVATIVE_HEAD.exec(output)?.[0];
	if (head === undefined) return output;
	const from = `${head}${signed.used})`;
	if (!output.startsWith(from)) return output;
	return `${head}${signed.typed})${output.slice(from.length)}`;
}
