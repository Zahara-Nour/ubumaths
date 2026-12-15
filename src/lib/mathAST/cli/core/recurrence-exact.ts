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
import { extractExactRational, numericNode, rationalToNode } from '../../common/numeric';
import { evaluate } from '../../eval/evaluate';
import { substitute } from '../../eval/substitute';
import { multiply, number, opposite, power } from '../../factory';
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
// Constantes
// =============================================================================

/**
 * V160 : au-delà d'un flottant, le terme exact se calcule jusqu'à 20 000
 * chiffres (`u(16)` de `u(n)^2` depuis 2 en a 19 729, calculé en quelques
 * millisecondes) ; au-delà, « trop grand pour être calculé ».
 */
export const MAX_LARGE_TERM_CHARACTERS = 20_000;

/** Les chiffres significatifs d'un terme approché, comme les autres (`toPrecision(15)`). */
const SIGNIFICANT_DIGITS = 15n;

/** Une croissance d'au moins ×1,5 par terme se prolonge pour prévoir le suivant. */
const GROWTH = 1.5;

/** La prévision doit dépasser la borne de 20 % pour arrêter : « sûrement ». */
const MARGIN = 1.2;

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
export function exactRecurrenceTerm(
	recurrence: ExactRecurrence,
	rank: number,
	maxCharacters: number = MAX_EXACT_CHARACTERS
): Rational | null {
	let n = recurrence.firstIndex;
	for (const value of exactRecurrenceTerms(recurrence, maxCharacters)) {
		// `>=` : un rang avant le premier rend le premier terme, comme avant le générateur
		if (n >= rank) return value;
		n++;
	}
	return null;
}

/**
 * Les termes exacts, du premier au dernier qui s'écrit (K10b : `.seuil` et
 * `.somme` les lisent en une seule passe, sans recommencer à chaque rang) :
 * le générateur s'arrête au premier terme sans fraction lisible.
 */
export function* exactRecurrenceTerms(
	recurrence: ExactRecurrence,
	maxCharacters: number = MAX_EXACT_CHARACTERS
): Generator<Rational, void, void> {
	const { step, indexName, previousName, firstIndex, firstTerm } = recurrence;
	let value = readable(firstTerm, maxCharacters);
	let previousSize = 0;
	for (let n = firstIndex; value !== null; n++) {
		yield value;
		// Une taille qui se multiplie (`u(n)^2/3`) : le terme suivant dépassera
		// sûrement la borne — on s'arrête AVANT de le calculer, il coûterait cher
		const size = sizeOf(value);
		if (
			previousSize > 0 &&
			size >= GROWTH * previousSize &&
			size * (size / previousSize) > maxCharacters * MARGIN
		) {
			return;
		}
		previousSize = size;
		value = readable(
			substitute(step, { [indexName]: number(String(n)), [previousName]: rationalToNode(value) }),
			maxCharacters
		);
	}
}

/** Les chiffres d'une fraction, numérateur et dénominateur. */
export function sizeOf(value: Rational): number {
	return value.n.toString().length + (value.d === 1n ? 0 : value.d.toString().length);
}

/**
 * V160 : un terme qu'un flottant ne tient plus (`u(n+1) = u(n)^2`, `u(0) = 2` :
 * `u(12)` a 1 234 chiffres). `overflow` : le flottant est parti à l'infini ;
 * sinon il n'est pas un nombre (`NaN`). Le terme exact se calcule encore tant
 * que ses termes ont au plus `MAX_LARGE_TERM_CHARACTERS` chiffres, et se montre
 * en valeur approchée (15 chiffres significatifs, comme les autres) ; au-delà,
 * « trop grand pour être calculé » — jamais « la suite diverge ».
 */
export function termBeyondFloat(
	recurrence: ExactRecurrence | null,
	name: string,
	rank: number,
	overflow: boolean
):
	| { readonly ok: true; readonly node: MathNode }
	| { readonly ok: false; readonly message: string } {
	if (!overflow) return { ok: false, message: notRealTermMessage(name, rank) };
	const exact =
		recurrence === null ? null : exactRecurrenceTerm(recurrence, rank, MAX_LARGE_TERM_CHARACTERS);
	return exact === null
		? { ok: false, message: tooLargeTermMessage(name, rank) }
		: { ok: true, node: scientificNode(exact) };
}

/** Un terme qu'aucun calcul ne tient plus. */
export function tooLargeTermMessage(name: string, rank: number): string {
	return `${name}(${rank}) est trop grand pour être calculé.`;
}

/** Un terme qui n'est pas un nombre réel (`√` d'un négatif en chemin). */
export function notRealTermMessage(name: string, rank: number): string {
	return `${name}(${rank}) ne se calcule pas : un des termes jusqu'à lui n'est pas un nombre réel.`;
}

/**
 * Une fraction en écriture scientifique à 15 chiffres significatifs, arrondie
 * au plus proche : 2^4096 → `1.04438888141315 · 10^1233`.
 */
export function scientificNode(value: Rational): MathNode {
	const negative = value.n < 0n !== value.d < 0n;
	const numerator = value.n < 0n ? -value.n : value.n;
	const denominator = value.d < 0n ? -value.d : value.d;
	// L'exposant, à un près d'après le nombre de chiffres, puis ajusté
	let exponent = numerator.toString().length - denominator.toString().length;
	let digits = scaledDigits(numerator, denominator, exponent);
	if (digits < 10n ** (SIGNIFICANT_DIGITS - 1n)) {
		exponent -= 1;
		digits = scaledDigits(numerator, denominator, exponent);
	}
	if (digits >= 10n ** SIGNIFICANT_DIGITS) {
		exponent += 1;
		digits = scaledDigits(numerator, denominator, exponent);
	}
	const written = digits.toString();
	const fraction = written.slice(1).replace(/0+$/, '');
	const mantissa = number(`${written[0]}${fraction === '' ? '' : `.${fraction}`}`);
	// L'écriture de `approximationNode` (`isScientificNotation`) : montrée telle quelle
	const scientific = multiply(
		mantissa,
		power(number('10'), numericNode(String(exponent))),
		'cross'
	);
	return negative ? opposite(scientific) : scientific;
}

/** n/d · 10^(14 − exposant), arrondi au plus proche : les 15 chiffres significatifs. */
function scaledDigits(numerator: bigint, denominator: bigint, exponent: number): bigint {
	const shift = BigInt(Number(SIGNIFICANT_DIGITS) - 1 - exponent);
	const [top, bottom] =
		shift >= 0n
			? [numerator * 10n ** shift, denominator]
			: [numerator, denominator * 10n ** -shift];
	return (2n * top + bottom) / (2n * bottom);
}

/**
 * Le rationnel exact d'une expression sans lettre, s'il est assez court pour
 * être lu. L'évaluateur du moteur dit lui-même s'il a arrondi (`exact`), comme
 * pour la valeur exacte du grapheur (`grapheur/exact.ts`).
 */
export function readable(node: MathNode, maxCharacters: number): Rational | null {
	let value: Rational | null;
	try {
		const result = evaluate(node);
		if (result.status !== 'value' || !result.exact) return null;
		value = extractExactRational(result.node);
	} catch {
		return null;
	}
	if (value === null || value.d === 0n) return null;
	return sizeOf(value) > maxCharacters ? null : value;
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
