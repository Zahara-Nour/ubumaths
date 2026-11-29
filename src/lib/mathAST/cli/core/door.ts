/**
 * La porte du registre des commandes (ADR 0046).
 *
 * Le registre parle la **langue interne** : point décimal, virgule
 * séparatrice. Un humain tape et lit la **langue de saisie** : virgule
 * décimale, « ; » entre les arguments d'un appel. La porte traduit dans les
 * deux sens, et elle seule : ni une commande, ni un outil.
 *
 * - `readTyped` : la ligne tapée → la langue interne, ou le refus à dire ;
 * - `writeTyped` : la réponse du registre → l'écriture française.
 *
 * Le « ; » d'une commande (`dans [0 ; 1]`, `en a=1 ; b=2`, `.diff x^2 ; t`) est
 * sa ponctuation : il n'est pas traduit (Q-F1, David, 2026-11-29).
 *
 * @module cli/core/door
 */

import type { ReplExecutionResult } from '../web/types';
import {
	commaRefusal,
	decimalCommaInput,
	decimalCommaLatex,
	decimalCommaProse,
	decimalCommaText
} from './decimal-comma';
import type { TypedLine } from './typed-line';

// =============================================================================
// Constantes
// =============================================================================

/** Les commandes de séries : `12,15,9` y reçoit sa forme corrigée (`12 ; 15 ; 9`). */
const SERIES_COMMAND = /^\s*\.(?:stats|linreg)(?:\s|$)/i;

// =============================================================================
// Fonctions
// =============================================================================

/**
 * La ligne tapée, en langue interne.
 *
 * @example
 * readTyped('.solve 2x = 0,6')  // { ok: true, text: '.solve 2x = 0.6' }
 * readTyped('max(1,5 ; 2)')     // { ok: true, text: 'max(1.5 , 2)' }
 * readTyped('.stats 1,2,3')     // { ok: false, message: 'Pour séparer des valeurs, …' }
 */
export function readTyped(line: string): TypedLine {
	const refused = commaRefusal(line, line.trim(), { series: SERIES_COMMAND.test(line) });
	if (refused !== null) return { ok: false, message: refused };
	return { ok: true, text: decimalCommaInput(line) };
}

/**
 * La réponse du registre, décimaux écrits à la française (`0,5`, `0{,}5`).
 *
 * L'arbre (`ast`, `quantityAst`) n'est pas une écriture : il ne change pas.
 */
export function writeTyped(result: ReplExecutionResult): ReplExecutionResult {
	const latex = (value: string | undefined) =>
		value === undefined ? undefined : decimalCommaLatex(value);
	const written = {
		latex: latex(result.latex),
		answer: latex(result.answer),
		decimal: latex(result.decimal),
		approximateLatex: latex(result.approximateLatex),
		exactLatex: latex(result.exactLatex)
	};
	return {
		...result,
		output: result.success ? decimalCommaText(result.output) : decimalCommaProse(result.output),
		...Object.fromEntries(Object.entries(written).filter(([, value]) => value !== undefined)),
		...(result.error !== undefined && {
			error: { ...result.error, message: decimalCommaProse(result.error.message) }
		})
	};
}
