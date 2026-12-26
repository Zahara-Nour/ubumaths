/**
 * Réécrire un calcul sans ouvrir un logarithme au prix du domaine (V399).
 *
 * `ln(x²) = 2 ln(x)` n'est vrai que pour x > 0 : la dérivée de `(x²)ˣ`, définie
 * pour x < 0, s'écrivait `2(x²)ˣ(ln(x) + 1)`. Quand la réécriture perd ainsi des
 * points, elle est refaite sans les propriétés du logarithme : `ln(x²)` reste.
 * `ln(x³) = 3 ln(x)`, de même domaine, reste permis.
 *
 * @module mathAST/pedagogical-simplify/within-domain
 */

import type { MathNode } from '../types';
import { add, parentheses } from '../factory';
import { isFunction } from '../guards';
import { hashMathNode } from '../normal/hash';
import { domainChanges } from '../tidy';
import { findNodes } from '../transforms';
import { rewrite } from './pipeline';
import type { PedagogicalSimplifyOptions, PedagogicalSimplifyResult } from './types';

const LOGARITHMS: ReadonlySet<string> = new Set(['ln', 'log', 'log2', 'log10']);

/**
 * `rewrite`, refait sans les propriétés du logarithme quand elles rétrécissent
 * le domaine.
 *
 * @param domain - Des expressions dont le domaine est déjà acquis (la fonction
 * dérivée) : `ln(x²)` → `2 ln(x)` reste permis si l'une contient `ln(x)`
 */
export function rewriteWithinDomain(
	node: MathNode,
	options: PedagogicalSimplifyOptions,
	domain: readonly MathNode[] = []
): PedagogicalSimplifyResult {
	const result = rewrite(node, options);
	if (result.aborted === true || !opensLogarithm(node, result.result)) return result;
	const onDomain = (expression: MathNode) =>
		domain.reduce<MathNode>((sum, f) => add(sum, parentheses(f)), expression);
	// Domaine illisible (`null`) : tenu pour rétréci
	const narrows = domainChanges(onDomain(node), onDomain(result.result))?.narrows ?? true;
	return narrows ? rewrite(node, { ...options, enableLogExp: false }) : result;
}

/** `after` porte-t-il un logarithme que `before` n'écrivait pas ? */
function opensLogarithm(before: MathNode, after: MathNode): boolean {
	const written = new Set(logarithms(before));
	return logarithms(after).some((logarithm) => !written.has(logarithm));
}

function logarithms(node: MathNode): string[] {
	return findNodes(node, (n) => isFunction(n) && LOGARITHMS.has(n.name)).map((n) =>
		hashMathNode(n)
	);
}
