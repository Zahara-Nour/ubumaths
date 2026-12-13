/**
 * Pedagogical Simplify — une racine au dénominateur qui se simplifie : `x/√x`
 *
 * Chantier fusion-moteurs, § 3.15 (famille 3) : seul le moteur de calcul
 * simplifiait `x/√x` en `√x` et `x²/√x` en `x√x`, sans étape, pour le bouton
 * « Simplifier pour x > 0 ». Le moteur pédagogique le raconte : on écrit
 * x = (√x)², ce qui vaut là où √x existe, puis on simplifie par √x, ce qui ne
 * vaut que là où √x ne s'annule pas (x > 0). La seconde étape change le
 * domaine : `.simplifier` la montre derrière son bouton, la ligne garde
 * l'écriture tapée (`keep-domain.ts`).
 *
 * `√x/x` et `(x − 1)/(√x − 1)` restent : le dénominateur n'est pas une racine
 * dont le numérateur a le carré en facteur.
 *
 * @module mathAST/pedagogical-simplify/sqrt-denominator
 */

import type { MathNode } from '../types';
import { func, multiply, number, superscript } from '../factory';
import { flattenProductShallow } from '../flatten';
import { nodesEqual } from '../normal/hash';
import { findNodes, mapNodeTopDown } from '../transforms';
import { toLatex } from '../latex-generator';
import { getVariables } from '../eval/substitute';
import { tidy } from '../tidy';
import { unwrapGrouping } from './expand-format';
import type { MakeStep } from './reduce-steps';
import type { PedagogicalSimplifyStep } from './types';

// =============================================================================
// Types
// =============================================================================

/** Une fraction N/√u dont N a le facteur u^k : le facteur, u et k. */
interface SquareFactor {
	readonly fraction: Extract<MathNode, { type: 'division' }>;
	readonly factor: MathNode;
	readonly radicand: MathNode;
	readonly exponent: number;
}

// =============================================================================
// Constantes
// =============================================================================

/** Au plus autant de fractions simplifiées dans une même expression. */
const MAX_FRACTIONS = 8;

// =============================================================================
// Fonctions
// =============================================================================

/** `√u` (racine carrée, un argument) : u ; `null` sinon. */
function squareRootRadicand(node: MathNode): MathNode | null {
	const bare = unwrapGrouping(node);
	if (bare.type !== 'function' || bare.name !== 'sqrt' || bare.base !== undefined) return null;
	if (bare.args.length !== 1 || bare.power !== undefined) return null;
	return getVariables(bare.args[0]).size > 0 ? unwrapGrouping(bare.args[0]) : null;
}

/** L'exposant k ≥ 1 du facteur `u` ou `u^k` de `factor`, `null` s'il n'est pas une puissance de u. */
function exponentOf(factor: MathNode, radicand: MathNode): number | null {
	const bare = unwrapGrouping(factor);
	if (nodesEqual(bare, radicand)) return 1;
	if (bare.type !== 'superscript' || bare.superscript.type !== 'number') return null;
	const k = Number(bare.superscript.value);
	if (!Number.isInteger(k) || k < 2) return null;
	return nodesEqual(unwrapGrouping(bare.base), radicand) ? k : null;
}

/** La première fraction N/√u dont le numérateur a un facteur u^k, k ≥ 1. */
function findSquareFactor(node: MathNode): SquareFactor | null {
	for (const fraction of findNodes(node, (n) => n.type === 'division')) {
		if (fraction.type !== 'division') continue;
		const radicand = squareRootRadicand(fraction.denominator);
		if (radicand === null) continue;
		for (const { factor } of flattenProductShallow(unwrapGrouping(fraction.numerator))) {
			const exponent = exponentOf(factor, radicand);
			if (exponent !== null) return { fraction, factor, radicand, exponent };
		}
	}
	return null;
}

/** `u^k` écrit, `u` pour k = 1. */
function power(radicand: MathNode, exponent: number): MathNode {
	return exponent === 1 ? radicand : superscript(radicand, number(String(exponent)));
}

/**
 * Les fractions N/√u dont le numérateur a un facteur u^k, simplifiées en deux
 * étapes : u = (√u)², puis la simplification par √u, pour u > 0
 * (`x/√x` → `√x`, `x²/√x` → `x√x`).
 */
export function cancelSquareRootDenominators(
	node: MathNode,
	makeStep: MakeStep
): { result: MathNode; steps: PedagogicalSimplifyStep[] } {
	let current = node;
	const steps: PedagogicalSimplifyStep[] = [];
	for (let i = 0; i < MAX_FRACTIONS; i++) {
		const found = findSquareFactor(current);
		if (found === null) break;
		const { fraction, factor, radicand, exponent } = found;
		const root = func('sqrt', [radicand]);
		const rest = exponent - 1;
		const squared = superscript(root, number('2'));
		const written = rest === 0 ? squared : multiply(power(radicand, rest), squared, 'implicit');
		const left = rest === 0 ? root : multiply(power(radicand, rest), root, 'implicit');

		// Par le haut : les nœuds sont reconnus par leur identité
		const asSquare = { ...fraction, numerator: replaced(fraction.numerator, factor, written) };
		const withSquare = mapNodeTopDown(current, (n) => (n === fraction ? asSquare : n));
		const cancelled = tidy(replaced(unwrapGrouping(fraction.numerator), factor, left));
		const withCancelled = mapNodeTopDown(current, (n) => (n === fraction ? cancelled : n));

		const radicandLatex = toLatex(radicand);
		steps.push({
			...makeStep('sqrt-write-as-square', fraction, asSquare, current, withSquare),
			description: `On écrit $${radicandLatex} = \\left( ${toLatex(root)} \\right)^2$`
		});
		steps.push({
			...makeStep('sqrt-cancel', asSquare, cancelled, withSquare, withCancelled),
			description: `On simplifie par $${toLatex(root)}$, pour $${radicandLatex} > 0$`
		});
		current = withCancelled;
	}
	return { result: current, steps };
}

/** `node` où le nœud `target` (par son identité) devient `by`. */
function replaced(node: MathNode, target: MathNode, by: MathNode): MathNode {
	return node === target ? by : mapNodeTopDown(node, (n) => (n === target ? by : n));
}
