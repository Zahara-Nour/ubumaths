/**
 * Le terme EXACT d'une suite récurrente (écart V159, chantier
 * `registre-reference`) : `u(n+1) = 2u(n)`, `u(0) = 1` → `u(60)` vaut
 * 1152921504606846976, pas le flottant 1152921504606850000 ; `u(n+1) = u(n)/3`
 * → `u(2)` vaut 1/9, pas 0,111111111111111.
 *
 * L'itération se fait en fractions tant que chaque terme est un rationnel
 * lisible ; dès qu'un terme n'a pas d'écriture exacte courte (`√`, `ln`, ou
 * plus de 1 000 caractères — la règle des grandes fractions,
 * `MAX_EXACT_CHARACTERS`), l'appelant garde sa valeur approchée, dite « ≈ ».
 * Partagé par le registre (`session-sequences.ts`) et l'Atelier (`engine.ts`).
 */

import type { MathNode } from '../../types';
import type { Rational } from '../../normal/types';
import { extractExactRational, rationalToNode } from '../../common/numeric';
import { evaluate } from '../../eval/evaluate';
import { substitute } from '../../eval/substitute';
import { number, opposite } from '../../factory';
import { isNumber } from '../../guards';
import { findNodes } from '../../transforms';
import { MAX_EXACT_CHARACTERS } from '../exact-size';

// =============================================================================
// Types
// =============================================================================

/** Ce qu'il faut pour itérer : le corps, et les noms du rang et du terme précédent. */
export interface ExactRecurrence {
	/** Le corps, où ne restent que le rang et le terme précédent */
	readonly step: MathNode;
	readonly indexName: string;
	readonly previousName: string;
	readonly firstIndex: number;
	readonly firstTerm: MathNode;
}

// =============================================================================
// Fonctions
// =============================================================================

/**
 * Le terme de rang `rank` en fraction exacte, ou `null` s'il n'en a pas de
 * lisible (un terme irrationnel, ou trop long, sur le chemin).
 *
 * @example
 * exactRecurrenceTerm({ step: 2·prev, firstTerm: 1, firstIndex: 0, … }, 60) // 1152921504606846976
 * exactRecurrenceTerm({ step: √(prev+2), … }, 3)                            // null
 */
export function exactRecurrenceTerm(recurrence: ExactRecurrence, rank: number): Rational | null {
	const { step, indexName, previousName, firstIndex, firstTerm } = recurrence;
	let value = readable(firstTerm);
	for (let n = firstIndex; value !== null && n < rank; n++) {
		value = readable(
			substitute(step, { [indexName]: number(String(n)), [previousName]: rationalToNode(value) })
		);
	}
	return value;
}

/**
 * Le rationnel exact d'une expression sans lettre, s'il est assez court pour
 * être lu. L'évaluateur du moteur dit lui-même s'il a arrondi (`exact`), comme
 * pour la valeur exacte du grapheur (`grapheur/exact.ts`).
 */
function readable(node: MathNode): Rational | null {
	let value: Rational | null;
	try {
		const result = evaluate(node);
		if (result.status !== 'value' || !result.exact) return null;
		value = extractExactRational(result.node);
	} catch {
		return null;
	}
	if (value === null || value.d === 0n) return null;
	const characters = value.n.toString().length + (value.d === 1n ? 0 : value.d.toString().length);
	return characters > MAX_EXACT_CHARACTERS ? null : value;
}

/** Une des écritures porte-t-elle un nombre à virgule (`0,5u(n)+3`) ? */
export function writesDecimal(...nodes: readonly MathNode[]): boolean {
	return nodes.some(
		(node) => findNodes(node, (n) => isNumber(n) && /[.,]/.test(n.value)).length > 0
	);
}

/**
 * Le terme exact en nœud : une fraction (`1/9`), ou le nombre à virgule quand
 * la suite est écrite avec des décimaux et que le terme en est un (`5,90625`,
 * pas 189/32).
 */
export function exactTermNode(value: Rational, decimalWritten: boolean): MathNode {
	return (decimalWritten ? decimalNode(value) : null) ?? rationalToNode(value);
}

/** L'écriture décimale EXACTE d'une fraction, si elle en a une (dénominateur 2ᵃ·5ᵇ). */
function decimalNode(value: Rational): MathNode | null {
	if (value.d === 1n) return null;
	let rest = value.d;
	let places = 0;
	let scale = 1n;
	while (rest % 10n === 0n) [rest, places] = [rest / 10n, places + 1];
	while (rest % 2n === 0n) [rest, scale, places] = [rest / 2n, scale * 5n, places + 1];
	while (rest % 5n === 0n) [rest, scale, places] = [rest / 5n, scale * 2n, places + 1];
	if (rest !== 1n) return null;
	const negative = value.n < 0n;
	const digits = ((negative ? -value.n : value.n) * scale).toString().padStart(places + 1, '0');
	const written = number(`${digits.slice(0, -places)}.${digits.slice(-places)}`);
	return negative ? opposite(written) : written;
}
