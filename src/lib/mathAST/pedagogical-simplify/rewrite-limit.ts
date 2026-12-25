/**
 * La limite d'une simplification fraction par fraction.
 *
 * @module mathAST/pedagogical-simplify/rewrite-limit
 */

import type { MathNode } from '../types';
import { findNodes } from '../transforms';

/** Tours permis même à une expression de peu de fractions. */
const MIN_REWRITES = 8;

/**
 * Au-delà, l'Atelier se figerait : il vérifie le domaine à chaque étape (20 fractions du
 * second degré : environ 6 s, plus au troisième degré, mesuré le 2026-12-25). Les
 * suivantes restent telles quelles ; aucun exercice n'en écrit autant.
 */
const MAX_REWRITES = 20;

/**
 * Autant de tours qu'il y a de fractions (20 au plus) : chaque tour en simplifie une. Un
 * plafond fixe de 8 laissait la 9ᵉ telle quelle (L72).
 */
export function fractionRewriteLimit(node: MathNode): number {
	const fractions = findNodes(node, (n) => n.type === 'division').length;
	return Math.min(MAX_REWRITES, Math.max(MIN_REWRITES, fractions));
}
