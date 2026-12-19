/**
 * Libellés des motifs de signalement (V299) : les boutons de l'élève, jamais
 * les notes FSRS ni l'anglais.
 */
import { describe, it, expect } from 'vitest';
import { flagTypeLabel } from '../flag-type-label.ts';

describe('flagTypeLabel', () => {
	it.each([
		['high_easy_ratio', 'Presque toujours « Réussi »'],
		['no_again', 'Jamais « Pas réussi »'],
		['fast_timeSpent', 'Révisions trop rapides'],
		['burst', 'Rafale de révisions'],
		['srs_vs_quiz_gap', 'Écart entre révisions et Monde 1'],
		['composite', 'Synthèse de plusieurs signaux']
	])('%s → %s', (type, label) => {
		expect(flagTypeLabel(type)).toBe(label);
	});

	it('motif inconnu : rendu tel quel', () => {
		expect(flagTypeLabel('nouveau_motif')).toBe('nouveau_motif');
	});
});
