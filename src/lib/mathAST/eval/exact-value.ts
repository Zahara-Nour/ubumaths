/**
 * La valeur exacte à afficher : UNE écriture pour tous les affichages d'une
 * valeur calculée — ligne de l'Atelier, `{{eval}}` d'un énoncé, valeurs du
 * tableau de variations, ordonnées du grapheur, limites, solutions (lot 5c du
 * chantier simplify-carte, décision A du § 13, comportements des § 57-58).
 *
 * `evaluate` rend une forme de CALCUL (`⅓ π`, `½ √2`) ; cette fonction en fait
 * une forme de LECTURE. `evaluate` reste inchangé pour les calculs internes.
 *
 * @module mathAST/eval/exact-value
 */

import type { MathNode } from '../types';
import type { Rational } from '../normal/types';
import { canonicalForm } from '../normal';
import { tidy } from '../tidy';
import { decimalString, hasDecimalLiteral } from '../tidy/decimal';
import { computeCost } from '../common/cost';
import {
	delimiter,
	divide,
	euler,
	func,
	multiply,
	opposite,
	superscript,
	variable
} from '../factory';
import {
	isDelimiter,
	isDivision,
	isFunction,
	isMathConstant,
	isMultiplication,
	isNumber,
	isOpposite,
	isSuperscript
} from '../guards';
import { findNodes, mapNode } from '../transforms';
import { extractRational, numericNode } from '../common/numeric';
import { divRational, negRational } from '../normal/rational';
import { flattenSumShallow, flipSign, unflattenSum, type SignedTerm } from '../flatten';
import { toLatex } from '../latex-generator';
import { getVariables } from './substitute';
import { guaranteedSign } from './evaluate';

// =============================================================================
// Types
// =============================================================================

export interface ExactValueOptions {
	/**
	 * L'expression d'où vient la valeur, non calculée (`π/12 + cos(π/6)`) : une
	 * écriture candidate de plus, et le registre de la saisie (décimal, notation
	 * scientifique).
	 */
	readonly source?: MathNode;
	/**
	 * Registre décimal déclaré sans source : une équation à décimaux
	 * (`2x = 0,6` → `x = 0,3`). Par défaut, lu sur la source.
	 */
	readonly decimal?: boolean;
	/**
	 * Garder une notation scientifique tapée (`3 × 10²⁰`, Q24) : la saisie de
	 * l'Atelier seulement. Dans un énoncé (`{{eval:a*10^{-3}}}`), la forme
	 * dépendrait du tirage de la mantisse.
	 */
	readonly keepScientific?: boolean;
}

// =============================================================================
// Fonction
// =============================================================================

/**
 * L'écriture affichée d'une valeur exacte.
 *
 * - le registre décimal de la saisie est gardé, avec la règle S1 de `tidy`
 *   (`0,1+0,2 → 0,3`, `1/3+0,5 → 5/6`) ; un irrationnel n'a pas d'écriture
 *   décimale finie (`0,5√2 → √2/2`, Q22) ;
 * - une notation scientifique tapée (`3 × 10²⁰`) reste telle quelle avec
 *   `keepScientific` (Q24, Atelier) ;
 * - un rationnel s'écrit depuis la valeur seule (la source n'apporterait rien,
 *   et `normalize` coûte cher sur une grosse saisie) ;
 * - sinon, parmi les écritures candidates (la valeur, la forme normale de la
 *   source, la source), mises au propre par `tidy`, la plus CALCULÉE — le moins
 *   de fonctions à calculer (`cos(π/6)` calculé), puis le moins de puissances
 *   d'une somme (`(1+√2)^{100}` développée) —, puis la moins chère ;
 * - une somme de fractions de même dénominateur s'écrit en une seule (Q23 :
 *   `(1 + √5)/2`) ;
 * - le logarithme d'un décimal tapé le garde (`ln(0,1)`, L170 ; `log(0,02)`, V418), même à
 *   côté d'un autre décimal, écrit lui en fraction (`ln(0,1)+0,5 → 1/2 + ln(0,1)`, V417) ;
 * - le logarithme d'une puissance d'un seul entier s'écrit `n ln p` (`ln 8 →
 *   3 ln 2`, `ln(1/2) → −ln 2`) ; sinon il reste tel quel (`ln 6`), aucune
 *   décomposition en facteurs premiers (décision de David, 2026-10-24).
 *
 * Un nombre seul (valeur approchée du mode décimal, `5,0990`) et une notation
 * scientifique calculée sont déjà écrits : rendus tels quels.
 *
 * @param value - La valeur calculée (`evaluate` exact), ou la source si le calcul a échoué
 */
export function exactValueToShow(value: MathNode, options: ExactValueOptions = {}): MathNode {
	const { source } = options;
	if (
		options.keepScientific === true &&
		source !== undefined &&
		isTypedScientificNotation(source)
	) {
		return withCross(source);
	}
	if (isWrittenNumber(value) || isTypedScientificNotation(value)) return value;

	const rational = rationalOf(value);
	const decimalRegister = options.decimal ?? (source !== undefined && hasDecimalLiteral(source));
	if (decimalRegister && rational !== null) {
		const written = decimalRegisterWriting(rational, source);
		if (written !== null) return written;
	}

	const candidates = [value];
	if (source !== undefined && rational === null) {
		const normalized = normalizeSafe(source);
		if (normalized !== null) candidates.push(normalized);
		candidates.push(source);
		const opened = withAbsoluteValuesOpened(source);
		if (opened !== null) candidates.push(opened);
	}
	// Chaque candidate est jugée sous sa forme finale, dénominateur commun compris
	// (`1/2 + √3/2` se compare en `(1 + √3)/2`)
	const finished = (candidate: MathNode) =>
		withCommonDenominator(tidySafe(withLogarithmsOfPowers(tidySafe(toEulerPowers(candidate)))));
	const tidied = candidates.map(finished);
	// Une candidate déjà réduite à un nombre (`0,25^{0,5} + log(0,1) → −0,5`) l'emporte
	if (source !== undefined && !tidied.some((candidate) => rationalOf(candidate) !== null)) {
		const logarithmsKept = withDecimalLogarithmsKept(source);
		if (logarithmsKept !== null) tidied.push(finished(logarithmsKept));
	}
	// Un décimal n'est gardé que s'il écrit exactement la valeur (Q22), ou dans un
	// logarithme : `ln(0,1)`, pas `−ln 2 − ln 5` (L170, David, 2026-12-26)
	const withoutDecimals = tidied.filter((candidate) => !hasDecimalOutsideLogarithm(candidate));
	const kept = withoutDecimals.length > 0 ? withoutDecimals : tidied;

	let best = kept[0];
	for (const candidate of kept.slice(1)) best = better(best, candidate);
	return best;
}

/**
 * La source, ses valeurs absolues ouvertes terme à terme : `e^{−|1/e − 3|}` →
 * `e^{1/e − 3}` (V397), là où le calcul rend `e^{(1 − 3e)/e}`. `null` si rien ne s'ouvre.
 */
function withAbsoluteValuesOpened(source: MathNode): MathNode | null {
	// Dans une autre fonction, la valeur calculée est plus simple : `cos(|2 − π|)` → `−cos(2)`
	const isAbsolute = (n: MathNode) => isFunction(n) && n.name === 'abs';
	const isNested = (n: MathNode) =>
		isFunction(n) && !isAbsolute(n) && findNodes(n, isAbsolute).length > 0;
	if (findNodes(source, isNested).length > 0) return null;
	const opened = new Set<MathNode>();
	const open = (terms: readonly SignedTerm[], node: MathNode): MathNode => {
		const sum = delimiter('parentheses', unflattenSum(terms) ?? node);
		opened.add(sum);
		return sum;
	};
	const flipped = (node: MathNode) =>
		flattenSumShallow(node).map(({ sign, term }) => ({ sign: flipSign(sign), term }));
	const result = mapNode(source, (n) => {
		if (isFunction(n) && n.name === 'abs' && n.args.length === 1 && n.power === undefined) {
			const [argument] = n.args;
			const sign = guaranteedSign(argument);
			if (sign === null) return n;
			return open(sign > 0 ? flattenSumShallow(argument) : flipped(argument), n);
		}
		if (isOpposite(n) && isDelimiter(n.operand) && opened.has(n.operand)) {
			return open(flipped(n.operand.content), n);
		}
		return n;
	});
	return opened.size > 0 ? result : null;
}

// =============================================================================
// Choisir l'écriture
// =============================================================================

/** Le coût relatif qu'une écriture plus tardive peut coûter en plus et gagner (biais du Compute Engine, `cost(new) <= 1.2 * cost(old)`). */
const LATER_CANDIDATE_BIAS = 1.2;

/**
 * La meilleure de deux écritures : la plus calculée (`uncomputed`), puis la
 * moins chère ; la plus tardive (la source) gagne les égalités, règle du
 * tableau de variations (`-1/(2e)` plutôt que `-½ e^{2·(−½)}`).
 */
function better(current: MathNode, candidate: MathNode): MathNode {
	const left = uncomputed(current);
	const right = uncomputed(candidate);
	for (let i = 0; i < left.length; i++) {
		if (left[i] !== right[i]) return right[i] < left[i] ? candidate : current;
	}
	return computeCost(candidate) <= LATER_CANDIDATE_BIAS * computeCost(current)
		? candidate
		: current;
}

/** Les radicaux sont des écritures exactes, pas des calculs laissés en plan. */
const RADICALS = new Set(['sqrt', 'root', 'cbrt']);

/**
 * Ce qu'une écriture laisse à calculer, dans l'ordre : les appels de fonction
 * sans variable (`cos(π/6)`, `ln 2`, pas `√3`), les puissances entières d'une
 * somme (`(1+√2)^{100}`), les puissances non réduites d'un radical ou d'un
 * nombre (`∛2⁴` pour `2∛2`, `3^{7/3}` pour `9∛3` : ordonnée réduite, C10b-2),
 * les radicaux au dénominateur (`1/(√3 − 1)`, dont la classe rend le
 * dénominateur rationnel).
 */
function uncomputed(node: MathNode): readonly number[] {
	const calls = findNodes(
		node,
		(n) => isFunction(n) && !RADICALS.has(n.name) && getVariables(n).size === 0
	).length;
	const powers = findNodes(node, isPowerOfSum).length;
	const unreducedPowers = findNodes(
		node,
		(n) => isUnreducedPower(n) || isRadicalOfFraction(n)
	).length;
	const radicalDenominators = findNodes(
		node,
		(n) =>
			isDivision(n) &&
			findNodes(n.denominator, (d) => isFunction(d) && RADICALS.has(d.name)).length > 0
	).length;
	return [calls, powers, unreducedPowers, radicalDenominators];
}

/** Un radical sans variable (`√5`, `∛2`, `∜(1/5)`). */
function isRadicalWithoutVariable(node: MathNode): boolean {
	return isFunction(node) && RADICALS.has(node.name) && getVariables(node).size === 0;
}

/**
 * Un radical d'une fraction numérique, que le calcul exact rationalise
 * (`√(1/5) = √5/5`, `∜(1/5) = ∜125/5`).
 */
function isRadicalOfFraction(node: MathNode): boolean {
	if (!isRadicalWithoutVariable(node) || !isFunction(node) || node.args.length === 0) return false;
	const radicand = rationalOf(isDelimiter(node.args[0]) ? node.args[0].content : node.args[0]);
	return radicand !== null && radicand.n > 0n && radicand.d !== 1n;
}

/**
 * Une puissance que le calcul exact réduit : un radical sans variable porté à
 * une puissance entière ≥ 2 (`∛2⁴ = 2∛2`, `∛2² = ∛4`, `√5³ = 5√5`), ou un
 * nombre porté à un exposant p/q, |p| > q (`3^{7/3} = 9∛3`).
 */
function isUnreducedPower(node: MathNode): boolean {
	if (!isSuperscript(node)) return false;
	const base = isDelimiter(node.base) ? node.base.content : node.base;
	if (isRadicalWithoutVariable(base)) {
		return (
			isNumber(node.superscript) &&
			/^\d+$/.test(node.superscript.value) &&
			node.superscript.value !== '1' &&
			node.superscript.value !== '0'
		);
	}
	if (rationalOf(base) === null) return false;
	const exponent = rationalOf(node.superscript);
	if (exponent === null || exponent.d === 1n) return false;
	const absN = exponent.n < 0n ? -exponent.n : exponent.n;
	return absN > exponent.d;
}

/** `(a + b)^n`, n entier écrit. */
function isPowerOfSum(node: MathNode): boolean {
	if (!isSuperscript(node) || !isNumber(node.superscript)) return false;
	if (!/^\d+$/.test(node.superscript.value)) return false;
	const base = isDelimiter(node.base) ? node.base.content : node.base;
	return base.type === 'addition' || base.type === 'subtraction';
}

// =============================================================================
// Registre
// =============================================================================

/** Un nombre écrit, signé ou non (`1024`, `-5.0990`). */
function isWrittenNumber(node: MathNode): boolean {
	return isNumber(node) || (isOpposite(node) && isNumber(node.operand));
}

/**
 * Une notation scientifique : `a × 10ⁿ`, 1 ≤ |a| < 10, n entier (`3 × 10²⁰`,
 * `2,5 × 10⁻³`). `12 × 10²` n'en est pas une : il se calcule.
 */
function isTypedScientificNotation(node: MathNode): boolean {
	const written = isOpposite(node) ? node.operand : node;
	if (!isMultiplication(written)) return false;
	const { left, right } = written;
	if (!isNumber(left) || !isSuperscript(right)) return false;
	const mantissa = Number(left.value);
	if (!(mantissa >= 1 && mantissa < 10)) return false;
	const exponent = isOpposite(right.superscript) ? right.superscript.operand : right.superscript;
	return (
		isNumber(right.base) &&
		right.base.value === '10' &&
		isNumber(exponent) &&
		/^\d+$/.test(exponent.value) &&
		exponent.value !== '0'
	);
}

/**
 * Une notation scientifique écrite avec ×, sans zéro final à la mantisse
 * (`8.7700*10^9` tapé → `8,77 × 10⁹`).
 */
function withCross(node: MathNode): MathNode {
	if (isOpposite(node)) return opposite(withCross(node.operand));
	if (!isMultiplication(node) || !isNumber(node.left)) return node;
	const mantissa = node.left.value.includes('.')
		? node.left.value.replace(/0+$/, '').replace(/\.$/, '')
		: node.left.value;
	return multiply(numericNode(mantissa), node.right, 'cross');
}

/** Valeur exacte d'un nombre, d'un opposé ou d'un quotient de nombres ; `null` sinon. */
function rationalOf(node: MathNode): Rational | null {
	if (isOpposite(node)) {
		const inner = rationalOf(node.operand);
		return inner === null ? null : negRational(inner);
	}
	if (isDivision(node)) {
		const numerator = rationalOf(node.numerator);
		const denominator = rationalOf(node.denominator);
		return numerator === null || denominator === null || denominator.n === 0n
			? null
			: divRational(numerator, denominator);
	}
	return extractRational(node);
}

/**
 * Un rationnel dans le registre décimal (S1). `tidy` en fixe la règle sur la
 * source : décimal, sauf si un opérande est une fraction ou une division
 * (`1/4 + 0,5 → 3/4`, `1,5/3 → 1/2`) ou si l'écriture décimale est infinie.
 * Ce qu'il ne calcule pas (`max(2,5 ; 1)`), ou sans source : décimal si
 * l'écriture est finie.
 */
function decimalRegisterWriting(r: Rational, source: MathNode | undefined): MathNode | null {
	if (source !== undefined) {
		const tidied = tidySafe(source);
		if (rationalOf(tidied) !== null) return tidied;
	}
	return decimalWriting(r);
}

/** L'écriture décimale d'un rationnel (`-1.6`), `null` si elle est infinie. */
function decimalWriting(r: Rational): MathNode | null {
	const text = decimalString(r);
	if (text === null) return null;
	return r.n < 0n ? opposite(numericNode(text)) : numericNode(text);
}

// =============================================================================
// Dénominateur commun (Q23)
// =============================================================================

/**
 * `1/2 + √5/2` → `(1 + √5)/2` : une somme dont TOUS les termes sont des
 * fractions de même dénominateur. Sinon l'écriture ne bouge pas.
 */
function withCommonDenominator(node: MathNode): MathNode {
	const terms = flattenSumShallow(node);
	if (terms.length < 2) return node;
	const numerators: SignedTerm[] = [];
	let denominator: MathNode | null = null;
	for (const { sign, term } of terms) {
		const negated = isOpposite(term);
		const fraction = negated ? term.operand : term;
		if (!isDivision(fraction)) return node;
		if (denominator === null) denominator = fraction.denominator;
		else if (toLatex(fraction.denominator) !== toLatex(denominator)) return node;
		numerators.push({ sign: negated ? flipSign(sign) : sign, term: fraction.numerator });
	}
	const numerator = unflattenSum(numerators);
	if (numerator === null || denominator === null) return node;
	return tidySafe(divide(numerator, denominator, 'fraction'));
}

// =============================================================================
// Logarithmes (décision de David, 2026-10-24, « B »)
// =============================================================================

/**
 * `ln(pᵏ) → k ln p`, `ln(1/m) → −ln m` : le logarithme d'une puissance d'un seul
 * entier (`ln 8 → 3 ln 2`, `ln 1000 → 3 ln 10`, `ln(1/8) → −3 ln 2`). `ln 6`,
 * `ln 12`, `ln(3/2)` restent tels quels.
 */
function withLogarithmsOfPowers(node: MathNode): MathNode {
	// Un quotient de deux logarithmes garde l'écriture de l'énoncé : la borne d'un
	// seuil (`2ⁿ > 1000` → `n > ln 1000 / ln 2`, décision de David, 2026-10-24, « b »)
	if (isQuotientOfLogarithms(node)) return node;
	return mapNode(node, (current) => {
		if (!isFunction(current) || current.name !== 'ln' || current.args.length !== 1) return current;
		const arg = isDelimiter(current.args[0]) ? current.args[0].content : current.args[0];
		// Un décimal écrit reste dans son registre : `ln(0,1)` (seuils des suites, 2026-10-09)
		if (hasDecimalLiteral(arg)) return current;
		const r = rationalOf(arg);
		if (r === null || r.n <= 0n) return current;
		if (r.d === 1n) return logarithmOfInteger(r.n) ?? current;
		if (r.n !== 1n) return current;
		const inverse = logarithmOfInteger(r.d);
		return opposite(inverse ?? func('ln', [numericNode(r.d.toString())]));
	});
}

/** `ln` ou `log` : le décimal de leur argument reste tel que tapé (L170, V418). */
const LOGARITHMS = new Set(['ln', 'log']);

/** Un décimal écrit ailleurs que dans un logarithme : `0,5√2`, pas `ln(0,1)`. */
function hasDecimalOutsideLogarithm(node: MathNode): boolean {
	return hasDecimalLiteral(
		mapNode(node, (current) =>
			isFunction(current) && LOGARITHMS.has(current.name) ? func('ln', [numericNode('2')]) : current
		)
	);
}

/**
 * La source calculée, sauf ses logarithmes de décimaux, gardés tels que tapés :
 * `ln(0,1) + 0,5` → `1/2 + ln(0,1)` (V417), `log(0,02) + cos(π/3)` →
 * `1/2 + log(0,02)`. Chacun tient lieu de lettre pendant le calcul ; `log(0,01)`,
 * qui vaut −2, se calcule. `null` si aucun n'est à garder.
 */
function withDecimalLogarithmsKept(source: MathNode): MathNode | null {
	const kept = new Map<string, MathNode>();
	const lettered = mapNode(source, (current) => {
		if (!isFunction(current) || !LOGARITHMS.has(current.name)) return current;
		if (!hasDecimalLiteral(current)) return current;
		const value = normalizeSafe(current);
		if (value === null || rationalOf(value) !== null) return current;
		const letter = `logarithme:${toLatex(current)}`;
		kept.set(letter, current);
		return variable(letter);
	});
	if (kept.size === 0) return null;
	const computed = normalizeSafe(lettered);
	if (computed === null) return null;
	const restored = mapNode(computed, (current) =>
		current.type === 'variable' ? (kept.get(current.name) ?? current) : current
	);
	return withAbsoluteValuesOpened(restored) ?? restored;
}

/** `ln a / ln b`, au signe près : la forme de la borne d'un seuil de suite. */
function isQuotientOfLogarithms(node: MathNode): boolean {
	const written = isOpposite(node) ? node.operand : node;
	return isDivision(written) && isLogarithm(written.numerator) && isLogarithm(written.denominator);
}

function isLogarithm(node: MathNode): boolean {
	const written = isOpposite(node) ? node.operand : node;
	return isFunction(written) && written.name === 'ln';
}

/** `k ln p` pour n = pᵏ, k ≥ 2 le plus grand ; `null` si n n'est pas une puissance. */
function logarithmOfInteger(n: bigint): MathNode | null {
	// Au-delà des entiers sûrs, la racine flottante ne guide plus : laissé tel quel
	if (n < 4n || n > BigInt(Number.MAX_SAFE_INTEGER)) return null;
	for (let k = n.toString(2).length - 1; k >= 2; k--) {
		const base = integerRoot(n, k);
		if (base !== null) {
			return multiply(
				numericNode(String(k)),
				func('ln', [numericNode(base.toString())]),
				'implicit'
			);
		}
	}
	return null;
}

/** La racine k-ième entière de n, ou `null`. */
function integerRoot(n: bigint, k: number): bigint | null {
	const guess = BigInt(Math.round(Number(n) ** (1 / k)));
	for (const candidate of [guess - 1n, guess, guess + 1n]) {
		if (candidate >= 2n && candidate ** BigInt(k) === n) return candidate;
	}
	return null;
}

// =============================================================================
// Outils
// =============================================================================

/**
 * `exp(u)` → `e^{u}` : l'écriture que `tidy` sait mettre au propre (e^{−1} → 1/e) ;
 * `(1/e)^{u}` → `e^{−u}` (l'image de x^x en 1/e, V201).
 */
function toEulerPowers(node: MathNode): MathNode {
	return mapNode(node, (current) => {
		if (isFunction(current) && current.name === 'exp' && current.args.length === 1) {
			return superscript(euler(), current.args[0]);
		}
		if (isSuperscript(current) && isInverseOfEuler(current.base)) {
			return superscript(euler(), opposite(current.superscript));
		}
		return current;
	});
}

/** `1/e` ou `e^{−1}`, parenthèses comprises. */
function isInverseOfEuler(node: MathNode): boolean {
	if (isDelimiter(node)) return isInverseOfEuler(node.content);
	if (isDivision(node)) return isOne(node.numerator) && isEuler(node.denominator);
	if (!isSuperscript(node) || !isEuler(node.base)) return false;
	const exponent = rationalOf(node.superscript);
	return exponent !== null && exponent.n === -1n && exponent.d === 1n;
}

function isEuler(node: MathNode): boolean {
	return isMathConstant(node) && node.constant === 'euler';
}

function isOne(node: MathNode): boolean {
	return isNumber(node) && node.value === '1';
}

/** La forme normale réécrite, `null` si `normalize` lève une exception. */
function normalizeSafe(node: MathNode): MathNode | null {
	try {
		return canonicalForm(node);
	} catch {
		return null;
	}
}

/** `tidy` peut lever une exception imprévue : on garde alors l'écriture reçue. */
function tidySafe(node: MathNode): MathNode {
	try {
		return tidy(node);
	} catch {
		return node;
	}
}
