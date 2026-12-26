/**
 * `.integrate` avec un paramètre (V56, V61, Q3 — David, 2026-10-14) : les
 * conditions que la réponse dit (`e^{ax}` → `e^{ax}/a (a ≠ 0)`), le refus d'une
 * intégrale bornée qui dépend du paramètre sans le dire (`1/x de 1 à a`), et la
 * forme réduite de la réponse (`x^{a-1+1}` → `x^a`).
 *
 * Descendu de l'Atelier (`atelier/calcul.ts`) dans le registre le 2026-11-29
 * (chantier `registre-reference`, PR `.intégrer`) : le registre est la référence
 * commune de l'Atelier, de `pnpm math` et de la calculatrice (D1). Un paramètre
 * est une lettre NON POSÉE : ni la variable, ni une valeur liée (`.let a = 2`,
 * `a = 2` dans l'Atelier).
 *
 * @module mathAST/cli/core/integral-parameters
 */

import type { MathNode } from '../../types';
import { getVariables } from '../../eval/substitute';
import { indexVariables } from '../../eval/index-variables';
import { isNumber, isOpposite } from '../../guards';
import { toLatex } from '../../latex-generator';
import { toCustom } from '../../custom-generator';
import { mapNode } from '../../transforms';
import { reduced } from '../../pedagogical-simplify/reduced';
import { compile } from '../../eval/compile';
import { computeDomain } from '../../domain/compute';
import { difference as domainDifference, isEmpty, isUniversal } from '../../domain/algebra';
import { closedInterval, intervalSet } from '../../domain/factory';
import { expandExcludedPoints } from '../../domain/validation/compare-domains';
import { add, divide, number, opposite } from '../../factory';
import { numericNode } from '../../common/numeric';
import { dependsOnMessage } from './parameter-refusal';

// =============================================================================
// Paramètres : lettres non posées
// =============================================================================

/**
 * Les lettres non posées d'un arbre, dans l'ordre où il les cite : ni la
 * variable, ni une valeur liée (`.let a = 2`, `a = 2` posé dans l'Atelier).
 */
export function freeParameters(
	ast: MathNode,
	variable: string,
	bound: Iterable<string> = []
): string[] {
	const excluded = new Set([...bound, variable]);
	return [...getVariables(indexVariables(ast).node)].filter((v) => !excluded.has(v));
}

/** Les lettres de `parameters` qu'un arbre contient. */
function citedParameters(ast: MathNode, parameters: readonly string[]): string[] {
	const letters = getVariables(indexVariables(ast).node);
	return parameters.filter((p) => letters.has(p));
}

/** Une relation d'une condition sur une lettre : `a ≠ 1`, `a ⩾ 0`, `a > -2`. */
type ConditionRelation = '≠' | '⩾' | '>' | '⩽' | '<';

/**
 * Une condition « a ≠ 0 », écrite pour la ligne (LaTeX) et pour le texte.
 * `bound` : la lettre, la relation et la valeur quand la condition porte sur
 * une lettre seule — ce qui permet de fusionner « a ⩾ 0 » et « a ≠ 0 ».
 */
export interface Condition {
	readonly latex: string;
	readonly text: string;
	readonly bound?: {
		readonly letter: string;
		readonly relation: ConditionRelation;
		readonly value: string;
	};
}

const RELATION_LATEX: Record<ConditionRelation, string> = {
	'≠': '\\neq',
	'⩾': '\\geqslant',
	'>': '>',
	'⩽': '\\leqslant',
	'<': '<'
};

/** La condition « lettre relation valeur », écrite pour la ligne et le texte. */
function boundCondition(letter: string, relation: ConditionRelation, value: string): Condition {
	return {
		latex: `${letter} ${RELATION_LATEX[relation]} ${value}`,
		text: `${letter} ${relation} ${value}`,
		bound: { letter, relation, value }
	};
}

/** `a ± n` ou `n ± a` : la lettre et le nombre, et le côté de la lettre. */
function letterAndNumber(
	node: MathNode
): { letter: string; number: string; letterFirst: boolean } | null {
	if (node.type !== 'addition' && node.type !== 'subtraction') return null;
	const { left, right } = node;
	if (left.type === 'variable' && isNumber(right)) {
		return { letter: left.name, number: right.value, letterFirst: true };
	}
	if (right.type === 'variable' && isNumber(left)) {
		return { letter: right.name, number: left.value, letterFirst: false };
	}
	return null;
}

/**
 * Les facteurs d'un dénominateur faits de paramètres seulement : `2a` → a,
 * `a x` → a (x est la variable), `(a-1)^2` → a − 1.
 */
function parameterFactors(
	node: MathNode,
	variable: string,
	parameters: readonly string[]
): MathNode[] {
	if (node.type === 'delimiter') return parameterFactors(node.content, variable, parameters);
	if (node.type === 'opposite') return parameterFactors(node.operand, variable, parameters);
	if (node.type === 'multiplication') {
		return [
			...parameterFactors(node.left, variable, parameters),
			...parameterFactors(node.right, variable, parameters)
		];
	}
	if (node.type === 'superscript' && isNumber(node.superscript)) {
		return parameterFactors(node.base, variable, parameters);
	}
	if (getVariables(node).has(variable) || citedParameters(node, parameters).length === 0) return [];
	return [node];
}

/**
 * La forme la plus lisible de « facteur ≠ 0 » : `a ≠ 0`, `a − 1` → `a ≠ 1`,
 * `a + 1` → `a ≠ −1` ; sinon le facteur entier, `a^2 + 1 ≠ 0`.
 */
function conditionOf(factor: MathNode): Condition | null {
	const node = factor.type === 'delimiter' ? factor.content : factor;
	// Toujours vraie (`a^2 + 1 ≠ 0`) : rien à dire
	if (isPositive(node)) return null;
	// √u ≠ 0, |u| ≠ 0 : u ≠ 0 (lot 3 : √a au dénominateur, fusionné avec a ⩾ 0)
	if (isEvenRoot(node) || (node.type === 'function' && node.name === 'abs')) {
		return node.args.length === 1 ? conditionOf(node.args[0]) : null;
	}
	if (node.type === 'variable') return boundCondition(node.name, '≠', '0');
	const pair = letterAndNumber(node);
	if (pair !== null) {
		// a − n, n − a → a ≠ n ; a + n, n + a → a ≠ −n
		return boundCondition(
			pair.letter,
			'≠',
			node.type === 'addition' ? `-${pair.number}` : pair.number
		);
	}
	return { latex: `${toLatex(node)} \\neq 0`, text: `${toCustom(node)} ≠ 0` };
}

/** Les conditions « ≠ 0 » des dénominateurs d'un arbre qui contiennent un paramètre. */
function denominatorConditions(
	ast: MathNode,
	variable: string,
	parameters: readonly string[]
): Condition[] {
	const found: Condition[] = [];
	mapNode(ast, (node) => {
		if (node.type === 'division') {
			for (const factor of parameterFactors(node.denominator, variable, parameters)) {
				const condition = conditionOf(factor);
				if (condition !== null && !found.some((c) => c.latex === condition.latex)) {
					found.push(condition);
				}
			}
		}
		return node;
	});
	return found;
}

/**
 * Q3 : les conditions qu'une primitive ou une intégrale INTRODUIT en divisant
 * par un paramètre (`e^{ax}` → `e^{ax}/a`, « a ≠ 0 »). Une division déjà dans
 * l'expression de départ (`1/(a x)`) n'est pas redite : la condition vient
 * d'elle, pas du calcul — comme pour `.dériver`.
 *
 * V61 : une intégrale BORNÉE dit toutes ses conditions, celles de l'intégrande
 * comprises — `1/(a x) de 1 à 2` → (ln 2)/a (a ≠ 0) : l'intégrande n'est plus
 * sur la ligne, et la valeur n'a de sens que pour a ≠ 0.
 */
export function introducedConditions(
	answer: MathNode,
	integrand: MathNode,
	variable: string,
	parameters: readonly string[],
	bounded: boolean
): Condition[] {
	if (parameters.length === 0) return [];
	const conditionsIn = (ast: MathNode): Condition[] =>
		unique([
			...argumentConditions(ast, variable, parameters),
			...denominatorConditions(ast, variable, parameters)
		]);
	const already = conditionsIn(integrand);
	const answered = conditionsIn(answer);
	if (!bounded) {
		return mergedConditions(answered.filter((c) => !already.some((a) => a.latex === c.latex)));
	}
	return mergedConditions(unique([...answered, ...already]));
}

/** Une condition par écriture, dans l'ordre de la première rencontre. */
function unique(conditions: readonly Condition[]): Condition[] {
	return conditions.filter((c, i) => conditions.findIndex((d) => d.latex === c.latex) === i);
}

/** `\sqrt{u}`, `\sqrt[4]{u}` : une racine d'indice pair (u ⩾ 0) ; `\sqrt[3]{u}` non. */
function isEvenRoot(node: MathNode): node is MathNode & { type: 'function' } {
	if (node.type !== 'function' || node.name !== 'sqrt') return false;
	if (node.base === undefined) return true;
	if (!isNumber(node.base)) return false;
	const index = Number(node.base.value);
	return Number.isInteger(index) && index % 2 === 0;
}

/**
 * Lot 3 (`ecarts-conditions`, 2026-11-01) : les conditions « u ⩾ 0 » des
 * racines d'indice pair et « u > 0 » des `\ln` / `\log` dont l'argument u
 * est fait de paramètres seulement — `\sqrt{a}` → a ⩾ 0, `\ln(a+2)` → a > −2.
 * Un argument qui contient la variable porte une condition sur x : pas ici.
 */
function argumentConditions(
	ast: MathNode,
	variable: string,
	parameters: readonly string[]
): Condition[] {
	const found: Condition[] = [];
	mapNode(ast, (node) => {
		if (node.type !== 'function' || node.args.length !== 1) return node;
		const strict = node.name === 'ln' || node.name === 'log';
		if (!strict && !isEvenRoot(node)) return node;
		const argument = node.args[0];
		if (
			getVariables(argument).has(variable) ||
			citedParameters(argument, parameters).length === 0
		) {
			return node;
		}
		const condition = signConditionOf(argument, strict);
		if (condition !== null) found.push(condition);
		return node;
	});
	return found;
}

/**
 * La forme la plus lisible de « u ⩾ 0 » (`strict` : « u > 0 ») : `a` → a ⩾ 0,
 * `a − 1` → a ⩾ 1, `3 − a` → a ⩽ 3, `a²` → a ≠ 0 (strict) ; toujours vraie
 * (`a² + 1`) → rien ; sinon l'argument entier, `a³ − a ⩾ 0`.
 */
function signConditionOf(argument: MathNode, strict: boolean): Condition | null {
	const node = argument.type === 'delimiter' ? argument.content : argument;
	if (isPositive(node)) return null;
	if (!strict && isNonNegative(node)) return null;
	const isAbs = node.type === 'function' && node.name === 'abs';
	if (!strict && isAbs) return null;
	// u² > 0, |u| > 0 : u ≠ 0
	if (strict && isNonNegative(node) && node.type === 'superscript') return conditionOf(node.base);
	if (strict && isAbs) return node.args.length === 1 ? conditionOf(node.args[0]) : null;
	if (node.type === 'variable') return boundCondition(node.name, strict ? '>' : '⩾', '0');
	const pair = letterAndNumber(node);
	if (pair !== null) {
		// n − a ⩾ 0 : a ⩽ n ; a − n : a ⩾ n ; a + n, n + a : a ⩾ −n
		const below = !pair.letterFirst && node.type === 'subtraction';
		const relation: ConditionRelation = below ? (strict ? '<' : '⩽') : strict ? '>' : '⩾';
		const value = node.type === 'subtraction' ? pair.number : `-${pair.number}`;
		return boundCondition(pair.letter, relation, value);
	}
	return {
		latex: `${toLatex(node)} ${strict ? '>' : '\\geqslant'} 0`,
		text: `${toCustom(node)} ${strict ? '>' : '⩾'} 0`
	};
}

/**
 * Q2 (David, 2026-11-01) : « a ⩾ v » et « a ≠ v » ensemble → « a > v » ; une
 * condition « a > v » rend « a ⩾ v » et « a ≠ v » inutiles. De même de l'autre
 * côté (revue de #2118) : « a ⩽ v » et « a ≠ v » → « a < v ». Les deux côtés
 * ensemble (`a ⩾ 1`, `a ⩽ 1`) restent écrits tels quels.
 */
function mergedConditions(conditions: readonly Condition[]): Condition[] {
	const merged: Condition[] = [];
	for (const condition of conditions) {
		const { bound } = condition;
		const index =
			bound === undefined
				? -1
				: merged.findIndex(
						(c) => c.bound?.letter === bound.letter && c.bound.value === bound.value
					);
		const previous = index === -1 ? undefined : merged[index].bound;
		const relation =
			bound === undefined || previous === undefined
				? null
				: combinedRelation(previous.relation, bound.relation);
		if (bound === undefined || relation === null) {
			merged.push(condition);
			continue;
		}
		merged[index] = boundCondition(bound.letter, relation, bound.value);
	}
	return merged;
}

/** La relation qui dit les deux à la fois, `null` si on garde les deux écrites. */
function combinedRelation(
	first: ConditionRelation,
	second: ConditionRelation
): ConditionRelation | null {
	const both = new Set([first, second]);
	if (both.size === 1) return first;
	const above = [...both].every((r) => r === '≠' || r === '⩾' || r === '>');
	if (above) return '>';
	const below = [...both].every((r) => r === '≠' || r === '⩽' || r === '<');
	if (below) return '<';
	return null;
}

/** Positif ou nul quelle que soit la valeur des lettres : `a^2`, `a^2 + b^2`, 3. */
function isNonNegative(node: MathNode): boolean {
	if (node.type === 'delimiter') return isNonNegative(node.content);
	if (isNumber(node)) return Number(node.value) >= 0;
	if (node.type === 'superscript' && isNumber(node.superscript)) {
		const exponent = Number(node.superscript.value);
		return Number.isInteger(exponent) && exponent % 2 === 0;
	}
	if (node.type === 'addition' || node.type === 'multiplication') {
		return isNonNegative(node.left) && isNonNegative(node.right);
	}
	return false;
}

/** Strictement positif quelle que soit la valeur des lettres : `a^2 + 1`. */
function isPositive(node: MathNode): boolean {
	if (node.type === 'delimiter') return isPositive(node.content);
	if (isNumber(node)) return Number(node.value) > 0;
	if (node.type === 'addition') {
		return (
			(isPositive(node.left) && isNonNegative(node.right)) ||
			(isNonNegative(node.left) && isPositive(node.right))
		);
	}
	if (node.type === 'multiplication') return isPositive(node.left) && isPositive(node.right);
	return false;
}

/** `x^{a-1+1}` → `x^a` : l'exposant à paramètre d'une puissance de la variable, réduit. */
export function reducedExponents(ast: MathNode, variable: string): MathNode {
	return mapNode(ast, (node) =>
		node.type === 'superscript' &&
		node.base.type === 'variable' &&
		node.base.name === variable &&
		!isNumber(node.superscript)
			? { ...node, superscript: reduced(node.superscript) }
			: node
	);
}

/** La valeur d'une borne écrite en nombre (`2`, `-1`), sinon `null`. */
function numericBound(ast: MathNode | undefined): number | null {
	if (ast === undefined) return null;
	if (isNumber(ast)) return Number(ast.value);
	if (isOpposite(ast) && isNumber(ast.operand)) return -Number(ast.operand.value);
	return null;
}

/**
 * Une intégrale bornée qui dépend du paramètre sans le dire (revue de
 * 0d3d9beea) :
 * - une borne à paramètre et une intégrande qui n'est pas définie partout
 *   (`1/x de 1 à a` → ln|a|, faux dès que 0 est entre 1 et a) ;
 * - `x^a` sur un segment qui touche 0 ou une borne à paramètre
 *   (`x^a de 0 à 1` diverge pour a ⩽ −1).
 * - un pôle qui dépend du paramètre, même entre deux nombres (`1/(x-a) de 0 à 1`).
 * `x^2 de 0 à a` (définie partout) reste : a³/3.
 */
export function parameterBoundsRefusal(
	integrand: MathNode,
	variable: string,
	bounds: { readonly lower: MathNode | undefined; readonly upper: MathNode | undefined },
	bound: Iterable<string> = []
): string | null {
	const { lower, upper } = bounds;
	const posed = [...bound];
	const inBounds = [lower, upper].flatMap((b) =>
		b === undefined ? [] : freeParameters(b, variable, posed)
	);
	const integrandParameters = freeParameters(integrand, variable, posed);
	const exponents = new Set<string>();
	mapNode(integrand, (node) => {
		if (node.type === 'superscript' && getVariables(node.base).has(variable)) {
			for (const p of citedParameters(node.superscript, integrandParameters)) exponents.add(p);
		}
		return node;
	});
	if (exponents.size > 0) {
		const low = numericBound(lower);
		const high = numericBound(upper);
		if (inBounds.length > 0 || (low !== null && high !== null && Math.min(low, high) <= 0)) {
			return dependsOnMessage([...new Set([...exponents, ...inBounds])]);
		}
	}
	// Un pôle qui dépend du paramètre, bornes en nombres compris
	// (`1/(x-a) de 0 à 1`, faux pour a dans [0 ; 1]) ; pas `1/(x^2+a^2+1)`,
	// toujours positif, ni `1/(x^2+a^2)` ou `1/(a x)` sur [1 ; 2] (V61)
	const a = numericBound(lower);
	const b = numericBound(upper);
	const segment =
		inBounds.length === 0 && a !== null && b !== null
			? { low: Math.min(a, b), high: Math.max(a, b) }
			: null;
	const poles = new Set<string>();
	mapNode(integrand, (node) => {
		if (
			node.type === 'division' &&
			getVariables(node.denominator).has(variable) &&
			!isPositive(node.denominator) &&
			(segment === null ||
				!nonZeroOnSegment(node.denominator, variable, integrandParameters, segment))
		) {
			for (const p of citedParameters(node.denominator, integrandParameters)) poles.add(p);
		}
		// Revue de V61 : les pôles et les domaines qui ne passent pas par une
		// division — `(x-a)^(-1) de 0 à 1` rendait ln|1 − a| − ln|a|, faux pour a = 0,5
		for (const p of domainParameters(node, variable, integrandParameters, segment)) poles.add(p);
		return node;
	});
	if (poles.size > 0) return dependsOnMessage([...new Set([...poles, ...inBounds])]);
	if (inBounds.length === 0) return null;
	const domain = computeDomain(integrand, variable);
	if (isUniversal(domain.domain) && (domain.unresolved?.length ?? 0) === 0) return null;
	return dependsOnMessage([...new Set(inBounds)]);
}

/** Les fonctions définies sur ℝ : leur argument n'a rien à prouver. */
const DEFINED_EVERYWHERE: ReadonlySet<string> = new Set([
	'sin',
	'cos',
	'exp',
	'arctan',
	'sinh',
	'cosh',
	'tanh',
	'abs'
]);

/** Les fonctions définies pour un argument strictement positif (au moins) : ln, log, √. */
const POSITIVE_ARGUMENT: ReadonlySet<string> = new Set(['ln', 'log', 'sqrt']);

/**
 * Revue de V61 : les paramètres d'un nœud qui peut sortir de son domaine sur le
 * segment selon leur valeur (ou tous ceux qu'il cite, dans le doute) :
 * - puissance d'une base en x à paramètre — exposant entier négatif : base non
 *   nulle (`nonZeroOnSegment`) ; exposant non entier : base positive ;
 * - exposant à paramètre d'une base en x : base positive (`(x-1)^a de 0 à 2`) ;
 * - fonction d'un argument en x à paramètre : ln, log, √ exigent un argument
 *   positif (`\ln(x + a^2)` sur [1 ; 2] gardé, `\ln(x-a)` refusé) ; sin, cos, exp,
 *   arctan, |·|… rien ; toute autre (tan, arcsin…) refuse.
 * `segment` nul (borne à paramètre ou écrite autrement qu'en nombre) : refus.
 */
function domainParameters(
	node: MathNode,
	variable: string,
	parameters: readonly string[],
	segment: Segment | null
): string[] {
	const positive = (n: MathNode) =>
		isPositive(n) || (segment !== null && positiveOnSegment(n, variable, parameters, segment));
	if (node.type === 'superscript' && getVariables(node.base).has(variable)) {
		const cited = citedParameters(node, parameters);
		if (cited.length === 0) return [];
		if (citedParameters(node.superscript, parameters).length > 0) {
			return positive(node.base) ? [] : cited;
		}
		if (getVariables(node.superscript).size > 0) return positive(node.base) ? [] : cited;
		let exponent: number;
		try {
			exponent = compile(node.superscript)({});
		} catch {
			return cited;
		}
		if (Number.isInteger(exponent) && exponent >= 0) return [];
		if (Number.isInteger(exponent)) {
			const nonZero =
				isPositive(node.base) ||
				(segment !== null && nonZeroOnSegment(node.base, variable, parameters, segment));
			return nonZero ? [] : cited;
		}
		return positive(node.base) ? [] : cited;
	}
	if (node.type === 'function') {
		const argument = node.args[0];
		const cited = citedParameters(node, parameters);
		if (argument === undefined || cited.length === 0) return [];
		if (!node.args.some((arg) => getVariables(arg).has(variable))) return [];
		if (DEFINED_EVERYWHERE.has(node.name)) return [];
		if (POSITIVE_ARGUMENT.has(node.name) && node.args.length === 1) {
			return positive(argument) ? [] : cited;
		}
		return cited;
	}
	return [];
}

/** Un segment [low ; high] de nombres, low ⩽ high. */
interface Segment {
	readonly low: number;
	readonly high: number;
}

/**
 * V61 : un dénominateur qui ne s'annule sur le segment pour AUCUNE valeur des
 * paramètres, hors facteurs faits de paramètres seuls (`a` dans `a x`) — ceux-là,
 * la condition « a ≠ 0 » de la ligne les écarte. Chaque autre facteur est :
 * - sans paramètre, et non nul sur le segment (`x` sur [1 ; 2]) ;
 * - ou une somme P + Q, P sans paramètre et > 0 sur le segment, Q ⩾ 0 quelle
 *   que soit la valeur des paramètres (`x^2 + a^2` sur [1 ; 2]).
 * Dans le doute, `false` : le refus reste (`x^2 - a`, `a x^2 + 1`, `x - a`).
 */
function nonZeroOnSegment(
	denominator: MathNode,
	variable: string,
	parameters: readonly string[],
	segment: Segment
): boolean {
	return variableFactors(denominator, variable).every((factor) =>
		citedParameters(factor, parameters).length === 0
			? nonZeroOn(factor, variable, segment)
			: positiveSumOnSegment(factor, variable, parameters, segment)
	);
}

/**
 * Strictement positive sur le segment pour toute valeur des paramètres :
 * toujours positive (`a^2 + 1`), sans paramètre et > 0 sur le segment, ou une
 * somme P + Q (voir `positiveSumOnSegment`). Dans le doute, `false`.
 */
function positiveOnSegment(
	node: MathNode,
	variable: string,
	parameters: readonly string[],
	segment: Segment
): boolean {
	if (isPositive(node)) return true;
	if (citedParameters(node, parameters).length === 0) return positiveOn(node, variable, segment);
	return positiveSumOnSegment(node, variable, parameters, segment);
}

/** P + Q, P sans paramètre et > 0 sur le segment, Q sans x et ⩾ 0 (`x^2 + a^2` sur [1 ; 2]). */
function positiveSumOnSegment(
	node: MathNode,
	variable: string,
	parameters: readonly string[],
	segment: Segment
): boolean {
	const terms = signedTerms(node);
	const withVariable = terms.filter((t) => getVariables(t).has(variable));
	const constant = terms.filter((t) => !getVariables(t).has(variable));
	if (withVariable.length === 0) return false;
	if (withVariable.some((t) => citedParameters(t, parameters).length > 0)) return false;
	if (!constant.every(isNonNegative)) return false;
	return positiveOn(
		withVariable.reduce((sum, term) => add(sum, term)),
		variable,
		segment
	);
}

/** Les facteurs d'un produit qui contiennent la variable : `a x (x+1)^2` → x, x + 1. */
function variableFactors(node: MathNode, variable: string): MathNode[] {
	if (node.type === 'delimiter') return variableFactors(node.content, variable);
	if (node.type === 'opposite') return variableFactors(node.operand, variable);
	if (node.type === 'multiplication') {
		return [...variableFactors(node.left, variable), ...variableFactors(node.right, variable)];
	}
	if (node.type === 'superscript' && isNumber(node.superscript)) {
		return variableFactors(node.base, variable);
	}
	return getVariables(node).has(variable) ? [node] : [];
}

/** Les termes d'une somme, une soustraction lue comme l'ajout de l'opposé. */
function signedTerms(node: MathNode): MathNode[] {
	if (node.type === 'delimiter') return signedTerms(node.content);
	if (node.type === 'addition') return [...signedTerms(node.left), ...signedTerms(node.right)];
	if (node.type === 'subtraction') {
		return [...signedTerms(node.left), ...signedTerms(node.right).map((t) => opposite(t))];
	}
	return [node];
}

/** Une expression sans paramètre, définie et non nulle en tout point du segment. */
function nonZeroOn(factor: MathNode, variable: string, segment: Segment): boolean {
	const result = computeDomain(divide(number('1'), factor, 'fraction'), variable);
	if ((result.unresolved?.length ?? 0) > 0) return false;
	const inside = intervalSet([closedInterval(numericNode(segment.low), numericNode(segment.high))]);
	return isEmpty(domainDifference(inside, expandExcludedPoints(result.domain)));
}

/**
 * Strictement positive sur le segment : non nulle en tout point (donc d'un seul
 * signe, l'expression étant continue là où elle est définie), positive au milieu.
 */
function positiveOn(node: MathNode, variable: string, segment: Segment): boolean {
	if (!nonZeroOn(node, variable, segment)) return false;
	try {
		return compile(node)({ [variable]: (segment.low + segment.high) / 2 }) > 0;
	} catch {
		return false;
	}
}
