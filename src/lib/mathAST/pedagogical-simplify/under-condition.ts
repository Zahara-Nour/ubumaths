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
	type TidyCondition,
	type TidyOptions
} from '../tidy';
import { toLatex } from '../latex-generator';
import { computeCost } from '../simplify/cost';
import { simplify } from '../simplify/simplify';
import { stripUnnecessaryBrackets } from '../transforms';
import { withValueInRegister } from '../integration/coefficient-register';
import { simplifiedKeepingDomain, writtenKeepingDomain } from './keep-domain';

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
 * (`√x` → `1/(2√x)`, le domaine rétrécit), ou elle ne s'écrit pas (`tan`).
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

/**
 * Le calcul entier du moteur pédagogique, sous sa condition (revue du § 4.2).
 * Le moteur s'arrête parfois avant la fin (`ln(x²) − ln(x²)` → `2ln(x) −
 * 2ln(x)`, que `tidy` garde) : `tidy` finit (`0`, pour x ≠ 0). `stepsValid` :
 * les étapes du moteur mènent à cette réponse et valent chacune là où la
 * condition le dit — `ln(x²) → 2 ln x` ne vaut que pour x > 0, pas pour x ≠ 0.
 */
export function engineUnderCondition(
	input: MathNode,
	full: PedagogicalSimplifyResult
): { readonly under: UnderCondition; readonly stepsValid: boolean } | undefined {
	if (full.steps.length === 0) return undefined;
	const finished = tidyWithConditions(full.result);
	const engineEnd =
		finished.conditions.length > 0
			? withValueInRegister(finished.result, full.result)
			: full.result;
	// Le moteur pédagogique peut finir plus long que `tidy` seul : `ln(xy) −
	// ln(xy)` devient `ln x + ln y − (ln x + ln y)`, où plus rien ne s'annule
	// sans changer le domaine ; `tidy` y lit `0`, pour xy > 0 (tidy-conditions,
	// PR D). La réponse la plus courte l'emporte, sans étapes.
	const direct = tidyWithConditions(input);
	const end =
		direct.conditions.length > 0 && computeCost(direct.result) < computeCost(engineEnd)
			? direct.result
			: engineEnd;
	const change = domainChanges(input, end);
	if (change === null || change.conditions.length === 0) return undefined;
	const stepsValid =
		end === full.result &&
		full.steps.every((step) => {
			// Le sous-arbre aussi : deux règles d'une même passe partagent leur
			// instantané global (`e^(ln(x²)) → e^(2ln(x)) → x²`)
			const at = domainChanges(input, step.globalAfter ?? step.after);
			const local = domainChanges(step.before, step.after);
			return at !== null && local !== null && (change.narrows || (!at.narrows && !local.narrows));
		});
	return { under: underCondition(end, change.conditions, change.narrows), stepsValid };
}

/**
 * `.simplifier` : la réponse brute, qui garde le domaine (celle de
 * `simplifyKeepingDomain`), et à côté la simplification sous condition — le
 * calcul entier du moteur pédagogique ; à défaut, celui du moteur de calcul.
 * Un seul calcul du moteur pour les deux.
 */
export function simplifyWithCondition(node: MathNode): KeptWithCondition {
	const simplified = simplifiedKeepingDomain(node);
	if (simplified !== null) {
		const under = engineUnderCondition(node, simplified.full)?.under;
		return { shown: simplified.answer, ...(under !== undefined && { under }) };
	}
	return guardedKeepingDomain(writtenKeepingDomain(node), simplify(node).result);
}
