/**
 * Libellé d'un motif de signalement (Surveillance de l'analytique), en mots du
 * prof : les boutons de l'élève (« Réussi », « Pas réussi ») plutôt que les
 * notes FSRS (Easy, Again), « révisions » plutôt que « reviews » (V299).
 * Partagé par la liste et par la fenêtre de détails.
 */
export function flagTypeLabel(type: string): string {
	switch (type) {
		case 'high_easy_ratio':
			return 'Presque toujours « Réussi »';
		case 'no_again':
			return 'Jamais « Pas réussi »';
		case 'fast_timeSpent':
			return 'Révisions trop rapides';
		case 'burst':
			return 'Rafale de révisions';
		case 'srs_vs_quiz_gap':
			return 'Écart entre révisions et Monde 1';
		case 'composite':
			return 'Synthèse de plusieurs signaux';
		default:
			return type;
	}
}
