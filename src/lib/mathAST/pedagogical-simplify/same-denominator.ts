/**
 * Pedagogical Simplify — une somme de fractions réduite au même dénominateur
 *
 * Chantier fusion-moteurs (ADR 0007 : « ce qu'on ne sait pas expliquer, on ne
 * le fait pas »). `1/(n+1) − 1/n`, ce que fabrique `.simplifier u_{n+1} − u_n`
 * avec u(n) = 1/n, n'avait aucune étape : le moteur de calcul la réduisait en
 * silence. Ici, comme au tableau :
 *
 * 1. on met les fractions au même dénominateur (le produit des facteurs des
 *    dénominateurs, chacun à sa plus grande puissance) ;
 * 2. on écrit une seule fraction ;
 * 3. on développe et on réduit le numérateur.
 *
 * Le dénominateur reste écrit en produit, `n(n + 1)` : c'est le produit des
 * dénominateurs écrits, pas une factorisation que le moteur aurait produite
 * (ADR 0007 vise celle-là), et son signe se lit (l'étude de u_{n+1} − u_n).
 *
 * Seulement si c'est STRICTEMENT plus court (David, 2026-12-13 : coût strictement
 * inférieur ; plus stricte que la règle de `simplify`, tidy-spec §B, et que celle de
 * `expandIfShorter`) : `x + 1/x` reste. Seulement une somme de tête, dont les
 * termes sont des polynômes ou des quotients de polynômes, et dont un
 * dénominateur au moins a une lettre (`x/2 + x/3` est à `tidy`). Chaque image
 * est vérifiée égale à l'entrée : une étape fausse ne s'affiche jamais.
 *
 * @module mathAST/pedagogical-simplify/same-denominator
 */

import type { MathNode } from '../types';
import { isNumber, isSuperscript } from '../guards';
import { findNodes } from '../transforms';
import { divide, multiply, number, parentheses } from '../factory';
import { flattenSumShallow, type Sign } from '../flatten';
import { domainChange, tidy } from '../tidy';
import { hasDecimalLiteral } from '../tidy/decimal';
import { computeCost } from '../simplify/cost';
import { getVariables } from '../eval/substitute';
import { isPolynomialIn } from '../analysis/expression-classify';
import { areEquivalent } from '../equivalence';
import { nodesEqual as sameWriting } from '../normal/hash';
import { orderExpanded, sumOf } from './expand-order';
import { unwrapGrouping, withExplicitMinusOne } from './expand-format';
import {
	readFactoredProduct,
	sameFactor,
	writeProduct,
	type Factor,
	type MakeStep
} from './reduce-steps';
import type { PedagogicalSimplifyStep } from './types';

// =============================================================================
// Types
// =============================================================================

/** Un terme de la somme lu comme une fraction : signe, numérateur, dénominateur. */
interface FractionTerm {
	readonly sign: Sign;
	readonly numerator: MathNode;
	/** Le contenu numérique du dénominateur (entier positif). */
	readonly content: bigint;
	/** Les facteurs à lettres du dénominateur, `[]` pour un polynôme. */
	readonly factors: readonly Factor[];
}

// =============================================================================
// Constantes
// =============================================================================

/** Au-delà, une puissance d'une somme n'est pas développée ici (V163). */
const MAX_POWER_OF_SUM = 10;

// =============================================================================
// Fonctions — lecture
// =============================================================================

/** Une puissance d'une somme d'exposant au-delà de `MAX_POWER_OF_SUM` (`(n+1)^{100}`). */
function hasLargePowerOfSum(node: MathNode): boolean {
	return (
		findNodes(
			node,
			(n) =>
				isSuperscript(n) &&
				isSum(unwrapGrouping(n.base)) &&
				isNumber(n.superscript) &&
				Number(n.superscript.value) > MAX_POWER_OF_SUM
		).length > 0
	);
}

function isSum(node: MathNode): boolean {
	return node.type === 'addition' || node.type === 'subtraction';
}

/** Un polynôme (ou un nombre), sans quotient par une lettre. */
function isPolynomialTerm(node: MathNode): boolean {
	return [...getVariables(node)].every((name) => isPolynomialIn(node, name));
}

/** `−a`, `−(−a)` : le signe sorti, et ce qui reste. */
function withoutMinus(sign: Sign, node: MathNode): { sign: Sign; node: MathNode } {
	let current = unwrapGrouping(node);
	let negative = sign === '-';
	while (current.type === 'opposite') {
		negative = !negative;
		current = unwrapGrouping(current.operand);
	}
	return { sign: negative ? '-' : '+', node: current };
}

/** Le produit des nombres entiers positifs d'un dénominateur, `null` sinon. */
function integerContent(numbers: readonly MathNode[]): bigint | null {
	let content = 1n;
	for (const n of numbers) {
		if (n.type !== 'number' || !/^\d+$/.test(n.value) || n.value === '0') return null;
		content *= BigInt(n.value);
	}
	return content;
}

/** Un terme de la somme, lu comme une fraction ; `null` hors du champ. */
function readTerm(
	signed: { sign: Sign; term: MathNode },
	variable: string | null
): FractionTerm | null {
	const { sign, node } = withoutMinus(signed.sign, signed.term);
	if (node.type !== 'division') {
		if (!isPolynomialTerm(node)) return null;
		return { sign, numerator: node, content: 1n, factors: [] };
	}
	if (!isPolynomialTerm(node.numerator) || !isPolynomialTerm(node.denominator)) return null;
	const denominator = readFactoredProduct(node.denominator, variable);
	if (denominator === null || denominator.negative) return null;
	const content = integerContent(denominator.numbers);
	if (content === null) return null;
	return {
		sign,
		numerator: unwrapGrouping(node.numerator),
		content,
		factors: denominator.factors
	};
}

// =============================================================================
// Fonctions — le dénominateur commun
// =============================================================================

function gcd(a: bigint, b: bigint): bigint {
	return b === 0n ? a : gcd(b, a % b);
}

/** Les facteurs du dénominateur commun : chacun à sa plus grande puissance, dans l'ordre lu. */
function commonFactors(terms: readonly FractionTerm[]): Factor[] {
	const common: Factor[] = [];
	for (const term of terms) {
		for (const factor of term.factors) {
			const index = common.findIndex((f) => sameFactor(f, factor));
			if (index === -1) common.push(factor);
			else if (common[index].exponent < factor.exponent) {
				common[index] = { ...common[index], exponent: factor.exponent };
			}
		}
	}
	return common;
}

/** Ce qui manque au dénominateur d'un terme pour être le dénominateur commun. */
function missingFactors(term: FractionTerm, common: readonly Factor[]): Factor[] {
	return common.flatMap((factor) => {
		const own = term.factors.find((f) => sameFactor(f, factor));
		const exponent = factor.exponent - (own?.exponent ?? 0);
		return exponent > 0 ? [{ ...factor, exponent }] : [];
	});
}

/** Un nombre entier écrit ; rien pour 1. */
function writtenNumber(value: bigint): MathNode[] {
	return value === 1n ? [] : [number(value.toString())];
}

/**
 * Le numérateur multiplié par ce qui manque : `n + 1`, `2(x + 1)`,
 * `3 × 2`. Le nombre devant, une somme entre parenthèses.
 */
function scaledNumerator(
	numerator: MathNode,
	factor: bigint,
	missing: readonly Factor[]
): MathNode {
	if (missing.length === 0 && factor === 1n) return numerator;
	const multiplier = writeProduct({
		negative: false,
		numbers: writtenNumber(factor),
		factors: missing
	});
	if (numerator.type === 'number' && numerator.value === '1') return unwrapGrouping(multiplier);
	// Deux nombres côte à côte : un ×, jamais `3 2`
	const style = factor === 1n ? 'implicit' : 'cross';
	if (numerator.type === 'number') return multiply(numerator, multiplier, style);
	const written = isSum(numerator) ? parentheses(numerator) : numerator;
	// Un nombre seul devant : `2(x + 1)`, `2x`
	if (missing.length === 0) return multiply(multiplier, written, 'implicit');
	// Juxtaposés seulement contre une parenthèse (`x(x + 2)`) ; sinon un × :
	// `x^2 \times x`, jamais `x^2 x` (revue Opus)
	const beside = written.type === 'delimiter' || multiplier.type === 'delimiter';
	return multiply(written, multiplier, beside ? 'implicit' : 'cross');
}

// =============================================================================
// Fonction publique
// =============================================================================

/**
 * La somme de tête réduite au même dénominateur, en trois étapes au plus ;
 * `null` si elle n'est pas dans le champ, n'y gagne rien ou ne se rédige pas.
 *
 * @param node - L'expression, après les autres réductions de `cleanest`
 * @param develop - Le développement (`expanded`), pour le numérateur
 */
export function reduceToSameDenominator(
	node: MathNode,
	develop: (node: MathNode) => MathNode,
	makeStep: MakeStep
): { result: MathNode; steps: PedagogicalSimplifyStep[] } | null {
	const start = unwrapGrouping(node);
	if (!isSum(start) || hasDecimalLiteral(start)) return null;
	const names = getVariables(start);
	const variable = names.size === 1 ? [...names][0] : null;
	const signed = flattenSumShallow(start);
	const terms: FractionTerm[] = [];
	for (const term of signed) {
		const read = readTerm(term, variable);
		if (read === null) return null;
		terms.push(read);
	}
	// Au moins une fraction à lettre au dénominateur
	if (!terms.some((term) => term.factors.length > 0)) return null;

	const common = commonFactors(terms);
	const content = terms.reduce((lcm, term) => (lcm / gcd(lcm, term.content)) * term.content, 1n);
	// Rangé comme la réponse l'écrira (`n(n + 1)`, pas `(n + 1)n`) : le même à chaque ligne
	const denominator = tidy(
		writeProduct({ negative: false, numbers: writtenNumber(content), factors: common })
	);
	const numerators = terms.map((term) =>
		scaledNumerator(term.numerator, content / term.content, missingFactors(term, common))
	);

	// 1. Chaque fraction sur le dénominateur commun
	const sameDenominator = sumOf(
		terms.map((term, index) => ({
			sign: term.sign,
			term: divide(numerators[index], denominator, 'fraction')
		}))
	);
	// 2. Une seule fraction : un numérateur somme entre parenthèses, sauf en tête
	const merged = divide(
		sumOf(
			terms.map((term, index) => {
				const written = unwrapGrouping(numerators[index]);
				const grouped = isSum(written) && (index > 0 || term.sign === '-');
				return { sign: term.sign, term: grouped ? parentheses(written) : written };
			})
		),
		denominator,
		'fraction'
	);
	// Une grande puissance d'une somme ne se développe pas : plus de
	// MAX_POWER_OF_SUM + 1 termes, jamais plus court, et `(n+1)^{100}` coûtait
	// 0,4 s à chaque `.variations` d'une suite comme 2ⁿ/n¹⁰⁰ (V163)
	if (hasLargePowerOfSum(merged.numerator)) return null;
	// 3. Le numérateur développé et réduit ; `tidy` sort le signe (`−1/…` → `−\frac{1}{…}`)
	let reducedNumerator: MathNode;
	try {
		reducedNumerator = tidy(
			orderExpanded(develop(withExplicitMinusOne(unwrapGrouping(merged.numerator))))
		);
	} catch {
		return null;
	}
	const answer = tidy(divide(reducedNumerator, denominator, 'fraction'));

	// Strictement plus court seulement (David, 2026-12-13) : à coût égal, rien ;
	// `x + 1/x`, `1 + 1/x`, `x² + 1/x` restent
	if (computeCost(answer) >= computeCost(start)) return null;
	// Le domaine ne change pas : `1/x − 1/x` vaut 0 pour x ≠ 0 seulement, c'est
	// l'affaire de la condition (`under-condition.ts`), pas d'une ligne d'ici
	const lost = domainChange(start, answer);
	if (lost === null || lost.length > 0) return null;

	const images: { rule: string; image: MathNode }[] = [];
	const alreadySame = terms.every(
		(term) => term.content === content && missingFactors(term, common).length === 0
	);
	if (!alreadySame) images.push({ rule: 'same-denominator', image: sameDenominator });
	images.push({ rule: 'same-denominator-merge', image: merged });
	images.push({ rule: 'same-denominator-numerator', image: answer });
	// Jamais une étape fausse : chaque image est l'entrée, autrement écrite
	if (!images.every(({ image }) => areEquivalent(image, start))) return null;

	const steps: PedagogicalSimplifyStep[] = [];
	let previous = start;
	for (const { rule, image } of images) {
		if (sameWriting(unwrapGrouping(image), unwrapGrouping(previous))) continue;
		steps.push(makeStep(rule, previous, image, previous, image));
		previous = image;
	}
	return steps.length === 0 ? null : { result: answer, steps };
}
