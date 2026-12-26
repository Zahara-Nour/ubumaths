/**
 * Forme exigée « toute écriture exacte réduite » (outils-manquants n° 62).
 *
 * Sans forme exigée, l'écriture de l'attendue sert de modèle de forme : attendu π/2 − 1/2,
 * (π − 1)/2 était refusé. Avec cette forme, l'attendue n'est plus un modèle : toute écriture
 * de même valeur (jugée ailleurs) est juste s'il n'y reste rien à calculer. Sinon elle est
 * refusée avec ce qu'il reste à faire : fraction à réduire, calcul entre nombres, termes
 * semblables à regrouper, racine à simplifier.
 * Décisions de David : phase 0 du 2026-11-29 (journal `outil-ecritures-exactes`).
 *
 * La valeur exacte d'un morceau d'écriture est lue par `exactRational` (forme canonique) :
 * √2 × √2, cos(π/3), ln 1, e⁰ valent un rationnel, donc un calcul reste à faire.
 *
 * Variante « sans racine au dénominateur » (outils-manquants n° 77, phase 0 du 2026-11-29) :
 * même lecture, plus aucune racine sous une barre de fraction (3/√2, 1/(√5 − 2)) ; ce défaut est
 * dit en premier.
 */

import type { MathNode, Rational } from '#lib/mathAST/index.ts';
import {
	divide,
	flattenProductShallow,
	flattenSumShallow,
	isNumber,
	toLatex
} from '#lib/mathAST/index.ts';
import { extractExactRational } from '#lib/mathAST/common/numeric.ts';
import { exactRational } from '#lib/mathAST/normal/canonical-form.ts';

// =============================================================================
// TYPES
// =============================================================================

/** Ce qu'il reste à faire dans l'écriture (`ok` : rien) */
export type ExactReducedAnalysis =
	| { kind: 'ok' }
	| { kind: 'fraction' }
	| { kind: 'calculation' }
	| { kind: 'likeTerms' }
	| { kind: 'radical' };

type Fault = Exclude<ExactReducedAnalysis['kind'], 'ok'>;

/** Ce qu'il reste à faire pour la forme « sans racine au dénominateur » */
export type ExactNoRadicalDenominatorAnalysis =
	ExactReducedAnalysis | { kind: 'radicalDenominator' } | { kind: 'rootOfFraction' };

// =============================================================================
// CONSTANTES
// =============================================================================

/** Message lu par l'élève, selon ce qu'il reste à faire */
export const EXACT_REDUCED_FEEDBACK = {
	fraction: 'Réduis la fraction.',
	calculation: 'Il reste un calcul à faire.',
	likeTerms: 'Regroupe les termes semblables.',
	radical: 'Simplifie la racine.'
} as const satisfies Record<Fault, string>;

/** Message lu par l'élève quand une racine reste sous une barre de fraction */
export const EXACT_NO_RADICAL_DENOMINATOR_FEEDBACK = 'Il reste une racine au dénominateur.';

/**
 * Plus grand k essayé pour trouver un facteur carré k² sous une racine : au-delà, la
 * racine est tenue pour simplifiée (une saisie de 40 chiffres ne doit pas bloquer le juge).
 */
const MAX_SQUARE_FACTOR_ROOT = 10_000n;

// =============================================================================
// FONCTIONS
// =============================================================================

/** Parenthèses retirées (le regroupement est porté par l'arbre) */
export function unwrap(node: MathNode): MathNode {
	return node.type === 'delimiter' && node.delimiters === 'parentheses'
		? unwrap(node.content)
		: node;
}

/** Entier positif porté par un littéral (`4`), sinon `null` */
export function positiveInteger(node: MathNode): bigint | null {
	const n = unwrap(node);
	if (!isNumber(n) || !/^\d+$/.test(n.value)) return null;
	const value = BigInt(n.value);
	return value > 0n ? value : null;
}

export function gcd(a: bigint, b: bigint): bigint {
	let [x, y] = [a < 0n ? -a : a, b < 0n ? -b : b];
	while (y !== 0n) [x, y] = [y, x % y];
	return x;
}

/** Entier positif, ou son opposé (`−5`) : la valeur absolue, sinon `null` */
export function signedIntegerMagnitude(node: MathNode): bigint | null {
	const n = unwrap(node);
	return n.type === 'opposite' ? positiveInteger(n.operand) : positiveInteger(n);
}

/**
 * Rationnel écrit sans calcul : `3`, `0,25`, `−5`, `5/3`, `−5/3` (fraction irréductible
 * d'entiers, signe devant ou au numérateur). `6/4`, `6/1`, `0,5/2`, `5/−3` n'en sont pas.
 */
function isRationalLiteral(node: MathNode): boolean {
	const n = unwrap(node);
	if (isNumber(n) || isPowerOfTen(n) || isScientificNotation(n)) return true;
	if (n.type === 'opposite')
		return unwrap(n.operand).type !== 'opposite' && isRationalLiteral(n.operand);
	if (n.type === 'division') {
		const num = signedIntegerMagnitude(n.numerator);
		const den = positiveInteger(n.denominator);
		return num !== null && den !== null && den > 1n && gcd(num, den) === 1n;
	}
	return false;
}

/**
 * Puissance de 10 d'exposant entier autre que 0 et 1 (`10^{-3}`, `10^{6}`) : écriture exacte
 * usuelle, gardée telle quelle (décision de David du 2026-11-29). `2^{10}`, `3^{-1}` ne le sont pas.
 */
export function isPowerOfTen(node: MathNode): boolean {
	const n = unwrap(node);
	if (n.type !== 'superscript') return false;
	const base = unwrap(n.base);
	if (!isNumber(base) || base.value !== '10') return false;
	const exponent = signedIntegerMagnitude(n.superscript);
	if (exponent === null || exponent === 0n) return false;
	return !(unwrap(n.superscript).type !== 'opposite' && exponent === 1n);
}

/** Nombre écrit d'un chiffre non nul avant la virgule (1 ≤ |a| < 10), signe moins permis */
function isScientificMantissa(node: MathNode): boolean {
	const n = unwrap(node);
	const number = n.type === 'opposite' ? unwrap(n.operand) : n;
	return isNumber(number) && /^[1-9]([.,]\d+)?$/.test(number.value) && number.value !== '1';
}

/**
 * Notation scientifique : a × 10ⁿ, a d'un chiffre non nul avant la virgule, autre que 1
 * (`3 \times 10^{-3}`, `-2,5 \times 10^{6}`). `12 \times 10^3`, `0,5 \times 10^{-3}`, `1 \times 10^3`
 * n'en sont pas : un calcul reste à faire.
 */
export function isScientificNotation(node: MathNode): boolean {
	const n = unwrap(node);
	if (n.type !== 'multiplication') return false;
	const factors = flattenProductShallow(n).map(({ factor }) => factor);
	return factors.length === 2 && isScientificMantissa(factors[0]) && isPowerOfTen(factors[1]);
}

/** Racine carrée d'un nombre rationnel (`√2`, `√(1/2)`) */
function isNumericRadical(node: MathNode): boolean {
	const n = unwrap(node);
	return (
		n.type === 'function' &&
		n.name === 'sqrt' &&
		n.args.length === 1 &&
		extractExactRational(n.args[0]) !== null
	);
}

/** Les deux écritures ne diffèrent que d'un facteur rationnel (π et 2π, √2 et 3√2) */
function differByRationalFactor(a: MathNode, b: MathNode): boolean {
	return exactRational(divide(a, b, 'fraction')) !== null;
}

/** Une paire du tableau satisfait `test` */
function somePair<T>(items: readonly T[], test: (a: T, b: T) => boolean): boolean {
	for (let i = 0; i < items.length; i++) {
		for (let j = i + 1; j < items.length; j++) {
			if (test(items[i], items[j])) return true;
		}
	}
	return false;
}

/**
 * Coefficient entier d'un terme (`2π` → 2, `π` → 1, `−3√2` → 3) ; `null` s'il porte une
 * fraction ou un décimal (le terme n'est pas « entier » : pas de fraction à réduire lue ici).
 */
function integerCoefficient(term: MathNode): bigint | null {
	let coefficient = 1n;
	for (const { factor } of flattenProductShallow(unwrap(term))) {
		const f = unwrap(factor);
		const inner = f.type === 'opposite' ? unwrap(f.operand) : f;
		if (inner.type === 'division') return null;
		if (!isNumber(inner)) continue;
		const value = positiveInteger(inner);
		if (value === null) return null;
		coefficient *= value;
	}
	return coefficient;
}

/** PGCD des coefficients entiers des termes (`2π − 2` → 2), `null` si l'un n'est pas entier */
function integerContent(node: MathNode): bigint | null {
	let content = 0n;
	for (const { term } of flattenSumShallow(unwrap(node))) {
		const t = unwrap(term);
		const coefficient = integerCoefficient(t.type === 'opposite' ? t.operand : t);
		if (coefficient === null) return null;
		content = gcd(content, coefficient);
	}
	return content;
}

/** Une fraction est écrite parmi les termes ou facteurs de `node` (fraction de fractions) */
function holdsFraction(node: MathNode): boolean {
	return flattenSumShallow(unwrap(node)).some(({ term }) => {
		const t = unwrap(term);
		return flattenProductShallow(t.type === 'opposite' ? unwrap(t.operand) : t).some(
			({ factor }) => unwrap(factor).type === 'division'
		);
	});
}

/** Ce qu'il reste à faire sur `node` lui-même (ses enfants sont lus ensuite) */
function faultHere(node: MathNode): Fault | null {
	// Racine : rationnelle (√4), d'une fraction (√(1/2)), d'un entier à facteur carré (√8)
	if (node.type === 'function' && node.name === 'sqrt' && node.args.length === 1) {
		const radicand = extractExactRational(node.args[0]);
		if (radicand !== null) {
			if (radicand.d !== 1n) return 'radical';
			for (let k = 2n; k <= MAX_SQUARE_FACTOR_ROOT && k * k <= radicand.n; k++) {
				if (radicand.n % (k * k) === 0n) return 'radical';
			}
		}
		if (exactRational(node) !== null) return 'radical';
	}

	// Signe double : −(−π)
	if (node.type === 'opposite' && unwrap(node.operand).type === 'opposite') return 'calculation';

	// Exposant qui vaut 1 ou 0 : π¹, 10^{-0}
	if (node.type === 'superscript') {
		const exponent = exactRational(node.superscript);
		if (exponent !== null && exponent.n === 1n && exponent.d === 1n) return 'calculation';
		// Exposant nul, −0 compris (lu comme un zéro signé) : 10^{-0}
		if (exponent?.n === 0n || unwrap(node.superscript).type === 'signed-zero') return 'calculation';
	}

	if (node.type === 'division') {
		const num = signedIntegerMagnitude(node.numerator);
		const den = positiveInteger(node.denominator);
		if (num !== null && den !== null && den > 1n && gcd(num, den) > 1n) return 'fraction';
		// Dénominateur négatif : π/(−2)
		if (isNegativeWriting(node.denominator)) return 'calculation';
		// Même base en haut et en bas : π²/π, e²/e
		if (sharesBase(node.numerator, node.denominator)) return 'calculation';
		if (holdsFraction(node.numerator) || holdsFraction(node.denominator)) return 'calculation';
		const denominator = exactRational(node.denominator);
		if (denominator !== null && denominator.n === denominator.d) return 'calculation';
		const numContent = integerContent(node.numerator);
		const denContent = integerContent(node.denominator);
		if (numContent !== null && denContent !== null && gcd(numContent, denContent) > 1n) {
			return 'fraction';
		}
	}

	// Un calcul qui donne un rationnel, écrit autrement qu'un rationnel (2 × 3, ln 1, e⁰)
	if (
		node.type !== 'number' &&
		node.type !== 'delimiter' &&
		!isRationalLiteral(node) &&
		exactRational(node) !== null
	) {
		return 'calculation';
	}

	if (node.type === 'addition' || node.type === 'subtraction') {
		const terms = flattenSumShallow(node).map(({ term }) => term);
		const rational = terms.filter((t) => exactRational(t) !== null);
		if (rational.length > 1) return 'calculation';
		if (rational.some((t) => exactRational(t)?.n === 0n)) return 'calculation';
		const symbolic = terms.filter((t) => exactRational(t) === null);
		if (somePair(symbolic, differByRationalFactor)) return 'likeTerms';
	}

	if (node.type === 'multiplication' && !isScientificNotation(node)) {
		const factors = flattenProductShallow(node).map(({ factor }) => factor);
		const rational = factors.filter((f) => exactRational(f) !== null);
		if (rational.length > 1) return 'calculation';
		if (rational.some((f) => isUnit(exactRational(f)))) return 'calculation';
		// Fraction multipliée par un nombre ou une autre fraction : π/2 × 2, ½ × π/3, 2 × (−π/4)
		const fractions = factors.filter((f) => fractionOf(f) !== null);
		if (fractions.length > 1) return 'calculation';
		if (
			fractions.length === 1 &&
			rational.some((f) => f !== fractions[0]) &&
			!isIntegerTimesReducedFraction(factors, rational, fractions[0])
		) {
			return 'calculation';
		}
		const symbolic = factors.filter((f) => exactRational(f) === null);
		if (symbolic.filter(isNumericRadical).length > 1) return 'calculation';
		if (somePair(symbolic, differByRationalFactor)) return 'calculation';
	}

	return null;
}

/**
 * Entier seul devant une fraction dont il ne reste rien à faire avec lui : `3 × √2/2`,
 * `√2/2 × 3`, `3 × (π − 1)/2` (David, 2026-11-29 : même écriture que `√2 × 3/2`, juste).
 * Refusé : `2 × π/4` (entier et dénominateur se simplifient), `3 × 2√2/5` (3 × 2 à calculer),
 * `1,5 × √2/2` (décimal), `3 × √2/2 × √3` (deux facteurs seulement : √2 × √3 à calculer),
 * `−3 × (−π/2)` (deux signes moins).
 */
function isIntegerTimesReducedFraction(
	factors: MathNode[],
	rational: MathNode[],
	fraction: MathNode
): boolean {
	if (factors.length !== 2 || rational.length !== 1) return false;
	if (isNegativeWriting(rational[0]) && isNegativeWriting(fraction)) return false;
	const integer = signedIntegerMagnitude(rational[0]);
	const f = fractionOf(fraction);
	if (integer === null || f === null) return false;
	const den = positiveInteger(f.denominator);
	return den !== null && gcd(integer, den) === 1n && integerContent(f.numerator) === 1n;
}

/** Fraction écrite, signe moins devant permis (`π/4`, `−π/4`), sinon `null` */
function fractionOf(node: MathNode): Extract<MathNode, { type: 'division' }> | null {
	const n = unwrap(node);
	const inner = n.type === 'opposite' ? unwrap(n.operand) : n;
	return inner.type === 'division' ? inner : null;
}

/** Écriture qui commence par un signe moins (`−2`, `−π`) */
function isNegativeWriting(node: MathNode): boolean {
	return unwrap(node).type === 'opposite';
}

/** Base d'un facteur : `π` pour `π²`, le facteur lui-même sinon (en LaTeX, pour comparer) */
function baseLatex(factor: MathNode): string {
	const f = unwrap(factor);
	return toLatex(f.type === 'superscript' ? f.base : f);
}

/** Bases non numériques des facteurs d'une écriture (`2π²` → π) */
function symbolicBases(node: MathNode): Set<string> {
	const n = unwrap(node);
	const factors = flattenProductShallow(n.type === 'opposite' ? unwrap(n.operand) : n);
	return new Set(
		factors
			.map(({ factor }) => factor)
			.filter((f) => exactRational(f) === null)
			.map(baseLatex)
	);
}

/** Le numérateur et le dénominateur ont un facteur de même base (π²/π) */
function sharesBase(numerator: MathNode, denominator: MathNode): boolean {
	const top = symbolicBases(numerator);
	return [...symbolicBases(denominator)].some((base) => top.has(base));
}

/** 1 ou −1 */
function isUnit(r: Rational | null): boolean {
	return r !== null && r.d === 1n && (r.n === 1n || r.n === -1n);
}

/** Plus grand exposant entier (en valeur absolue) lu sans refuser l'écriture */
const MAX_EXPONENT = 1000n;

/** Un exposant entier écrit dépasse `MAX_EXPONENT` */
function hasHugeExponent(node: MathNode): boolean {
	if (node.type === 'superscript') {
		const exponent = signedIntegerMagnitude(node.superscript);
		if (exponent !== null && exponent > MAX_EXPONENT) return true;
	}
	return childrenOf(node).some(hasHugeExponent);
}

/** Enfants d'un nœud, dans l'ordre de lecture */
function childrenOf(node: MathNode): MathNode[] {
	switch (node.type) {
		case 'addition':
		case 'subtraction':
		case 'multiplication':
			return [node.left, node.right];
		case 'division':
			return [node.numerator, node.denominator];
		case 'opposite':
		case 'positive':
			return [node.operand];
		case 'delimiter':
			return [node.content];
		case 'superscript':
			return [node.base, node.superscript];
		case 'function':
			return [...node.args, ...(node.power ? [node.power] : [])];
		default:
			return [];
	}
}

/** Première chose à faire, en lisant l'écriture de l'extérieur vers l'intérieur */
function firstFault(node: MathNode): Fault | null {
	const here = faultHere(node);
	if (here !== null) return here;
	for (const child of childrenOf(node)) {
		const fault = firstFault(child);
		if (fault !== null) return fault;
	}
	return null;
}

/**
 * Lit une réponse déjà analysée (parenthèses inutiles retirées) et dit ce qu'il y reste à
 * faire. La valeur n'est pas jugée ici.
 */
export function analyzeExactReduced(node: MathNode): ExactReducedAnalysis {
	// Exposant démesuré (10^{99999999}) : la valeur exacte coûterait des secondes, et aucun
	// élève ne l'écrit ; refusé sans calcul
	if (hasHugeExponent(node)) return { kind: 'calculation' };
	const fault = firstFault(node);
	return fault === null ? { kind: 'ok' } : { kind: fault };
}

/** Racine (carrée ou d'indice n) écrite quelque part dans `node` */
function containsRoot(node: MathNode): boolean {
	if (node.type === 'function' && node.name === 'sqrt') return true;
	return childrenOf(node).some(containsRoot);
}

/** Une racine est écrite sous une barre de fraction, à quelque profondeur que ce soit */
function hasRadicalInDenominator(node: MathNode): boolean {
	if (node.type === 'division' && containsRoot(node.denominator)) return true;
	return childrenOf(node).some(hasRadicalInDenominator);
}

/**
 * Comme `analyzeExactReduced`, avec en plus aucune racine au dénominateur (dite d'abord :
 * 6/(2√2) → racine au dénominateur, pas fraction à réduire).
 */
export function analyzeExactNoRadicalDenominator(
	node: MathNode
): ExactNoRadicalDenominatorAnalysis {
	if (hasRadicalInDenominator(node)) return { kind: 'radicalDenominator' };
	const analysis = analyzeExactReduced(node);
	// √(1/2) : racine au dénominateur cachée, valeur juste (E95, David, 2026-12-05)
	if (analysis.kind === 'radical' && hasRootOfFraction(node)) return { kind: 'rootOfFraction' };
	return analysis;
}

/** Une racine (carrée ou d'indice n) d'une fraction non entière (√(1/2), ∛(1/2)) est écrite dans `node` */
function hasRootOfFraction(node: MathNode): boolean {
	if (node.type === 'function' && node.name === 'sqrt' && node.args.length === 1) {
		const radicand = extractExactRational(node.args[0]);
		if (radicand !== null && radicand.d !== 1n) return true;
	}
	return childrenOf(node).some(hasRootOfFraction);
}

/** Message de l'élève pour une analyse « sans racine au dénominateur » refusée */
export function exactNoRadicalDenominatorFeedback(
	analysis: Exclude<ExactNoRadicalDenominatorAnalysis, { kind: 'ok' } | { kind: 'rootOfFraction' }>
): string {
	return analysis.kind === 'radicalDenominator'
		? EXACT_NO_RADICAL_DENOMINATOR_FEEDBACK
		: EXACT_REDUCED_FEEDBACK[analysis.kind];
}
