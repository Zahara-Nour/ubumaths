/**
 * Reciprocal Command — `.réciproque`
 *
 * La réponse brute d'une réciproque (chantier `registre-reference`, Q1) : le
 * calcul de `core/reciprocal-answer.ts`, le même que l'Atelier. La réponse
 * dit la formule ET ses deux ensembles, départ → arrivée (Q-R1, David,
 * 2026-11-30) : `.réciproque 2x+3` → `(x−3)/2, ℝ → ℝ`. Une fonction de la
 * session citée par son nom garde son nom : `.def f(x) = 2x+3` puis
 * `.réciproque f` → `f⁻¹(x) = (x−3)/2, ℝ → ℝ`.
 *
 * Pas bijective, pas su calculer, constante : un refus, comme dans l'Atelier.
 * Les cartes `f⁻¹`, les curseurs et les étapes restent à l'Atelier
 * (`atelier/reciprocal.ts`) ; le registre ne range aucune réciproque.
 */

import { BaseCommand } from './base-command';
import type { CommandContext, CommandResult } from '../types';
import type { MathNode } from '../../types';
import { substitute } from '../../eval/substitute';
import { substituteFunction } from '../../eval/function-bindings';
import { parse } from '../core/pipeline';
import { getFunction } from '../core/eval-state';
import { intervalWord } from '../core/interval-words';
import { typedExpressionRefusal } from '../core/limit-answer';
import { NOT_BIJECTIVE } from '../core/context-reciprocals';
import {
	reciprocalLineRefusal,
	reciprocalOfExpression,
	reciprocalOfNamedFunction,
	typedVariable,
	type ReciprocalConclusion
} from '../core/reciprocal-answer';

// =============================================================================
// Constantes
// =============================================================================

/** `f`, `f(x)`, `u_1(t)` : une fonction citée par son nom, seule. */
const NAMED = /^([A-Za-z](?:_\d+)?)\s*(?:\(\s*([A-Za-z])\s*\))?$/;

// =============================================================================
// Reciprocal Command
// =============================================================================

export class ReciprocalCommand extends BaseCommand {
	readonly name = 'reciprocal';
	readonly aliases = [] as const;
	readonly description = 'Compute the inverse function (on an interval: sur …)';
	readonly usage = 'reciprocal <expression | function> [sur <interval>]';
	// La ligne se lit `EXPR sur I` : pas une expression à elle seule
	override readonly requiresAst = false;

	execute(ctx: CommandContext): CommandResult {
		// Tapée seule : un refus, jamais « la dernière expression » du terminal
		const word = intervalWord(ctx.input.trim(), 'detect');
		const body = (word === null ? ctx.input : word.before).trim();
		const on = word === null ? undefined : word.after.trim();
		const missing = reciprocalLineRefusal(body);
		if (missing !== null) return refusal(missing);

		const several = this.severalVariablesRefusal(body, ctx);
		if (several !== null) return refusal(several);
		const named = this.namedFunction(body, ctx);
		if (named !== null) {
			return resultOf(reciprocalOfNamedFunction(named.name, named.definition, named.letter, on));
		}

		const unreadable = typedExpressionRefusal(body);
		if (unreadable !== null) return refusal(unreadable);
		const parserOptions = ctx.evalState ? { evalState: ctx.evalState } : undefined;
		const ast = parse(body, parserOptions).ast;
		if (ast === undefined) return refusal(`Je n'ai pas su lire « ${body} ».`);
		// La variable se lit sur ce qui est tapé : une valeur de la session ne la remplace pas
		const computed = withSessionValues(ast, ctx, typedVariable(ast));
		return resultOf(reciprocalOfExpression(computed, on, body));
	}

	/**
	 * `f` ou `f(x)` pour f définie à plusieurs variables (`.def f(x,y) = x+y`) :
	 * un refus (Q-R7, David, 2026-11-30), jamais la lettre f lue comme une variable.
	 */
	private severalVariablesRefusal(body: string, ctx: CommandContext): string | null {
		const match = NAMED.exec(body);
		if (match === null || ctx.evalState === undefined) return null;
		const count = getFunction(ctx.evalState, match[1])?.parameters.length ?? 1;
		if (count < 2) return null;
		const said = count === 2 ? 'deux' : String(count);
		return `${match[1]} a ${said} variables : une réciproque se cherche pour une fonction d'une seule variable.`;
	}

	/** La fonction de la session que la ligne cite par son nom (`f`, `f(x)`), ou `null`. */
	private namedFunction(
		body: string,
		ctx: CommandContext
	): { readonly name: string; readonly definition: MathNode; readonly letter: string } | null {
		const match = NAMED.exec(body);
		if (match === null || ctx.evalState === undefined) return null;
		const [, name, argument] = match;
		const definition = getFunction(ctx.evalState, name);
		if (definition === undefined || definition.parameters.length !== 1) return null;
		const letter = definition.parameters[0];
		// `f(t)` pour f définie en x : une expression, pas la fonction elle-même
		if (argument !== undefined && argument !== letter) return null;
		return { name, definition: withSessionValues(definition.expression, ctx, letter), letter };
	}
}

// =============================================================================
// Fonctions
// =============================================================================

/**
 * L'expression calculée : les fonctions de la session remplacées par leur
 * définition, ses valeurs par leur nombre — sauf la lettre de la fonction.
 */
function withSessionValues(ast: MathNode, ctx: CommandContext, letter: string): MathNode {
	const state = ctx.evalState;
	if (state === undefined) return ast;
	let expanded = ast;
	try {
		expanded = substituteFunction(ast, state.functions);
	} catch {
		// Une définition qui ne se compose pas : l'expression telle quelle
	}
	const values = Object.fromEntries([...state.bindings].filter(([name]) => name !== letter));
	return substitute(expanded, values);
}

function resultOf(conclusion: ReciprocalConclusion): CommandResult {
	if (!conclusion.ok) return refusal(conclusion.message, conclusion.formulas === true);
	return {
		success: true,
		output: conclusion.output,
		ast: conclusion.expression,
		answer: conclusion.answer,
		steps: conclusion.steps
	};
}

function refusal(message: string, formulas = false): CommandResult {
	return {
		success: false,
		output: '',
		error: { code: formulas ? NOT_BIJECTIVE : 'INPUT_REFUSED', message }
	};
}
