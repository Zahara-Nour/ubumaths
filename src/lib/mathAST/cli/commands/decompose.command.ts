/**
 * Decompose Command — `.décomposer 360` (K6 du chantier calculatrice)
 *
 * La décomposition d'un entier en produit de facteurs premiers : `2^{3} \times
 * 3^{2} \times 5`. Un nombre premier se rend lui-même, avec la note qui le dit ;
 * 1 rend une phrase. Le nombre peut être un calcul qui vaut un entier (Q-K6-3).
 * Sans mémoire.
 */

import { BaseCommand } from './base-command';
import { integerRefusal, MAX_INTEGER, readInteger, TOO_LARGE } from './integer-argument';
import { primeFactorization, type PrimePower } from '../../eval/integer-arithmetic';
import type { CommandContext, CommandResult } from '../types';

// Constantes

const FORM = 'Écris un nombre entier : décomposer 360.';
const NOT_NATURAL = 'Seul un nombre entier positif, 1 ou plus, se décompose en facteurs premiers.';

// Decompose Command

export class DecomposeCommand extends BaseCommand {
	readonly name = 'decompose';
	readonly aliases = [] as const;
	readonly description = 'Prime factorization of a natural number';
	readonly usage = 'decompose <n>';
	// La commande lit `ctx.input` : son refus dit la forme attendue
	override readonly requiresAst = false;

	execute(ctx: CommandContext): CommandResult {
		const typed = ctx.input.trim();
		if (typed === '') return integerRefusal(FORM);
		const reading = readInteger(typed, ctx.evalState);
		if (reading.kind === 'unreadable') return integerRefusal(FORM);
		if (reading.kind !== 'integer' || reading.value < 1n) return integerRefusal(NOT_NATURAL);
		if (reading.value > MAX_INTEGER) return integerRefusal(TOO_LARGE);

		const n = reading.value;
		if (n === 1n) return { success: true, output: '1 n’a pas de facteur premier.' };
		const factors = primeFactorization(n);
		const answer = factors.map(latexOf).join(' \\times ');
		if (factors.length === 1 && factors[0].exponent === 1) {
			const note = `${n} est un nombre premier.`;
			return { success: true, output: `${n} (${note})`, answer, note };
		}
		return { success: true, output: factors.map(textOf).join(' × '), answer };
	}
}

// Fonctions

function latexOf({ prime, exponent }: PrimePower): string {
	return exponent === 1 ? `${prime}` : `${prime}^{${exponent}}`;
}

function textOf({ prime, exponent }: PrimePower): string {
	return exponent === 1 ? `${prime}` : `${prime}^${exponent}`;
}
