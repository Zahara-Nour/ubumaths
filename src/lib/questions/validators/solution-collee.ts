/**
 * Garde : `{{solution:html}}` collé à l'explication en tête d'une étape du corrigé (V340)
 * =====================================================================================
 *
 * `{{solution:html}}` devient le texte du bon choix, sans rien autour : une étape écrite
 * `{{solution:html}}Une probabilité…` se lit « FauxUne probabilité… ». David (2026-12-22) : des
 * modèles propres plutôt qu'un patch du rendu ; on écrit `{{solution:html}}. Une probabilité…`.
 * Lu par `checkTemplate`, donc à la publication et dans les scripts d'import ; jamais à la
 * génération : un modèle touché garde ses tirages.
 *
 * Champs lus : les étapes du corrigé des variations et des valeurs communes.
 */

import type { QuestionTemplate } from '../types';

// ============================================================================
// CONSTANTES
// ============================================================================

/**
 * En tête d'étape, `{{solution:html}}` puis :
 *  - sans espace, autre chose qu'une ponctuation (mot, formule, guillemet) : « FauxUne… » ;
 *  - après une espace, une majuscule ou un guillemet : une nouvelle phrase (« Vrai Elle… ») ;
 *  - après une espace, une formule qui ne prolonge pas la réponse : « Faux $a^0=1$ : … ».
 * Laissés : seul, suivi de `.`, `,`, `:`…, d'une espace puis d'une minuscule (la réponse sujet de
 * la phrase : « {{solution:html}} est un diviseur de 21 », modèle 71621ba5) ou d'une formule qui
 * la prolonge (`$= …$`, `$<…$`, `$~\unit{cm}$`, `$\,\%$`, `$\approx …$`, `$\text{…}$`).
 */
const SOLUTION_COLLEE =
	/^\{\{solution:html\}\}(?:[^\s.,;:!?)]| +[\p{Lu}«"]| +\$(?!\s*(?:[=<>~]|\\[,;]|\\(?:unit|text|approx|leq|geq|neq|%))))/u;

export const SOLUTION_COLLEE_ADVICE =
	'la réponse se lit collée à la phrase (« FauxUne probabilité… ») : écrire `{{solution:html}}. Une probabilité…`';

// ============================================================================
// FUNCTIONS
// ============================================================================

/** Une étape du corrigé de `correction` commence-t-elle par la réponse collée ? */
function hasGluedStep(correction: unknown): boolean {
	if (typeof correction !== 'object' || correction === null) return false;
	const steps = (correction as { steps?: unknown }).steps;
	if (!Array.isArray(steps)) return false;
	return steps.some((step) => typeof step === 'string' && SOLUTION_COLLEE.test(step));
}

/** Où le modèle colle la réponse à l'explication (« valeurs communes », « variation 2 ») */
export function solutionColleeLocations(template: QuestionTemplate): string[] {
	const parts: Array<[string, unknown]> = [
		['valeurs communes', template.shared?.correction],
		...template.variations.map((variation, index): [string, unknown] => [
			`variation ${index + 1}`,
			variation.correction
		])
	];
	return parts.filter(([, correction]) => hasGluedStep(correction)).map(([label]) => label);
}

/** Raison de refus (une seule, qui nomme chaque endroit), ou `null` */
export function solutionColleeReason(template: QuestionTemplate): string | null {
	const locations = solutionColleeLocations(template);
	if (locations.length === 0) return null;
	return `{{solution:html}} en tête d’étape du corrigé (${locations.join(', ')}) : ${SOLUTION_COLLEE_ADVICE}`;
}
