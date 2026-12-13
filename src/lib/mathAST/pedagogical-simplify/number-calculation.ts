/**
 * Pedagogical Simplify — les étapes d'un calcul de nombres (outil 122)
 *
 * Phase 0 validée par David le 2026-12-13 (`docs/wip/outil-122-progress.md`
 * § 2). Sans étape du moteur pédagogique, `.simplifier` montrait le nombre de
 * ces calculs sans rien expliquer (`without-steps.ts`) ; ADR 0007 : « ce qu'on
 * ne sait pas expliquer, on ne le fait pas ». Quatre familles, dans une
 * expression SANS LETTRE (π, e et i sont des nombres) ni décimal tapé :
 *
 * - D. un quotient de complexes : on multiplie en haut et en bas par le
 *   conjugué, on développe le numérateur, (a − bi)(a + bi) = a² + b² ;
 * - B. une racine carrée chassée d'un dénominateur a ± b : la quantité
 *   conjuguée, (a − b)(a + b) = a² − b² ;
 * - A. les valeurs remarquables d'arcsin, arccos et arctan ;
 * - C. les factorielles (10!/6!, 5!, 0!) et les coefficients binomiaux.
 *
 * Chaque famille dit elle-même quand elle calcule (chantier fusion-moteurs,
 * § 3.15 ; avant, elle s'abstenait si sa dernière image ne s'écrivait pas comme
 * le moteur de calcul, `simplify`) : `n!` jusqu'à 15! ; la racine chassée
 * seulement si la réponse a + b√r est plus courte que l'écriture tapée ; un
 * quotient de complexes et une valeur remarquable, toujours. Chaque image est
 * vérifiée égale à l'entrée : une étape fausse ne s'affiche jamais.
 *
 * @module mathAST/pedagogical-simplify/number-calculation
 */

import type { MathNode } from '../types';
import type { Rational } from '../normal/types';
import { flattenSumShallow } from '../flatten';
import { computeCost } from '../simplify/cost';
import {
	add,
	fraction,
	func,
	imaginaryUnit,
	implicitMultiply,
	multiply,
	number,
	opposite,
	parentheses,
	piConstant,
	subtract
} from '../factory';
import {
	addRational,
	divRational,
	fromInteger,
	isNegative,
	isOne,
	isZero,
	mulRational,
	negRational,
	subRational
} from '../normal/rational';
import { findNodes, mapNode, mapNodeTopDown } from '../transforms';
import { toLatex } from '../latex-generator';
import { evaluate } from '../eval/evaluate';
import { getVariables } from '../eval/substitute';
import { hasDecimalLiteral } from '../tidy/decimal';
import { areEquivalent } from '../equivalence';
import { expand } from './expand';
import { expandIfShorter, type MakeStep } from './reduce-steps';
import { unwrapGrouping } from './expand-format';
import type { PedagogicalSimplifyStep } from './types';

// =============================================================================
// Types
// =============================================================================

/** Ce que rend une famille : le nombre atteint, les étapes, leur version résumée. */
export interface NumberCalculation {
	readonly result: MathNode;
	readonly steps: readonly PedagogicalSimplifyStep[];
	/** Les mêmes étapes, le développement du numérateur résumé (famille D). */
	readonly summary: readonly PedagogicalSimplifyStep[];
}

/** Un nombre complexe à parties rationnelles : a + bi. */
interface Gaussian {
	readonly re: Rational;
	readonly im: Rational;
}

/** Un terme d'un dénominateur a ± b : q ou q√r (r entier, pas un carré). */
interface RadicalTerm {
	readonly coefficient: Rational;
	readonly radicand: bigint | null;
}

/** Une valeur remarquable d'une réciproque : l'argument (décimal) et l'angle kπ/m. */
interface InverseValue {
	readonly argument: number;
	readonly turns: readonly [number, number];
}

/** Une image d'une chaîne locale : sa règle, son titre. */
interface ChainImage {
	readonly rule: string;
	readonly description: string;
	readonly image: MathNode;
}

// =============================================================================
// Constantes
// =============================================================================

/**
 * Écart toléré avant de dire qu'un argument est hors de [−1 ; 1] ou n'est pas
 * entier : `log₅(125)` vaut 3,0000000000000004 en flottant (revue).
 */
const REMARK_TOLERANCE = 1e-9;

/** Écart toléré entre l'argument et une valeur remarquable (décimaux). */
const TOLERANCE = 1e-12;

/** Au-delà, `n!` n'est pas écrit en produit : une étape « on calcule » (phase 0). */
const MAX_WRITTEN_FACTORIAL = 10;

/**
 * Au-delà, `n!` n'est pas calculé et reste écrit (`16!`, `20!`) : la limite du
 * moteur de calcul d'avant (15! = 1 307 674 368 000), écrite ici depuis son
 * retrait (chantier fusion-moteurs, § 3.15). Lue aussi par `without-steps.ts`.
 */
export const MAX_COMPUTED_FACTORIAL = 15;

/** Au-delà, `n!/m!` et `binom(n, k)` ne s'écrivent pas en produit : rien ici. */
const MAX_WRITTEN_FACTORS = 10;

/** Au plus autant d'occurrences calculées dans une même expression (`5! + 3!`). */
const MAX_OCCURRENCES = 8;

/** Au-delà, une puissance n'est pas lue comme un nombre complexe. */
const MAX_COMPLEX_POWER = 10;

const HALF = 0.5;
const SQRT2_2 = Math.SQRT2 / 2;
const SQRT3_2 = Math.sqrt(3) / 2;
const SQRT3 = Math.sqrt(3);
const SQRT3_3 = Math.sqrt(3) / 3;

/**
 * Les valeurs remarquables (phase 0) : arcsin, arccos de 0, ±1/2, ±√2/2,
 * ±√3/2, ±1 ; arctan de 0, ±1, ±√3, ±√3/3. L'angle kπ/m est `turns`.
 */
const INVERSE_VALUES: Readonly<Record<string, readonly InverseValue[]>> = {
	arcsin: [
		{ argument: 0, turns: [0, 1] },
		{ argument: HALF, turns: [1, 6] },
		{ argument: SQRT2_2, turns: [1, 4] },
		{ argument: SQRT3_2, turns: [1, 3] },
		{ argument: 1, turns: [1, 2] },
		{ argument: -HALF, turns: [-1, 6] },
		{ argument: -SQRT2_2, turns: [-1, 4] },
		{ argument: -SQRT3_2, turns: [-1, 3] },
		{ argument: -1, turns: [-1, 2] }
	],
	arccos: [
		{ argument: 0, turns: [1, 2] },
		{ argument: HALF, turns: [1, 3] },
		{ argument: SQRT2_2, turns: [1, 4] },
		{ argument: SQRT3_2, turns: [1, 6] },
		{ argument: 1, turns: [0, 1] },
		{ argument: -HALF, turns: [2, 3] },
		{ argument: -SQRT2_2, turns: [3, 4] },
		{ argument: -SQRT3_2, turns: [5, 6] },
		{ argument: -1, turns: [1, 1] }
	],
	arctan: [
		{ argument: 0, turns: [0, 1] },
		{ argument: 1, turns: [1, 4] },
		{ argument: SQRT3, turns: [1, 3] },
		{ argument: SQRT3_3, turns: [1, 6] },
		{ argument: -1, turns: [-1, 4] },
		{ argument: -SQRT3, turns: [-1, 3] },
		{ argument: -SQRT3_3, turns: [-1, 6] }
	]
};

/** La fonction dont chaque réciproque inverse la restriction, et l'intervalle de ses valeurs. */
const INVERSE_OF: Readonly<Record<string, { direct: string; range: string }>> = {
	arcsin: { direct: 'sin', range: '\\left[ -\\dfrac{\\pi}{2} ; \\dfrac{\\pi}{2} \\right]' },
	arccos: { direct: 'cos', range: '[0 ; \\pi]' },
	arctan: { direct: 'tan', range: '\\left] -\\dfrac{\\pi}{2} ; \\dfrac{\\pi}{2} \\right[' }
};

// =============================================================================
// Fonctions — lecture
// =============================================================================

/** Un calcul de nombres : sans lettre, sans décimal tapé, sans pourcentage. */
function isNumberCalculation(node: MathNode): boolean {
	return (
		getVariables(node).size === 0 &&
		!hasDecimalLiteral(node) &&
		findNodes(node, (part) => part.type === 'percentage').length === 0
	);
}

/** La valeur décimale d'un nombre sans lettre, ou `null`. */
function decimalValue(node: MathNode): number | null {
	try {
		const result = evaluate(node, { mode: 'decimal' });
		return result.status === 'value' && typeof result.value === 'number' && isFinite(result.value)
			? result.value
			: null;
	} catch {
		return null;
	}
}

/** Un entier positif ou nul écrit (`6`), ou `null`. */
function writtenInteger(node: MathNode): bigint | null {
	const bare = unwrapGrouping(node);
	return bare.type === 'number' && /^\d+$/.test(bare.value) ? BigInt(bare.value) : null;
}

function isSum(node: MathNode): boolean {
	return node.type === 'addition' || node.type === 'subtraction';
}

function isWrittenOne(node: MathNode): boolean {
	return node.type === 'number' && node.value === '1';
}

function times(a: Gaussian, b: Gaussian): Gaussian {
	return {
		re: subRational(mulRational(a.re, b.re), mulRational(a.im, b.im)),
		im: addRational(mulRational(a.re, b.im), mulRational(a.im, b.re))
	};
}

function conjugate(z: Gaussian): Gaussian {
	return { re: z.re, im: negRational(z.im) };
}

function squaredModulus(z: Gaussian): Rational {
	return addRational(mulRational(z.re, z.re), mulRational(z.im, z.im));
}

function realGaussian(re: Rational): Gaussian {
	return { re, im: fromInteger(0) };
}

/** Le nombre complexe a + bi qu'écrit le nœud, parties rationnelles ; `null` sinon. */
function readGaussian(node: MathNode): Gaussian | null {
	switch (node.type) {
		case 'number':
			return /^\d+$/.test(node.value) ? realGaussian(fromInteger(BigInt(node.value))) : null;
		case 'complex': {
			const re = readGaussian(node.real);
			const im = readGaussian(node.imaginary);
			if (re === null || im === null || !isZero(re.im) || !isZero(im.im)) return null;
			return { re: re.re, im: im.re };
		}
		case 'delimiter':
			return node.semantic === undefined || node.semantic === 'grouping'
				? readGaussian(node.content)
				: null;
		case 'positive':
			return readGaussian(node.operand);
		case 'opposite': {
			const value = readGaussian(node.operand);
			return value === null ? null : { re: negRational(value.re), im: negRational(value.im) };
		}
		case 'addition':
		case 'subtraction': {
			const left = readGaussian(node.left);
			const right = readGaussian(node.right);
			if (left === null || right === null) return null;
			const combine = node.type === 'addition' ? addRational : subRational;
			return { re: combine(left.re, right.re), im: combine(left.im, right.im) };
		}
		case 'multiplication': {
			const left = readGaussian(node.left);
			const right = readGaussian(node.right);
			return left === null || right === null ? null : times(left, right);
		}
		case 'division': {
			const top = readGaussian(node.numerator);
			const bottom = readGaussian(node.denominator);
			if (top === null || bottom === null) return null;
			const norm = squaredModulus(bottom);
			if (isZero(norm)) return null;
			const product = times(top, conjugate(bottom));
			return { re: divRational(product.re, norm), im: divRational(product.im, norm) };
		}
		case 'superscript': {
			const base = readGaussian(node.base);
			const exponent = writtenInteger(node.superscript);
			if (base === null || exponent === null || exponent > BigInt(MAX_COMPLEX_POWER)) return null;
			let value = realGaussian(fromInteger(1));
			for (let k = 0n; k < exponent; k++) value = times(value, base);
			return value;
		}
		default:
			return null;
	}
}

/** `√r`, r entier ≥ 2 qui n'est pas un carré : r ; `null` sinon (`∛2`, `√4`). */
function squareRootOfInteger(node: MathNode): bigint | null {
	if (node.type !== 'function' || node.name !== 'sqrt' || node.base !== undefined) return null;
	if (node.args.length !== 1) return null;
	const radicand = writtenInteger(node.args[0]);
	if (radicand === null || radicand < 2n) return null;
	const root = BigInt(Math.round(Math.sqrt(Number(radicand))));
	return root * root === radicand ? null : radicand;
}

/** Un terme q ou q√r d'un dénominateur, r entier qui n'est pas un carré ; `null` sinon. */
function readRadicalTerm(node: MathNode): RadicalTerm | null {
	const bare = unwrapGrouping(node);
	if (bare.type === 'opposite') {
		const term = readRadicalTerm(bare.operand);
		return term === null ? null : { ...term, coefficient: negRational(term.coefficient) };
	}
	const integer = writtenInteger(bare);
	if (integer !== null) return { coefficient: fromInteger(integer), radicand: null };
	const radicand = squareRootOfInteger(bare);
	if (radicand !== null) return { coefficient: fromInteger(1), radicand };
	if (bare.type === 'multiplication') {
		const coefficient = writtenInteger(bare.left);
		const root = squareRootOfInteger(bare.right);
		if (coefficient !== null && root !== null) {
			return { coefficient: fromInteger(coefficient), radicand: root };
		}
	}
	return null;
}

/** Le carré d'un terme : q² ou q²r. */
function squareOf(term: RadicalTerm): Rational {
	const square = mulRational(term.coefficient, term.coefficient);
	return term.radicand === null ? square : mulRational(square, fromInteger(term.radicand));
}

// =============================================================================
// Fonctions — écriture
// =============================================================================

/** Un rationnel écrit : `3`, `\frac{3}{5}`, `−\frac{1}{5}` (jamais de nombre négatif littéral). */
function rationalNode(r: Rational): MathNode {
	if (isNegative(r)) return opposite(rationalNode(negRational(r)));
	return r.d === 1n
		? number(r.n.toString())
		: fraction(number(r.n.toString()), number(r.d.toString()));
}

/** bi pour b > 0 : `i`, `5i`, `\frac{3}{5}i`. */
function imaginaryTerm(b: Rational): MathNode {
	return isOne(b) ? imaginaryUnit() : implicitMultiply(rationalNode(b), imaginaryUnit());
}

/** a + bi écrit : `1 + i`, `−i`, `−\frac{1}{5} + \frac{3}{5}i`. */
function gaussianNode(z: Gaussian): MathNode {
	if (isZero(z.im)) return rationalNode(z.re);
	const magnitude = imaginaryTerm(isNegative(z.im) ? negRational(z.im) : z.im);
	if (isZero(z.re)) return isNegative(z.im) ? opposite(magnitude) : magnitude;
	return isNegative(z.im)
		? subtract(rationalNode(z.re), magnitude)
		: add(rationalNode(z.re), magnitude);
}

/** Un facteur d'un produit écrit sans × : entre parenthèses s'il le faut. */
function asFactor(node: MathNode): MathNode {
	return isSum(node) || node.type === 'opposite' || node.type === 'multiplication'
		? parentheses(node)
		: node;
}

/** `10 × 9 × 8` : un produit écrit avec ×. */
function crossProduct(factors: readonly MathNode[]): MathNode {
	return factors
		.slice(1)
		.reduce((product, factor) => multiply(product, factor, 'cross'), factors[0]);
}

/** Les entiers de `from` à `to`, décroissants, écrits. */
function descending(from: bigint, to: bigint): MathNode[] {
	const factors: MathNode[] = [];
	for (let k = from; k >= to; k--) factors.push(number(k.toString()));
	return factors;
}

function factorialNode(n: bigint): MathNode {
	return func('factorial', [number(n.toString())]);
}

function productValue(from: bigint, to: bigint): bigint {
	let value = 1n;
	for (let k = from; k >= to; k--) value *= k;
	return value;
}

/** `kπ/m` écrit : `\frac{\pi}{4}`, `\frac{2\pi}{3}`, `−\frac{\pi}{6}`, `\pi`, `0`. */
function angleNode([k, m]: readonly [number, number]): MathNode {
	if (k === 0) return number('0');
	if (k < 0) return opposite(angleNode([-k, m]));
	const top = k === 1 ? piConstant() : implicitMultiply(number(String(k)), piConstant());
	return m === 1 ? top : fraction(top, number(String(m)));
}

/** `2^2`, `\left( \frac{1}{2} \right)^2` : le carré d'une partie, sans son signe. */
function squaredLatex(r: Rational): string {
	const magnitude = isNegative(r) ? negRational(r) : r;
	const written = toLatex(rationalNode(magnitude));
	return magnitude.d === 1n ? `${written}^2` : `\\left( ${written} \\right)^2`;
}

/** `(\sqrt{2})^2`, `(2\sqrt{5})^2`, `1^2` : le carré d'un terme écrit, sans son signe. */
function termSquaredLatex(term: MathNode): string {
	const bare = unwrapGrouping(term);
	const magnitude = bare.type === 'opposite' ? bare.operand : bare;
	return magnitude.type === 'number'
		? `${toLatex(magnitude)}^2`
		: `\\left( ${toLatex(magnitude)} \\right)^2`;
}

// =============================================================================
// Fonctions — garde
// =============================================================================

/** Les images sont toutes égales à l'entrée (au moins une). */
function holds(input: MathNode, images: readonly MathNode[]): boolean {
	if (images.length === 0) return false;
	try {
		return images.every((image) => areEquivalent(image, input));
	} catch {
		return false;
	}
}

// =============================================================================
// Famille D — quotient de complexes
// =============================================================================

/**
 * `(3 + i)/(2 − i)` : par le conjugué `2 + i`, le numérateur développé (les
 * étapes de `.développer`), le dénominateur par a² + b², puis a + bi.
 */
function complexQuotient(node: MathNode, makeStep: MakeStep): NumberCalculation | null {
	const quotient = unwrapGrouping(node);
	if (quotient.type !== 'division') return null;
	const top = readGaussian(quotient.numerator);
	const bottom = readGaussian(quotient.denominator);
	if (top === null || bottom === null || isZero(bottom.im)) return null;

	const conj = gaussianNode(conjugate(bottom));
	const writtenTop = unwrapGrouping(quotient.numerator);
	const writtenBottom = unwrapGrouping(quotient.denominator);
	const conjFactor = conj.type === 'complex' ? conj : parentheses(conj);
	const numerator = isWrittenOne(writtenTop)
		? conj
		: implicitMultiply(asFactor(writtenTop), conjFactor);
	const denominator = implicitMultiply(asFactor(writtenBottom), conjFactor);
	const multiplied = fraction(numerator, denominator);

	const steps: PedagogicalSimplifyStep[] = [];
	const summary: PedagogicalSimplifyStep[] = [];
	const push = (step: PedagogicalSimplifyStep) => {
		steps.push(step);
		summary.push(step);
	};
	push({
		...makeStep('complex-conjugate', node, multiplied, node, multiplied),
		description: `On multiplie le numérateur et le dénominateur par le conjugué du dénominateur, $${toLatex(conj)}$`
	});

	// Le numérateur développé, sous la barre qui ne bouge pas (les étapes de `.développer`)
	const topValue = times(top, conjugate(bottom));
	const developedTop = gaussianNode(topValue);
	const placed = (image: MathNode) => fraction(image, denominator);
	const expanded = expandIfShorter(numerator, expand);
	if (expanded !== null) {
		// La dernière ligne s'écrit a + bi (`−1 + 3i`, pas `3i − 1`)
		const lift = (step: PedagogicalSimplifyStep, last: boolean): PedagogicalSimplifyStep => ({
			...step,
			...(last && { after: developedTop }),
			globalBefore: placed(step.globalBefore ?? step.before),
			globalAfter: placed(last ? developedTop : (step.globalAfter ?? step.after))
		});
		const lastOf = (list: readonly PedagogicalSimplifyStep[]) => list.length - 1;
		steps.push(...expanded.steps.map((step, i) => lift(step, i === lastOf(expanded.steps))));
		summary.push(...expanded.summary.map((step, i) => lift(step, i === lastOf(expanded.summary))));
	} else if (toLatex(numerator) !== toLatex(developedTop)) {
		return null;
	}
	const developed = placed(developedTop);

	// Le dénominateur : (a − bi)(a + bi) = a² + b²
	const norm = squaredModulus(bottom);
	const computed = isOne(norm) ? developedTop : fraction(developedTop, rationalNode(norm));
	const normLatex = toLatex(rationalNode(norm));
	const description = isZero(bottom.re)
		? `On utilise $\\imaginaryI^2 = -1$ : $${toLatex(denominator)} = ${normLatex}$`
		: `On utilise $(a - b\\,\\imaginaryI)(a + b\\,\\imaginaryI) = a^2 + b^2$ : $${squaredLatex(bottom.re)} + ${squaredLatex(bottom.im)} = ${normLatex}$`;
	push({
		...makeStep(
			'complex-conjugate-denominator',
			denominator,
			rationalNode(norm),
			developed,
			computed
		),
		description
	});

	// a + bi : chaque partie divisée par a² + b²
	const answer = gaussianNode({
		re: divRational(topValue.re, norm),
		im: divRational(topValue.im, norm)
	});
	const images = [multiplied, developed, computed];
	if (toLatex(answer) !== toLatex(computed)) {
		push({
			...makeStep('complex-divide', computed, answer, computed, answer),
			description: `On divise la partie réelle et la partie imaginaire par $${normLatex}$`
		});
		images.push(answer);
	}
	if (!holds(node, images)) return null;
	return { result: answer, steps, summary };
}

// =============================================================================
// Famille B — racine chassée d'un dénominateur
// =============================================================================

/** `r = k²·s` : k et s, s sans facteur carré (`12` → 2 et 3). */
function squareFree(r: bigint): { root: bigint; rest: bigint } {
	let root = 1n;
	let rest = r;
	for (let k = 2n; k * k <= rest; k++) {
		while (rest % (k * k) === 0n) {
			rest /= k * k;
			root *= k;
		}
	}
	return { root, rest };
}

/** Un terme q ou q√r, r sans facteur carré (`√12` → `2√3`, `√4` n'arrive pas). */
function reducedTerm(term: RadicalTerm): RadicalTerm {
	if (term.radicand === null) return term;
	const { root, rest } = squareFree(term.radicand);
	const coefficient = mulRational(term.coefficient, fromInteger(root));
	return rest === 1n ? { coefficient, radicand: null } : { coefficient, radicand: rest };
}

/**
 * Une somme de termes q ou q√r (`3 + 2√2`, `2(√3 − 1)`), les termes de même
 * radicande regroupés ; `null` si un terme n'en est pas un.
 */
function readRadicalSum(node: MathNode): RadicalTerm[] | null {
	const bare = unwrapGrouping(node);
	if (bare.type === 'multiplication') {
		const factor = writtenInteger(bare.left);
		if (factor !== null && isSum(unwrapGrouping(bare.right))) {
			const inner = readRadicalSum(bare.right);
			return inner === null
				? null
				: inner.map((term) => ({
						...term,
						coefficient: mulRational(term.coefficient, fromInteger(factor))
					}));
		}
	}
	const terms: RadicalTerm[] = [];
	for (const { sign, term } of flattenSumShallow(bare)) {
		const read = readRadicalTerm(term);
		if (read === null) return null;
		const reduced = reducedTerm(read);
		const coefficient = sign === '-' ? negRational(reduced.coefficient) : reduced.coefficient;
		const same = terms.findIndex((t) => t.radicand === reduced.radicand);
		if (same === -1) terms.push({ coefficient, radicand: reduced.radicand });
		else
			terms[same] = {
				...terms[same],
				coefficient: addRational(terms[same].coefficient, coefficient)
			};
	}
	return terms;
}

/** |q|√r écrit : `√2`, `2\sqrt{2}`, `\frac{\sqrt{2}}{2}`, `\frac{3\sqrt{5}}{2}`, `3`. */
function magnitudeTermNode(term: RadicalTerm): MathNode {
	const q = isNegative(term.coefficient) ? negRational(term.coefficient) : term.coefficient;
	if (term.radicand === null) return rationalNode(q);
	const root = func('sqrt', [number(term.radicand.toString())]);
	const top = q.n === 1n ? root : implicitMultiply(number(q.n.toString()), root);
	return q.d === 1n ? top : fraction(top, number(q.d.toString()));
}

/**
 * a + b√r + … écrit comme l'écrivait le moteur de calcul : le nombre d'abord,
 * puis les racines par radicande croissant (`1 + √2`, `√2 + √3`) ; un terme
 * positif en tête plutôt qu'un signe moins (`√3 − 1`, `2√5 − 1`, mais
 * `−3 − 2√2`). `null` si tout s'annule.
 */
function radicalSumNode(terms: readonly RadicalTerm[]): MathNode | null {
	const order = (t: RadicalTerm) => (t.radicand === null ? 0n : t.radicand);
	const sorted = terms
		.filter((t) => !isZero(t.coefficient))
		.sort((a, b) => (order(a) < order(b) ? -1 : order(a) > order(b) ? 1 : 0));
	const positives = sorted.filter((t) => !isNegative(t.coefficient));
	const ordered = [...positives, ...sorted.filter((t) => isNegative(t.coefficient))];
	if (ordered.length === 0) return null;
	const [first, ...rest] = ordered;
	const head = isNegative(first.coefficient)
		? opposite(magnitudeTermNode(first))
		: magnitudeTermNode(first);
	return rest.reduce<MathNode>(
		(sum, term) =>
			isNegative(term.coefficient)
				? subtract(sum, magnitudeTermNode(term))
				: add(sum, magnitudeTermNode(term)),
		head
	);
}

/**
 * `1/(√2 − 1)` : par la quantité conjuguée `√2 + 1`, (a − b)(a + b) = a² − b²,
 * puis a + b√r. Seulement si cette réponse est plus courte que l'écriture
 * tapée (le coût de `simplify/cost.ts`) : `1/(√3 − 1)` reste, sa réponse
 * `1/2 + √3/2` est plus longue ; `4/(2 + √2)` aussi, `4 − 2√2` n'est pas plus
 * court. C'est le choix du moteur de calcul d'avant, écrit (§ 3.15).
 */
function conjugateRadical(node: MathNode, makeStep: MakeStep): NumberCalculation | null {
	const quotient = unwrapGrouping(node);
	if (quotient.type !== 'division') return null;
	if (findNodes(node, (part) => part.type === 'complex').length > 0) return null;
	const bottom = unwrapGrouping(quotient.denominator);
	if (bottom.type !== 'addition' && bottom.type !== 'subtraction') return null;
	const first = readRadicalTerm(bottom.left);
	const second = readRadicalTerm(bottom.right);
	if (first === null || second === null) return null;
	if (first.radicand === null && second.radicand === null) return null;
	const value = subRational(squareOf(first), squareOf(second));
	if (isZero(value)) return null;

	const conj =
		bottom.type === 'addition'
			? subtract(bottom.left, bottom.right)
			: add(bottom.left, bottom.right);
	const top = unwrapGrouping(quotient.numerator);
	const numerator = isWrittenOne(top) ? conj : implicitMultiply(asFactor(top), parentheses(conj));
	const multiplied = fraction(numerator, implicitMultiply(parentheses(bottom), parentheses(conj)));
	const squares = subtract(rationalNode(squareOf(first)), rationalNode(squareOf(second)));
	const differenceOfSquares = fraction(numerator, squares);

	const steps: PedagogicalSimplifyStep[] = [
		{
			...makeStep('rationalize-conjugate', node, multiplied, node, multiplied),
			description: `On multiplie le numérateur et le dénominateur par la quantité conjuguée $${toLatex(conj)}$`
		},
		{
			...makeStep(
				'rationalize-difference-squares',
				multiplied,
				differenceOfSquares,
				multiplied,
				differenceOfSquares
			),
			description: `On utilise $(a - b)(a + b) = a^2 - b^2$ : $${termSquaredLatex(bottom.left)} - ${termSquaredLatex(bottom.right)} = ${toLatex(squares)}$`
		}
	];
	const images: MathNode[] = [multiplied, differenceOfSquares];
	const summary: PedagogicalSimplifyStep[] = [...steps];
	const push = (step: PedagogicalSimplifyStep) => {
		steps.push(step);
		summary.push(step);
	};

	// Le numérateur développé, sous la barre (revue : `(1 + √2)/(1 − √2)` le sautait
	// dans « On simplifie »), sauf `2(√3 − 1)/2`, qui se simplifie par 2
	const factor = writtenInteger(top);
	const divides =
		factor !== null &&
		value.d === 1n &&
		(value.n < 0n ? -value.n : value.n) > 1n &&
		factor % value.n === 0n;
	let developedTop: MathNode = numerator;
	if (numerator.type === 'multiplication' && !divides) {
		const expanded = expandIfShorter(numerator, expand);
		if (expanded === null) return null;
		const placed = (image: MathNode) => fraction(image, squares);
		const lift = (step: PedagogicalSimplifyStep): PedagogicalSimplifyStep => ({
			...step,
			globalBefore: placed(step.globalBefore ?? step.before),
			globalAfter: placed(step.globalAfter ?? step.after)
		});
		steps.push(...expanded.steps.map(lift));
		summary.push(...expanded.summary.map(lift));
		developedTop = expanded.result;
		images.push(placed(developedTop));
	}

	// La réponse a + b√r, chaque coefficient divisé par a² − b² ; plus longue que
	// l'écriture tapée, elle n'est pas montrée (`3/(1 + 2√5)` reste écrit)
	const terms = readRadicalSum(developedTop);
	if (terms === null) return null;
	const answer = radicalSumNode(
		terms.map((term) => ({ ...term, coefficient: divRational(term.coefficient, value) }))
	);
	if (answer === null || computeCost(answer) >= computeCost(node)) return null;

	const computedLatex = `$${toLatex(squares)} = ${toLatex(rationalNode(value))}$`;
	const before = fraction(developedTop, squares);
	if (isOne(value)) {
		push({
			...makeStep('rationalize-finish', before, answer, before, answer),
			description: `On calcule le dénominateur : ${computedLatex}`
		});
	} else {
		const divided = fraction(developedTop, rationalNode(value));
		push({
			...makeStep('rationalize-compute-denominator', before, divided, before, divided),
			description: `On calcule le dénominateur : ${computedLatex}`
		});
		images.push(divided);
		if (toLatex(divided) !== toLatex(answer)) {
			push({
				...makeStep('rationalize-finish', divided, answer, divided, answer),
				description: divides ? `On simplifie par $${toLatex(rationalNode(value))}$` : 'On simplifie'
			});
		}
	}
	images.push(answer);
	if (!holds(node, images)) return null;
	return { result: answer, steps, summary };
}

// =============================================================================
// Occurrences (familles A et C) : une suite d'images par nœud, dans l'expression
// =============================================================================

/**
 * Les chaînes de chaque nœud reconnu, posées l'une après l'autre dans
 * l'expression entière (`5! + 3!`). Chaque nœud finit sur la réponse du moteur
 * de calcul pour ce nœud ; sinon il reste écrit.
 */
function occurrences(
	node: MathNode,
	makeStep: MakeStep,
	chainOf: (candidate: MathNode) => readonly ChainImage[] | null
): NumberCalculation | null {
	const steps: PedagogicalSimplifyStep[] = [];
	let current = node;
	// Une chaîne par nœud, calculée une fois (revue : `findNodes` puis l'appel
	// suivant la recalculaient, et `300000!` se calculait deux fois)
	const known = new Map<MathNode, readonly ChainImage[] | null>();
	const chainHolding = (candidate: MathNode): readonly ChainImage[] | null => {
		const cached = known.get(candidate);
		if (cached !== undefined) return cached;
		const chain = chainOf(candidate);
		const held =
			chain !== null &&
			holds(
				candidate,
				chain.map(({ image }) => image)
			)
				? chain
				: null;
		known.set(candidate, held);
		return held;
	};
	// Cherché à nouveau dans l'arbre courant : une occurrence remplacée n'en est plus une
	for (let i = 0; i < MAX_OCCURRENCES; i++) {
		const target = findNodes(current, (candidate) => chainHolding(candidate) !== null)[0];
		if (target === undefined) break;
		const chain = chainHolding(target);
		if (chain === null) break;
		let before = target;
		let globalBefore = current;
		const start = current;
		for (const { rule, description, image } of chain) {
			const globalAfter = mapNodeTopDown(start, (n) => (n === target ? image : n));
			steps.push({ ...makeStep(rule, before, image, globalBefore, globalAfter), description });
			before = image;
			globalBefore = globalAfter;
		}
		current = globalBefore;
	}
	return steps.length === 0 ? null : { result: current, steps, summary: steps };
}

// =============================================================================
// Famille A — valeurs remarquables des réciproques
// =============================================================================

/** L'écriture d'un nombre, `1/2` tapé en ligne lu `\frac{1}{2}`, `-1/2` lu `-\frac{1}{2}`. */
function writtenAsFraction(node: MathNode): string {
	const asFraction = (part: MathNode): MathNode => {
		if (part.type !== 'division') return part;
		const top = unwrapGrouping(part.numerator);
		return top.type === 'opposite'
			? opposite(fraction(top.operand, part.denominator))
			: fraction(part.numerator, part.denominator);
	};
	return toLatex(mapNode(unwrapGrouping(node), asFraction));
}

/** La valeur d'un argument de la table, écrite comme dans la table (`\frac{\sqrt{2}}{2}`). */
function tableArgument(value: number): MathNode | null {
	if (value < 0) {
		const magnitude = tableArgument(-value);
		return magnitude === null ? null : opposite(magnitude);
	}
	const root = (n: string) => func('sqrt', [number(n)]);
	const written: readonly (readonly [number, () => MathNode])[] = [
		[0, () => number('0')],
		[1, () => number('1')],
		[HALF, () => fraction(number('1'), number('2'))],
		[SQRT2_2, () => fraction(root('2'), number('2'))],
		[SQRT3_2, () => fraction(root('3'), number('2'))],
		[SQRT3, () => root('3')],
		[SQRT3_3, () => fraction(root('3'), number('3'))]
	];
	const found = written.find(([candidate]) => Math.abs(candidate - value) < TOLERANCE);
	return found === undefined ? null : found[1]();
}

/** `arctan(1)` : « Valeur remarquable : tan(π/4) = 1, donc arctan(1) = π/4 ». */
function inverseTrigChain(candidate: MathNode): readonly ChainImage[] | null {
	if (candidate.type !== 'function' || candidate.args.length !== 1) return null;
	if (candidate.power !== undefined || candidate.base !== undefined) return null;
	const table = INVERSE_VALUES[candidate.name];
	const inverse = INVERSE_OF[candidate.name];
	if (table === undefined || inverse === undefined) return null;
	const argument = candidate.args[0];
	const value = decimalValue(argument);
	if (value === null) return null;
	const match = table.find((entry) => Math.abs(entry.argument - value) < TOLERANCE);
	if (match === undefined) return null;
	// L'argument écrit comme dans la table seulement : `(√6 × √6)/6` donnait
	// « cos(0) = 6/6 » (revue) ; sinon, pas de rédaction (le repli montre le nombre)
	const tableForm = tableArgument(match.argument);
	if (tableForm === null || writtenAsFraction(argument) !== toLatex(tableForm)) return null;
	const angle = angleNode(match.turns);
	const direct = func(inverse.direct, [angle]);
	// Argument négatif : l'intervalle dit pourquoi c'est CET angle (cos(−2π/3) = −1/2 aussi)
	const range =
		value < 0 ? ` ($\\${candidate.name}$ prend ses valeurs dans $${inverse.range}$)` : '';
	return [
		{
			rule: 'inverse-trig-remarkable-value',
			description: `Valeur remarquable : $${toLatex(direct)} = ${toLatex(argument)}$, donc $${toLatex(candidate)} = ${toLatex(angle)}$${range}`,
			image: angle
		}
	];
}

// =============================================================================
// Famille C — factorielles et coefficients binomiaux
// =============================================================================

/** `5!` : 5 × 4 × 3 × 2 × 1, puis 120 ; `0! = 1` ; au-delà de 10!, « on calcule ». */
function factorialChain(candidate: MathNode): readonly ChainImage[] | null {
	if (candidate.type !== 'function' || candidate.name !== 'factorial') return null;
	if (candidate.args.length !== 1) return null;
	const n = writtenInteger(candidate.args[0]);
	// Rien n'est calculé au-delà : le moteur de calcul garde `20!` écrit (revue :
	// `100000!` se calculait en BigInt avant tout test, 1,2 s)
	if (n === null || n > BigInt(MAX_COMPUTED_FACTORIAL)) return null;
	const written = toLatex(candidate);
	const value = number(productValue(n, 1n).toString());
	if (n === 0n) {
		return [{ rule: 'factorial-zero', description: 'Par convention, $0! = 1$', image: value }];
	}
	if (n === 1n || n > BigInt(MAX_WRITTEN_FACTORIAL)) {
		const description = n === 1n ? '$1! = 1$' : `On calcule $${written}$`;
		return [{ rule: 'factorial-compute', description, image: value }];
	}
	const product = crossProduct(descending(n, 1n));
	return [
		{ rule: 'factorial-expand', description: `$${written} = ${toLatex(product)}$`, image: product },
		{ rule: 'factorial-compute', description: 'On calcule', image: value }
	];
}

/** `binom(10, 2)` : (10 × 9)/(2 × 1), puis 45. */
function binomialChain(candidate: MathNode): readonly ChainImage[] | null {
	if (candidate.type !== 'function' || candidate.name !== 'binom') return null;
	if (candidate.args.length !== 2) return null;
	const n = writtenInteger(candidate.args[0]);
	const k = writtenInteger(candidate.args[1]);
	if (n === null || k === null || k < 1n || k > n || k > BigInt(MAX_WRITTEN_FACTORS)) return null;
	const formula = fraction(
		crossProduct(descending(n, n - k + 1n)),
		crossProduct(descending(k, 1n))
	);
	const value = productValue(n, n - k + 1n) / productValue(k, 1n);
	return [
		{
			rule: 'binomial-formula',
			description: 'On utilise $\\binom{n}{k} = \\dfrac{n(n-1)\\cdots(n-k+1)}{k!}$',
			image: formula
		},
		{ rule: 'factorial-compute', description: 'On calcule', image: number(value.toString()) }
	];
}

/** `10!/6!` : 10! = 10 × 9 × 8 × 7 × 6!, on simplifie par 6!, 5040. */
function factorialQuotient(node: MathNode, makeStep: MakeStep): NumberCalculation | null {
	const quotient = unwrapGrouping(node);
	if (quotient.type !== 'division') return null;
	const top = unwrapGrouping(quotient.numerator);
	const bottom = unwrapGrouping(quotient.denominator);
	if (top.type !== 'function' || top.name !== 'factorial' || top.args.length !== 1) return null;
	if (bottom.type !== 'function' || bottom.name !== 'factorial' || bottom.args.length !== 1) {
		return null;
	}
	const n = writtenInteger(top.args[0]);
	const m = writtenInteger(bottom.args[0]);
	if (n === null || m === null || m < 1n || n <= m) return null;
	if (n - m > BigInt(MAX_WRITTEN_FACTORS)) return null;

	const written = crossProduct([...descending(n, m + 1n), factorialNode(m)]);
	const expanded = fraction(written, factorialNode(m));
	const product = crossProduct(descending(n, m + 1n));
	const value = number(productValue(n, m + 1n).toString());
	const steps: PedagogicalSimplifyStep[] = [
		{
			...makeStep('factorial-expand', top, written, node, expanded),
			description: `On écrit $${toLatex(top)} = ${toLatex(written)}$`
		},
		{
			...makeStep('factorial-cancel', expanded, product, expanded, product),
			description: `On simplifie par $${toLatex(bottom)}$`
		}
	];
	const images: MathNode[] = [expanded, product];
	if (toLatex(product) !== toLatex(value)) {
		steps.push({
			...makeStep('factorial-compute', product, value, product, value),
			description: 'On calcule'
		});
		images.push(value);
	}
	if (!holds(node, images)) return null;
	return { result: value, steps, summary: steps };
}

// =============================================================================
// Point d'entrée
// =============================================================================

/**
 * Les étapes d'un calcul de nombres (familles D, B, A, C, dans cet ordre) ;
 * `null` si l'expression a une lettre ou n'est d'aucune famille.
 *
 * @param node - L'expression telle qu'écrite (avant `tidy`, qui rangerait `√3 + 1` en `1 + √3`)
 * @param makeStep - La fabrique d'étapes du pipeline
 * @param options - `trig` : les réciproques circulaires (lycée et au-delà)
 */
export function numberCalculationSteps(
	node: MathNode,
	makeStep: MakeStep,
	options: { readonly trig: boolean }
): NumberCalculation | null {
	if (!isNumberCalculation(node)) return null;
	return (
		complexQuotient(node, makeStep) ??
		conjugateRadical(node, makeStep) ??
		(options.trig ? occurrences(node, makeStep, inverseTrigChain) : null) ??
		factorialQuotient(node, makeStep) ??
		occurrences(
			node,
			makeStep,
			(candidate) => factorialChain(candidate) ?? binomialChain(candidate)
		)
	);
}

/**
 * Pourquoi un calcul de nombres reste écrit, quand c'est une erreur de
 * l'élève (phase 0) : `arcsin(2)` n'existe pas, `(1,5)!` non plus ; `null`
 * sinon (`arctan(2)` est un nombre, seulement pas une valeur remarquable).
 */
export function numberCalculationRemark(node: MathNode): string | null {
	if (getVariables(node).size > 0) return null;
	for (const part of findNodes(node, (candidate) => candidate.type === 'function')) {
		if (part.type !== 'function' || part.args.length !== 1) continue;
		const argument = part.args[0];
		const value = decimalValue(argument);
		if (value === null) continue;
		if (
			(part.name === 'arcsin' || part.name === 'arccos') &&
			Math.abs(value) > 1 + REMARK_TOLERANCE
		) {
			return `$${toLatex(part)}$ n’existe pas : $${toLatex(argument)}$ n’est pas entre $-1$ et $1$.`;
		}
		if (
			part.name === 'factorial' &&
			(value < -REMARK_TOLERANCE || Math.abs(value - Math.round(value)) > REMARK_TOLERANCE)
		) {
			return 'La factorielle ne s’applique qu’à un entier positif.';
		}
	}
	return null;
}
