/**
 * Une valeur montrée par un calcul interne, réduite (ADR 0032, but « montrer ») :
 * la valeur d'une lettre dans un refus, un appel `f(a)` remplacé, un exposant à
 * paramètre, un coefficient de Taylor. Le moteur pédagogique en `réduire`
 * (ADR 0007), sans ses étapes : `2(x + 3)` reste, `a − 1 + 1` → `a`.
 *
 * Remplace les appels internes de `simplify()` qui montrent une valeur
 * (chantier fusion-moteurs, § 3.10).
 *
 * @module mathAST/pedagogical-simplify/reduced
 */

import type { MathNode } from '../types';
import { generatePedagogicalSimplifySteps } from './pipeline';
import { tidiedWithConditions } from './finish';
import { keepingDomain, writtenKeepingDomain } from './keep-domain';
import { evaluate } from '../eval/evaluate';
import { exactValueToShow } from '../eval/exact-value';
import { nodesEqual } from '../normal/hash';
import { getVariables } from '../eval/substitute';
import { findNodes, mapNode } from '../transforms';
import { isNumber } from '../guards';
import { isTooLongToCompute } from '../cli/exact-size';

/**
 * Passes au plus : le moteur, puis les constantes calculées, puis le moteur sur
 * ce qu'elles ont libéré (`exp(0)·a·x` → `1·a·x` → `ax`).
 */
const MAX_PASSES = 4;

/**
 * `node` réduit par le moteur pédagogique, coupé avant la première étape qui
 * change le domaine (comme `.simplifier`) : `ln(−2a)` ne devient pas
 * `ln a + ln(−2)`. Les morceaux sans lettre sont calculés quand c'est plus
 * court (`exp(0)` → `1`, `ln(1)` → `0`, `a^{2+1}` → `a³`), puis le moteur
 * repasse, jusqu'à ce que plus rien ne bouge. Ce que le moteur ne sait pas lire
 * (matrice, inéquation) est seulement mis au propre.
 */
export function reduced(node: MathNode): MathNode {
	let current = node;
	for (let pass = 0; pass < MAX_PASSES; pass++) {
		const next = withConstantsComputed(reducedOnce(current));
		if (nodesEqual(next, current)) return next;
		current = next;
	}
	return current;
}

/**
 * `node` réduit, puis simplifié même là où cela change le domaine (`a/a` → `1`,
 * `a²/(2a²)` → `1/2`). Pour le coefficient de Taylor, comme le faisait
 * `simplify()` : la dérivée est définie au centre pour une valeur d'essai du
 * paramètre, et le coefficient est revérifié en chiffres à cette valeur. Ce
 * n'est pas une garantie pour toutes les valeurs (`ax/a` → `1`, même pour a = 0).
 */
export function reducedUnderCondition(node: MathNode): MathNode {
	// `tan(a·0)` → `tan(0)` → `0` : réduire, simplifier sous condition, recalculer
	let current = reduced(node);
	for (let pass = 0; pass < MAX_PASSES; pass++) {
		const next = reduced(tidiedWithConditions(current).result);
		if (nodesEqual(next, current)) return next;
		current = next;
	}
	return current;
}

/** Une passe du moteur pédagogique en `réduire`, domaine gardé, puis mise au propre. */
function reducedOnce(node: MathNode): MathNode {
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
 * Chaque morceau sans lettre remplacé par sa valeur exacte à afficher
 * (`evaluate` exact puis `exactValueToShow`, l'écriture commune des valeurs
 * calculées) quand elle est plus courte : `cos(0)` → `1`. Un décimal ou un
 * pourcentage tapé reste écrit (il deviendrait une fraction).
 */
function withConstantsComputed(node: MathNode): MathNode {
	return mapNode(node, (part) => {
		if (isNumber(part) || !isComputableConstant(part)) return part;
		const value = exactValue(part);
		return value !== null && nodeCount(value) < nodeCount(part) ? value : part;
	});
}

/** La valeur exacte à afficher de `node`, `null` si le calcul exact échoue. */
function exactValue(node: MathNode): MathNode | null {
	try {
		const result = evaluate(node, { mode: 'exact' });
		return result.status === 'value' ? exactValueToShow(result.node, { source: node }) : null;
	} catch {
		return null;
	}
}

function isComputableConstant(node: MathNode): boolean {
	if (getVariables(node).size > 0) return false;
	if (isTooLongToCompute(node)) return false;
	return (
		findNodes(
			node,
			(part) => part.type === 'percentage' || (isNumber(part) && part.value.includes('.'))
		).length === 0
	);
}

function nodeCount(node: MathNode): number {
	return findNodes(node, () => true).length;
}
