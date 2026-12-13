/**
 * Une valeur montrée par un calcul interne, réduite (ADR 0032, but « montrer ») :
 * la valeur d'une lettre dans un refus, un appel `f(a)` remplacé, un exposant à
 * paramètre, un coefficient de Taylor. Le moteur pédagogique en `réduire`
 * (ADR 0007), sans ses étapes : `2(x + 3)` reste, `a − 1 + 1` → `a`.
 *
 * Remplace les appels internes de `simplify()` qui montrent une valeur
 * (chantier fusion-moteurs, § 3.4).
 *
 * @module mathAST/pedagogical-simplify/reduced
 */

import type { MathNode } from '../types';
import { generatePedagogicalSimplifySteps } from './pipeline';
import { tidiedWithConditions } from './finish';
import { keepingDomain, writtenKeepingDomain } from './keep-domain';

/**
 * `node` réduit par le moteur pédagogique, coupé avant la première étape qui
 * change le domaine (comme `.simplifier`) : `ln(−2a)` ne devient pas
 * `ln a + ln(−2)`. `node` lui-même s'il n'a rien à réduire ou ne sait pas le
 * lire (matrice, inéquation).
 */
export function reduced(node: MathNode): MathNode {
	try {
		const full = generatePedagogicalSimplifySteps(node, {
			intent: 'reduire',
			schoolLevel: 'lycee'
		});
		// Mis au propre ensuite, domaine gardé : `ln(a·(−1))` → `ln(−a)`
		return writtenKeepingDomain(keepingDomain(node, full).kept.result);
	} catch {
		return writtenKeepingDomain(node);
	}
}

/**
 * `node` réduit, puis simplifié même là où cela change le domaine (`a/a` → `1`,
 * `a²/(2a²)` → `1/2`). Pour un appelant qui sait la condition remplie : le
 * coefficient de Taylor, dont la dérivée est définie au point (un facteur
 * simplifié venait de son dénominateur) et revérifié en chiffres.
 */
export function reducedUnderCondition(node: MathNode): MathNode {
	return tidiedWithConditions(reduced(node)).result;
}
