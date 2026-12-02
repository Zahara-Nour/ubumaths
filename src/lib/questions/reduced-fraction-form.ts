/**
 * Forme exigée « fraction irréductible » (outils-manquants n° 113).
 *
 * Un nombre écrit en fraction irréductible d'entiers, signe devant la barre (−12/5),
 * ou un entier seul (2). Le décimal de même valeur
 * (−2,4) est refusé : c'est ce que « exactReduced » laissait passer et que « fraction » ne savait
 * pas faire avec un signe devant. La valeur est jugée ailleurs.
 *
 * Décisions de David, phase 0 du 2026-12-02 (journal `outil-fraction-signe`) : signe devant
 * la barre seulement, au numérateur ou au dénominateur ½ point ; `÷` et `:` refusés ; entier seul juste, n/1 refusé ; parenthèses
 * inutiles ½ point (remarque cosmétique de la case, pas ce module).
 */

import type { MathNode } from '#lib/mathAST/index.ts';
import { isNumber } from '#lib/mathAST/index.ts';
import { exactRational } from '#lib/mathAST/normal/canonical-form.ts';
import {
	analyzeExactReduced,
	EXACT_REDUCED_FEEDBACK,
	gcd,
	isPowerOfTen,
	isScientificNotation,
	positiveInteger,
	signedIntegerMagnitude,
	unwrap
} from './exact-reduced-form';

// =============================================================================
// TYPES
// =============================================================================

/** Ce qui manque à l'écriture (`ok` : rien) */
export type ReducedFractionAnalysis =
	| { kind: 'ok' }
	| { kind: 'misplacedSign' }
	| { kind: 'decimal' }
	| { kind: 'fraction' }
	| { kind: 'calculation' };

type Fault = Exclude<ReducedFractionAnalysis['kind'], 'ok'>;

// =============================================================================
// CONSTANTES
// =============================================================================

/** Message lu par l'élève, selon ce qui manque */
export const REDUCED_FRACTION_FEEDBACK = {
	misplacedSign: 'Écris le signe moins devant la fraction.',
	decimal: 'Écris le résultat sous forme de fraction.',
	fraction: EXACT_REDUCED_FEEDBACK.fraction,
	calculation: EXACT_REDUCED_FEEDBACK.calculation
} as const satisfies Record<Fault, string>;

// =============================================================================
// FONCTIONS
// =============================================================================

/** Écriture décimale : `2,4`, `0,25`, `10^{-1}`, `3 × 10^{-1}` (signe déjà retiré) */
function isDecimalWriting(node: MathNode): boolean {
	if (isNumber(node)) return !/^\d+$/.test(node.value);
	return isPowerOfTen(node) || isScientificNotation(node);
}

/** Puissance de 10 ou notation scientifique de valeur entière (`10^3`, `1,2 × 10^3`) */
function isIntegerPowerWriting(node: MathNode): boolean {
	if (!isPowerOfTen(node) && !isScientificNotation(node)) return false;
	const value = exactRational(node);
	return value !== null && value.d === 1n;
}

/** Écriture qui commence par un signe moins (`−12`) */
function isNegative(node: MathNode): boolean {
	return unwrap(node).type === 'opposite';
}

/** Une fraction d'entiers : réduite, signe au bon endroit, dénominateur autre que 1 */
function analyzeFraction(
	division: Extract<MathNode, { type: 'division' }>,
	signedOutside: boolean
): ReducedFractionAnalysis {
	const numerator = signedIntegerMagnitude(division.numerator);
	const denominator = signedIntegerMagnitude(division.denominator);
	if (numerator === null || denominator === null) return { kind: 'calculation' };
	// `12 ÷ 5`, `12 : 5` : une division à faire, pas une fraction (David, 2026-12-02)
	if (division.displayStyle === 'ratio') return { kind: 'calculation' };
	const signs =
		Number(signedOutside) +
		Number(isNegative(division.numerator)) +
		Number(isNegative(division.denominator));
	if (signs > 1) return { kind: 'calculation' };
	if (denominator === 1n) return { kind: 'calculation' };
	if (gcd(numerator, denominator) !== 1n) return { kind: 'fraction' };
	// Signe devant la barre seulement (David, 2026-12-02) : au numérateur ou au dénominateur,
	// ½ point. `-12/5` écrit en ligne a son signe devant toute l'écriture : juste
	if (isNegative(division.denominator)) return { kind: 'misplacedSign' };
	if (isNegative(division.numerator) && division.displayStyle !== 'inline') {
		return { kind: 'misplacedSign' };
	}
	return { kind: 'ok' };
}

/**
 * Lit une réponse déjà analysée (parenthèses inutiles retirées) et dit ce qui lui manque pour
 * être une fraction irréductible (ou un entier). La valeur n'est pas jugée ici.
 */
export function analyzeReducedFraction(node: MathNode): ReducedFractionAnalysis {
	let n = unwrap(node);
	let signedOutside = false;
	if (n.type === 'opposite') {
		n = unwrap(n.operand);
		if (n.type === 'opposite') return { kind: 'calculation' };
		signedOutside = true;
	}
	if (isNumber(n) && positiveInteger(n) !== null) return { kind: 'ok' };
	// 0 juste, −0 : un signe à retirer
	if (isNumber(n) && n.value === '0') return { kind: signedOutside ? 'calculation' : 'ok' };
	// 10^3 vaut un entier : à calculer, pas à écrire en fraction
	if (isIntegerPowerWriting(n)) return { kind: 'calculation' };
	if (isDecimalWriting(n)) return { kind: 'decimal' };
	if (n.type === 'division') return analyzeFraction(n, signedOutside);
	// Autre écriture : ce qu'en dit la forme exacte réduite (fraction à réduire), sinon un calcul
	return analyzeExactReduced(node).kind === 'fraction'
		? { kind: 'fraction' }
		: { kind: 'calculation' };
}
