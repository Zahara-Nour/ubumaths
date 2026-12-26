/**
 * Finir sous condition le calcul du moteur pédagogique (écarts V80, V81, V82,
 * V84, L65 ; David, 2026-11-29).
 *
 * Le moteur développe `ln(ab)` en `ln a + ln b`, puis met au propre avec
 * `tidy`, qui garde le domaine : `ln x − ln x` reste écrit. Le calcul s'arrêtait
 * donc à mi-chemin (`ln(6x) − ln(2x)` → `ln 6 + ln x − (ln x + ln 2)`). Ici, il
 * va jusqu'au bout en étapes : les parenthèses que le développement a laissées
 * derrière un signe moins, puis les termes qui s'annulent (ce qui change le
 * domaine), puis `ln 6 − ln 2 = ln(6/2)`. Le domaine est ensuite gardé par
 * l'appelant : la ligne s'arrête avant (`keep-domain.ts`), le bouton montre
 * tout (`under-condition.ts`).
 *
 * @module pedagogical-simplify/finish
 */

import type { MathNode } from '../types';
import type { PedagogicalSimplifyResult, PedagogicalSimplifyStep } from './types';
import type { MatchBindings } from '../pattern/types';
import { isMathNodeBinding } from '../pattern/types';
import { P } from '../pattern/builder';
import { applyRulesDeepOnceTracked, createRule } from '../pattern/rule';
import { nodesEqual } from '../pattern/match';
import { TidyStepRecorder, tidy, tidyWithConditions } from '../tidy';
import { add, divide, func, subtract } from '../factory';
import { extractRational } from '../common/numeric';
import { mapNode } from '../transforms';
import { withValueInRegister } from '../integration/coefficient-register';
import { evenPowerOfSqrt, powerRules } from '../pattern/rule-sets/powers';
import { createStepFactory, rewrite } from './pipeline';

// =============================================================================
// Constantes
// =============================================================================

/**
 * `ln a − ln b = ln(a/b)`, a et b entiers, b divise a (V84 : `ln 6 − ln 2 =
 * ln(6/2)`) : le quotient se calcule ensuite, `ln 3`. Une fraction qui reste
 * (`ln 2 − ln 3`) n'est pas plus simple : la règle ne s'applique pas.
 */
const lnNumbersQuotient = createRule(
	P.sub(P.func('ln', [P._('a')]), P.func('ln', [P._('b')])),
	(bindings) =>
		func('ln', [divide(bindings.get('a') as MathNode, bindings.get('b') as MathNode, 'fraction')]),
	{
		name: 'ln-quotient-combine',
		condition: (bindings) => {
			const a = positiveInteger(bindings, 'a');
			const b = positiveInteger(bindings, 'b');
			return a !== null && b !== null && b !== 1n && a % b === 0n;
		}
	}
);

/** `(√a)² = a`, `(√a)⁴ = a²` : `√x³·√x` → `(√x)⁴` → `x²` (V79). */
const SQRT_POWER_RULES = [
	...powerRules.filter((rule) => rule.name === 'square-sqrt'),
	evenPowerOfSqrt
];

// =============================================================================
// Fonctions
// =============================================================================

/** Un nombre entier strictement positif lié à `name`. */
function positiveInteger(bindings: MatchBindings, name: string): bigint | null {
	const bound = bindings.get(name);
	if (bound === undefined || !isMathNodeBinding(bound) || bound.type !== 'number') return null;
	const value = extractRational(bound);
	return value !== null && value.d === 1n && value.n > 0n ? value.n : null;
}

/** Une somme, parenthèses de groupement traversées. */
function sumOf(node: MathNode): MathNode | null {
	const inner =
		node.type === 'delimiter' && (node.semantic === undefined || node.semantic === 'grouping')
			? node.content
			: node;
	return inner.type === 'addition' || inner.type === 'subtraction' ? inner : null;
}

/** `a − (l + r)` = `a − l − r` ; `a − (l − r)` = `a − l + r`. */
function minusSum(left: MathNode, right: MathNode): MathNode {
	const sum = sumOf(right);
	if (sum === null) return subtract(left, right);
	if (sum.type === 'addition') return minusSum(minusSum(left, sum.left), sum.right);
	if (sum.type === 'subtraction') return add(minusSum(left, sum.left), sum.right);
	return subtract(left, right);
}

/** Les parenthèses d'une somme derrière un signe moins, retirées. */
function withoutParenthesesAfterMinus(node: MathNode): MathNode {
	return mapNode(node, (n) =>
		n.type === 'subtraction' && sumOf(n.right) !== null ? minusSum(n.left, n.right) : n
	);
}

/**
 * `tidy` qui simplifie aussi ce qui change le domaine (`tidyWithConditions`),
 * ses gestes en étapes ; `changesDomain` : il a posé une condition. Lu aussi
 * par `under-condition.ts` sur l'expression tapée.
 */
export function tidiedWithConditions(
	node: MathNode,
	makeStep: ReturnType<typeof createStepFactory> = createStepFactory()
): { result: MathNode; steps: PedagogicalSimplifyStep[]; changesDomain: boolean } {
	const recorder = new TidyStepRecorder();
	const { result, conditions } = tidyWithConditions(node, { recorder });
	const steps = recorder
		.getSteps()
		.map((step) => makeStep(step.rule, step.before, step.after, step.before, step.after));
	return { result, steps, changesDomain: conditions.length > 0 };
}

/**
 * V79 — les puissances paires de racines, réduites après tout le reste : la ligne
 * de `.simplifier`, coupée là où le domaine change, garde le calcul d'avant
 * (`(√x)⁴ + 2(x + 1) − 2x` → `(√x)⁴ + 2`). Ce qu'elles laissent (`x³/x²`) est
 * simplifié à son tour. Aucune puissance de racine : le calcul tel quel.
 */
function withSqrtPowersReduced(full: PedagogicalSimplifyResult): PedagogicalSimplifyResult {
	const start = full.result;
	const reduced = applyRulesDeepOnceTracked(SQRT_POWER_RULES, start);
	if (full.aborted === true || reduced.steps.length === 0) return full;

	const makeStep = createStepFactory();
	const rest = rewrite(reduced.result, {
		toward: 'cleanest',
		schoolLevel: 'lycee',
		verbosity: 'detailed',
		sameDenominator: true
	});
	const powers = reduced.steps.map((step) =>
		makeStep(step.ruleName, step.before, step.after, start, reduced.result)
	);
	const renumber = (list: readonly PedagogicalSimplifyStep[]) =>
		list.map((step, index) => ({ ...step, id: index + 1 }));
	return {
		...rest,
		steps: renumber([...full.steps, ...powers, ...rest.steps]),
		...((full.summary !== undefined || rest.summary !== undefined) && {
			summary: renumber([
				...(full.summary ?? full.steps),
				...powers,
				...(rest.summary ?? rest.steps)
			])
		})
	};
}

/**
 * Le calcul du moteur, fini sous condition : ses étapes, puis celles qui
 * annulent ce que `tidy` a gardé pour ne pas changer le domaine. Rien à
 * annuler : le calcul tel quel (même référence).
 */
export function finishedUnderCondition(calc: PedagogicalSimplifyResult): PedagogicalSimplifyResult {
	const full = withSqrtPowersReduced(calc);
	if (full.steps.length === 0) return full;
	const makeStep = createStepFactory();
	const start = full.result;
	let finishing: PedagogicalSimplifyStep[] = [];
	let end = start;

	const direct = tidiedWithConditions(start, makeStep);
	if (direct.changesDomain) {
		finishing = direct.steps;
		end = withValueInRegister(direct.result, start);
	} else {
		// `ln 6 + ln x − (ln x + ln 2)` : les parenthèses que `ln-product` a laissées
		const opened = withoutParenthesesAfterMinus(start);
		if (nodesEqual(opened, start)) return full;
		const tidied = tidiedWithConditions(opened, makeStep);
		if (!tidied.changesDomain) return full;
		// Le titre de `.développer` pour le même geste (`expand-steps.ts`)
		const opening = {
			...makeStep('expand-remove-parentheses', start, opened, start, opened),
			description: 'On enlève les parenthèses précédées d’un −'
		};
		finishing = [opening, ...tidied.steps];
		end = withValueInRegister(tidied.result, start);
	}

	// `ln 6 − ln 2 = ln(6/2)`, puis le quotient calculé
	const combined = applyRulesDeepOnceTracked([lnNumbersQuotient], end);
	if (combined.steps.length > 0) {
		for (const step of combined.steps) {
			finishing.push(makeStep(step.ruleName, step.before, step.after, end, combined.result));
		}
		const recorder = new TidyStepRecorder();
		const folded = tidy(combined.result, { recorder });
		for (const step of recorder.getSteps()) {
			finishing.push(makeStep(step.rule, step.before, step.after, step.before, step.after));
		}
		end = folded;
	}

	// Ids renumérotés : les étapes du moteur ont leur propre compteur
	const renumber = (list: readonly PedagogicalSimplifyStep[]) =>
		list.map((step, index) => ({ ...step, id: index + 1 }));
	return {
		...full,
		result: end,
		steps: renumber([...full.steps, ...finishing]),
		...(full.summary !== undefined && { summary: renumber([...full.summary, ...finishing]) })
	};
}
