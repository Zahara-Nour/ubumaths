/**
 * Pedagogical Simplify — `reduced` et `cleanest` sans `normalize`
 *
 * Chantier simplify-carte, lot 3 (`docs/archive/wip/simplify-carte-progress.md` § 33,
 * validé par David le 2026-10-23). Avant, les deux intentions finissaient par
 * `normalize`, qui développe tout : `2(x+3) → 2x+6`, `(x+1)² → x²+2x+1`, et
 * `cleanest` montrait l'aller-retour `x²+2x+1 → (x+1)² → x²+2x+1`.
 *
 * - **`réduire`** (ne développe ni ne factorise) : après les règles de la
 *   phase A, `tidy`, qui raconte ses gestes (`tidy-*`).
 * - **`cleanest`** : `réduire`, puis les fractions de polynômes simplifiées en
 *   montrant la factorisation, avec la condition (Q4 : « `cleanest` ne factorise
 *   jamais » vise le résultat, pas les étapes), puis « développer seulement si
 *   c'est plus court », la règle de `simplify` (tidy-spec §B), rédigé comme
 *   `.développer` (« une intention, une rédaction »).
 *
 * Les intentions voisines sont passées en fonctions (`factorise`, `develop`),
 * comme pour les stratégies de `factored` : ce module ne rappelle pas le
 * pipeline qui l'appelle.
 *
 * @module mathAST/pedagogical-simplify/reduce-steps
 */

import type { MathNode } from '../types';
import type { Rational } from '../normal/types';
import {
	divide,
	fraction as fractionOf,
	multiply,
	number,
	opposite,
	parentheses,
	superscript
} from '../factory';
import { flattenProductShallow, flattenSumShallow } from '../flatten';
import { findNodes, mapNode, mapNodeTopDown } from '../transforms';
import { nodesEqual } from '../pattern/match';
import { nodesEqual as sameWriting } from '../normal/hash';
import { describeConditions, tidy, TidyStepRecorder } from '../tidy';
import { hasDecimalLiteral } from '../tidy/decimal';
import { computeCost } from '../common/cost';
import { divRational, equalRational, isNegative, negRational } from '../normal/rational';
import { readWrittenPolynomial } from './pedagogical-rules/polynomial-identities';
import { getVariables, substitute } from '../eval/substitute';
import { evaluate } from '../eval/evaluate';
import { exactValueToShow } from '../eval/exact-value';
import { isPolynomialIn } from '../analysis/expression-classify';
import { toCustom } from '../custom-generator';
import { toLatex } from '../latex-generator';
import {
	hasImaginaryFactor,
	isMonomial,
	magnitudeOfNegative,
	orderExpanded,
	sumOf
} from './expand-order';
import { writeExpandSteps } from './expand-steps';
import { fractionRewriteLimit } from './rewrite-limit';
import { writesDuration } from '../tidy/duration';
import {
	decimalFraction,
	hasUnfinishedArithmetic,
	unwrapGrouping,
	withExplicitMinusOne,
	withoutGrouping
} from './expand-format';
import type { PedagogicalSimplifyStep } from './types';

// =============================================================================
// Types
// =============================================================================

/** La fabrique d'étapes du pipeline (numérotation, description, catégorie). */
export type MakeStep = (
	rule: string,
	before: MathNode,
	after: MathNode,
	globalBefore: MathNode,
	globalAfter: MathNode
) => PedagogicalSimplifyStep;

/** Une étape de la chaîne : une expression, et comment on y est arrivé. */
interface Stage {
	readonly result: MathNode;
	readonly steps: readonly PedagogicalSimplifyStep[];
}

/** Un facteur d'un produit factorisé : sa base, son exposant, son polynôme. */
export interface Factor {
	readonly base: MathNode;
	readonly exponent: number;
	/**
	 * Les coefficients de la base, `c0 + c1·x + …`, quand la fraction n'a qu'une
	 * lettre : la clé de comparaison. Plusieurs lettres : `null`, on compare les
	 * écritures mises au propre.
	 */
	readonly poly: readonly Rational[] | null;
}

/** Un produit factorisé lu facteur par facteur. */
export interface FactoredProduct {
	readonly negative: boolean;
	/** Les nombres du produit (`2(x+1)` : `2`). */
	readonly numbers: readonly MathNode[];
	readonly factors: readonly Factor[];
}

// =============================================================================
// Fonctions — `tidy` raconté
// =============================================================================

/**
 * Même écriture À L'ÉCRAN : même arbre, et une durée en h-min-s des deux côtés ou d'aucun
 * (`1[h]+30[min]` et `1[h] 30[min]` ont le même arbre, pas le même affichage : 2026-11-03).
 */
function sameShown(a: MathNode, b: MathNode): boolean {
	return sameWriting(a, b) && writesDuration(a) === writesDuration(b);
}

/**
 * `tidy`, ses gestes en étapes. Chaque étape de `tidy` est une image entière
 * de l'expression : elle sert aussi de contexte global.
 */
export function tidyAsSteps(node: MathNode, makeStep: MakeStep): Stage {
	const recorder = new TidyStepRecorder();
	const result = tidy(node, { recorder });
	// Une étape qui ne retire que des parenthèses de groupement ne montre rien à
	// l'élève : `(x+1)/(x−1)` s'affiche déjà `\frac{x+1}{x-1}`
	const steps = recorder
		.getSteps()
		.filter((step) => !sameShown(withoutGrouping(step.before), withoutGrouping(step.after)))
		.map((step) => makeStep(step.rule, step.before, step.after, step.before, step.after));
	// Ranger par degré une somme qui a encore un produit à développer n'a pas de
	// sens (`(x+1)(x−1)+1` devenait `1+(x+1)(x−1)`, « par degré décroissant ») :
	// on garde l'ordre écrit (revue du lot 3)
	const last = steps[steps.length - 1];
	const sorts = last?.rule === 'tidy-sort-terms' || last?.rule === 'tidy-sort-numbers';
	if (sorts && hasSumToDevelop(result)) {
		steps.pop();
		const before = last.globalBefore ?? last.before;
		return steps.length === 0 && sameShown(withoutGrouping(before), withoutGrouping(node))
			? { result: node, steps }
			: { result: before, steps };
	}
	// Rien de visible : l'écriture de l'élève reste la sienne
	if (steps.length === 0 && sameShown(withoutGrouping(result), withoutGrouping(node))) {
		return { result: node, steps };
	}
	return { result, steps };
}

// =============================================================================
// Fonctions — fractions de polynômes (Q4)
// =============================================================================

/** `(x+1)²` → base `x+1`, exposant 2 ; sinon exposant 1. */
function baseAndExponent(node: MathNode): { base: MathNode; exponent: number } {
	const bare = unwrapGrouping(node);
	if (bare.type === 'superscript' && bare.superscript.type === 'number') {
		const exponent = Number(bare.superscript.value);
		if (Number.isInteger(exponent) && exponent >= 1) {
			return { base: unwrapGrouping(bare.base), exponent };
		}
	}
	return { base: bare, exponent: 1 };
}

/** Un polynôme en chacune de ses lettres, et au moins une lettre. */
export function isPolynomial(node: MathNode): boolean {
	const names = [...getVariables(node)];
	return names.length > 0 && names.every((name) => isPolynomialIn(node, name));
}

/**
 * Un produit factorisé, lu facteur par facteur, ou `null` hors du champ.
 * `variable` : la seule lettre de la fraction, `null` s'il y en a plusieurs.
 */
export function readFactoredProduct(
	node: MathNode,
	variable: string | null
): FactoredProduct | null {
	let current = unwrapGrouping(node);
	let negative = false;
	while (current.type === 'opposite') {
		negative = !negative;
		current = unwrapGrouping(current.operand);
	}
	const numbers: MathNode[] = [];
	const factors: Factor[] = [];
	for (const { factor } of flattenProductShallow(current)) {
		if (factor.type === 'number') {
			numbers.push(factor);
			continue;
		}
		const { base, exponent } = baseAndExponent(factor);
		if (variable === null) {
			if (!isPolynomial(base)) return null;
			factors.push({ base, exponent, poly: null });
			continue;
		}
		const written = readWrittenPolynomial(base, variable);
		if (written !== null) {
			factors.push({ base, exponent, poly: written.poly });
			continue;
		}
		// `x − √2` (coefficients irrationnels, § 3.15) : comparé par son écriture
		if (!isPolynomial(base)) return null;
		factors.push({ base, exponent, poly: null });
	}
	return { negative, numbers, factors };
}

/** Deux facteurs égaux : mêmes coefficients, ou même écriture mise au propre. */
export function sameFactor(a: Factor, b: Factor): boolean {
	if (a.poly !== null && b.poly !== null) {
		const [p, q] = [a.poly, b.poly];
		return p.length === q.length && p.every((c, i) => equalRational(c, q[i]));
	}
	return sameWriting(tidy(a.base), tidy(b.base));
}

/** Deux facteurs opposés : `1 − x` et `x − 1` (coefficients opposés). */
function oppositeFactor(a: Factor, b: Factor): boolean {
	if (a.poly === null || b.poly === null) return false;
	const [p, q] = [a.poly, b.poly];
	return p.length === q.length && p.every((c, i) => equalRational(c, negRational(q[i])));
}

/** Points d'essai d'un facteur du premier degré (aucune racine « ronde » ne tombe dessus). */
const PROBES: readonly number[] = [0.37, 1.91, 4.53];

/** Écart relatif toléré entre deux rapports décimaux. */
const RATIO_TOLERANCE = 1e-9;

/** La valeur de `node` pour `letter = at`, en décimal ; `null` si elle n'existe pas. */
function decimalAt(node: MathNode, letter: string, at: number): number | null {
	try {
		const result = evaluate(substitute(node, { [letter]: at }), { mode: 'decimal' });
		return result.status === 'value' && typeof result.value === 'number' && isFinite(result.value)
			? result.value
			: null;
	} catch {
		return null;
	}
}

/**
 * Le nombre c tel que `b = c·a`, deux facteurs du premier degré en une même
 * lettre (`2x − √2 = 2(x − √2/2)`, `√2 − x = −(x − √2)`), écrit exactement ;
 * `null` s'ils ne sont pas proportionnels (§ 3.15, revue : les coefficients
 * irrationnels ne se comparent pas par `poly`).
 */
function proportionalRatio(a: Factor, b: Factor): MathNode | null {
	const letters = new Set([...getVariables(a.base), ...getVariables(b.base)]);
	if (letters.size !== 1 || a.exponent !== 1 || b.exponent !== 1) return null;
	const [letter] = [...letters];
	if (!isPolynomialIn(a.base, letter) || !isPolynomialIn(b.base, letter)) return null;
	const ratios: number[] = [];
	for (const at of PROBES) {
		const top = decimalAt(a.base, letter, at);
		const bottom = decimalAt(b.base, letter, at);
		if (top === null || bottom === null || Math.abs(top) < RATIO_TOLERANCE) return null;
		ratios.push(bottom / top);
	}
	const [first] = ratios;
	if (ratios.some((r) => Math.abs(r - first) > RATIO_TOLERANCE * Math.max(1, Math.abs(first)))) {
		return null;
	}
	// Le rapport exact, en un point où a ne s'annule pas : le premier point d'essai
	// est décimal, on prend un entier
	for (const at of [1, 2, 3]) {
		try {
			const quotient = fractionOf(
				substitute(b.base, { [letter]: at }),
				substitute(a.base, { [letter]: at })
			);
			const result = evaluate(quotient, { mode: 'exact' });
			if (result.status === 'value') return exactValueToShow(result.node, { source: quotient });
		} catch {
			// a s'annule en ce point : le suivant
		}
	}
	return null;
}

/**
 * Le dénominateur dont un facteur est proportionnel à un facteur du
 * numérateur, écrit avec celui du numérateur : `1 − x` → `−(x − 1)` en face
 * de `x − 1`, `2x − √2` → `2(x − √2/2)` en face de `x − √2/2` (chantier
 * fusion-moteurs, § 3.15). `null` s'il n'y en a pas.
 */
function withProportionalFactorsTurned(
	top: FactoredProduct,
	bottom: FactoredProduct
): { bottom: FactoredProduct; turned: readonly { from: MathNode; to: MathNode }[] } | null {
	let negative = bottom.negative;
	const numbers = [...bottom.numbers];
	const turned: { from: MathNode; to: MathNode }[] = [];
	const factors = bottom.factors.map((factor) => {
		if (top.factors.some((f) => sameFactor(f, factor))) return factor;
		const flipped = top.factors.find((f) => oppositeFactor(f, factor));
		if (flipped !== undefined) {
			if (factor.exponent % 2 === 1) negative = !negative;
			const written = { negative: true, numbers: [], factors: [{ ...flipped, exponent: 1 }] };
			turned.push({ from: factor.base, to: writeProduct(written) });
			return { ...factor, base: flipped.base, poly: flipped.poly };
		}
		for (const candidate of top.factors) {
			const ratio = proportionalRatio(candidate, factor);
			if (ratio === null) continue;
			const bare = unwrapGrouping(ratio);
			const minus = bare.type === 'opposite';
			const size = bare.type === 'opposite' ? bare.operand : bare;
			const scale = size.type === 'number' && size.value === '1' ? [] : [size];
			if (minus) negative = !negative;
			numbers.push(...scale);
			turned.push({
				from: factor.base,
				to: writeProduct({ negative: minus, numbers: scale, factors: [candidate] })
			});
			return { ...candidate, exponent: factor.exponent };
		}
		return factor;
	});
	return turned.length === 0 ? null : { bottom: { ...bottom, negative, numbers, factors }, turned };
}

/** Un facteur écrit dans un produit : une somme entre parenthèses, une puissance. */
function writeFactor(base: MathNode, exponent: number): MathNode {
	const isSum = base.type === 'addition' || base.type === 'subtraction';
	const written = isSum ? parentheses(base) : base;
	return exponent === 1 ? written : superscript(written, number(String(exponent)));
}

/** Le produit de ce qui reste, `1` s'il ne reste rien. */
export function writeProduct(product: {
	negative: boolean;
	numbers: readonly MathNode[];
	factors: readonly { base: MathNode; exponent: number }[];
}): MathNode {
	const parts = [
		...product.numbers,
		...product.factors.map(({ base, exponent }) => writeFactor(base, exponent))
	];
	const body =
		parts.length === 0
			? number('1')
			: parts
					.slice(1)
					.reduce<MathNode>((left, right) => multiply(left, right, 'implicit'), parts[0]);
	return product.negative ? opposite(body) : body;
}

/** `−3/2`, `25` : signe moins typographique. */
function rationalText(r: Rational): string {
	const magnitude = `${r.n < 0n ? -r.n : r.n}${r.d === 1n ? '' : `/${r.d}`}`;
	return isNegative(r) ? `−${magnitude}` : magnitude;
}

/** `x-y` → `x − y`, `x^2+1` → `x² + 1` : le facteur écrit dans un titre. */
function plainText(node: MathNode): string {
	return toCustom(node)
		.replace(/\^2/g, '²')
		.replace(/\^3/g, '³')
		.replace(/-/g, ' − ')
		.replace(/\+/g, ' + ')
		.trim();
}

/**
 * « x ≠ −1 » pour un facteur du premier degré en une lettre (`y + 1` d'une
 * fraction en x et y compris), « x − y ≠ 0 » sinon.
 */
function conditionText(factor: Factor): string {
	const written = readWrittenPolynomial(factor.base);
	if (written !== null && written.poly.length === 2) {
		const root = divRational(negRational(written.poly[0]), written.poly[1]);
		return `${written.variable} ≠ ${rationalText(root)}`;
	}
	// Coefficients irrationnels (`x − √2`, § 3.15) : la condition écrite comme
	// celle du bouton, en texte (« x ≠ √2 »)
	if (factor.poly === null) {
		const written = describeConditions([{ expression: factor.base, relation: 'nonzero' }])[0];
		if (written !== undefined) return written.text;
	}
	return `${plainText(factor.base)} ≠ 0`;
}

/**
 * Ce qui reste après la simplification, développé s'il est écrit en facteurs :
 * le résultat de `cleanest` n'est jamais une forme factorisée qu'il a produite
 * (`(x³+6x²+11x+6)/(x+3)` → `(x+1)(x+2)` → `x²+3x+2`). Une fraction : son
 * numérateur et son dénominateur, chacun.
 */
function developRemainder(node: MathNode, develop: (node: MathNode) => MathNode): MathNode {
	const part = (n: MathNode) =>
		hasSumToDevelop(n) ? tidy(orderExpanded(develop(withExplicitMinusOne(unwrapGrouping(n))))) : n;
	if (node.type === 'division') {
		return { ...node, numerator: part(node.numerator), denominator: part(node.denominator) };
	}
	return part(node);
}

/**
 * La première fraction de polynômes qui a un facteur commun, simplifiée en deux
 * étapes : la factorisation, puis la simplification avec la condition. `null`
 * s'il n'y en a pas.
 */
function simplifyOneFraction(
	node: MathNode,
	factorise: (node: MathNode) => MathNode,
	develop: (node: MathNode) => MathNode,
	makeStep: MakeStep
): Stage | null {
	for (const fraction of findNodes(node, (n) => n.type === 'division')) {
		if (fraction.type !== 'division') continue;
		const { numerator: top0, denominator: bottom0 } = fraction;
		if (!isPolynomial(bottom0) || ![...getVariables(top0)].every((v) => isPolynomialIn(top0, v))) {
			continue;
		}
		// Une seule lettre en tout : les facteurs se comparent par leurs coefficients
		const names = new Set([...getVariables(top0), ...getVariables(bottom0)]);
		const variable = names.size === 1 ? [...names][0] : null;

		let numerator: MathNode;
		let denominator: MathNode;
		try {
			numerator = factorise(fraction.numerator);
			denominator = factorise(fraction.denominator);
		} catch {
			continue;
		}
		const top = readFactoredProduct(numerator, variable);
		let bottom = readFactoredProduct(denominator, variable);
		if (top === null || bottom === null) continue;
		// `(x−1)(x+1)/(1−x)` : le dénominateur écrit `−(x−1)`, le facteur commun paraît
		const opposites = withProportionalFactorsTurned(top, bottom);
		if (opposites !== null) {
			bottom = opposites.bottom;
			denominator = writeProduct(bottom);
		}

		// Les facteurs communs, à la plus petite des deux puissances
		const common: { factor: Factor; exponent: number }[] = [];
		const restBottom = bottom.factors.map((f) => ({ ...f }));
		const restTop = top.factors.map((factor) => {
			const match = restBottom.find((f) => f.exponent > 0 && sameFactor(f, factor));
			if (match === undefined) return factor;
			const shared = Math.min(match.exponent, factor.exponent);
			common.push({ factor, exponent: shared });
			match.exponent -= shared;
			return { ...factor, exponent: factor.exponent - shared };
		});
		if (common.length === 0) continue;

		const factored = divide(numerator, denominator, fraction.displayStyle);
		const keep = (f: { exponent: number }) => f.exponent > 0;
		const remainingBottom = { ...bottom, factors: restBottom.filter(keep) };
		const newTop = writeProduct({ ...top, factors: restTop.filter(keep) });
		// Il ne reste au dénominateur que le signe : il passe devant (`−(x + 1)`)
		const onlySign = remainingBottom.factors.length === 0 && remainingBottom.numbers.length === 0;
		const simplified = !onlySign
			? divide(newTop, writeProduct(remainingBottom), fraction.displayStyle)
			: remainingBottom.negative
				? opposite(newTop.type === 'opposite' ? parentheses(newTop) : newTop)
				: newTop;
		const reduced = tidy(simplified);

		// Par le haut : `mapNode` reconstruit les parents avant de les voir, et la
		// fraction ne serait jamais reconnue par son identité
		const withFactored = mapNodeTopDown(node, (n) => (n === fraction ? factored : n));
		const withReduced = mapNodeTopDown(node, (n) => (n === fraction ? reduced : n));
		const steps: PedagogicalSimplifyStep[] = [];
		if (!nodesEqual(unwrapGrouping(factored), unwrapGrouping(fraction))) {
			const factorise = makeStep('fraction-factorise', fraction, factored, node, withFactored);
			// Le facteur opposé se dit : `1 − x = −(x − 1)`
			const written = (opposites?.turned ?? []).map(
				({ from, to }) => `$${toLatex(from)} = ${toLatex(to)}$`
			);
			steps.push(
				written.length === 0
					? factorise
					: {
							...factorise,
							description: `On factorise, et on écrit ${written.join(' et ')}, pour faire apparaître un facteur commun`
						}
			);
		}
		const cancel = makeStep('fraction-cancel', factored, reduced, withFactored, withReduced);
		const conditions = [...new Set(common.map(({ factor }) => conditionText(factor)))];
		steps.push({
			...cancel,
			description: `On simplifie par le facteur commun, pour ${conditions.join(' et ')}`
		});

		let developed: MathNode;
		try {
			developed = developRemainder(reduced, develop);
		} catch {
			developed = reduced;
		}
		if (sameWriting(withoutGrouping(developed), withoutGrouping(reduced))) {
			return { result: withReduced, steps };
		}
		const withDeveloped = mapNodeTopDown(node, (n) => (n === fraction ? developed : n));
		steps.push(makeStep('fraction-develop', reduced, developed, withReduced, withDeveloped));
		return { result: withDeveloped, steps };
	}
	return null;
}

/**
 * Les fractions de polynômes à facteur commun, simplifiées une à une : on
 * factorise le numérateur et le dénominateur, puis on simplifie, en disant
 * pour quelles valeurs (`(x²−1)/(x+1) = (x−1)(x+1)/(x+1) = x−1`, pour
 * `x ≠ −1`). Une fraction sans facteur commun reste telle quelle.
 */
export function simplifyPolynomialFractions(
	node: MathNode,
	factorise: (node: MathNode) => MathNode,
	develop: (node: MathNode) => MathNode,
	makeStep: MakeStep
): Stage {
	let current = node;
	const steps: PedagogicalSimplifyStep[] = [];
	const limit = fractionRewriteLimit(node);
	for (let i = 0; i < limit; i++) {
		const next = simplifyOneFraction(current, factorise, develop, makeStep);
		if (next === null) break;
		steps.push(...next.steps);
		current = next.result;
	}
	return { result: current, steps };
}

// =============================================================================
// Fonctions — développer seulement si c'est plus court
// =============================================================================

/** Une somme entre parenthèses (`(x+1)`), ou nue dans une puissance. */
function isSum(node: MathNode): boolean {
	const bare = unwrapGrouping(node);
	return bare.type === 'addition' || bare.type === 'subtraction';
}

/**
 * Une somme à développer : facteur d'un produit, base d'une puissance entière,
 * ou précédée d'un signe −. Pas sous une fonction ni dans une fraction : la
 * rédaction de `.développer` ne les sait pas.
 */
export function hasSumToDevelop(node: MathNode): boolean {
	return (
		findNodes(node, (n) => {
			if (n.type === 'multiplication') {
				const factors = flattenProductShallow(n);
				return factors.length > 1 && factors.some(({ factor }) => isSum(factor));
			}
			if (n.type === 'superscript') return isSum(n.base) && n.superscript.type === 'number';
			if (n.type === 'opposite') return n.operand.type === 'delimiter' && isSum(n.operand);
			// `x − (x − 1)` : la parenthèse précédée d'un − est le terme de droite
			if (n.type === 'subtraction') return n.right.type === 'delimiter' && isSum(n.right);
			return false;
		}).length > 0
	);
}

/** Nombre de termes de la somme de tête (1 pour tout ce qui n'est pas une somme). */
function termCount(node: MathNode): number {
	return flattenSumShallow(node).length;
}

/** Un développement rédigé : la réponse, ses étapes détaillées et résumées. */
interface Expanded {
	result: MathNode;
	steps: PedagogicalSimplifyStep[];
	summary: PedagogicalSimplifyStep[];
}

/**
 * Une somme dont les termes n'ont pas tous un degré (`−1/(n + 1) + 1/n`,
 * `−3 × 0,8^{n+1} + 3 × 0,8ⁿ`) garde l'ordre du module, qu'aucune règle ne
 * justifie : s'il met un terme négatif en tête, le premier terme positif y
 * passe (`1/n − 1/(n + 1)`, chantier fusion-moteurs). Une somme de monômes
 * garde l'ordre du manuel, signes compris (`−x² + x + 1`).
 */
function positiveFirst(node: MathNode): MathNode {
	const terms = flattenSumShallow(node).map(({ sign, term }) => {
		const magnitude = magnitudeOfNegative(term);
		return magnitude === null
			? { sign, term }
			: { sign: sign === '+' ? ('-' as const) : ('+' as const), term: magnitude };
	});
	// Avec i en facteur, les termes sans i restent devant (`−1 + ieˣ`, D64)
	if (terms.some(({ term }) => hasImaginaryFactor(term))) return node;
	if (terms.length < 2 || terms.every(({ term }) => isMonomial(term))) return node;
	if (terms[0].sign === '+') return node;
	const positive = terms.findIndex(({ sign }) => sign === '+');
	if (positive === -1) return node;
	return sumOf([terms[positive], ...terms.filter((_, index) => index !== positive)]);
}

/**
 * La forme développée, si elle est plus courte, avec les étapes de
 * `.développer` (détaillées et résumées) ; `null` sinon.
 *
 * Plus courte : la règle de `simplify` (tidy-spec §B) — coût strictement
 * inférieur, ou égal sans plus de termes (`2(x+1)` reste : 13 contre 13, mais
 * deux termes). Une forme qu'on ne sait pas rédiger n'est pas retenue : `cleanest`
 * ne montre jamais un résultat tombé du ciel.
 */
function expandWhole(start: MathNode, develop: (node: MathNode) => MathNode): Expanded | null {
	// Rien à développer : le développement par `normalize` ferait passer en
	// silence ses autres réductions (`cos(−x) → cos(x)`) sous « On réduit »
	if (!hasSumToDevelop(start)) return null;
	let developed: MathNode;
	try {
		developed = develop(withExplicitMinusOne(start));
	} catch {
		return null;
	}
	const decimal = hasDecimalLiteral(start);
	const format = (image: MathNode) => (decimal ? mapNode(image, decimalFraction) : image);
	// « Plus court » se décide sur l'ordre du manuel : le terme positif mis en
	// tête ne fait qu'afficher, sans quoi le − de tête perdu ferait retenir un
	// développement plus long (`−2(x + 1) + √x` reste, revue fusion-moteurs)
	const measured = format(orderExpanded(developed));
	if (nodesEqual(measured, start) || hasUnfinishedArithmetic(measured)) return null;
	const answerCost = computeCost(measured);
	const startCost = computeCost(start);
	const shorter =
		answerCost < startCost || (answerCost === startCost && termCount(measured) <= termCount(start));
	if (!shorter) return null;

	const ordered = positiveFirst(orderExpanded(developed));
	const answer = format(ordered);
	if (nodesEqual(answer, start)) return null;

	const raw = writeExpandSteps(start, ordered, { format });
	if (raw === null) return null;
	return { result: answer, steps: [...raw.steps], summary: [...raw.summary] };
}

/**
 * Un quotient : son numérateur, puis son dénominateur, développés chacun s'il
 * est une somme et y gagne, sous la barre qui ne bouge pas — `(3(n + 1) − 5)/(3n − 5)` →
 * `(3n + 3 − 5)/(3n − 5)` → `(3n − 2)/(3n − 5)` (`.simplifier u_{n+1}/u_n`,
 * chantier fusion-moteurs). Le quotient n'est pas touché autrement.
 */
function expandQuotientParts(
	quotient: MathNode & { type: 'division' },
	develop: (node: MathNode) => MathNode
): Expanded | null {
	let numerator = quotient.numerator;
	let denominator = quotient.denominator;
	const whole = (top: MathNode, bottom: MathNode) =>
		divide(top, bottom, quotient.displayStyle, {
			operatorMetadata: quotient.operatorMetadata,
			metadata: quotient.metadata
		});
	const steps: PedagogicalSimplifyStep[] = [];
	const summary: PedagogicalSimplifyStep[] = [];
	for (const part of ['numerator', 'denominator'] as const) {
		const written = unwrapGrouping(quotient[part]);
		// Une somme seulement : un produit (`n(n + 1)`, le même dénominateur) reste écrit
		if (written.type !== 'addition' && written.type !== 'subtraction') continue;
		const expanded = expandWhole(written, develop);
		if (expanded === null) continue;
		// Les images de la partie, posées dans le quotient entier
		const placed = (image: MathNode) =>
			part === 'numerator' ? whole(image, denominator) : whole(numerator, image);
		const lift = (step: PedagogicalSimplifyStep): PedagogicalSimplifyStep => ({
			...step,
			globalBefore: placed(step.globalBefore ?? step.before),
			globalAfter: placed(step.globalAfter ?? step.after)
		});
		steps.push(...expanded.steps.map(lift));
		summary.push(...expanded.summary.map(lift));
		if (part === 'numerator') numerator = expanded.result;
		else denominator = expanded.result;
	}
	if (steps.length === 0) return null;
	return { result: whole(numerator, denominator), steps, summary };
}

/**
 * La forme développée, si elle est plus courte, avec les étapes de
 * `.développer` (`expandWhole`) ; à défaut, pour un quotient, ses deux parties
 * chacune (`expandQuotientParts`) ; `null` sinon.
 */
export function expandIfShorter(
	node: MathNode,
	develop: (node: MathNode) => MathNode
): Expanded | null {
	const start = unwrapGrouping(node);
	const whole = expandWhole(start, develop);
	// `(x + 1)²/2` se développe entier (`½(x + 1)²`) ; sinon chaque partie
	if (whole !== null || start.type !== 'division') return whole;
	return expandQuotientParts(start, develop);
}
