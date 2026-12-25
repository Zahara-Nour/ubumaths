/**
 * Exposants à calculer ou à décaler, pour COMPARER.
 *
 * ## Les trous, mesurés (2026-12-25)
 *
 * - `q^{k-1}-q^{k} ≢ q^{k-1}(1-q)` (écart V281, réponse d'élève comptée fausse) : une puissance à
 *   exposant littéral reste un nœud opaque, et `q^{k-1}`, `q^{k}` étaient deux nœuds sans lien.
 *   Les bases numériques, elles, sont déjà traitées (`general-power.ts`, `mergeNegativeBasePowers`).
 * - `2^{3!} ≢ 64`, `2^{2+1} ≢ 8` (écart L168) : la normalisation ne lit un exposant que s'il est
 *   écrit comme un nombre.
 *
 * ## Les réécritures, et pourquoi elles sont sûres
 *
 * - Un exposant dont la valeur est un ENTIER est écrit comme cet entier : même puissance.
 * - `a^{u+k} → a^{u}·a^{k}` pour `k` entier : vrai partout où les deux membres existent, SANS
 *   hypothèse sur `a` (seul `a = 0` avec `k < 0` sort du domaine). C'est ce qui la sépare de
 *   `x^a·x^b = x^{a+b}` et `(x^2)^n = x^{2n}`, qui demandent `x > 0` et restent non reconnues sans
 *   hypothèse de l'énoncé (ADR 0012).
 *
 * Rien n'est sorti d'un exposant à constante non entière (`x^{n+1/2}`) ni fractionnaire
 * (`x^{(n+1)/2}`).
 *
 * ## Dérivée n-ième
 *
 * `y^{(3)}` et `f^{(n+1)}(x)` (exposant ENTIER entre parenthèses, sur une lettre) sont des dérivées :
 * le parseur les lit comme des puissances, mais aucune des deux règles ne les touche, sinon
 * `y^{(3)} ≡ y^3`.
 *
 * ## Réduire pour COMPARER, pas pour écrire
 *
 * Comme `general-power.ts`, ce module vit sur le chemin de `equivalenceForm` seul (ADR 0006) :
 * `simplify(x^{n+1})` continue de rendre `x^{n+1}`.
 */

import { divide, multiply, number, opposite, superscript } from '../../factory';
import { isDelimiter, isSuperscript, isUnit, isVariable } from '../../guards';
import { findFirst, mapNode } from '../../transforms';
import type { MathNode, SuperscriptNode } from '../../types';
import type { Rational } from '../types';

/** Plafond de l'exposant calculé ou sorti, base à un seul terme (`x`, `2q`). */
const MAX_INTEGER_EXPONENT = 1000n;
/**
 * Plafond du nombre de termes de la puissance DÉVELOPPÉE, base à plusieurs termes : la
 * normalisation développe `(x+y+z)^{k}`. Mesuré sans lui : 60 s pour `(a+b+c+d+f+g)^{n+20}`.
 */
const MAX_EXPANDED_TERMS = 64;

/** Ce que la règle demande à la normalisation, en rappels (dépendance circulaire sinon). */
export interface IntegerShiftContext {
	/** La valeur rationnelle exacte du nœud, ou `null` s'il n'en a pas une. */
	rationalValue: (node: MathNode) => Rational | null;
	/** L'exposant séparé en partie entière constante et reste, ou `null` si elle est nulle. */
	splitExponent: (exponent: MathNode) => { shift: bigint; rest: MathNode } | null;
	/** Le nombre de termes de la base normalisée, ou `null` si elle ne se normalise pas. */
	termCount: (base: MathNode) => number | null;
}

const absolute = (value: bigint): bigint => (value < 0n ? -value : value);

function integerNode(value: bigint): MathNode {
	const magnitude = number(absolute(value).toString());
	return value < 0n ? opposite(magnitude) : magnitude;
}

/** `y^{(n)}`, `f^{(2)}` : notation de la dérivée n-ième. */
function isNthDerivativeNotation(node: SuperscriptNode): boolean {
	return isDelimiter(node.superscript) && isVariable(node.base);
}

/** Vrai si `base^{power}` se développe en un nombre raisonnable de termes. */
function isCheapPower(base: MathNode, power: bigint, ctx: IntegerShiftContext): boolean {
	if (power > MAX_INTEGER_EXPONENT) return false;
	const terms = ctx.termCount(base);
	if (terms === null) return false;
	if (terms <= 1) return true;
	// Combinaisons avec répétition : C(terms + power − 1, power) termes
	let expanded = 1;
	for (let i = 1; i <= Number(power); i++) {
		expanded = (expanded * (terms + i - 1)) / i;
		if (expanded > MAX_EXPANDED_TERMS) return false;
	}
	return true;
}

/** `2^{3!}` → `2^{6}` : l'exposant de valeur entière, écrit comme un entier. */
function computeConstantExponentAt(node: MathNode, ctx: IntegerShiftContext): MathNode | null {
	if (!isSuperscript(node) || node.superscript.type === 'number') return null;
	if (isNthDerivativeNotation(node)) return null;
	const exponent = ctx.rationalValue(node.superscript);
	if (exponent === null || exponent.d !== 1n) return null;
	if (!isCheapPower(node.base, absolute(exponent.n), ctx)) return null;
	return superscript(node.base, integerNode(exponent.n));
}

/** À appeler AVANT `expandPositiveBasePowers`, qui laisse les exposants rationnels intacts. */
export function computeConstantExponents(node: MathNode, ctx: IntegerShiftContext): MathNode {
	return mapNode(node, (current) => computeConstantExponentAt(current, ctx) ?? current);
}

/** `a^{u+k}` → `a^{u}·a^{k}` (ou `a^{u}/a^{-k}`) ; `null` quand il n'y a rien à faire. */
function splitIntegerShiftAt(node: MathNode, ctx: IntegerShiftContext): MathNode | null {
	if (!isSuperscript(node) || isNthDerivativeNotation(node)) return null;
	// Base rationnelle : déjà traitée ailleurs, et `0^{n-1}` donnerait une division par zéro
	if (ctx.rationalValue(node.base) !== null) return null;
	if (findFirst(node.base, isUnit) !== undefined) return null;
	// Exposant rationnel : la forme normale sait déjà faire
	if (ctx.rationalValue(node.superscript) !== null) return null;

	const split = ctx.splitExponent(node.superscript);
	if (split === null) return null;
	const magnitude = absolute(split.shift);
	if (!isCheapPower(node.base, magnitude, ctx)) return null;

	const power = superscript(node.base, split.rest);
	const shifted = superscript(node.base, number(magnitude.toString()));
	return split.shift > 0n ? multiply(power, shifted, 'cross') : divide(power, shifted, 'fraction');
}

/**
 * À appeler APRÈS `expandPositiveBasePowers` : les bases positives (rationnelles ou déclarées) y
 * sont déjà des exponentielles.
 */
export function splitIntegerShifts(node: MathNode, ctx: IntegerShiftContext): MathNode {
	return mapNode(node, (current) => splitIntegerShiftAt(current, ctx) ?? current);
}
