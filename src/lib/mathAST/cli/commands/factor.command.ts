/**
 * Factor Command — `.factoriser`
 *
 * La réponse brute de la factorisation (chantier `registre-reference`, Q1) :
 * le calcul de `pedagogical-simplify/factor-answer.ts`, le même que l'Atelier.
 * Trois issues : la forme factorisée (`answer`), une phrase sans réponse
 * (« Je ne sais pas factoriser « x^2+1 ». » — la commande a tourné, ce n'est
 * pas un refus), ou un refus.
 */

import { BaseCommand } from './base-command';
import { withSessionValues } from '../core/session-values';
import type { CommandContext, CommandResult } from '../types';
import { factorAnswer, FACTOR_MISSING } from '../../pedagogical-simplify/factor-answer';

// =============================================================================
// Factor Command
// =============================================================================

export class FactorCommand extends BaseCommand {
	readonly name = 'factor';
	readonly aliases = [] as const;
	readonly description = 'Factor a mathematical expression';
	readonly usage = 'factor <expression>';
	// Une ligne illisible est refusée par la commande, avec sa phrase
	override readonly requiresAst = false;

	execute(ctx: CommandContext): CommandResult {
		const typed = ctx.input.trim();
		// Tapée seule : un refus, jamais « la dernière expression » du terminal
		if (typed === '') return refusal(FACTOR_MISSING);

		const outcome = factorAnswer(ctx.ast ? withSessionValues(ctx.ast, ctx.evalState) : null, typed);
		switch (outcome.kind) {
			case 'factorisee':
				return {
					success: true,
					output: outcome.text,
					ast: outcome.ast,
					answer: outcome.answer,
					...(outcome.condition !== undefined && { underCondition: outcome.condition.under })
				};
			case 'inchangee':
				return {
					success: true,
					output: outcome.message,
					...(outcome.condition !== undefined && { underCondition: outcome.condition.under })
				};
			case 'illisible':
				return refusal(outcome.message);
		}
	}
}

// =============================================================================
// Fonctions
// =============================================================================

function refusal(message: string): CommandResult {
	return { success: false, output: '', error: { code: 'INPUT_REFUSED', message } };
}
