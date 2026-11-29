// Réponse d'une case texte : normalisation commune au juge (`answer-validator.ts`)
// et au générateur (doublons des autres réponses justes, `alsoAccepted`)

/**
 * Normalize string for fuzzy comparison: lowercase + strip accents.
 * Le bruit de saisie n'est pas une faute : espaces supprimés, ponctuation finale
 * retirée, virgule décimale lue comme un point (« 3cm » = « 3 cm », « oui. » = « Oui »).
 */
export function normalizeForFuzzy(s: string): string {
	return s
		.trim()
		.toLowerCase()
		.normalize('NFD')
		.replace(/[\u0300-\u036f]/g, '')
		.replace(/[.!?;:]+$/u, '')
		.replace(/\s+/gu, '')
		.replace(/,/g, '.');
}
