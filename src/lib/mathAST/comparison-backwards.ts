/**
 * Une comparaison lue de droite à gauche : `3 ⩾ x > −2` dit la même chose que
 * `−2 < x ⩽ 3` (outils-manquants n° 81, décision de David du 2026-12-01).
 */

import type { MathNode, RelationNode, RelationType } from './types';
import { flattenRelationChain, unflattenRelationChain } from './flatten';

/** Le signe qui dit la même chose quand on lit la comparaison de droite à gauche */
const MIRRORED_COMPARISON: Partial<Record<RelationType, RelationType>> = {
	'<': '>',
	'>': '<',
	'<=': '>=',
	'>=': '<='
};

/**
 * La comparaison (simple ou en chaîne) écrite de droite à gauche : membres dans
 * l'ordre inverse, chaque signe retourné (`3 ⩾ x > −2` → `−2 < x ⩽ 3`).
 * `null` pour ce qui n'est pas une comparaison : une égalité, une chaîne qui
 * mêle `=` et `<`, une expression sans relation.
 */
export function comparisonReadBackwards(node: MathNode): RelationNode | null {
	if (node.type !== 'relation') return null;
	const { operands, relations } = flattenRelationChain(node);
	const mirrored: RelationType[] = [];
	for (const relation of relations) {
		const mirror = MIRRORED_COMPARISON[relation];
		if (mirror === undefined) return null;
		mirrored.push(mirror);
	}
	return unflattenRelationChain([...operands].reverse(), mirrored.reverse());
}
