/**
 * Type d'erreur deviné sur une expression littérale (chantier `erreurs-expressions`)
 * =================================================================================
 *
 * Pendant de `guessErrorKind` (error-kind.ts) quand l'attendu contient au moins
 * une lettre : on compare la réponse fausse à l'attendu du MÊME tirage, sans
 * connaître la consigne, et on reconnaît une relation connue entre les deux.
 *
 * Familles (décisions de David, 2026-12-13, journal `erreurs-expressions` § 5-6) :
 * - `term-missing` : attendu privé d'UN terme de sa somme de premier niveau ;
 * - `term-sign` : UN SEUL terme de la somme de premier niveau change de signe ;
 * - `opposite` : réponse = −attendu ;
 * - `parenthesis-sign` : un terme d'une somme IMBRIQUÉE (dans un facteur, sous
 *   une puissance, une racine, au dénominateur…) change de signe ;
 * - `numeric-factor` : réponse = k × attendu, k entier ou inverse d'un entier,
 *   au signe près, k ≠ 0, 1, −1 ;
 * - `exponent` : UN exposant entier n de l'attendu (au signe près : `x^{-2}`
 *   compte) remplacé par un entier m de [−9 ; 9], m ≠ n, m ≠ 0 ; m = 1 couvre
 *   l'exposant oublié (`(x+4)^2` écrit `x+4`). Exposant littéral, non entier
 *   ou implicite (`x` écrit `x^2`) et racines : hors famille ;
 * - `inverted-quotient` : numérateur et dénominateur d'UN quotient de
 *   l'attendu (fraction, `/`, `÷`, à tout niveau) échangés. Puissance négative
 *   (ce n'est pas un nœud quotient), quotient dans un exposant : hors famille.
 *
 * Une puissance ou un quotient SANS lettre (`2^3`, `\frac{1}{2}`) est un nombre :
 * ni `exponent` ni `inverted-quotient` n'y touchent, sinon ils feraient taire
 * `numeric-factor` (`2x` pour `\frac{1}{2}x`, revue du 2026-12-13).
 *
 * Méthode : évaluation numérique (`compile`) en plusieurs points fixes. Chaque
 * famille fabrique, à partir de l'arbre de l'attendu, les expressions qu'elle
 * prédit (terme retiré, signe changé…) et les compare à la réponse en chaque
 * point. L'ordre des termes ou des facteurs de l'élève ne compte donc pas.
 * Les points où la réponse ou l'attendu n'est pas défini (log, racine,
 * division par 0) sont ignorés ; il en faut au moins `MIN_VALID_POINTS`.
 *
 * Règles :
 * - deux familles vraies à la fois → rien (on ne devine jamais entre deux), sauf
 *   `exponent` avec `inverted-quotient` seuls : le quotient l'emporte ;
 * - réponse de même valeur que l'attendu (juste ou mal écrite) → rien ;
 * - attendu sans lettre, constant ou nul → rien ;
 * - équation, inégalité, ensemble, vecteur, unité, pourcentage → rien ;
 * - illisible, vide, plus de `MAX_LENGTH` caractères → rien. Ne lève jamais.
 *
 * @module mathAST/expression-error-kind
 */

import type { MathNode } from './types';
import { parseLatexSafe } from './parser';
import { compile, type CompiledFn } from './eval/compile';
import { normalizeDecimalComma, removeSpaces } from './cosmetic-transforms';
import { flattenSumShallow, flipSign, unflattenSum, type FlatSum } from './flatten';
import { findNodes, getChildren, mapNodeTopDown } from './transforms';
import {
	isAddition,
	isDelimiter,
	isDivision,
	isGreek,
	isNumber,
	isOpposite,
	isSubtraction,
	isSuperscript,
	isVariable
} from './guards';
import { divide, opposite, power } from './factory';
import { numericNode } from './common/numeric';

// =============================================================================
// Types
// =============================================================================

export type ExpressionErrorKind =
	| 'term-missing'
	| 'term-sign'
	| 'opposite'
	| 'parenthesis-sign'
	| 'numeric-factor'
	| 'exponent'
	| 'inverted-quotient';

export type ExpressionErrorGuess = { kind: ExpressionErrorKind };

/** Valeurs d'une expression aux points d'évaluation (`NaN` hors domaine) */
type Values = readonly number[];

/** Une valeur par variable, pour un point d'évaluation */
type Point = Record<string, number>;

// =============================================================================
// Constantes
// =============================================================================

/** Saisie plus longue : on ne cherche pas (texte d'élève arbitraire) */
const MAX_LENGTH = 300;

/** Écart relatif toléré entre deux valeurs calculées */
const RELATIVE_TOLERANCE = 1e-9;

/**
 * Valeurs prises par les variables, déterministes : non entières (un hasard
 * d'entiers fait des coïncidences), de signes mêlés, sans 0, 1 ni −1.
 * La variable n° v prend au point j la valeur n° (j + 3v) mod 10 : deux
 * variables n'ont jamais la même valeur au même point (3 et 10 premiers entre
 * eux), ce qui évite `b − f = 0` pour toutes les lettres à la fois.
 * Petites et grandes valeurs mêlées : sur un intervalle étroit, `|x − 4|` vaut
 * partout `−(x − 4)` et `x − 4` passerait pour la réponse opposée (mesuré sur
 * le corpus des erreurs prévues, 2026-12-13).
 */
const SAMPLE_VALUES = [1.37, -0.83, 2.61, 0.53, -1.71, 7.19, -5.83, 0.29, 13.23, -11.47];

/** Borne technique du facteur simple (pas une règle de métier : 60 reste reconnu) */
const MAX_SIMPLE_FACTOR = 1e6;

/** Nom d'une vraie lettre (latine, ou grecque nommée) : ni « ° » ni autre symbole */
const LETTER = /^[a-zA-Z]+$/;

/** Exposants essayés à la place d'un exposant entier : [−9 ; 9] sauf 0 */
const MAX_TRIED_EXPONENT = 9;

/** Points où réponse et attendu sont définis : en dessous, on ne conclut pas */
const MIN_VALID_POINTS = 4;

/** Nœuds hors v1 : équation, inégalité, unité, pourcentage, vecteur, logique */
const EXCLUDED_TYPES: ReadonlySet<MathNode['type']> = new Set([
	'relation',
	'unit',
	'percentage',
	'matrix',
	'logical',
	'logical-not',
	'boolean',
	'complex'
]);

// =============================================================================
// Fonctions
// =============================================================================

/**
 * Le type d'erreur d'une réponse fausse quand l'attendu est une expression
 * littérale, ou `null` s'il n'est pas reconnu sans ambiguïté.
 *
 * @example
 * guessExpressionErrorKind('64+9x^2', '64+48x+9x^2')  // { kind: 'term-missing' }
 * guessExpressionErrorKind('3(x+4)^2', '3(x-4)^2')     // { kind: 'parenthesis-sign' }
 * guessExpressionErrorKind('x', 'x+x')                 // null (terme oublié ET facteur 1/2)
 */
export function guessExpressionErrorKind(
	answerLatex: string,
	expectedLatex: string
): ExpressionErrorGuess | null {
	try {
		return guess(answerLatex, expectedLatex);
	} catch {
		// Texte d'élève arbitraire : une erreur interne ne doit jamais remonter
		return null;
	}
}

function guess(answerLatex: string, expectedLatex: string): ExpressionErrorGuess | null {
	if (answerLatex.length > MAX_LENGTH || expectedLatex.length > MAX_LENGTH) return null;
	const answer = parseNode(answerLatex);
	const parsedExpected = parseNode(expectedLatex);
	if (!answer || !parsedExpected) return null;
	if (hasExcludedNode(answer) || hasExcludedNode(parsedExpected)) return null;

	const expected = stripOuterDelimiters(parsedExpected);
	const expectedVariables = variableNames(expected);
	if (expectedVariables.length === 0) return null;
	const names = [...new Set([...expectedVariables, ...variableNames(answer)])];
	// « ° » nu se lit comme une lettre : `30°` est un nombre à unité, pas une expression
	if (names.some((name) => !LETTER.test(name))) return null;
	const points = samplePoints(names);

	const answerValues = evaluate(answer, points);
	const expectedValues = evaluate(expected, points);
	if (!answerValues || !expectedValues) return null;

	// Points où les deux sont définis : seuls ceux-là comptent
	const valid = points
		.map((_, j) => j)
		.filter((j) => Number.isFinite(answerValues[j]) && Number.isFinite(expectedValues[j]));
	if (valid.length < MIN_VALID_POINTS) return null;

	// Attendu constant (nul compris) : ce n'est pas une expression littérale
	if (valid.every((j) => close(expectedValues[j], expectedValues[valid[0]]))) return null;
	// Même valeur : réponse juste, ou bonne valeur de mauvaise forme
	if (matches(answerValues, expectedValues, valid)) return null;

	const kinds = new Set<ExpressionErrorKind>();
	const matchesTree = (candidate: MathNode | null): boolean => {
		if (!candidate) return false;
		const values = evaluate(candidate, points);
		return values !== null && matches(answerValues, values, valid);
	};

	const terms = flattenSumShallow(expected);
	if (terms.length >= 2) {
		for (let i = 0; i < terms.length; i++) {
			if (matchesTree(unflattenSum(terms.filter((_, k) => k !== i)))) kinds.add('term-missing');
			if (matchesTree(unflattenSum(flipTerm(terms, i)))) kinds.add('term-sign');
		}
	}

	if (matchesTree(opposite(expected))) kinds.add('opposite');

	for (const nestedSum of nestedSums(terms)) {
		const nestedTerms = flattenSumShallow(nestedSum);
		for (let i = 0; i < nestedTerms.length; i++) {
			const flipped = unflattenSum(flipTerm(nestedTerms, i));
			if (!flipped) continue;
			const candidate = mapNodeTopDown(expected, (node) => (node === nestedSum ? flipped : node));
			if (matchesTree(candidate)) kinds.add('parenthesis-sign');
		}
	}

	if (hasNumericFactor(answerValues, expectedValues, valid)) kinds.add('numeric-factor');

	// Un seul nœud modifié à la fois : on remplace ce nœud-là, par identité
	const replaceNode = (target: MathNode, replacement: MathNode): MathNode =>
		mapNodeTopDown(expected, (node) => (node === target ? replacement : node));

	for (const node of findNodes(expected, isSuperscript)) {
		const n = integerExponent(node.superscript);
		if (n === null) continue;
		// Puissance d'un nombre (`2^3`, `10^{-2}`) : c'est un nombre, lu par `numeric-factor`
		if (variableNames(node.base).length === 0) continue;
		for (let m = -MAX_TRIED_EXPONENT; m <= MAX_TRIED_EXPONENT; m++) {
			if (m === 0 || m === n) continue;
			const changed = m === 1 ? node.base : power(node.base, numericNode(m));
			if (matchesTree(replaceNode(node, changed))) kinds.add('exponent');
		}
	}

	// Un quotient dans un exposant (`x^{1/2}`, racine écrite en puissance) n'est
	// pas un quotient de l'expression : `x^2` n'est pas `x^{1/2}` « renversé »
	const inExponent = new Set<MathNode>(
		findNodes(expected, isSuperscript).flatMap((node) => findNodes(node.superscript, isDivision))
	);
	for (const node of findNodes(expected, isDivision)) {
		if (inExponent.has(node)) continue;
		// Quotient de deux nombres (`\frac{1}{2}`) : c'est un nombre, lu par `numeric-factor`
		if (variableNames(node).length === 0) continue;
		const inverted = divide(node.denominator, node.numerator, node.displayStyle);
		if (matchesTree(replaceNode(node, inverted))) kinds.add('inverted-quotient');
	}

	// Seule exception à « deux familles → rien » (décision de David, 2026-12-13) :
	// `x^2` pour `\frac{1}{x^2}` est à la fois un exposant changé (−2 → 2) et un
	// quotient renversé ; l'élève voit un quotient, c'est lui qu'on nomme
	if (kinds.size === 2 && kinds.has('exponent') && kinds.has('inverted-quotient')) {
		return { kind: 'inverted-quotient' };
	}
	return kinds.size === 1 ? { kind: [...kinds][0] } : null;
}

/** Nœud d'une écriture LaTeX, `null` si elle ne se lit pas */
function parseNode(latex: string): MathNode | null {
	if (!latex.trim()) return null;
	const parsed = parseLatexSafe(normalizeDecimalComma(removeSpaces(latex)));
	if (!parsed.ast || parsed.errors.length > 0) return null;
	return parsed.ast;
}

/** Un nœud hors v1 quelque part dans l'arbre */
function hasExcludedNode(node: MathNode): boolean {
	return findNodes(node, (n) => EXCLUDED_TYPES.has(n.type)).length > 0;
}

/** `(x + 2)` se lit comme `x + 2` : la somme de premier niveau est dedans */
function stripOuterDelimiters(node: MathNode): MathNode {
	let current = node;
	while (isDelimiter(current)) current = current.content;
	return current;
}

/** Noms des lettres (latines ou grecques), dans l'ordre de `compile` */
function variableNames(node: MathNode): string[] {
	const names = new Set<string>();
	for (const n of findNodes(node, (m) => isVariable(m) || isGreek(m))) {
		if (isVariable(n)) names.add(n.name);
		else if (isGreek(n)) names.add(n.letter);
	}
	return [...names].sort();
}

/** Les points d'évaluation, une valeur différente par variable */
function samplePoints(names: readonly string[]): Point[] {
	return SAMPLE_VALUES.map((_, j) => {
		const point: Point = {};
		names.forEach((name, v) => {
			point[name] = SAMPLE_VALUES[(j + 3 * v) % SAMPLE_VALUES.length];
		});
		return point;
	});
}

/** Valeurs en chaque point, `null` si l'expression ne se calcule pas */
function evaluate(node: MathNode, points: readonly Point[]): Values | null {
	let fn: CompiledFn;
	try {
		fn = compile(node);
	} catch {
		return null;
	}
	return points.map((point) => {
		try {
			return fn(point);
		} catch {
			return NaN;
		}
	});
}

/** Mêmes valeurs en tous les points valides (candidat défini partout) */
function matches(answer: Values, candidate: Values, valid: readonly number[]): boolean {
	return valid.every((j) => Number.isFinite(candidate[j]) && close(answer[j], candidate[j]));
}

/**
 * Réponse = k × attendu, k constant et simple (−1 est `opposite`, 1 la bonne
 * valeur). Les points où l'attendu s'annule ne donnent pas de rapport.
 */
function hasNumericFactor(answer: Values, expected: Values, valid: readonly number[]): boolean {
	const nonZero = valid.filter((j) => Math.abs(expected[j]) > RELATIVE_TOLERANCE);
	// Là où l'attendu s'annule, k × attendu s'annule aussi
	if (!valid.every((j) => nonZero.includes(j) || close(answer[j], 0))) return false;
	const ratios = nonZero.map((j) => answer[j] / expected[j]);
	if (ratios.length < MIN_VALID_POINTS) return false;
	const k = ratios[0];
	if (!ratios.every((r) => close(r, k))) return false;
	return isSimpleFactor(k);
}

/**
 * Facteur simple : un entier ou l'inverse d'un entier, au signe près, hors 0 et
 * ±1 (décision de David, 2026-12-13). `5x` pour `6x` (5/6) est une erreur de
 * calcul, pas un facteur oublié ; e^{−2} (signe dans un exposant) n'en est pas un.
 */
function isSimpleFactor(k: number): boolean {
	const size = Math.abs(k);
	if (close(size, 0) || close(size, 1)) return false;
	const whole = size > 1 ? size : 1 / size;
	// Au-delà, l'écart toléré par `close` dépasse l'écart entre deux entiers
	if (whole > MAX_SIMPLE_FACTOR) return false;
	return close(whole, Math.round(whole));
}

/** La somme où le terme n° i a changé de signe */
function flipTerm(terms: FlatSum, i: number): FlatSum {
	return terms.map((t, k) => (k === i ? { sign: flipSign(t.sign), term: t.term } : t));
}

/**
 * Sommes imbriquées dans les termes de premier niveau : dans un facteur, sous
 * une puissance, une racine, une fonction, au dénominateur… Une somme dans une
 * somme imbriquée compte aussi.
 */
function nestedSums(terms: FlatSum): MathNode[] {
	const sums: MathNode[] = [];
	const visit = (node: MathNode): void => {
		if (isAddition(node) || isSubtraction(node)) {
			sums.push(node);
			for (const { term } of flattenSumShallow(node)) visit(term);
			return;
		}
		for (const child of getChildren(node)) visit(child);
	};
	for (const { term } of terms) visit(term);
	return sums;
}

/**
 * L'exposant s'il est un entier écrit (`5`, `-2`, `(-2)`), `null` sinon :
 * exposant littéral (`n`, `2x`), fraction (`1/2`), décimal.
 */
function integerExponent(node: MathNode): number | null {
	const inner = stripOuterDelimiters(node);
	if (isOpposite(inner)) {
		const size = integerExponent(inner.operand);
		return size === null ? null : -size;
	}
	if (!isNumber(inner)) return null;
	const value = Number(inner.value);
	return Number.isInteger(value) ? value : null;
}

/** Égalité à l'écart relatif près */
function close(x: number, y: number): boolean {
	const scale = Math.max(Math.abs(x), Math.abs(y), 1);
	return Math.abs(x - y) <= RELATIVE_TOLERANCE * scale;
}
