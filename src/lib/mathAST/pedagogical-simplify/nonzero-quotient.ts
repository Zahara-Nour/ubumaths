/**
 * Pedagogical Simplify — un quotient A/A dont A ne s'annule jamais vaut 1
 *
 * Décision L3 de David (2026-10-26, `atelier/__tests__/domaine-reglage.test.ts`) :
 * `(arctan(x) − 2)/(arctan(x) − 2)` vaut 1 sans changer le domaine, arctan est
 * à valeurs dans ]−π/2 ; π/2[ et 2 > π/2. Le moteur de calcul le savait, le
 * moteur pédagogique n'avait rien à en dire (chantier fusion-moteurs, ADR 0007 :
 * « ce qu'on ne sait pas expliquer, on ne le fait pas »).
 *
 * Le critère est celui du domaine (`domainChange`) : le quotient seul a le
 * domaine de 1. `x/x` et `(arctan(x) − 1)/(arctan(x) − 1)` restent : leur
 * simplification change le domaine, elle passe par la condition (« Simplifier
 * pour … », `under-condition.ts`). `(x² + 1)/(x² + 1)`, `eˣ/eˣ` : `tidy` ou les
 * règles de puissances les simplifient déjà, ils n'arrivent pas jusqu'ici.
 *
 * @module mathAST/pedagogical-simplify/nonzero-quotient
 */

import type { MathNode } from '../types';
import { number, opposite } from '../factory';
import { nodesEqual } from '../pattern/match';
import { findNodes, mapNodeTopDown } from '../transforms';
import { domainChange } from '../tidy';
import { toLatex } from '../latex-generator';
import { evaluate } from '../eval/evaluate';
import { getVariables } from '../eval/substitute';
import { unwrapGrouping } from './expand-format';
import { magnitudeOfNegative } from './expand-order';
import type { MakeStep } from './reduce-steps';
import type { PedagogicalSimplifyStep } from './types';

// =============================================================================
// Types
// =============================================================================

/** Une réciproque circulaire : son ensemble de valeurs, écrit et en décimal. */
interface InverseRange {
	readonly low: number;
	readonly high: number;
	readonly lowLatex: string;
	readonly highLatex: string;
}

// =============================================================================
// Constantes
// =============================================================================

/** Au plus autant de quotients simplifiés dans une même expression. */
const MAX_QUOTIENTS = 8;

/** Les valeurs des réciproques circulaires (bornes comprises ou non, peu importe ici). */
const INVERSE_RANGES: Readonly<Record<string, InverseRange>> = {
	arctan: {
		low: -Math.PI / 2,
		high: Math.PI / 2,
		lowLatex: '-\\frac{\\pi}{2}',
		highLatex: '\\frac{\\pi}{2}'
	},
	arcsin: {
		low: -Math.PI / 2,
		high: Math.PI / 2,
		lowLatex: '-\\frac{\\pi}{2}',
		highLatex: '\\frac{\\pi}{2}'
	},
	arccos: { low: 0, high: Math.PI, lowLatex: '0', highLatex: '\\pi' }
};

// =============================================================================
// Fonctions
// =============================================================================

/** La valeur décimale d'un nombre sans lettre (π compris), ou `null`. */
function decimalValue(node: MathNode): number | null {
	if (getVariables(node).size > 0) return null;
	try {
		const result = evaluate(node, { mode: 'decimal' });
		return result.status === 'value' && typeof result.value === 'number' && isFinite(result.value)
			? result.value
			: null;
	} catch {
		return null;
	}
}

/**
 * Pourquoi `f(u) − c` ne s'annule jamais, f réciproque circulaire et c hors de
 * ses valeurs : « $\arctan(x)$ est toujours entre $-\frac{\pi}{2}$ et
 * $\frac{\pi}{2}$, et $2 > \frac{\pi}{2}$ ». `null` pour une autre forme.
 */
function inverseRangeReason(denominator: MathNode): string | null {
	const node = unwrapGrouping(denominator);
	if (node.type !== 'subtraction' && node.type !== 'addition') return null;
	const call = node.left;
	if (call.type !== 'function' || call.args.length !== 1) return null;
	const range = INVERSE_RANGES[call.name];
	if (range === undefined) return null;
	const shift = decimalValue(node.right);
	if (shift === null) return null;
	// f(u) − c = 0 ⇔ f(u) = c ; f(u) + c = 0 ⇔ f(u) = −c
	const target = node.type === 'subtraction' ? shift : -shift;
	// La valeur c écrite par un nœud, jamais par concaténation : `+ (−2)` donne 2, pas `--2`
	const shifted = unwrapGrouping(node.right);
	const targetLatex = toLatex(
		node.type === 'subtraction' ? shifted : (magnitudeOfNegative(shifted) ?? opposite(shifted))
	);
	const values = `$${toLatex(call)}$ est toujours entre $${range.lowLatex}$ et $${range.highLatex}$`;
	if (target > range.high) return `${values}, et $${targetLatex} > ${range.highLatex}$`;
	if (target < range.low) return `${values}, et $${targetLatex} < ${range.lowLatex}$`;
	return null;
}

/** Le titre de l'étape : ce qu'on simplifie, et pourquoi on le peut. */
function cancelTitle(denominator: MathNode): string {
	const written = `$${toLatex(unwrapGrouping(denominator))}$`;
	const reason = inverseRangeReason(denominator);
	return reason === null
		? `On simplifie par ${written}, qui ne s'annule jamais : le quotient vaut 1`
		: `On simplifie par ${written}, qui ne s'annule jamais (${reason}) : le quotient vaut 1`;
}

/**
 * Les quotients A/A dont le dénominateur ne s'annule jamais, remplacés par 1,
 * une étape chacun. Le quotient est jugé SEUL : il est défini partout où 1
 * l'est, donc A ne s'annule jamais (revue Opus : dans `x/x + 1/x`, le 1/x
 * d'à côté garde le domaine entier, mais x s'annule).
 */
export function cancelNonVanishingQuotients(
	node: MathNode,
	makeStep: MakeStep
): { result: MathNode; steps: PedagogicalSimplifyStep[] } {
	let current = node;
	const steps: PedagogicalSimplifyStep[] = [];
	for (let i = 0; i < MAX_QUOTIENTS; i++) {
		const quotient = findNodes(
			current,
			(n) =>
				n.type === 'division' &&
				nodesEqual(unwrapGrouping(n.numerator), unwrapGrouping(n.denominator)) &&
				getVariables(n.denominator).size > 0 &&
				definedEverywhere(n)
		)[0];
		if (quotient === undefined || quotient.type !== 'division') break;
		const one = number('1');
		// Par le haut : le quotient est reconnu par son identité
		const replaced = mapNodeTopDown(current, (n) => (n === quotient ? one : n));
		const step = makeStep('quotient-nonzero-self', quotient, one, current, replaced);
		steps.push({ ...step, description: cancelTitle(quotient.denominator) });
		current = replaced;
	}
	return { result: current, steps };
}

/** Le quotient seul a le domaine de 1 : son dénominateur ne s'annule jamais. */
function definedEverywhere(quotient: MathNode): boolean {
	const lost = domainChange(quotient, number('1'));
	return lost !== null && lost.length === 0;
}
