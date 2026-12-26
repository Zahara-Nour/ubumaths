/**
 * `f(x) = 0` tapée quand f existe : f est toujours remplacée (décision de
 * David, 2026-12-01 — la ligne n'est PAS lue comme une équation), mais la
 * réponse le dit, avec ce que f valait et la commande pour résoudre
 * (`.résoudre x^2 = 0`, l'ancienne formule). L'élève qui voulait résoudre
 * f(x) = 0 ne perd plus f sans le savoir.
 *
 * Une seule phrase pour le registre (`web-repl-engine.ts`) et l'Atelier
 * (`calcul.ts`, PR « n entier », A-N1).
 */

import type { MathNode } from '../../types';
import { substitute } from '../../eval/substitute';
import { variable } from '../../factory';
import { toCustom } from '../../custom-generator';

// =============================================================================
// Types
// =============================================================================

/** Une fonction telle qu'écrite : ses lettres et sa formule, dans ces lettres. */
export interface WrittenFunction {
	readonly parameters: readonly string[];
	readonly expression: MathNode;
}

// =============================================================================
// Fonctions
// =============================================================================

/**
 * La note d'une fonction remplacée, ou `null` : la même formule (`f(t) = t^2`
 * après `f(x) = x^2`), rien à dire. « Pour résoudre » : pas pour une suite
 * (lettre n) ni une fonction de plusieurs lettres.
 *
 * @example
 * redefinitionNote('f', { parameters: ['x'], expression: x^2 }, { parameters: ['x'], expression: 0 })
 * // 'f est remplacée (elle valait x^2). Pour résoudre : .résoudre x^2 = 0'
 */
export function redefinitionNote(
	name: string,
	before: WrittenFunction,
	after: WrittenFunction
): string | null {
	const [parameter] = after.parameters;
	// `f(t) = t^2` après `f(x) = x^2` : la même fonction, rien à dire
	const renamed =
		before.parameters.length === 1 && after.parameters.length === 1
			? substitute(before.expression, { [before.parameters[0]]: variable(parameter) })
			: before.expression;
	if (toCustom(renamed) === toCustom(after.expression)) return null;
	const replaced = `${name} est remplacée (elle valait ${toCustom(before.expression)}).`;
	// L'équation que l'élève voulait peut-être : l'ANCIENNE formule = ce qu'il a tapé
	// (`.résoudre f(x) = 0` répondrait ℝ, f vaut déjà 0) ; pas pour une suite ni
	// une fonction de plusieurs lettres
	const solvable =
		before.parameters.length === 1 && after.parameters.length === 1 && parameter !== 'n';
	return solvable
		? `${replaced} Pour résoudre : .résoudre ${toCustom(renamed)} = ${toCustom(after.expression)}`
		: replaced;
}
