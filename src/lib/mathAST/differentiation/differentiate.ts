/**
 * MathAST Symbolic Differentiation
 *
 * Compute symbolic derivatives of mathematical expressions.
 * Supports basic calculus rules including chain rule, product rule,
 * quotient rule, and derivatives of transcendental functions.
 *
 * @module mathAST/differentiation
 */

import type { MathNode, FunctionNode } from '../types';
import type { DifferentiationOptions } from './types';
import type { FunctionBindings, FunctionDefinition } from '../eval/function-bindings';
import { DEFAULT_DIFFERENTIATION_OPTIONS, DifferentiationError } from './types';
import {
	zero,
	containsVariable,
	constantRule,
	variableRule,
	greekLetterRule,
	sumRule,
	differenceRule,
	productRule,
	quotientRule,
	generalPowerRule,
	powerRuleConstantExp,
	negationRule,
	sinRule,
	cosRule,
	tanRule,
	lnRule,
	logRule,
	expRule,
	sqrtRule,
	rootIndexOf,
	nthRootRule,
	nthRootPowerRadicand,
	nthRootOfPowerRule,
	arcsinRule,
	arccosRule,
	arctanRule,
	sinhRule,
	coshRule,
	tanhRule,
	asinhRule,
	acoshRule,
	atanhRule,
	simplifiedMultiply
} from './rules';
import { segmentHasName } from '../common/segment-names';
import { one } from '../common/simplify';
import { substitute } from '../eval/substitute';
import {
	derivativeFunc,
	fraction,
	func,
	number,
	multiply,
	percentage,
	piecewise,
	piecewisePiece
} from '../factory';
import { isDerivativeFunction, isInverseFunction, isZero } from '../guards';
import { rewriteFunctionPower } from '../common/function-power';
import { reservedVariableRefusal } from '../common/reserved-letters';

// =============================================================================
// Main Differentiation Function
// =============================================================================

/**
 * Compute the symbolic derivative of a MathAST expression.
 *
 * Implements standard differentiation rules:
 * - Constant rule: d/dx(c) = 0
 * - Variable rule: d/dx(x) = 1, d/dx(y) = 0
 * - Sum rule: d/dx(f + g) = f' + g'
 * - Product rule: d/dx(f * g) = f'g + fg'
 * - Quotient rule: d/dx(f/g) = (f'g - fg')/g^2
 * - Chain rule: d/dx(f(g(x))) = f'(g(x)) * g'(x)
 * - Power rule: d/dx(x^n) = n*x^(n-1)
 * - General power: d/dx(f^g) = f^g * (g'*ln(f) + g*f'/f)
 *
 * @param node - The expression to differentiate
 * @param options - Differentiation options
 * @returns The derivative as a MathNode
 *
 * @example
 * // d/dx(x^2) = 2x
 * differentiate(parseLatex('x^2'));
 *
 * // d/dx(sin(x)) = cos(x)
 * differentiate(parseLatex('\\sin(x)'));
 *
 * // d/dx(f(x)) with f(x) = x^2
 * differentiate(parseLatex('f(x)'), {
 *   functions: { f: { expression: parseLatex('x^2'), parameters: ['x'] } }
 * });
 *
 * // d/dy(x*y) = x
 * differentiate(parseLatex('x*y'), { variable: 'y' });
 */
export function differentiate(node: MathNode, options?: DifferentiationOptions): MathNode {
	const variable = options?.variable ?? DEFAULT_DIFFERENTIATION_OPTIONS.variable;
	const simplify = options?.simplify ?? DEFAULT_DIFFERENTIATION_OPTIONS.simplify;
	const functions = options?.functions;

	const refusal = reservedVariableRefusal(variable, node);
	if (refusal !== null) {
		throw new DifferentiationError(refusal, 'variable', `variable: ${variable}`, refusal);
	}

	return differentiateNode(node, variable, simplify, functions);
}

/**
 * Compute the nth derivative of a MathAST expression.
 *
 * @param node - The expression to differentiate
 * @param n - Order of differentiation (1, 2, 3, ...)
 * @param options - Differentiation options
 * @returns The nth derivative as a MathNode
 * @throws Error if n is not a positive integer
 *
 * @example
 * // d^2/dx^2(x^3) = 6x
 * differentiateN(parseLatex('x^3'), 2);
 *
 * // d^3/dx^3(x^4) = 24x
 * differentiateN(parseLatex('x^4'), 3);
 */
export function differentiateN(
	node: MathNode,
	n: number,
	options?: DifferentiationOptions
): MathNode {
	if (!Number.isInteger(n) || n < 1) {
		throw new Error(`Derivative order must be a positive integer, got ${n}`);
	}

	let result = node;
	for (let i = 0; i < n; i++) {
		result = differentiate(result, options);
	}
	return result;
}

// =============================================================================
// Internal Differentiation Logic
// =============================================================================

/**
 * Internal recursive differentiation function
 */
function differentiateNode(
	node: MathNode,
	variable: string,
	simplify: boolean,
	functions?: FunctionBindings
): MathNode {
	// If the expression doesn't contain the variable, it's a constant
	if (!containsVariable(node, variable)) {
		return constantRule();
	}

	switch (node.type) {
		case 'number':
			return constantRule();

		case 'variable':
			return variableRule(node.name, variable);

		case 'greek':
			return greekLetterRule(node.letter, variable);

		case 'symbol':
			return constantRule();

		case 'hole':
		case 'constant':
			// Holes and mathematical constants are treated as constants
			// Note: d/dx(e) = 0 and d/dx(π) = 0
			return constantRule();

		case 'segmentLength':
			// Une longueur est une inconnue : d/dAB(AB) = d/dAB(BA) = 1, constante sinon
			return segmentHasName(node, variable) ? one() : constantRule();

		case 'figureName':
			// Un nom de figure (`ABC`) n'est pas une inconnue : constante
			return constantRule();

		case 'addition': {
			const df = differentiateNode(node.left, variable, simplify, functions);
			const dg = differentiateNode(node.right, variable, simplify, functions);
			return sumRule(df, dg, simplify);
		}

		case 'subtraction': {
			const df = differentiateNode(node.left, variable, simplify, functions);
			const dg = differentiateNode(node.right, variable, simplify, functions);
			return differenceRule(df, dg, simplify);
		}

		case 'multiplication': {
			const f = node.left;
			const g = node.right;
			const df = differentiateNode(f, variable, simplify, functions);
			const dg = differentiateNode(g, variable, simplify, functions);
			return productRule(f, g, df, dg, simplify);
		}

		case 'division': {
			const f = node.numerator;
			const g = node.denominator;
			const df = differentiateNode(f, variable, simplify, functions);
			const dg = differentiateNode(g, variable, simplify, functions);
			return quotientRule(f, g, df, dg, simplify);
		}

		case 'opposite': {
			const df = differentiateNode(node.operand, variable, simplify, functions);
			return negationRule(df, simplify);
		}

		case 'positive':
			// +x has the same derivative as x
			return differentiateNode(node.operand, variable, simplify, functions);

		case 'percentage':
			// Linéaire : (u %)' = u' %
			return percentage(differentiateNode(node.operand, variable, simplify, functions));

		case 'superscript': {
			// Handle x^n (power)
			const base = node.base;
			const exp = node.superscript;
			const dBase = differentiateNode(base, variable, simplify, functions);
			const dExp = differentiateNode(exp, variable, simplify, functions);

			// Check if exponent is constant
			if (!containsVariable(exp, variable)) {
				return powerRuleConstantExp(base, exp, dBase, simplify);
			}

			return generalPowerRule(base, exp, dBase, dExp, simplify);
		}

		case 'function': {
			// `sin^2(x)` : le parseur porte l'exposant dans `power`. On dérive la
			// forme `sin(x)^2` (règle de la puissance + chaîne) — sans ce détour,
			// l'exposant était ignoré et (sin²x)' rendait cos x.
			// `\cos^{-1}(x)` est la réciproque : on dérive `arccos(x)`.
			const asPower = rewriteFunctionPower(node);
			if (asPower) return differentiateNode(asPower, variable, simplify, functions);
			return differentiateFunctionNode(node, variable, simplify, functions);
		}

		case 'delimiter':
			// Parentheses don't change the derivative
			return differentiateNode(node.content, variable, simplify, functions);

		case 'subscript':
			// Subscript is typically used for indexed variables
			// Treat the whole subscripted expression as a single entity
			// For example, x_1 should be treated as a variable
			// If it matches the differentiation variable, return 1; otherwise 0
			// This is a simplification - in practice, subscripts are often constants
			return constantRule();

		case 'relation':
			throw new DifferentiationError(
				'Cannot differentiate a relation',
				'relation',
				'Differentiation is only defined for expressions, not equations or inequalities'
			);

		case 'unit':
			// Units should be handled carefully - for now, differentiate the expression
			// and keep the same unit (this may need refinement for dimensional analysis)
			throw new DifferentiationError(
				'Cannot differentiate expressions with units',
				'unit',
				'Remove units before differentiating or use dimensionless expressions'
			);

		case 'composition':
			// Composition node represents f o g (function composition as an expression)
			// We need to handle this with chain rule conceptually
			throw new DifferentiationError(
				'Cannot directly differentiate composition nodes',
				'composition',
				'Apply the composition to an argument first, e.g., (f o g)(x)'
			);

		case 'matrix':
			// Matrix differentiation is not yet supported in Phase 1
			throw new DifferentiationError(
				'Cannot differentiate matrix nodes',
				'matrix',
				'Matrix calculus is not yet implemented'
			);

		case 'complex':
			// Complex differentiation: d/dx(a+bi) = da/dx + (db/dx)i
			// For now, throw error as complex expressions with variables are not common
			throw new DifferentiationError(
				'Cannot differentiate complex nodes with variables',
				'complex',
				'Complex differentiation is not yet implemented'
			);

		case 'infinity':
			// Infinity is a constant - derivative is 0
			return number('0');

		case 'limit':
			// Differentiation of limits is complex - would need L'Hôpital's rule in many cases
			throw new DifferentiationError(
				'Cannot differentiate limit expressions directly',
				'limit',
				'Limit differentiation is not yet implemented'
			);

		case 'boolean':
		case 'logical':
		case 'logical-not':
			throw new DifferentiationError(
				'Cannot differentiate boolean / logical expressions',
				node.type,
				'Boolean and logical operators do not represent differentiable functions'
			);

		case 'signed-zero':
			// Signed zero is a constant — derivative is 0
			return number('0');

		case 'piecewise': {
			// Per-branch differentiation. Conditions are predicates and remain
			// unchanged. C¹ continuity at junctions is a separate concern, not
			// part of computing the piecewise derivative.
			const newPieces = node.pieces.map((p) =>
				piecewisePiece(p.condition, differentiateNode(p.value, variable, simplify, functions))
			);
			const newOtherwise =
				node.otherwise !== undefined
					? differentiateNode(node.otherwise, variable, simplify, functions)
					: undefined;
			return piecewise(newPieces, newOtherwise, node.metadata);
		}

		default: {
			const _exhaustive: never = node;
			return _exhaustive;
		}
	}
}

// =============================================================================
// Function Differentiation
// =============================================================================

/**
 * L'argument d'une fonction définie se pose en UNE passe : il vit dans la
 * portée de l'appelant. Itérer remplaçait aussi le x de l'argument — avec
 * f(x) = x², `.diff f(2x)` rendait 4096x (dix passes ; 2026-11-30).
 */
const ARGUMENT_ONCE = { maxIterations: 1 } as const;

/** sec, csc, cot et leurs hyperboliques, écrites avec les fonctions que le moteur dérive. */
const RECIPROCAL_DEFINITIONS: Readonly<Record<string, (u: MathNode) => MathNode>> = {
	sec: (u) => fraction(number('1'), func('cos', [u])),
	csc: (u) => fraction(number('1'), func('sin', [u])),
	cot: (u) => fraction(func('cos', [u]), func('sin', [u])),
	sech: (u) => fraction(number('1'), func('cosh', [u])),
	csch: (u) => fraction(number('1'), func('sinh', [u])),
	coth: (u) => fraction(func('cosh', [u]), func('sinh', [u]))
};

/** Pourquoi la dérivée est refusée, en français — montré tel quel à l'élève. */
const NOT_DIFFERENTIABLE_MESSAGES: Readonly<Record<string, string>> = {
	abs: "la valeur absolue n'est pas dérivable en 0 : dérive-la par morceaux, |u| = u ou −u selon le signe de u.",
	floor: "la partie entière n'est pas dérivable partout (elle saute à chaque entier).",
	ceil: "la partie entière (supérieure) n'est pas dérivable partout (elle saute à chaque entier).",
	round: "l'arrondi n'est pas dérivable partout (il saute à chaque demi-entier).",
	sign: "la fonction signe n'est pas dérivable partout (elle saute en 0).",
	sgn: "la fonction signe n'est pas dérivable partout (elle saute en 0)."
};

/**
 * Differentiate a function node
 * Handles built-in functions (sin, cos, etc.) and generic functions with bindings
 */
function differentiateFunctionNode(
	node: FunctionNode,
	variable: string,
	simplify: boolean,
	functions?: FunctionBindings
): MathNode {
	const funcName = node.name.toLowerCase();
	const nodeArgs = node.args;
	const nodeName = node.name;
	const nodeBase = node.base;

	// Handle derivative functions like f'(x)
	if (isDerivativeFunction(node)) {
		return differentiateDerivativeFunction(node, variable, simplify, functions);
	}

	// Handle inverse functions like f^{-1}(x)
	if (isInverseFunction(node)) {
		return differentiateInverseFunction(node, variable, simplify, functions);
	}

	// Check for generic function with binding
	if (functions && nodeName in functions) {
		return differentiateGenericFunction(node, variable, simplify, functions);
	}

	// Handle built-in functions
	// Most functions have exactly one argument
	if (nodeArgs.length === 1) {
		const u = nodeArgs[0];

		// Special case: ln(abs(v)) has derivative v'/v (same as ln(v))
		// This handles the absolute value that appears in integration results
		// Must be checked before computing du since abs throws an error
		if (funcName === 'ln' && u.type === 'function' && u.name === 'abs' && u.args.length === 1) {
			const inner = u.args[0];
			const innerDu = differentiateNode(inner, variable, simplify, functions);
			return lnRule(inner, innerDu, simplify);
		}

		// Racine n-ième : l'indice est dans `base` (∛x n'est pas √x)
		const rootIndex = funcName === 'sqrt' ? rootIndexOf(node) : null;
		if (rootIndex !== null) {
			const powerRadicand = nthRootPowerRadicand(u, rootIndex);
			if (powerRadicand !== null) {
				const dv = differentiateNode(powerRadicand.v, variable, simplify, functions);
				return nthRootOfPowerRule(powerRadicand, dv, simplify);
			}
			return nthRootRule(
				u,
				rootIndex,
				differentiateNode(u, variable, simplify, functions),
				simplify
			);
		}

		// sec, csc, cot (et leurs hyperboliques) : dérivées par leur DÉFINITION.
		// Sans quoi elles tombaient dans les fonctions génériques : `3sec'(3x)`
		const definition = RECIPROCAL_DEFINITIONS[funcName];
		if (definition !== undefined) {
			return differentiateNode(definition(u), variable, simplify, functions);
		}

		const du = differentiateNode(u, variable, simplify, functions);

		switch (funcName) {
			case 'sin':
				return sinRule(u, du, simplify);

			case 'cos':
				return cosRule(u, du, simplify);

			case 'tan':
				return tanRule(u, du, simplify);

			case 'ln':
				return lnRule(u, du, simplify);

			case 'log': {
				// log without base is log_10 by default
				const base = nodeBase ?? number('10');
				return logRule(u, base, du, simplify);
			}

			case 'exp':
				return expRule(u, du, simplify);

			case 'sqrt':
				return sqrtRule(u, du, simplify);

			case 'arcsin':
				return arcsinRule(u, du, simplify);

			case 'arccos':
				return arccosRule(u, du, simplify);

			case 'arctan':
				return arctanRule(u, du, simplify);

			case 'sinh':
				return sinhRule(u, du, simplify);

			case 'cosh':
				return coshRule(u, du, simplify);

			case 'tanh':
				return tanhRule(u, du, simplify);

			case 'arcsinh':
				return asinhRule(u, du, simplify);

			case 'arccosh':
				return acoshRule(u, du, simplify);

			case 'arctanh':
				return atanhRule(u, du, simplify);

			case 'abs':
				// d/dx(|u|) = u'/|u| * u (for u != 0)
				// This is a simplification; the true derivative involves sign(u)
				throw new DifferentiationError(
					'Cannot differentiate absolute value',
					'function',
					'The derivative of |x| is not defined at x = 0 and requires sign function',
					NOT_DIFFERENTIABLE_MESSAGES.abs
				);

			case 'floor':
			case 'ceil':
			case 'round':
			case 'sign':
			case 'sgn':
				throw new DifferentiationError(
					`Cannot differentiate ${funcName}`,
					'function',
					`The ${funcName} function is not differentiable at integer points`,
					NOT_DIFFERENTIABLE_MESSAGES[funcName]
				);

			case 'min':
			case 'max':
				throw new DifferentiationError(
					`Cannot differentiate ${funcName}`,
					'function',
					`The ${funcName} function is not differentiable at points where arguments are equal`
				);

			default:
				// Unknown function - if it's a user-defined function that's not in bindings,
				// we need to treat it symbolically using the chain rule
				return differentiateUnknownFunction(node, variable, simplify, functions);
		}
	}

	// Handle multi-argument functions
	throw new DifferentiationError(
		`Cannot differentiate multi-argument function ${nodeName}`,
		'function',
		'Only single-argument functions are supported for automatic differentiation'
	);
}

/**
 * Differentiate a derivative function like f'(x) or f''(x)
 * Returns f''(x) or f'''(x) respectively
 */
function differentiateDerivativeFunction(
	node: FunctionNode,
	variable: string,
	simplify: boolean,
	functions?: FunctionBindings
): MathNode {
	const order = node.derivativeOrder ?? 1;
	const funcDef = functions?.[node.name];

	// If we have a function definition with a pre-computed derivative
	if (funcDef?.derivative && order === 1) {
		// Substitute the argument into the derivative and differentiate that
		const substituted = substituteDerivative(funcDef, node.args);
		return differentiateNode(substituted, variable, simplify, functions);
	}

	// If we have the original function definition, compute higher-order derivative
	if (funcDef) {
		// Compute the (order)th derivative of the expression
		let expr = funcDef.expression;
		for (let i = 0; i < order; i++) {
			expr = differentiateNode(expr, funcDef.parameters[0], simplify, functions);
		}
		// Now differentiate once more (we're differentiating f^(n)(x))
		// Apply chain rule: d/dx[f^(n)(g(x))] = f^(n+1)(g(x)) * g'(x)
		const substituted = substitute(expr, { [funcDef.parameters[0]]: node.args[0] }, ARGUMENT_ONCE);
		return differentiateNode(substituted, variable, simplify, functions);
	}

	// For unknown functions, return symbolic representation
	// d/dx[f'(u)] = f''(u) * u'
	const u = node.args[0];
	const du = differentiateNode(u, variable, simplify, functions);

	if (isZero(du)) {
		return zero();
	}

	// Create f''(u) (or increase derivative order)
	const higherDerivative = derivativeFunc(node.name, node.args, order + 1);

	if (simplify) {
		return simplifiedMultiply(higherDerivative, du);
	}
	return multiply(higherDerivative, du, 'implicit');
}

/**
 * Differentiate an inverse function like f^{-1}(x)
 */
function differentiateInverseFunction(
	node: FunctionNode,
	variable: string,
	simplify: boolean,
	functions?: FunctionBindings
): MathNode {
	const funcDef = functions?.[node.name];

	// If we have the inverse defined explicitly
	if (funcDef?.inverse) {
		// Substitute the argument into the inverse and differentiate
		const substituted = substituteInverse(funcDef, node.args);
		return differentiateNode(substituted, variable, simplify, functions);
	}

	// For inverse functions without explicit definition:
	// d/dx[f^{-1}(u)] = u' / f'(f^{-1}(u))
	// This requires knowing f', which we might not have

	throw new DifferentiationError(
		`Cannot differentiate inverse function ${node.name}^{-1}`,
		'function',
		'Provide the inverse function definition or its derivative in function bindings'
	);
}

/**
 * Differentiate a generic function with a binding (like f(x) where f is defined)
 */
function differentiateGenericFunction(
	node: FunctionNode,
	variable: string,
	simplify: boolean,
	functions: FunctionBindings
): MathNode {
	const funcDef = functions[node.name];

	// Validate argument count
	if (node.args.length !== funcDef.parameters.length) {
		throw new DifferentiationError(
			`Function ${node.name} expects ${funcDef.parameters.length} arguments but got ${node.args.length}`,
			'function',
			`Parameters: [${funcDef.parameters.join(', ')}]`
		);
	}

	// Plusieurs variables (`f(x,y) = x·y²`) : la formule, ses arguments posés,
	// se dérive comme une expression. La règle de la chaîne ci-dessous ne lit
	// que le premier argument : `.diff f(x,y) ; y` rendait 0.
	if (funcDef.parameters.length > 1) {
		const bindings: Record<string, MathNode> = {};
		for (let i = 0; i < funcDef.parameters.length; i++) {
			bindings[funcDef.parameters[i]] = node.args[i];
		}
		return differentiateNode(
			substitute(funcDef.expression, bindings, ARGUMENT_ONCE),
			variable,
			simplify,
			functions
		);
	}

	// If derivative is pre-computed, use it with chain rule
	if (funcDef.derivative) {
		return applyChainRuleWithDerivative(node, funcDef, variable, simplify, functions);
	}

	// Otherwise, compute derivative from the expression
	return applyChainRuleFromExpression(node, funcDef, variable, simplify, functions);
}

/**
 * Apply chain rule using pre-computed derivative
 * d/dx[f(u)] = f'(u) * u'
 */
function applyChainRuleWithDerivative(
	node: FunctionNode,
	funcDef: FunctionDefinition,
	variable: string,
	simplify: boolean,
	functions: FunctionBindings
): MathNode {
	const u = node.args[0];
	const du = differentiateNode(u, variable, simplify, functions);

	// If u' = 0, the whole thing is 0
	if (isZero(du)) {
		return zero();
	}

	// Substitute u into f'
	const dfSubstituted = substitute(
		funcDef.derivative!,
		{ [funcDef.parameters[0]]: u },
		ARGUMENT_ONCE
	);

	if (simplify) {
		return simplifiedMultiply(dfSubstituted, du);
	}
	return multiply(dfSubstituted, du, 'implicit');
}

/**
 * Apply chain rule by computing derivative from expression
 * d/dx[f(u)] where f(t) = expr(t)
 * = (d/dt expr)(u) * du/dx
 */
function applyChainRuleFromExpression(
	node: FunctionNode,
	funcDef: FunctionDefinition,
	variable: string,
	simplify: boolean,
	functions: FunctionBindings
): MathNode {
	const u = node.args[0];
	const du = differentiateNode(u, variable, simplify, functions);

	// If u' = 0, the whole thing is 0
	if (isZero(du)) {
		return zero();
	}

	// Compute f'(t) with respect to the parameter
	const param = funcDef.parameters[0];
	const df = differentiateNode(funcDef.expression, param, simplify, functions);

	// Substitute u for the parameter in f'
	const dfSubstituted = substitute(df, { [param]: u }, ARGUMENT_ONCE);

	if (simplify) {
		return simplifiedMultiply(dfSubstituted, du);
	}
	return multiply(dfSubstituted, du, 'implicit');
}

/**
 * Differentiate an unknown function symbolically
 * d/dx[f(u)] = f'(u) * u'
 */
function differentiateUnknownFunction(
	node: FunctionNode,
	variable: string,
	simplify: boolean,
	functions?: FunctionBindings
): MathNode {
	if (node.args.length !== 1) {
		throw new DifferentiationError(
			`Cannot differentiate multi-argument function ${node.name}`,
			'function',
			'Only single-argument functions can be differentiated symbolically'
		);
	}

	const u = node.args[0];
	const du = differentiateNode(u, variable, simplify, functions);

	// If u' = 0, the derivative is 0
	if (isZero(du)) {
		return zero();
	}

	// Create f'(u)
	const fPrime = derivativeFunc(node.name, [u], 1);

	// f'(u) * u'
	if (simplify) {
		return simplifiedMultiply(fPrime, du);
	}
	return multiply(fPrime, du, 'implicit');
}

// =============================================================================
// Helper Functions
// =============================================================================

/**
 * Substitute arguments into a function's derivative expression
 */
function substituteDerivative(funcDef: FunctionDefinition, args: readonly MathNode[]): MathNode {
	const bindings: Record<string, MathNode> = {};
	for (let i = 0; i < funcDef.parameters.length; i++) {
		bindings[funcDef.parameters[i]] = args[i];
	}
	return substitute(funcDef.derivative!, bindings, ARGUMENT_ONCE);
}

/**
 * Substitute arguments into a function's inverse expression
 */
function substituteInverse(funcDef: FunctionDefinition, args: readonly MathNode[]): MathNode {
	const bindings: Record<string, MathNode> = {};
	for (let i = 0; i < funcDef.parameters.length; i++) {
		bindings[funcDef.parameters[i]] = args[i];
	}
	return substitute(funcDef.inverse!, bindings, ARGUMENT_ONCE);
}
