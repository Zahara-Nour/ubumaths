/**
 * Atelier — développer une expression
 *
 * Comme `.factoriser`, `.développer` porte une intention de
 * `pedagogical-simplify` (`developper`), sans repli : le cas « rien à
 * développer » doit se DIRE.
 *
 * Développer, c'est aussi réduire (la consigne scolaire « développer et
 * réduire », décision de David du 2026-09-21).
 *
 * **La réponse et le « Comment ? »** viennent d'`explainExpansion`
 * (`mathAST/pedagogical-simplify/expand-explained.ts`), la même fonction que les
 * corrections d'exercices générées : une intention, une seule rédaction
 * (décision de David du 2026-10-14, option B). Les étapes (section E de la
 * phase 0 `atelier-developper-phase0.md`) partent de l'expression écrite et
 * finissent sur la réponse de la ligne ; la trace de l'intention `developper`
 * n'est pas montrée. Ce que la rédaction ne sait pas expliquer n'a pas
 * d'étapes ; la réponse reste. Ici, ce qui est propre à l'atelier : les refus,
 * les messages, le plafond de termes, le mode décimal.
 *
 * **Le calcul est celui du registre** (`mathAST/pedagogical-simplify/expand-answer.ts`,
 * commande `expand`, chantier `registre-reference`, Q1) : l'Atelier lit la ligne,
 * résume les étapes et pose le bouton de la simplification sous condition.
 *
 * @module atelier/expand
 */

import type { RenderedStep } from '#lib/mathAST/common/step-renderer-base.ts';
import { expandAnswer, EXPAND_MISSING } from '#lib/mathAST/pedagogical-simplify/expand-answer.ts';
import { astOf } from './parse';
import { summaryOf } from './steps-summary';
import { conditionAlternative, type DomainAlternative } from './domain-guard';

export { EXPAND_EXAMPLE } from '#lib/mathAST/pedagogical-simplify/expand-answer.ts';

// =============================================================================
// Types
// =============================================================================

/** Le mode de Calcul : en décimal, un coefficient à écriture décimale finie s'écrit en décimal. */
export type ExpandMode = 'exact' | 'decimal';

/**
 * Ce qu'une demande de développement produit — trois issues, comme
 * `.factoriser` : la réponse, « rien à développer » (une réponse, pas une
 * erreur), ou un refus.
 */
export type ExpandedOutcome =
	| {
			readonly kind: 'developpee';
			/** La forme développée et réduite, en LaTeX — ce que la ligne affiche. */
			readonly answer: string;
			/** La même en syntaxe texte (historique, export). */
			readonly text: string;
			/** Les étapes du « Comment ? », absentes quand on ne sait pas les rédiger. */
			readonly steps?: readonly RenderedStep[];
			/** Les mêmes en version résumée, absente si elle ne dit rien de moins. */
			readonly summary?: readonly RenderedStep[];
			/**
			 * La simplification qui change le domaine, derrière le bouton de la
			 * ligne : `x(1/x − 1)` → `−x + x/x`, « Simplifier pour x ≠ 0 » → `−x + 1`.
			 */
			readonly alternative?: DomainAlternative;
	  }
	| { readonly kind: 'inchangee'; readonly message: string }
	| { readonly kind: 'illisible'; readonly message: string };

// =============================================================================
// Fonction principale
// =============================================================================

/**
 * Développer et réduire une expression, et dire ce qui s'est passé.
 *
 * ⚠️ Aucun chemin ne jette — une exception remonterait jusqu'à `desk.submit`,
 * qui n'afficherait alors AUCUNE ligne.
 *
 * @param expression - L'expression, noms d'objets DÉJÀ substitués (§6 bis)
 * @param mode - Le mode de Calcul
 * @param typed - L'expression telle que l'élève l'a tapée, citée par les refus
 */
export function expandExpression(
	expression: string,
	mode: ExpandMode,
	typed: string = expression.trim()
): ExpandedOutcome {
	if (expression.trim() === '') return { kind: 'illisible', message: EXPAND_MISSING };

	let parsed: ReturnType<typeof astOf>;
	try {
		// Illisible, ou une liste de l'atelier (`L` → `1 ; 2 ; 3`) : le même refus
		parsed = astOf(expression, 'text');
	} catch {
		parsed = null;
	}
	const outcome = expandAnswer(parsed, typed, mode === 'decimal');
	if (outcome.kind !== 'developpee') return outcome;

	try {
		const { answer, text } = outcome;
		// Le développement garde le domaine ; le bouton va plus loin (tidy-conditions)
		const withAlternative =
			outcome.under === undefined ? {} : { alternative: conditionAlternative(outcome.under) };
		// Sans rédaction, la réponse reste, sans « Comment ? »
		if (outcome.steps === undefined)
			return { kind: 'developpee', answer, text, ...withAlternative };
		const steps = outcome.steps.detailed;
		// La version résumée, si elle dit quelque chose de moins
		const summary = summaryOf(steps, outcome.steps.summarized);
		return {
			kind: 'developpee',
			answer,
			text,
			steps,
			...(summary !== undefined && { summary }),
			...withAlternative
		};
	} catch {
		// Un bouton ou un résumé qui jette : un refus, jamais une ligne absente
		return {
			kind: 'illisible',
			message: `« ${typed} » n’est pas une expression qu’on sait développer.`
		};
	}
}
