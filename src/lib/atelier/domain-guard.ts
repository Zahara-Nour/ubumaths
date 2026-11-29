/**
 * Atelier — garder le domaine (chantier tidy-conditions, David 2026-10-26)
 *
 * Toutes les lignes se comportent comme une expression tapée et `.développer` :
 * une simplification n'a lieu que si le domaine ne change pas. Mesuré avant :
 * `.simplifier x/x` → `1`, `.simplifier (x²−1)/(x+1)` → `x − 1`,
 * `.simplifier ln(x) − ln(x)` → `0`, sans condition sur la ligne.
 *
 * Celle qui change le domaine passe par le bouton de la ligne : « Simplifier
 * pour x ≠ 0 » montre le résultat avec sa condition, et ses étapes. Une
 * condition qu'on ne sait pas écrire (`tan`) : ni simplification, ni bouton.
 *
 * Le CALCUL de la simplification sous condition vit dans le moteur
 * (`pedagogical-simplify/under-condition.ts`, chantier `registre-reference`,
 * étape H) : le registre y lit la même réponse. Ici, seulement le bouton.
 *
 * @module atelier/domain-guard
 */

import type { MathNode } from '#lib/mathAST/types.ts';
import type { RenderedStep } from '#lib/mathAST/common/step-renderer-base.ts';
import type { PedagogicalSimplifyResult } from '#lib/mathAST/pedagogical-simplify/types.ts';
import {
	describeConditions,
	type TidyCondition,
	type TidyOptions
} from '#lib/mathAST/tidy/index.ts';
import {
	engineUnderCondition,
	guardedKeepingDomain,
	literalKeepingDomain,
	tidyFurtherKeepingDomain,
	tidyUnderCondition,
	underCondition,
	type KeptWithCondition,
	type UnderCondition
} from '#lib/mathAST/pedagogical-simplify/under-condition.ts';

// =============================================================================
// Types
// =============================================================================

/** L'autre écriture d'une ligne, montrée par son bouton (`Alternative` de `calcul.ts`). */
export interface DomainAlternative {
	/** « Simplifier pour x ≠ 0 » */
	readonly label: string;
	/** Ce que dit le bouton basculé */
	readonly back: string;
	/** `1\text{,}\quad\text{pour } x \neq 0` */
	readonly latex: string;
	readonly steps?: readonly RenderedStep[];
	readonly summary?: readonly RenderedStep[];
	/** Ce que le réglage, la note et `avec` / `dans` lisent (§ 3) */
	readonly domain: DomainFacts;
}

/** La simplification derrière le bouton : sa réponse seule et ses conditions. */
export type DomainFacts = UnderCondition;

/** Les étapes d'un bouton, et leur résumé. */
interface ButtonSteps {
	readonly steps?: readonly RenderedStep[];
	readonly summary?: readonly RenderedStep[];
}

/** Une écriture qui garde le domaine, et le bouton de la simplification qui le change. */
interface Guarded {
	readonly shown: MathNode;
	readonly alternative?: DomainAlternative;
}

// =============================================================================
// Constantes
// =============================================================================

/** Le bouton basculé : revenir à la ligne qui garde le domaine. */
const BACK = 'Sans simplifier';

// =============================================================================
// Fonctions
// =============================================================================

/** Les conditions écrites et reliées par « et » : `x ≠ 0 et y ≠ 0`. */
function joined(conditions: readonly TidyCondition[]): { text: string; latex: string } {
	const written = describeConditions(conditions);
	return {
		text: written.map((c) => c.text).join(' et '),
		latex: written.map((c) => c.latex).join('\\text{ et }')
	};
}

/** Le bouton d'une simplification sous condition : `1\text{,}\quad\text{pour } x \neq 0`. */
function alternativeOf(under: UnderCondition, steps?: ButtonSteps): DomainAlternative {
	const { text, latex } = joined(under.conditions);
	return {
		label: `Simplifier pour ${text}`,
		back: BACK,
		// La virgule en texte : la virgule décimale lirait `0,5,` comme une liste (`0,5 ;`)
		latex: `${under.answer}\\text{,}\\quad\\text{pour }${latex}`,
		...(steps?.steps !== undefined && { steps: steps.steps }),
		...(steps?.summary !== undefined && { summary: steps.summary }),
		domain: under
	};
}

/** L'écriture gardée, et son bouton s'il y a une simplification sous condition. */
function guardedOf(kept: KeptWithCondition): Guarded {
	return {
		shown: kept.shown,
		...(kept.under !== undefined && { alternative: alternativeOf(kept.under) })
	};
}

/**
 * Le bouton d'une simplification qui change le domaine : la réponse, puis sa
 * condition, `1\text{,}\quad\text{pour } x \neq 0`.
 */
export function domainAlternative(
	answer: MathNode,
	conditions: readonly TidyCondition[],
	steps?: ButtonSteps,
	narrows = false
): DomainAlternative {
	return alternativeOf(underCondition(answer, conditions, narrows), steps);
}

/**
 * Une ligne déjà écrite sans perte de domaine (`x/x`, `−x + x/x`) : le bouton
 * de la simplification que `tidy` a refusée, s'il y en a une.
 */
export function tidyAlternative(
	shown: MathNode,
	options?: TidyOptions
): DomainAlternative | undefined {
	const under = tidyUnderCondition(shown, options);
	return under === undefined ? undefined : alternativeOf(under);
}

/**
 * Une expression tapée, déjà écrite sans perte de domaine : ce que `tidy` a
 * refusé par prudence et qui garde pourtant le domaine passe sur la ligne
 * (`x/x + ln(x)` → `ln(x) + 1`, ln dit déjà x > 0) ; ce qui le change passe
 * au bouton.
 */
export function tidyFurther(shown: MathNode, options?: TidyOptions): Guarded {
	return guardedOf(tidyFurtherKeepingDomain(shown, options));
}

/**
 * Le bouton du calcul entier du moteur pédagogique (revue du § 4.2) ; ses
 * étapes ne sont montrées que si elles mènent à la réponse et valent chacune
 * là où la condition le dit (`engineUnderCondition`).
 */
export function engineAlternative(
	input: MathNode,
	full: PedagogicalSimplifyResult,
	render: () => ButtonSteps | undefined
): DomainAlternative | undefined {
	const engine = engineUnderCondition(input, full);
	if (engine === undefined) return undefined;
	return alternativeOf(engine.under, engine.stepsValid ? render() : undefined);
}

/**
 * Une réponse venue d'ailleurs que le moteur pédagogique (repli du moteur de
 * calcul, `tidy` d'une expression tapée) : gardée si le domaine ne change pas ;
 * sinon l'expression d'origine, et le bouton de la réponse avec sa condition.
 */
export function guardedAnswer(input: MathNode, answer: MathNode): Guarded {
	return guardedOf(guardedKeepingDomain(input, answer));
}

/**
 * Une expression littérale tapée (`x/x`, `1/(1/x)`) : son écriture qui garde
 * le domaine, et le bouton de la simplification qui le change.
 */
export function literalGuarded(written: MathNode, shown: MathNode): Guarded {
	return guardedOf(literalKeepingDomain(written, shown));
}
