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
import { parse } from '../core/pipeline';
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
		const line = splitLimitLine(ctx.input);
		if (!line.ok) return refusal(line.message);
		const reading = readLimitPoint(line.point);
		if (!reading.ok) return refusal(reading.message);
		const unreadable = typedExpressionRefusal(line.expression);
		if (unreadable !== null) return refusal(unreadable);

		const ast = parse(line.expression).ast;
		if (ast === undefined) return refusal(LIMIT_UNREADABLE);
		const relation = relationRefusal(ast);
		if (relation !== null) return refusal(relation);

		const { point, side, variable } = reading.value;
		const letter = limitLetter(ast, variable, reading.pointText, line.expression);
		if (!letter.ok) return refusal(letter.message);

		const conclusion = concludeLimit({
			ast,
			variable: letter.letter,
			letter: letter.letter,
			point,
			side,
			typedSide: side,
			body: expressionBody(ast),
			subject: null
		});
		if (conclusion.kind === 'phrase') return { success: true, output: conclusion.output };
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

function refusal(message: string): CommandResult {
	return { success: false, output: '', error: { code: 'INPUT_REFUSED', message } };
}
