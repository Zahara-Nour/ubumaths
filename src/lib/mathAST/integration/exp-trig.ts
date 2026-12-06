/**
 * Reconnaissance de c·e^{ax + p}·sin/cos(bx + q) (V220), partagée par
 * l'intégrateur par parties (`integrators/parts.ts`, réponse de `.intégrer`)
 * et l'IPP cyclique du « Comment ? » (`pedagogical-integration/pipeline.ts`).
 * Module à part : `pipeline.ts` ne peut pas importer `parts.ts` (cycle
 * d'initialisation des intégrateurs).
 *
 * @module mathAST/integration/exp-trig
 */

import type { MathNode } from '../types';
import type { Rational } from '../normal/types';
import { differentiate } from '../differentiation';
import { containsVariable } from '../common/contains-variable';
import { exactRational } from '../normal';
import { ONE, negRational } from '../normal/rational';
import { substitute } from '../eval/substitute';
import { fraction, multiply, number } from '../factory';
import {
	isEulerConstant,
	isFunction,
	isMultiplication,
	isOpposite,
	isSuperscript
} from '../guards';

/** c·E·trig(w) : E = e^{v}, v et w affines en la variable, c rationnel */
export interface ExpTrigPattern {
	/** Coefficient constant devant (signe compris) */
	readonly coefficient: Rational;
	/** L'exponentielle telle que tapée (e^{2x}, e^{x/2}, exp(x)) */
	readonly exp: MathNode;
	/** Pente a de l'exposant */
	readonly a: Rational;
	readonly trigFunc: 'sin' | 'cos';
	/** Argument du sinus ou du cosinus, pente positive (cos(−2x) → cos(2x)) */
	readonly trigArg: MathNode;
	/** Pente b > 0 de l'argument */
	readonly b: Rational;
	/** Le sinus ou le cosinus tel que tapé, quand la parité l'a réécrit (cos(−2x)) */
	readonly typedTrig?: MathNode;
}

/**
 * Reconnaît c·e^{ax + p}·sin(bx + q) ou c·e^{ax + p}·cos(bx + q), facteurs
 * dans n'importe quel ordre, signe moins compris : 3eˣ sin x, −eˣ sin x,
 * e^{x/2} sin(x/3), eˣ cos(−2x) (V220). a, b et c rationnels exacts.
 * cos(−u) = cos u, sin(−u) = −sin u : la pente de l'argument est rendue
 * positive quand il s'écrit sans constante (−2x → 2x). Sert aussi à l'IPP
 * cyclique du « Comment ? » (pedagogical-integration/pipeline.ts).
 */
export function extractExpTrigPattern(expr: MathNode, variable: string): ExpTrigPattern | null {
	const { negative, factors } = signedFactors(expr);
	const constants = factors.filter((f) => !containsVariable(f, variable));
	const varying = factors.filter((f) => containsVariable(f, variable));
	if (varying.length !== 2) return null;
	const exp = varying.find(isExpPattern);
	const trig = varying.find(isTrigPattern);
	if (!exp || !trig || !isFunction(trig) || trig.args.length !== 1) return null;
	if (trig.power || trig.isInverse) return null;

	const product =
		constants.length === 0
			? ONE
			: exactRational(constants.reduce((acc, f) => multiply(acc, f, 'implicit')));
	if (product === null || product.n === 0n) return null;

	const exponent = isFunction(exp) ? exp.args[0] : isSuperscript(exp) ? exp.superscript : null;
	if (!exponent) return null;
	const a = affineSlope(exponent, variable);
	const slope = affineSlope(trig.args[0], variable);
	if (a === null || slope === null || a.n === 0n || slope.n === 0n) return null;

	const trigFunc = trig.name === 'sin' ? 'sin' : 'cos';
	let coefficient = negative ? negRational(product) : product;
	let trigArg = trig.args[0];
	let b = slope;
	let typedTrig: MathNode | undefined;
	if (slope.n < 0n && isZeroAt(trigArg, variable)) {
		typedTrig = trig;
		b = negRational(slope);
		const x: MathNode = { type: 'variable', name: variable };
		trigArg = positiveSlopeArg(b, x);
		if (trigFunc === 'sin') coefficient = negRational(coefficient);
	}
	return { coefficient, exp, a, trigFunc, trigArg, b, ...(typedTrig && { typedTrig }) };
}

/**
 * bx pour la pente b = p/q > 0, écrit comme on le tape : x, 2x, x/2, 2x/3
 * (jamais ½x : il s'écrit dans le titre de l'étape de parité, V222)
 */
function positiveSlopeArg(b: Rational, x: MathNode): MathNode {
	const numerator = b.n === 1n ? x : multiply(number(b.n.toString()), x, 'implicit');
	return b.d === 1n ? numerator : fraction(numerator, number(b.d.toString()));
}

/** Facteurs d'un produit, signes moins sortis (−eˣ·sin x → −, [eˣ, sin x]) */
function signedFactors(node: MathNode): { negative: boolean; factors: MathNode[] } {
	if (isOpposite(node)) {
		const inner = signedFactors(node.operand);
		return { negative: !inner.negative, factors: inner.factors };
	}
	if (node.type === 'delimiter') return signedFactors(node.content);
	if (isMultiplication(node)) {
		const left = signedFactors(node.left);
		const right = signedFactors(node.right);
		return {
			negative: left.negative !== right.negative,
			factors: [...left.factors, ...right.factors]
		};
	}
	return { negative: false, factors: [node] };
}

/** Pente exacte de u quand u est affine en la variable (u′ rationnel), null sinon */
function affineSlope(node: MathNode, variable: string): Rational | null {
	try {
		const derivative = differentiate(node, { variable });
		if (containsVariable(derivative, variable)) return null;
		return exactRational(derivative);
	} catch {
		return null;
	}
}

/** u(0) = 0 : u s'écrit sans constante (−2x, x/3) */
export function isZeroAt(node: MathNode, variable: string): boolean {
	const value = exactRational(substitute(node, { [variable]: number('0') }, { maxIterations: 1 }));
	return value !== null && value.n === 0n;
}

/**
 * Check if node is exp(something)
 */
function isExpPattern(node: MathNode): boolean {
	// Function notation: exp(x)
	if (isFunction(node) && node.name === 'exp') {
		return true;
	}
	// Power notation: e^x
	if (isSuperscript(node) && isEulerConstant(node.base)) {
		return true;
	}
	return false;
}

/**
 * Check if node is sin or cos
 */
function isTrigPattern(node: MathNode): boolean {
	return isFunction(node) && (node.name === 'sin' || node.name === 'cos');
}
