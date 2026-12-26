/**
 * Réécrire un calcul sans ouvrir un logarithme au prix du domaine (V399).
 *
 * `ln(x²) = 2 ln(x)` n'est vrai que pour x > 0 : la dérivée de `(x²)ˣ`, définie
 * pour x < 0, s'écrivait `2(x²)ˣ(ln(x) + 1)`. Quand la réécriture perd ainsi des
 * points, elle est refaite en tenant ces logarithmes fermés : `ln(x²)` reste.
 * `ln(x³) = 3 ln(x)`, de même domaine, reste permis.
 *
 * @module mathAST/pedagogical-simplify/within-domain
 */

import type { MathNode } from '../types';
import { substitute } from '../eval/substitute';
import { add, parentheses, variable } from '../factory';
import { isFunction } from '../guards';
import { hashMathNode } from '../normal/hash';
import { domainChanges } from '../tidy';
import { findNodes, mapNode } from '../transforms';
import { rewrite } from './pipeline';
import type { PedagogicalSimplifyOptions, PedagogicalSimplifyResult } from './types';

const LOGARITHMS: ReadonlySet<string> = new Set(['ln', 'log', 'log2', 'log10']);

/**
 * `rewrite`, refait quand il rétrécit le domaine en ouvrant un logarithme : ceux qui
 * ne s'ouvrent pas sans perte (`ln(x²)`) sont tenus fermés, les autres (`ln(e^{2x})`)
 * se simplifient toujours.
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
	if (result.aborted === true || !narrows(node, result.result, domain)) return result;
	const { closed, names } = withLogarithmsClosed(node, options, domain);
	const kept = rewrite(closed, options);
	const reopened = { ...kept, result: substitute(kept.result, Object.fromEntries(names)) };
	return kept.aborted === true || !narrows(node, reopened.result, domain)
		? reopened
		: rewrite(node, { ...options, enableLogExp: false });
}

/** `after`, qui ouvre un logarithme de `before`, a-t-il un domaine plus petit ? Illisible : oui. */
function narrows(before: MathNode, after: MathNode, domain: readonly MathNode[]): boolean {
	const written = new Set(logarithms(before).map(hashMathNode));
	if (logarithms(after).every((logarithm) => written.has(hashMathNode(logarithm)))) return false;
	const onDomain = (expression: MathNode) =>
		domain.reduce<MathNode>((sum, f) => add(sum, parentheses(f)), expression);
	return domainChanges(onDomain(before), onDomain(after))?.narrows ?? true;
}

/** `node`, une lettre à la place de chaque logarithme dont la réécriture perd des points. */
function withLogarithmsClosed(
	node: MathNode,
	options: PedagogicalSimplifyOptions,
	domain: readonly MathNode[]
): { readonly closed: MathNode; readonly names: ReadonlyMap<string, MathNode> } {
	const names = new Map<string, MathNode>();
	const nameByHash = new Map<string, string | null>();
	const closed = mapNode(node, (n) => {
		if (!isLogarithm(n)) return n;
		const hash = hashMathNode(n);
		let name = nameByHash.get(hash);
		if (name === undefined) {
			name = narrows(n, rewrite(n, options).result, domain) ? `ln_ferme_${names.size}` : null;
			nameByHash.set(hash, name);
			if (name !== null) names.set(name, n);
		}
		return name === null ? n : variable(name);
	});
	return { closed, names };
}

function logarithms(node: MathNode): MathNode[] {
	return findNodes(node, isLogarithm);
}

function isLogarithm(node: MathNode): boolean {
	return isFunction(node) && LOGARITHMS.has(node.name);
}
