/**
 * Garde : `\dots` dans un modèle
 * ==============================
 *
 * MathLive ne connaît pas `\dots` (`convertLatexToMarkup` → `ML__error`) : l'élève verrait la
 * commande brute. On écrit `\cdots` dans une somme ou une chaîne d'inégalités, `\ldots` ailleurs
 * (listes, ensembles, cases). Lu par `checkTemplate`, donc à la publication et dans les scripts
 * d'import ; jamais à la génération (`validateTemplate`) : un modèle touché garde ses tirages.
 *
 * Champs lus : tout ce qui peut s'afficher (titre, description, consigne, valeurs communes,
 * options, variations, réponses attendues comprises). Les specs de test, jamais montrées, sont ignorées.
 */

import type { QuestionTemplate } from '../types';

// ============================================================================
// CONSTANTES
// ============================================================================

/**
 * `\dots` seul, pas `\dotsc`, `\dotsb`… (lettre après). `\ldots`, `\cdots` ne contiennent pas
 * `\dots` (la lettre précède `dots`, pas la barre).
 */
const DOTS_COMMAND = /\\dots(?![a-zA-Z])/;

export const DOTS_ADVICE =
	'MathLive ne l’affiche pas : écrire `\\cdots` dans une somme ou une chaîne d’inégalités, `\\ldots` dans une liste, un ensemble ou une case';

// ============================================================================
// FUNCTIONS
// ============================================================================

/** Une chaîne quelque part dans `value` (objets et tableaux parcourus) contient-elle `\dots` ? */
function containsDots(value: unknown): boolean {
	if (typeof value === 'string') return DOTS_COMMAND.test(value);
	if (Array.isArray(value)) return value.some(containsDots);
	if (typeof value === 'object' && value !== null) return Object.values(value).some(containsDots);
	return false;
}

/** Où le modèle porte `\dots` (« titre », « variation 2 »…), dans l'ordre du modèle */
export function dotsCommandLocations(template: QuestionTemplate): string[] {
	const parts: Array<[string, unknown]> = [
		['titre', template.title],
		['description', template.description],
		['consigne', template.exerciseInstruction],
		['valeurs communes', template.shared],
		['options', template.options],
		...template.variations.map((variation, index): [string, unknown] => [
			`variation ${index + 1}`,
			variation
		])
	];
	return parts.filter(([, value]) => containsDots(value)).map(([label]) => label);
}

/** Raison de refus (une seule, qui nomme chaque endroit), ou `null` */
export function dotsCommandReason(template: QuestionTemplate): string | null {
	const locations = dotsCommandLocations(template);
	if (locations.length === 0) return null;
	return `\\dots (${locations.join(', ')}) : ${DOTS_ADVICE}`;
}
