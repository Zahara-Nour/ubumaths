/**
 * Expand Command — `.développer`
 *
 * La réponse brute du développement, réduite (chantier `registre-reference`,
 * Q1) : le calcul de `pedagogical-simplify/expand-answer.ts`, le même que
 * l'Atelier. Trois issues : la forme développée (`answer`), une phrase sans
 * réponse (« « 2x+3 » est déjà développée et réduite. » — pas un refus), ou
 * un refus (une équation se résout, elle ne se développe pas).
 */

import { BaseCommand } from './base-command';
import { withSessionValues } from '../core/session-values';
import type { CommandContext, CommandResult } from '../types';
import { expandAnswer, EXPAND_MISSING } from '../../pedagogical-simplify/expand-answer';

// =============================================================================
// Expand Command
// =============================================================================

export class ExpandCommand extends BaseCommand {
	readonly name = 'expand';
	readonly aliases = [] as const;
	readonly description = 'Expand and reduce a mathematical expression';
	readonly usage = 'expand <expression>';
	// Une ligne illisible est refusée par la commande, avec sa phrase
	override readonly requiresAst = false;

	execute(ctx: CommandContext): CommandResult {
		const typed = ctx.input.trim();
		// Tapée seule : un refus, jamais « la dernière expression » du terminal
		if (typed === '') return refusal(EXPAND_MISSING);

		const outcome = expandAnswer(
			ctx.ast ? withSessionValues(ctx.ast, ctx.evalState) : null,
			typed,
			ctx.evalState?.mode === 'decimal'
		);
		switch (outcome.kind) {
			case 'developpee':
				return {
					success: true,
					output: outcome.text,
					ast: outcome.ast,
					answer: outcome.answer,
					...(outcome.under !== undefined && { underCondition: outcome.under })
				};
			case 'inchangee':
				return { success: true, output: outcome.message };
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
