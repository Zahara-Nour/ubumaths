/**
 * Limit Command — `.limite`
 *
 * La réponse brute d'une limite (chantier `registre-reference`, Q1) : le
 * calcul de `core/limit-answer.ts`, le même que l'Atelier. Trois issues : la
 * VALEUR seule (`answer` : `2`, `+\infty` — Q-L1, David, 2026-11-30 ; la
 * formule `lim x→1 … = 2` est le texte de la ligne), une phrase sans réponse
 * (« Pas de limite en 0 : à gauche -∞, à droite +∞. », « Je ne sais pas
 * calculer cette limite. » — pas un refus), ou un refus.
 *
 * Les fonctions et les suites citées par leur nom, l'ensemble choisi et les
 * étapes restent à l'Atelier (`atelier/limit.ts`).
 */

import { BaseCommand } from './base-command';
import type { CommandContext, CommandResult } from '../types';
import type { MathNode } from '../../types';
import { substitute } from '../../eval/substitute';
import { substituteFunction } from '../../eval/function-bindings';
import { parse } from '../core/pipeline';
import { sequenceLimitAtInfinity } from '../core/session-sequences';
import {
	concludeLimit,
	expressionBody,
	limitLetter,
	LIMIT_UNREADABLE,
	readLimitPoint,
	relationRefusal,
	splitLimitLine,
	typedExpressionRefusal
} from '../core/limit-answer';

// =============================================================================
// Limit Command
// =============================================================================

export class LimitCommand extends BaseCommand {
	readonly name = 'limit';
	readonly aliases = [] as const;
	readonly description = 'Compute a limit (at a point, from one side, at infinity)';
	readonly usage = 'limit <expression> en <point>';
	// La ligne se lit `EXPR en POINT` : pas une expression à elle seule
	override readonly requiresAst = false;

	execute(ctx: CommandContext): CommandResult {
		// Tapée seule : un refus, jamais « la dernière expression » du terminal
		// `.limite u` d'une suite explicite, sans point : en +∞ (phase 0 des suites, question 5)
		const line = splitLimitLine(sequenceLimitAtInfinity(ctx.input, ctx.evalState) ?? ctx.input);
		if (!line.ok) return refusal(line.message);
		const reading = readLimitPoint(line.point);
		if (!reading.ok) return refusal(reading.message);
		const unreadable = typedExpressionRefusal(line.expression);
		if (unreadable !== null) return refusal(unreadable);

		const parserOptions = ctx.evalState
			? { evalState: ctx.evalState, expandFunctions: true }
			: undefined;
		const ast = parse(line.expression, parserOptions).ast;
		if (ast === undefined) return refusal(LIMIT_UNREADABLE);
		const relation = relationRefusal(ast);
		if (relation !== null) return refusal(relation);

		// Les fonctions et les valeurs de la session valent leur définition, comme pour
		// `.integrate` : sans elles, `h(x)` (h(x) = 1/x) était une fonction inconnue,
		// supposée continue — « lim h(x) = h(0) » (revue du 2026-11-30)
		const { point, side, variable } = reading.value;
		const computed = withSessionValues(ast, ctx, variable);
		const letter = limitLetter(computed, variable, reading.pointText, line.expression);
		if (!letter.ok) return refusal(letter.message);

		const conclusion = concludeLimit({
			ast: computed,
			variable: letter.letter,
			letter: letter.letter,
			point,
			side,
			typedSide: side,
			body: expressionBody(ast),
			subject: null
		});
		// Une phrase rend l'expression lue : sans `ast`, le moteur reprendrait sa lecture
		// de toute la ligne, « en 0 » compris
		if (conclusion.kind === 'phrase') return { success: true, output: conclusion.output, ast };
		return {
			success: true,
			output: conclusion.output,
			ast: conclusion.value,
			answer: conclusion.answer
		};
	}
}

// =============================================================================
// Fonctions
// =============================================================================

/**
 * L'expression calculée : les fonctions de la session remplacées par leur
 * définition, ses valeurs par leur nombre — sauf la lettre tapée après `en`.
 */
function withSessionValues(ast: MathNode, ctx: CommandContext, variable: string | null): MathNode {
	const state = ctx.evalState;
	if (state === undefined) return ast;
	let expanded = ast;
	try {
		expanded = substituteFunction(ast, state.functions);
	} catch {
		// Une définition qui ne se compose pas : l'expression telle quelle
	}
	const values = Object.fromEntries([...state.bindings].filter(([name]) => name !== variable));
	return substitute(expanded, values);
}

function refusal(message: string): CommandResult {
	return { success: false, output: '', error: { code: 'INPUT_REFUSED', message } };
}
