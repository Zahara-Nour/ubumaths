/**
 * La valeur approchée d'un résultat exact — le bouton ≈ de la vue Calcul.
 *
 * Décisions de David (2026-10-11, `docs/archive/wip/atelier-cas-phase0.md`, PR 2) :
 * - **4 décimales**, zéros compris : `\approx 5.0990` ;
 * - une valeur dont l'écriture décimale tient dans l'arrondi s'écrit avec
 *   **=**, sans zéros inutiles : 1/4 → `= 0.25` ;
 * - **rien** pour un résultat déjà entier ou décimal, ni pour une expression
 *   littérale.
 *
 * ⚠️ « Exacte » se décide sur le RATIONNEL, jamais à une tolérance près : un
 * seuil relatif écrivait `= 485165195.4098` pour e²⁰ (revue).
 *
 * Hors de [10⁻⁶ ; 10⁹[, la **notation scientifique** du collège, 4 décimales sur la
 * mantisse : `\approx 8.7700 \times 10^{9}` (décisions a, b, c de David, 2026-10-12,
 * `docs/wip/mode-decimal-progress.md`). Un entier exact s'écrit en entier jusqu'à 15
 * chiffres. Mantisse et exposant se calculent sur la FRACTION exacte, jamais sur un
 * flottant : `0.3^{1000}` vaut 1,3221 × 10⁻⁵²³, hors de portée d'un flottant, et
 * 2⁶⁴ s'écrivait `18446744073709552000` (chiffres du flottant, faux).
 *
 * Le point décimal reste un point : la vue Calcul écrit la virgule à la
 * française à son point de passage (`decimal-comma.ts`), comme pour le reste.
 *
 * @module mathAST/cli/approximation
 */

import type { MathNode } from '../types';
import type { Rational } from '../normal/types';
import {
	isFunction,
	isMultiplication,
	isNumber,
	isOpposite,
	isSuperscript,
	isUnit
} from '../guards';
import { multiply, number, opposite, power } from '../factory';
import { findNodes } from '../transforms';
import { getVariables } from '../eval/substitute';
import {
	evaluateNodeToRational,
	evaluateNodeToRationalExactly,
	evaluateNodeToRationalWithError,
	exactRationalOrNull
} from '../eval/evaluate';
import {
	containsZero,
	decimalScaled,
	guaranteed,
	isPoint,
	magnitude,
	toFraction,
	type Enclosure
} from '../eval/enclosure';
import { addReduced, floatToRational, mulReduced, subReduced } from '../normal/rational';

// =============================================================================
// Types
// =============================================================================

/** Une valeur écrite en décimal, et si cette écriture est exacte. */
export interface ApproximateDigits {
	/** Le nombre décimal, ou la mantisse en notation scientifique, signe compris : `-8.7700`. */
	readonly digits: string;
	/** La puissance de 10 de la notation scientifique (`8.7700 × 10⁹` : 9), `null` sinon. */
	readonly exponent: number | null;
	readonly exact: boolean;
}

// =============================================================================
// Constantes
// =============================================================================

/** Le nombre de décimales de la valeur approchée (décision de David). */
const PLACES = 4;
const SCALE = 10n ** BigInt(PLACES);

/**
 * À partir de 10⁹, la notation scientifique : 4 décimales demanderaient plus de
 * chiffres qu'un flottant n'en porte (une fonction transcendante y entre par son
 * flottant), et la mantisse n'en montre que 5.
 */
const SCIENTIFIC_FROM = 10n ** 9n;

/**
 * La pleine précision (K0 du chantier calculatrice, Q5 de David, 2026-12-02 :
 * « le registre calcule toujours la valeur approchée avec le plus de décimales
 * possible, c'est l'outil qui s'adapte ») : 15 chiffres significatifs, ce
 * qu'un flottant porte sans mentir.
 */
const FULL_SIGNIFICANT = 15;

/** 1, en rationnel. */
const ONE: Rational = { n: 1n, d: 1n };

/** Sous 10⁻⁶ (10⁶ × valeur < 1), la notation scientifique. */
const SCIENTIFIC_BELOW_INVERSE = 10n ** 6n;

/** Un entier exact plus petit s'écrit en entier, sans `≈` (décision b : 15 chiffres). */
const WHOLE_BELOW = 10n ** 15n;

// =============================================================================
// Fonctions
// =============================================================================

/** Un nombre écrit tel quel (`3`, `2.5`, `-3`) : sa valeur approchée n'apprend rien. */
export function isWrittenNumber(node: MathNode): boolean {
	return isNumber(node) || (isOpposite(node) && isNumber(node.operand));
}

/** Un nombre écrit d'au plus 15 chiffres significatifs : ce qu'un flottant porte sans mentir. */
export function isFloatWriting(node: MathNode): boolean {
	if (!isWrittenNumber(node)) return false;
	const written = isNumber(node)
		? node.value
		: isOpposite(node) && isNumber(node.operand)
			? node.operand.value
			: '';
	return written.replace(/[.,]/, '').replace(/^0+/, '').length <= 15;
}

/** Les zéros inutiles d'une écriture décimale retirés : `0.2500` → `0.25`, `3.0000` → `3`. */
function withoutTrailingZeros(digits: string): string {
	return digits.includes('.') ? digits.replace(/\.?0+$/, '') : digits;
}

/** La valeur rationnelle d'une expression sans variable ni unité, ou `null`. */
function rationalOf(node: MathNode): Rational | null {
	if (getVariables(node).size > 0) return null;
	// L'arbre d'une grandeur a perdu le sens de son unité : pas de valeur approchée
	if (findNodes(node, isUnit).length > 0) return null;
	try {
		const { n, d } = evaluateNodeToRational(node);
		if (d === 0n) return null;
		return d < 0n ? { n: -n, d: -d } : { n, d };
	} catch {
		return null;
	}
}

/** `q` dix-millièmes (par défaut), écrits avec leurs 4 décimales : `-14142` → `-1.4142`. */
function withPlaces(q: bigint, places = PLACES): string {
	const scale = 10n ** BigInt(places);
	const size = q < 0n ? -q : q;
	const units = (size / scale).toString();
	const decimals = (size % scale).toString().padStart(places, '0');
	return `${q < 0n ? '-' : ''}${units}.${decimals}`;
}

/** Le nombre de bits d'un entier positif. */
function bitLength(x: bigint): number {
	return x.toString(2).length;
}

/** size / d ⩾ 10^k, en entiers. */
function atLeastPowerOfTen(size: bigint, d: bigint, k: number): boolean {
	return k >= 0 ? size >= d * 10n ** BigInt(k) : size * 10n ** BigInt(-k) >= d;
}

/**
 * L'exposant décimal de size / d > 0 : le k tel que 10^k ⩽ size / d < 10^(k+1).
 * Estimé par le nombre de bits (à 1 près), puis ajusté en entiers.
 */
function decimalExponent(size: bigint, d: bigint): number {
	let k = Math.floor((bitLength(size) - bitLength(d)) * Math.log10(2));
	while (!atLeastPowerOfTen(size, d, k)) k -= 1;
	while (atLeastPowerOfTen(size, d, k + 1)) k += 1;
	return k;
}

/**
 * La notation scientifique de n / d (d > 0) : mantisse arrondie à `places`
 * décimales (4 par défaut ; 14 pour la pleine précision), demi loin de zéro, en
 * entiers exacts. Une retenue garde la mantisse sous 10 : 9,99996 × 10⁹ s'écrit
 * 1,0000 × 10¹⁰.
 */
function scientific(n: bigint, d: bigint, places = PLACES, strip = true): ApproximateDigits {
	const scale = 10n ** BigInt(places);
	const negative = n < 0n;
	const size = negative ? -n : n;
	let exponent = decimalExponent(size, d);
	// mantisse × 10^places = size × 10^(places − exponent) / d
	const shift = places - exponent;
	const numerator = shift >= 0 ? size * 10n ** BigInt(shift) : size;
	const denominator = shift >= 0 ? d : d * 10n ** BigInt(-shift);
	const remainder = numerator % denominator;
	let q = numerator / denominator + (2n * remainder >= denominator ? 1n : 0n);
	if (q === 10n * scale) {
		q = scale;
		exponent += 1;
	}
	const mantissa = withPlaces(negative ? -q : q, places);
	const exact = remainder === 0n;
	return { digits: exact && strip ? withoutTrailingZeros(mantissa) : mantissa, exponent, exact };
}

/**
 * Entre 10⁻⁶ et 10⁻⁴ : 4 chiffres significatifs, en entiers exacts (4 décimales
 * donneraient « ≈ 0 »). Exacte si ces 4 chiffres disent toute la valeur — revue :
 * l'exactitude se décidait à 10 décimales et l'écriture à 4 chiffres, si bien que
 * 0,0000123456 s'écrivait « = 0.00001235 ».
 */
function fourSignificantDigits(n: bigint, d: bigint, strip = true): ApproximateDigits {
	const negative = n < 0n;
	const size = negative ? -n : n;
	// 10^k ⩽ valeur < 10^(k+1), k = −6 ou −5 : les 4 chiffres vont jusqu'à 10^(k−3)
	let places = PLACES - 1 - decimalExponent(size, d);
	const scaled = size * 10n ** BigInt(places);
	const remainder = scaled % d;
	let q = scaled / d + (2n * remainder >= d ? 1n : 0n);
	// Retenue : 9,99996 × 10⁻⁵ s'arrondit à 1,000 × 10⁻⁴ (4 chiffres, pas 5)
	if (q === 10n ** BigInt(PLACES)) {
		q /= 10n;
		places -= 1;
	}
	const text = `0.${q.toString().padStart(places, '0')}`;
	const exact = remainder === 0n;
	return {
		digits: `${negative ? '-' : ''}${exact && strip ? withoutTrailingZeros(text) : text}`,
		exponent: null,
		exact
	};
}

/** L'écriture décimale d'une valeur rationnelle EXACTE (d > 0), « = » si elle y tient. */
function exactDigitsOf(n: bigint, d: bigint): ApproximateDigits {
	if (n === 0n) return { digits: '0', exponent: null, exact: true };
	const size = n < 0n ? -n : n;
	// Décision b : un entier exact jusqu'à 15 chiffres, écrit en entier
	if (d === 1n && size < WHOLE_BELOW) return { digits: n.toString(), exponent: null, exact: true };
	if (size >= d * SCIENTIFIC_FROM || size * SCIENTIFIC_BELOW_INVERSE < d) return scientific(n, d);

	if (size * SCALE < d) return fourSignificantDigits(n, d);

	const scaled = n * SCALE;
	const remainder = scaled % d;
	if (remainder === 0n) {
		return { digits: withoutTrailingZeros(withPlaces(scaled / d)), exponent: null, exact: true };
	}
	return { digits: withPlaces(roundedPlaces(n, d)), exponent: null, exact: false };
}

/** n × 10⁴ / d arrondi à l'entier, demi loin de zéro (d > 0). */
function roundedPlaces(n: bigint, d: bigint): bigint {
	const scaled = n * SCALE;
	const remainder = scaled % d;
	const half = 2n * (remainder < 0n ? -remainder : remainder) >= d;
	return scaled / d + (half ? (n < 0n ? -1n : 1n) : 0n);
}

/**
 * L'écriture ARRONDIE d'une valeur non nulle (d > 0), toujours avec ses zéros : la même règle
 * qu'`exactDigitsOf`, sans le cas exact — pour comparer les deux bornes d'un encadrement.
 */
function roundedDigitsOf(n: bigint, d: bigint): ApproximateDigits {
	const size = n < 0n ? -n : n;
	if (size >= d * SCIENTIFIC_FROM || size * SCIENTIFIC_BELOW_INVERSE < d) {
		return { ...scientific(n, d, PLACES, false), exact: false };
	}
	if (size * SCALE < d) return { ...fourSignificantDigits(n, d, false), exact: false };
	return { digits: withPlaces(roundedPlaces(n, d)), exponent: null, exact: false };
}

/** Deux écritures identiques (chiffres et puissance de 10). */
function sameWriting(a: ApproximateDigits, b: ApproximateDigits): boolean {
	return a.digits === b.digits && a.exponent === b.exponent;
}

/** La fraction d'une borne, dénominateur positif. */
function boundFraction(bound: Enclosure['lo']): { n: bigint; d: bigint } {
	return toFraction(bound);
}

/**
 * L'écriture décimale tranchée par un encadrement : un point (valeur connue exactement) s'écrit
 * comme une valeur exacte ; sinon les deux bornes doivent s'écrire pareil — c'est alors la
 * bonne écriture, au dernier chiffre près. `null` : à refaire avec plus de bits.
 */
function decideDigits(box: Enclosure): ApproximateDigits | null {
	if (isPoint(box)) {
		const { n, d } = boundFraction(box.lo);
		return exactDigitsOf(n, d);
	}
	if (containsZero(box)) return null;
	if (Math.abs(magnitude(box.lo)) > HUGE_MAGNITUDE) return decideHugeDigits(box);
	const low = boundFraction(box.lo);
	const high = boundFraction(box.hi);
	const lowDigits = roundedDigitsOf(low.n, low.d);
	return sameWriting(lowDigits, roundedDigitsOf(high.n, high.d)) ? lowDigits : null;
}

/**
 * Au-delà de 2^±4096 (1 233 chiffres), une borne ne passe plus par sa fraction exacte :
 * `√2^{40000000}` en avait 20 millions de bits, et l'écrire coûtait 660 ms.
 */
const HUGE_MAGNITUDE = 4096;

/**
 * `decideDigits` d'une valeur hors d'échelle : l'encadrement divisé par 10^k (mantisse de
 * l'ordre de 1), les deux bornes de la mantisse écrites en notation scientifique, k ajouté.
 */
function decideHugeDigits(box: Enclosure): ApproximateDigits | null {
	const bits = Math.max(bitLength(box.lo.m), bitLength(box.hi.m));
	const ctx = { p: bits + 64, deadline: Number.POSITIVE_INFINITY };
	const { mantissa, exponent } = decimalScaled(box, ctx);
	const write = (bound: Enclosure['lo']): ApproximateDigits => {
		const { n, d } = boundFraction(bound);
		const digits = scientific(n, d, PLACES, false);
		return { ...digits, exponent: (digits.exponent ?? 0) + exponent, exact: false };
	};
	const lowDigits = write(mantissa.lo);
	return sameWriting(lowDigits, write(mantissa.hi)) ? lowDigits : null;
}

/**
 * Refus d'une valeur approchée qui ne se tranche pas au plafond de précision (phase 0 bis de la
 * PR 2 de `ecarts-mathast-refus-valeurs`, points 4 et 5, validés par David le 2026-12-06).
 */
export const UNSURE_INTEGER_PART_REFUSAL =
	'Valeur trop proche d’un entier pour en donner la partie entière sûrement.';
export const UNSURE_VALUE_REFUSAL = 'Valeur impossible à calculer sûrement.';

/** Sous 2⁻¹⁰⁰⁰, un encadrement autour de 0 au plafond s'écrit « ≈ 0 » (point 3). */
const ZERO_MAGNITUDE = -1000;

/** Une valeur approchée garantie, ou le refus d'une valeur qui ne se tranche pas. */
export type GuaranteedApproximation = ApproximateDigits | { readonly refusal: string };

/** Le dernier calcul, gardé : l'Atelier demande les chiffres puis le refus du même arbre. */
const lastGuaranteed = new WeakMap<MathNode, GuaranteedApproximation | null>();

/**
 * La valeur approchée GARANTIE d'une expression numérique (PR 2 de
 * `ecarts-mathast-refus-valeurs`, V170 à V173) :
 * - sans flottant (rationnels, puissances entières, racines qui tombent juste) : la fraction
 *   exacte, « = » si l'écriture y tient ;
 * - sinon (π, e, fonction transcendante) : un ENCADREMENT garanti (`eval/enclosure`), resserré
 *   jusqu'à ce que ses deux bornes s'écrivent pareil — jamais « = » ;
 * - un encadrement qui reste autour de 0 au plafond : « ≈ 0 » ; un autre, indécis : un refus.
 *
 * `null` pour une expression littérale, une grandeur ou une valeur non réelle.
 */
export function guaranteedApproximationOf(node: MathNode): GuaranteedApproximation | null {
	if (lastGuaranteed.has(node)) return lastGuaranteed.get(node) ?? null;
	const value = computeGuaranteedApproximation(node);
	lastGuaranteed.set(node, value);
	return value;
}

function computeGuaranteedApproximation(node: MathNode): GuaranteedApproximation | null {
	if (getVariables(node).size > 0) return null;
	// L'arbre d'une grandeur a perdu le sens de son unité : pas de valeur approchée
	if (findNodes(node, isUnit).length > 0) return null;
	// Un calcul par flottant qui lève (`ln(10^{400})`, hors d'échelle) : l'encadrement peut
	// encore la donner ; hors du domaine, il ne l'encadre pas non plus
	let exact: Rational | null = null;
	let thrown = false;
	try {
		exact = evaluateNodeToRationalExactly(node);
	} catch {
		thrown = true;
	}
	if (exact !== null) {
		if (exact.d === 0n) return null;
		return exact.d < 0n ? exactDigitsOf(-exact.n, -exact.d) : exactDigitsOf(exact.n, exact.d);
	}
	const result = guaranteed(node, decideDigits, exactRationalOrNull);
	if (result.status === 'decided') return result.value;
	if (result.status === 'undecided') {
		if (result.reason === 'integer') return { refusal: UNSURE_INTEGER_PART_REFUSAL };
		const box = result.enclosure;
		if (box !== null && containsZero(box) && isTiny(box)) {
			return { digits: '0', exponent: null, exact: false };
		}
		return { refusal: UNSURE_VALUE_REFUSAL };
	}
	// Une expression que l'encadrement ne connaît pas : son flottant, jamais « = », et seulement
	// si la borne de son erreur garantit le dernier chiffre affiché
	if (thrown || rationalOf(node) === null) return null;
	return measuredDigitsOf(node) ?? { refusal: UNSURE_VALUE_REFUSAL };
}

/**
 * L'écriture d'une valeur lue par le flottant, si ses deux bornes d'erreur
 * (`evaluateNodeToRationalWithError`) s'écrivent pareil ; `null` sinon.
 */
function measuredDigitsOf(node: MathNode): ApproximateDigits | null {
	let measured: { readonly value: Rational; readonly error: number | null };
	try {
		measured = evaluateNodeToRationalWithError(node);
	} catch {
		return null;
	}
	const { value, error } = measured;
	if (error === null || value.d === 0n || value.n === 0n) return null;
	const { n, d } = value.d < 0n ? { n: -value.n, d: -value.d } : value;
	const margin = floatToRational(error);
	const low = mulReduced({ n, d }, subReduced(ONE, margin));
	const high = mulReduced({ n, d }, addReduced(ONE, margin));
	const lowDigits = roundedDigitsOf(low.n, low.d);
	return sameWriting(lowDigits, roundedDigitsOf(high.n, high.d)) ? lowDigits : null;
}

/** Les deux bornes sous 2⁻¹⁰⁰⁰ en valeur absolue. */
function isTiny(box: Enclosure): boolean {
	const small = (bound: Enclosure['lo']) => bound.m === 0n || magnitude(bound) < ZERO_MAGNITUDE;
	return small(box.lo) && small(box.hi);
}

/**
 * L'écriture décimale d'une expression numérique : arrondie à 4 décimales
 * (demi loin de zéro, en entiers exacts), ou exacte si elle y tient ; hors de
 * [10⁻⁶ ; 10⁹[, en notation scientifique. Juste au dernier chiffre affiché
 * (`guaranteedApproximationOf`). `null` pour une expression littérale, une
 * grandeur, une valeur non réelle, ou une valeur refusée (`approximationRefusalOf`).
 */
export function approximateDigitsOf(node: MathNode): ApproximateDigits | null {
	const value = guaranteedApproximationOf(node);
	return value === null || 'refusal' in value ? null : value;
}

/** Le refus d'une valeur approchée qui ne se tranche pas sûrement, ou `null`. */
export function approximationRefusalOf(node: MathNode): string | null {
	const value = guaranteedApproximationOf(node);
	return value !== null && 'refusal' in value ? value.refusal : null;
}

/**
 * `count` chiffres significatifs de n / d (d > 0 ; valeur sous 10^count, donc
 * au moins un chiffre après la virgule ici), demi loin de zéro, en entiers
 * exacts. Exacte si ces chiffres disent toute la valeur, et alors sans zéros
 * inutiles.
 */
function significantDigits(n: bigint, d: bigint, count: number): ApproximateDigits {
	const negative = n < 0n;
	const size = negative ? -n : n;
	// 10^k ⩽ valeur < 10^(k+1) : les chiffres vont jusqu'à 10^(k − count + 1)
	let places = count - 1 - decimalExponent(size, d);
	// Moins de chiffres que la partie entière n'en a (le bout d'un intervalle) : on divise
	const numerator = places >= 0 ? size * 10n ** BigInt(places) : size;
	const denominator = places >= 0 ? d : d * 10n ** BigInt(-places);
	const remainder = numerator % denominator;
	let q = numerator / denominator + (2n * remainder >= denominator ? 1n : 0n);
	// Retenue : 0,999…96 s'arrondit à 1,00…0 (toujours `count` chiffres)
	if (q === 10n ** BigInt(count)) {
		q /= 10n;
		places -= 1;
	}
	const text =
		places > 0
			? withPlaces(q, places)
			: places === 0
				? q.toString()
				: (q * 10n ** BigInt(-places)).toString();
	const exact = remainder === 0n;
	return {
		digits: `${negative ? '-' : ''}${exact ? withoutTrailingZeros(text) : text}`,
		exponent: null,
		exact
	};
}

/**
 * La valeur approchée à PLEINE PRÉCISION (K0 du chantier calculatrice) : la
 * règle d'`approximateDigitsOf` — fraction exacte quand il y en a une, entier
 * exact en entier jusqu'à 15 chiffres, notation scientifique hors de
 * [10⁻⁶ ; 10⁹[ —, mais jusqu'à 15 chiffres significatifs au lieu de 4
 * décimales : `√34` → `5.83095189484530`, `1/4` → `0.25` (exacte), `2^64` →
 * `1.84467440737096 × 10¹⁹`.
 *
 * ⚠️ AUCUN CHIFFRE RENDU N'EST FAUX (revue de K0). `typed`, l'expression tapée
 * (substituée), sert à refuser une fonction à sauts d'un flottant que le calcul
 * a déjà réduite (`floor(e^{40})` y est encore un `floor`). Une valeur où entre un
 * flottant (π, e, fonction transcendante, puissance calculée en flottant) porte
 * une erreur que le calcul amplifie : `e^{100}` en perd deux chiffres,
 * `1.0000001^{1000000}` six. La borne de cette erreur
 * (`evaluateNodeToRationalWithError`) décide combien de chiffres sont sûrs :
 * 15 au plus, moins s'il le faut ; `null` si aucun ne l'est.
 */
export function fullPrecisionDigitsOf(node: MathNode, typed?: MathNode): ApproximateDigits | null {
	// Un champ de plus, additif : son échec ne doit jamais faire tomber `decimal` ni la ligne
	try {
		if (getVariables(node).size > 0) return null;
		if (findNodes(node, isUnit).length > 0) return null;
		const exact = evaluateNodeToRationalExactly(node);
		if (exact !== null) return exactFullDigitsOf(exact);
		const result = guaranteed(
			node,
			(box) => fullDigitsOfEnclosure(box, FULL_SIGNIFICANT),
			exactRationalOrNull
		);
		if (result.status === 'decided') return result.value;
		if (result.status === 'undecided') {
			// Au plafond : les chiffres sûrs qui restent, moins de 15
			const box = result.enclosure;
			if (box === null || result.reason === 'integer') return null;
			for (let count = FULL_SIGNIFICANT - 1; count >= 1; count -= 1) {
				const digits = fullDigitsOfEnclosure(box, count);
				if (digits !== null) return digits;
			}
			return null;
		}
		// Une expression que l'encadrement ne connaît pas : la borne d'erreur du flottant
		if (roundsAFloat(node) || (typed !== undefined && roundsAFloat(typed))) return null;
		return guaranteedDigitsOf(node);
	} catch {
		return null;
	}
}

/** La pleine précision d'une valeur rationnelle exacte. */
function exactFullDigitsOf(value: Rational): ApproximateDigits | null {
	if (value.d === 0n) return null;
	const { n, d } = value.d < 0n ? { n: -value.n, d: -value.d } : value;
	if (n === 0n) return { digits: '0', exponent: null, exact: true };
	const size = n < 0n ? -n : n;
	if (d === 1n && size < WHOLE_BELOW) return { digits: n.toString(), exponent: null, exact: true };
	return fullWritten(n, d, FULL_SIGNIFICANT);
}

/**
 * `count` chiffres significatifs de n / d (d > 0), en notation scientifique hors de
 * [10⁻⁶ ; 10⁹[ ou quand les chiffres n'atteignent pas les unités — plutôt que des zéros qui
 * auraient l'air justes (37 300 000 pour 3 chiffres).
 */
function fullWritten(n: bigint, d: bigint, count: number): ApproximateDigits {
	const size = n < 0n ? -n : n;
	const inScientific = size >= d * SCIENTIFIC_FROM || size * SCIENTIFIC_BELOW_INVERSE < d;
	return inScientific || count - 1 < decimalExponent(size, d)
		? scientific(n, d, count - 1)
		: significantDigits(n, d, count);
}

/** `count` chiffres sûrs d'un encadrement : ses deux bornes s'écrivent pareil, ou `null`. */
function fullDigitsOfEnclosure(box: Enclosure, count: number): ApproximateDigits | null {
	if (isPoint(box)) {
		const { n, d } = boundFraction(box.lo);
		return exactFullDigitsOf({ n, d });
	}
	if (containsZero(box)) return null;
	const low = boundFraction(box.lo);
	const high = boundFraction(box.hi);
	const lowDigits = fullWritten(low.n, low.d, count);
	const highDigits = fullWritten(high.n, high.d, count);
	// Une borne qui tombe pile (`exact`) perd ses zéros : on compare les valeurs écrites
	return sameWriting(lowDigits, highDigits) && !lowDigits.exact && !highDigits.exact
		? { ...lowDigits, exact: false }
		: null;
}

/** Les fonctions à sauts : un argument à peine faux change tout le résultat. */
const DISCONTINUOUS = new Set(['floor', 'ceil', 'round', 'sign']);

/**
 * Une fonction à sauts dont l'argument dépend d'un flottant (seconde revue de
 * K0) : `floor(1 − π·10^{-20})` se calcule 1 par le flottant de π (vrai : 0),
 * `floor(e^{40})` perd son dernier chiffre. Son résultat n'est pas sûr : pas de
 * pleine précision. Un argument rationnel (`floor(7/2)`) reste exact.
 */
function roundsAFloat(node: MathNode): boolean {
	const calls = findNodes(node, (n) => isFunction(n) && DISCONTINUOUS.has(n.name.toLowerCase()));
	return calls.some((call) =>
		isFunction(call)
			? call.args.some((argument) => {
					try {
						return evaluateNodeToRationalWithError(argument).error !== 0;
					} catch {
						return true;
					}
				})
			: false
	);
}

/** `fullPrecisionDigitsOf`, qui peut lever. */
function guaranteedDigitsOf(node: MathNode): ApproximateDigits | null {
	if (getVariables(node).size > 0) return null;
	if (findNodes(node, isUnit).length > 0) return null;
	let measured: { readonly value: Rational; readonly error: number | null };
	try {
		measured = evaluateNodeToRationalWithError(node);
	} catch {
		return null;
	}
	const { value, error } = measured;
	if (value.d === 0n || error === null) return null;
	const { n, d } = value.d < 0n ? { n: -value.n, d: -value.d } : value;
	if (n === 0n) return error === 0 ? { digits: '0', exponent: null, exact: true } : null;
	const size = n < 0n ? -n : n;
	if (error === 0 && d === 1n && size < WHOLE_BELOW) {
		return { digits: n.toString(), exponent: null, exact: true };
	}
	const inScientific = size >= d * SCIENTIFIC_FROM || size * SCIENTIFIC_BELOW_INVERSE < d;
	const exponent = decimalExponent(size, d);
	// Des chiffres sûrs qui n'atteignent pas les unités : la notation scientifique, plutôt
	// que des zéros qui auraient l'air justes (37 300 000 pour 3 chiffres)
	const written = (wn: bigint, wd: bigint, count: number): ApproximateDigits =>
		inScientific || count - 1 < exponent
			? scientific(wn, wd, count - 1)
			: significantDigits(wn, wd, count);
	if (error === 0) return written(n, d, FULL_SIGNIFICANT);
	// Les deux bouts de [valeur × (1 − erreur) ; valeur × (1 + erreur)] : un chiffre est
	// sûr quand ils s'écrivent pareil
	const margin = floatToRational(error);
	const low = mulReduced({ n, d }, subReduced(ONE, margin));
	const high = mulReduced({ n, d }, addReduced(ONE, margin));
	for (let count = FULL_SIGNIFICANT; count >= 1; count -= 1) {
		const lowDigits = written(low.n, low.d, count);
		const highDigits = written(high.n, high.d, count);
		if (lowDigits.digits === highDigits.digits && lowDigits.exponent === highDigits.exponent) {
			return { ...written(n, d, count), exact: false };
		}
	}
	return null;
}

/** Le texte, qui se retape dans la console : `0.25`, `8.7700*10^9`, `1.4286*10^-7`. */
export function approximationText(approximation: ApproximateDigits): string {
	const { digits, exponent } = approximation;
	return exponent === null ? digits : `${digits}*10^${exponent}`;
}

/** Le LaTeX : `0.25`, `8.7700 \times 10^{9}`. */
export function approximationLatex(approximation: ApproximateDigits): string {
	const { digits, exponent } = approximation;
	return exponent === null ? digits : `${digits} \\times 10^{${exponent}}`;
}

/** L'arbre, pour l'écran : `8.7700 × 10⁹`, le signe devant. */
export function approximationNode(approximation: ApproximateDigits): MathNode {
	const { digits, exponent } = approximation;
	const negative = digits.startsWith('-');
	const magnitude = number(negative ? digits.slice(1) : digits);
	const written =
		exponent === null
			? magnitude
			: multiply(
					magnitude,
					power(
						number('10'),
						exponent < 0 ? opposite(number(String(-exponent))) : number(String(exponent))
					),
					'cross'
				);
	return negative ? opposite(written) : written;
}

/**
 * Une notation scientifique écrite par `approximationNode` (`3 × 10²⁰`) : à
 * montrer telle quelle — `tidy` la recalculerait en 300000000000000000000.
 */
export function isScientificNotation(node: MathNode): boolean {
	const written = isOpposite(node) ? node.operand : node;
	if (!isMultiplication(written) || written.displayStyle !== 'cross') return false;
	const { left, right } = written;
	if (!isNumber(left) || !isSuperscript(right)) return false;
	const exponent = isOpposite(right.superscript) ? right.superscript.operand : right.superscript;
	return isNumber(right.base) && right.base.value === '10' && isNumber(exponent);
}

/** `\\approx 0.7071`, `= 0.25` : une valeur décimale déjà lue, avec sa relation. */
export function approximateLatexOf(approximation: ApproximateDigits): string {
	return `${approximation.exact ? '=' : '\\approx'} ${approximationLatex(approximation)}`;
}

/**
 * Des solutions en valeurs approchées, DANS L'ORDRE DONNÉ — celui de la ligne
 * qu'elles accompagnent : `S \approx \left\{ -1.4142 \,;\, 1.4142 \right\}`,
 * `S = \left\{ 0.5 \right\}` — un ensemble même pour une seule solution, comme
 * la ligne (`S = \{√2\}`, chantier `registre-reference`, Q2).
 *
 * `null` si toutes sont déjà des nombres écrits, ou si l'une n'a pas de
 * valeur approchée (paramètre, valeur non réelle).
 */
export function approximateSolutionsLatex(solutions: readonly MathNode[]): string | null {
	if (solutions.length === 0 || solutions.every(isWrittenNumber)) return null;
	const approximations: ApproximateDigits[] = [];
	for (const solution of solutions) {
		const approximation = approximateDigitsOf(solution);
		if (approximation === null) return null;
		approximations.push(approximation);
	}
	const relation = approximations.every((a) => a.exact) ? '=' : '\\approx';
	const values = approximations.map(approximationLatex).join(' \\,;\\, ');
	return `S ${relation} \\left\\{ ${values} \\right\\}`;
}
