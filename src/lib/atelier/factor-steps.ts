/**
 * Atelier — la factorisation expliquée
 *
 * ⚠️ **`.simplifier` ne factorise pas** : il travaille en intention `cleanest`
 * (`x² - 4` y reste `x² - 4`, et c'est voulu — « simplifier » ne dit pas
 * « factoriser »). `.factoriser` porte l'intention `factored` de
 * `pedagogical-simplify`, et il n'y a pas de repli : le cas « je n'ai pas su »
 * doit se DIRE — rendre l'entrée inchangée ferait passer `3x + 6` pour une
 * forme factorisée.
 *
 * **Le calcul est celui du registre** (`mathAST/pedagogical-simplify/factor-answer.ts`,
 * commande `factor`, chantier `registre-reference`, Q1) : ici, seulement ce qui
 * est propre à l'Atelier — la lecture de la ligne, le résumé des étapes, le
 * bouton de la simplification sous condition.
 *
 * @module atelier/factor-steps
 */

import type { RenderedStep } from '#lib/mathAST/common/step-renderer-base.ts';
import { PedagogicalSimplifyRenderer } from '#lib/mathAST/pedagogical-simplify/renderer.ts';
import {
	factorAnswer,
	type FactorRawSteps,
	type FactorUnderCondition
} from '#lib/mathAST/pedagogical-simplify/factor-answer.ts';
import { astOf } from './parse';
import { summaryOf } from './steps-summary';
import { conditionAlternative, type DomainAlternative } from './domain-guard';
import { collapseRepeats } from './simplify-steps';

// =============================================================================
// Types
// =============================================================================

/**
 * Ce qu'une demande de factorisation produit.
 *
 * Trois issues, et non « un résultat ou `null` » : sans moteur derrière, c'est
 * ici que se décide ce que l'élève lira. Les distinguer oblige à écrire les
 * trois phrases, au lieu de laisser une ligne vide tenir lieu de réponse.
 */
export type FactoredOutcome =
	/** Le module a factorisé : la réponse et son raisonnement. */
	| {
			readonly kind: 'factorisee';
			readonly steps: readonly RenderedStep[];
			/** Les mêmes étapes en version résumée, absente si elle ne dit rien de moins. */
			readonly summary?: readonly RenderedStep[];
			/** La forme factorisée en LaTeX — ce que la ligne affiche. */
			readonly answer: string;
			/** La même en syntaxe texte, pour le cas où le LaTeX ne se compose pas. */
			readonly text: string;
			/** Le calcul qui change le domaine, derrière le bouton de la ligne (tidy-conditions). */
			readonly alternative?: DomainAlternative;
	  }
	/** Rien n'a bougé : ce n'est pas une erreur, c'est une réponse. */
	| {
			readonly kind: 'inchangee';
			readonly message: string;
			readonly alternative?: DomainAlternative;
	  }
	/** La demande elle-même ne tient pas : l'atelier refuse. */
	| { readonly kind: 'illisible'; readonly message: string };

// =============================================================================
// Fonctions
// =============================================================================

/** Les étapes rendues et leur résumé, pour le bouton de la ligne. */
function renderedSteps(steps: FactorRawSteps): {
	steps: readonly RenderedStep[];
	summary?: readonly RenderedStep[];
} {
	const renderer = new PedagogicalSimplifyRenderer();
	// Deux étapes d'une même passe (`ln(xy)` deux fois) se rendent pareil : une seule (V80)
	const detailed = collapseRepeats(
		renderer.renderAll(steps, { schoolLevel: 'lycee', verbosity: 'detailed' })
	);
	const summary = summaryOf(
		detailed,
		collapseRepeats(renderer.renderAll(steps, { schoolLevel: 'lycee', verbosity: 'summarized' }))
	);
	return { steps: detailed, ...(summary !== undefined && { summary }) };
}

/** Le bouton de la simplification qui change le domaine, avec son calcul. */
function alternativeField(condition: FactorUnderCondition | undefined): {
	alternative?: DomainAlternative;
} {
	return condition === undefined
		? {}
		: {
				alternative: conditionAlternative(
					condition.under,
					condition.rawSteps === undefined ? undefined : renderedSteps(condition.rawSteps)
				)
			};
}

/**
 * Factoriser une expression, et dire ce qui s'est passé.
 *
 * ⚠️ Aucun chemin ne jette — une exception remonterait jusqu'à `desk.submit`,
 * qui n'afficherait alors AUCUNE ligne.
 *
 * @param expression - L'expression, noms d'objets DÉJÀ substitués (§6 bis)
 */
export function factorSteps(expression: string): FactoredOutcome {
	const written = expression.trim();

	try {
		const outcome = factorAnswer(astOf(expression, 'text'), written);
		if (outcome.kind === 'illisible') return outcome;
		if (outcome.kind === 'inchangee') {
			return {
				kind: 'inchangee',
				message: outcome.message,
				...alternativeField(outcome.condition)
			};
		}
		// Le même calcul, rédigé sans les « pourquoi » (interrupteur du dépliage)
		const summary = summaryOf(
			outcome.steps,
			new PedagogicalSimplifyRenderer().renderAll(outcome.rawSteps, {
				schoolLevel: 'lycee',
				verbosity: 'summarized'
			})
		);
		return {
			kind: 'factorisee',
			steps: outcome.steps,
			answer: outcome.answer,
			text: outcome.text,
			...(summary !== undefined && { summary }),
			...alternativeField(outcome.condition)
		};
	} catch {
		// Une lecture qui jette : le même refus que le calcul
		return {
			kind: 'illisible',
			message: `« ${written} » n’est pas une expression qu’on sait factoriser.`
		};
	}
}
