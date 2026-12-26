/**
 * Le pilote de la valeur garantie : encadrer une expression à 256 bits, et, tant que
 * l'encadrement ne tranche pas (le dernier chiffre affiché, une partie entière), recommencer
 * avec deux fois plus de bits, jusqu'à 4 096 bits ou la fin du temps donné.
 *
 * Décision de David (2026-12-06, PR 2 de `ecarts-mathast-refus-valeurs`) : une valeur approchée
 * est juste au dernier chiffre affiché ; ce qui reste indécis est refusé, jamais deviné.
 *
 * @module mathAST/eval/enclosure/guaranteed
 */

import type { MathNode } from '../../types';
import { OutOfRange } from './binary';
import { OutOfTime, Undecided, type Enclosure, type UndecidedReason } from './arithmetic';
import { encloseNode, type ExactValue } from './enclosure';

// =============================================================================
// Types
// =============================================================================

/**
 * - `decided` : la valeur tranchée ;
 * - `unsupported` : l'expression ne s'encadre pas (variable, fonction inconnue, hors du domaine,
 *   hors des exposants représentables) — l'appelant garde son chemin d'avant ;
 * - `undecided` : encadrée, mais trop large pour trancher au plafond (`reason` : une valeur, ou
 *   une partie entière) ; `enclosure`, le dernier encadrement obtenu.
 */
export type Guaranteed<T> =
	| { readonly status: 'decided'; readonly value: T }
	| { readonly status: 'unsupported' }
	| {
			readonly status: 'undecided';
			readonly reason: UndecidedReason;
			readonly enclosure: Enclosure | null;
	  };

// =============================================================================
// Constantes
// =============================================================================

/** Les précisions essayées, en bits : 77 chiffres d'abord, 1 233 au plus. */
const PRECISIONS = [256, 512, 1024, 2048, 4096];

/** Le temps donné à une valeur (ms) : au-delà, elle reste indécise. */
const TIME_BUDGET_MS = 250;

// =============================================================================
// Fonctions
// =============================================================================

/**
 * La valeur garantie d'une expression : `decide` lit un encadrement et rend la valeur s'il la
 * tranche, `null` sinon (on recommence avec plus de bits). `exact` donne la valeur d'une
 * sous-expression que l'encadrement ne connaît pas (`binom`, `gcd`, `mod`…), si elle en a une.
 */
export function guaranteed<T>(
	node: MathNode,
	decide: (enclosure: Enclosure) => T | null,
	exact?: ExactValue
): Guaranteed<T> {
	const deadline = Date.now() + TIME_BUDGET_MS;
	let reason: UndecidedReason = 'value';
	let last: Enclosure | null = null;
	for (const p of PRECISIONS) {
		let enclosure: Enclosure | null;
		try {
			enclosure = encloseNode(node, { p, deadline }, exact);
		} catch (error) {
			if (error instanceof Undecided) {
				reason = error.reason;
				continue;
			}
			if (error instanceof OutOfTime) break;
			if (error instanceof OutOfRange) return { status: 'unsupported' };
			throw error;
		}
		if (enclosure === null) return { status: 'unsupported' };
		last = enclosure;
		reason = 'value';
		const value = decide(enclosure);
		if (value !== null) return { status: 'decided', value };
		if (Date.now() > deadline) break;
	}
	return { status: 'undecided', reason, enclosure: last };
}
