/**
 * Divide Command — `.diviser 17 par 5` (K6 du chantier calculatrice)
 *
 * La division euclidienne de deux entiers naturels : l'égalité du cahier
 * (`17 = 5 × 3 + 2`) en réponse, le quotient et le reste dans la note. Chaque
 * nombre peut être un calcul qui vaut un entier (Q-K6-3). Sans mémoire.
 */

import { BaseCommand } from './base-command';
import { integerRefusal, MAX_INTEGER, readInteger, TOO_LARGE } from './integer-argument';
import { euclideanDivision } from '../../eval/integer-arithmetic';
import type { CommandContext, CommandResult } from '../types';

// Constantes

const FORM = 'Écris deux nombres entiers : diviser 17 par 5.';
const NOT_NATURAL = 'La division euclidienne se fait entre deux nombres entiers positifs.';

/** Le mot qui sépare les deux nombres, entouré d'espaces. */
const BY = /\s+par\s+/;

// Divide Command

export class DivideCommand extends BaseCommand {
	readonly name = 'divide';
	readonly aliases = [] as const;
	readonly description = 'Euclidean division of two natural numbers: divide 17 par 5';
	readonly usage = 'divide <a> par <b>';
	// `17 par 5` ne se lit pas comme une expression : la commande lit `ctx.input`
	override readonly requiresAst = false;

	execute(ctx: CommandContext): CommandResult {
		const parts = ctx.input.trim().split(BY);
		if (parts.length !== 2 || parts.some((part) => part.trim() === '')) {
			return integerRefusal(FORM);
		}
		const [dividend, divisor] = parts.map((part) => readInteger(part, ctx.evalState));
		if (dividend.kind === 'unreadable' || divisor.kind === 'unreadable') {
			return integerRefusal(FORM);
		}
		if (divisor.kind === 'integer' && divisor.value === 0n) {
			return integerRefusal('On ne divise pas par 0.');
		}
		if (
			dividend.kind !== 'integer' ||
			divisor.kind !== 'integer' ||
			dividend.value < 0n ||
			divisor.value < 0n
		) {
			return integerRefusal(NOT_NATURAL);
		}
		if (dividend.value > MAX_INTEGER || divisor.value > MAX_INTEGER) {
			return integerRefusal(TOO_LARGE);
		}

		const a = dividend.value;
		const b = divisor.value;
		const { quotient, remainder } = euclideanDivision(a, b);
		const note = `quotient ${quotient}, reste ${remainder}`;
		return {
			success: true,
			output: `${a} = ${b} × ${quotient} + ${remainder} (${note})`,
			answer: `${a} = ${b} \\times ${quotient} + ${remainder}`,
			note
		};
	}
}
