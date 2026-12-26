/**
 * La simplification SOUS CONDITION : ce qu'une expression deviendrait si l'on
 * acceptait de changer son domaine, et à quelle condition (chantier
 * tidy-conditions, David 2026-10-26 ; descendue de l'Atelier le 2026-11-29,
 * chantier `registre-reference`, étape H).
 *
 * La réponse brute garde le domaine (`x/x` reste écrit, ADR 0032 S3) ; à côté,
 * `1` pour x ≠ 0. Le registre s'en sert pour lire `avec` / `dans`
 * (`mathAST/hypotheses`) et dire qu'on peut simplifier davantage ; l'Atelier en
 * fait son bouton « Simplifier pour x ≠ 0 » (`atelier/domain-guard.ts`).
 *
 * @module pedagogical-simplify/under-condition
 */

import type { MathNode } from '../types';
import type { PedagogicalSimplifyResult } from './types';
import {
	describeConditions,
	domainChange,
	domainChanges,
	plainConditions,
	tidyWithConditions,
	type DomainChangeDetail,
	type TidyCondition,
	type TidyOptions
} from '../tidy';
import { add } from '../factory';
import { finishedUnderCondition, tidiedWithConditions } from './finish';
import { toLatex } from '../latex-generator';
import { computeCost } from '../common/cost';
import { reducedUnderCondition } from './reduced';
import { stripUnnecessaryBrackets } from '../transforms';
import { withValueInRegister } from '../integration/coefficient-register';
import { simplifiedKeepingDomain, writtenKeepingDomain } from './keep-domain';
import { shownWithoutSteps } from './without-steps';

// =============================================================================
// Types
// =============================================================================

/** La simplification qui change le domaine : sa réponse seule et ses conditions. */
export interface UnderCondition {
	readonly conditions: readonly TidyCondition[];
	/** La réponse en LaTeX, sans « pour … » */
	readonly answer: string;
	readonly ast: MathNode;
	/** Le domaine rétrécit (`ln(x²) → 2 ln x`, § 4.2) : la note dit l'écriture qu'on aurait. */
	readonly narrows: boolean;
}

/** Une écriture qui garde le domaine, et la simplification qui le changerait. */
export interface KeptWithCondition {
	readonly shown: MathNode;
	readonly under?: UnderCondition;
}

// =============================================================================
// Fonctions
// =============================================================================

/** La réponse sous condition, mise au propre, et ses conditions dites simplement. */
export function underCondition(
	answer: MathNode,
	conditions: readonly TidyCondition[],
	narrows = false
): UnderCondition {
	// La réponse du moteur pédagogique garde ses parenthèses de travail
	// (`ln((x+1))`, `1/((x−1))`), qu'un bouton du § 4.2 montrait
	const cleaned = stripUnnecessaryBrackets(answer);
	// `ln(x) ≠ 0` se dit `x ≠ 1` quand la réponse garantit x > 0 (revue du § 4.2)
	const plain = plainConditions(conditions, cleaned);
	return { conditions: plain, answer: toLatex(cleaned), ast: cleaned, narrows };
}

/** Les conditions écrites et reliées par « et » : `x ≠ 0 et y ≠ 0`. */
export function conditionsWritten(conditions: readonly TidyCondition[]): {
	readonly text: string;
	readonly latex: string;
} {
	const written = describeConditions(conditions);
	return {
		text: written.map((c) => c.text).join(' et '),
		latex: written.map((c) => c.latex).join('\\text{ et }')
	};
}

/**
 * Une réponse qui dit sa condition : `1\text{,}\quad\text{pour } x \neq 0`
 * (le bouton de l'Atelier, la dérivée du registre) ; sans condition, la
 * réponse seule.
 */
export function answerForConditions(answer: string, conditions: readonly TidyCondition[]): string {
	if (conditions.length === 0) return answer;
	// La virgule en texte : la virgule décimale lirait `0,5,` comme une liste (`0,5 ;`)
	return `${answer}\\text{,}\\quad\\text{pour }${conditionsWritten(conditions).latex}`;
}

/** `, pour x ≠ 0` : la même mention dans une sortie texte ; rien sans condition. */
export function restrictionSuffix(conditions: readonly TidyCondition[]): string {
	return conditions.length === 0 ? '' : `, pour ${conditionsWritten(conditions).text}`;
}

/**
 * La restriction de f que l'écriture de f′ a EFFACÉE (`x/x` → `0` : x ≠ 0 ;
 * `ln(x)` → `1/x` : x > 0), à dire avec la dérivée (choix A, David,
 * 2026-11-29). `undefined` : rien de perdu, ou f′ la montre encore
 * (`√x` → `1/(2√x)`, le domaine rétrécit), ou elle ne s'écrit pas (`sec`).
 */
export function erasedRestriction(f: MathNode, derivative: MathNode): UnderCondition | undefined {
	const change = domainChanges(f, derivative);
	if (change === null || change.conditions.length === 0 || change.narrows) return undefined;
	// L'écriture de f′ est celle de la commande : seules les conditions sont mises au propre
	return {
		conditions: plainConditions(change.conditions, derivative),
		answer: toLatex(derivative),
		ast: derivative,
		narrows: false
	};
}

/**
 * Une ligne déjà écrite sans perte de domaine (`x/x`, `−x + x/x`) : la
 * simplification que `tidy` a refusée, s'il y en a une.
 */
export function tidyUnderCondition(
	shown: MathNode,
	options?: TidyOptions
): UnderCondition | undefined {
	const { result, conditions } = tidyWithConditions(shown, options);
	// Un décimal tapé reste décimal (revue : `0,5x/x` donnait `1/2`)
	return conditions.length === 0
		? undefined
		: underCondition(withValueInRegister(result, shown), conditions);
}

/**
 * Une expression tapée, déjà écrite sans perte de domaine : ce que `tidy` a
 * refusé par prudence et qui garde pourtant le domaine passe sur la ligne
 * (`x/x + ln(x)` → `ln(x) + 1`, ln dit déjà x > 0) ; ce qui le change reste
 * sous condition.
 */
export function tidyFurtherKeepingDomain(
	shown: MathNode,
	options?: TidyOptions
): KeptWithCondition {
	const { result: tidied, conditions } = tidyWithConditions(shown, options);
	// Un décimal tapé reste décimal (revue : `0,5x/x` donnait `1/2`)
	const result = withValueInRegister(tidied, shown);
	if (conditions.length > 0) return { shown, under: underCondition(result, conditions) };
	const change = domainChange(shown, result);
	return { shown: change !== null && change.length === 0 ? result : shown };
}

/**
 * Une réponse venue d'ailleurs que le moteur pédagogique (repli du moteur de
 * calcul, `tidy` d'une expression tapée) : gardée si le domaine ne change pas ;
 * sinon l'expression d'origine, et la réponse sous sa condition.
 */
export function guardedKeepingDomain(input: MathNode, answer: MathNode): KeptWithCondition {
	const change = domainChanges(input, answer);
	if (change === null) return { shown: input };
	if (change.conditions.length === 0) return { shown: answer };
	return { shown: input, under: underCondition(answer, change.conditions, change.narrows) };
}

/**
 * Une expression littérale tapée (`x/x`, `1/(1/x)`) : son écriture qui garde
 * le domaine, et la simplification qui le change. `written` : la ligne lue ;
 * `shown` : la forme rangée que l'outil afficherait.
 */
export function literalKeepingDomain(written: MathNode, shown: MathNode): KeptWithCondition {
	const guarded = guardedKeepingDomain(writtenKeepingDomain(written, { order: 'kept' }), shown);
	if (guarded.under !== undefined) return guarded;
	return tidyFurtherKeepingDomain(guarded.shown, { order: 'kept' });
}

/** Un calcul qui change le domaine : sa fin, et ce qu'il fait du domaine de l'entrée. */
interface Candidate {
	readonly calc: PedagogicalSimplifyResult;
	readonly change: DomainChangeDetail;
}

/**
 * Les étapes du calcul mènent à sa fin et valent chacune là où la condition
 * le dit : `ln(x²) → 2 ln x` ne vaut que pour x > 0, pas pour x ≠ 0. Le
 * sous-arbre aussi : deux règles d'une même passe partagent leur instantané
 * global (`e^(ln(x²)) → e^(2ln(x)) → x²`) ; une réécriture qui rétrécit le
 * domaine du sous-arbre vaut quand l'entrée le dit déjà (`ln(xy) → ln x + ln y`
 * dans `ln x + ln y − ln(xy)`, défini pour x > 0 et y > 0, V81).
 */
function stepsHold(input: MathNode, { calc, change }: Candidate): boolean {
	// Le domaine annoncé quand il rétrécit : celui de l'entrée et de la réponse ensemble
	const announced = add(input, calc.result);
	return calc.steps.every((step) => {
		const at = domainChanges(input, step.globalAfter ?? step.after);
		const local = domainChanges(step.before, step.after);
		if (at === null || local === null) return false;
		// L66 : aucune étape ne demande plus que la condition annoncée
		if (change.narrows) return saidBy(announced, step.globalAfter ?? step.after);
		return !at.narrows && (!local.narrows || saidBy(input, step.after));
	});
}

/** Le domaine de `input` dit déjà celui de `node` : `input + node` a le même. */
function saidBy(input: MathNode, node: MathNode): boolean {
	const change = domainChanges(input, add(input, node));
	return change !== null && change.conditions.length === 0;
}

/** Le calcul comme candidat : `undefined` s'il ne change pas le domaine, ou ne sait pas le dire. */
function candidate(input: MathNode, calc: PedagogicalSimplifyResult): Candidate | undefined {
	const change = domainChanges(input, calc.result);
	if (change === null || change.conditions.length === 0) return undefined;
	return { calc, change };
}

/**
 * L'expression tapée simplifiée d'un seul geste par `tidy`, qui dit sa
 * condition (`ln(xy) − ln(xy) → 0`, pour xy > 0) ; `undefined` sans condition.
 */
function tidiedUnderCondition(input: MathNode): PedagogicalSimplifyResult | undefined {
	const direct = tidiedWithConditions(input);
	return direct.changesDomain ? { result: direct.result, steps: direct.steps } : undefined;
}

/**
 * Le calcul entier du moteur pédagogique, sous sa condition (revue du § 4.2).
 * Le moteur s'arrête parfois avant la fin (`ln(x²) − ln(x²)` → `2ln(x) −
 * 2ln(x)`, `ln(6x) − ln(2x)` → `ln 6 + ln x − (ln x + ln 2)`, que `tidy`
 * garde) : `finishedUnderCondition` finit, en étapes. `calc` : le calcul
 * montré ; `stepsValid` : ses étapes mènent à la réponse et valent chacune là
 * où la condition le dit (`stepsHold`).
 */
export function engineUnderCondition(
	input: MathNode,
	full: PedagogicalSimplifyResult
):
	| {
			readonly under: UnderCondition;
			readonly stepsValid: boolean;
			readonly calc: PedagogicalSimplifyResult;
	  }
	| undefined {
	if (full.steps.length === 0) return undefined;
	const finished = finishedUnderCondition(full);
	const engine = candidate(input, finished);
	// Le moteur peut finir plus long que `tidy` seul : `ln(xy) − ln(xy)` devient
	// `ln x + ln y − (ln x + ln y)` ; `tidy` y lit `0`, pour xy > 0 (tidy-conditions,
	// PR D), d'un seul geste. Le plus court l'emporte ; à égalité, celui dont les
	// étapes valent sous la condition (V80 : `ln(xy) = ln x + ln y` ne vaut pas
	// pour x < 0 et y < 0)
	const tidied = tidiedUnderCondition(input);
	const direct = tidied === undefined ? undefined : candidate(input, tidied);
	const directCost = direct === undefined ? Infinity : computeCost(direct.calc.result);
	const engineCost = computeCost(finished.result);
	const engineHolds = engine !== undefined && stepsHold(input, engine);
	const chosen =
		direct !== undefined &&
		(directCost < engineCost ||
			(engine !== undefined &&
				!engineHolds &&
				directCost === engineCost &&
				stepsHold(input, direct)))
			? direct
			: engine;
	if (chosen === undefined) return undefined;
	const stepsValid = chosen === engine ? engineHolds : stepsHold(input, chosen);
	return {
		under: underCondition(chosen.calc.result, chosen.change.conditions, chosen.change.narrows),
		stepsValid,
		calc: chosen.calc
	};
}

/**
 * Sans étape du moteur pédagogique : `as-typed` (`.simplifier`, ADR 0007)
 * garde l'expression écrite, sauf un calcul de nombres (`without-steps.ts`) ;
 * `computed` montre l'expression réduite (`reducedUnderCondition`, un calcul
 * interne : la différence u(n+1) − u(n) dont on étudie le signe).
 */
export interface SimplifyWithConditionOptions {
	readonly withoutSteps?: 'as-typed' | 'computed';
}

/**
 * `.simplifier` : la réponse brute, qui garde le domaine, et à côté la
 * simplification sous condition — le calcul entier du moteur pédagogique ;
 * à défaut, l'expression réduite puis simplifiée sous condition
 * (`reducedUnderCondition`, `x/x` → `1`), qui ne fait que le bouton (sauf
 * `withoutSteps: 'computed'`). Le moteur de calcul (`simplify`) n'y sert plus
 * (chantier fusion-moteurs, § 3.15). Un seul calcul du moteur pour les deux.
 */
export function simplifyWithCondition(
	node: MathNode,
	options: SimplifyWithConditionOptions = {}
): KeptWithCondition {
	const simplified = simplifiedKeepingDomain(node);
	if (simplified !== null) {
		const under = engineUnderCondition(node, simplified.full)?.under;
		return { shown: simplified.answer, ...(under !== undefined && { under }) };
	}
	const written = writtenKeepingDomain(node);
	const guarded = guardedKeepingDomain(written, reducedUnderCondition(node));
	if (options.withoutSteps === 'computed' || guarded.under !== undefined) return guarded;
	return { shown: shownWithoutSteps(node, written) };
}
