/**
 * Les Comptes de Mère Ubu — le modèle de question d'une grille
 * ============================================================
 *
 * Chantier `regles-reponses`, PR 3 (ADR 0060) : une grille des Comptes compte comme une
 * réponse au modèle publié de même sorte (nombres de la grille) et de même taille.
 *
 * | Partie                      | Grille                  | Modèle                    |
 * | --------------------------- | ----------------------- | ------------------------- |
 * | Registres 1 à 3             | 3 × 3, entiers          | entiers, petite grille    |
 * | Registres 4 à 9, du jour    | 4 × 4 et 5 × 5, entiers | entiers, grande grille    |
 * | Registres 10 à 12           | 4 × 4, décimaux         | décimaux, grande grille   |
 * | Registres 13 à 15, libre    | 5 × 5, relatifs         | relatifs, grande grille   |
 *
 * Les deux modèles d'entiers n'ont pas de point du programme : leurs réponses comptent pour
 * les révisions, pas pour un acquis.
 *
 * Identifiants des modèles : `scripts/questions/rayer-modeles/`.
 *
 * @module server/games/comptes-modele
 */

import type { NombresKind } from '#lib/ubumark/types/rayer.ts';
import type { GrilleComptes } from '#lib/games/comptes/comptes.ts';

// ============================================================================
// TYPES
// ============================================================================

type Taille = 'petite' | 'grande';

// ============================================================================
// CONSTANTES
// ============================================================================

/** Une petite grille a au plus 12 cases (3 × 3, 4 × 3, 3 × 4) ; une grande, 16 et plus */
const CASES_PETITE_GRILLE = 12;

export const MODELES_RAYER: Record<NombresKind, Record<Taille, string>> = {
	entiers: {
		petite: 'f3f832f3-8e73-4430-9777-2caa0e92b932',
		grande: 'fadac55b-e47e-43e3-a03a-579cc4b3d169'
	},
	decimaux: {
		petite: '92c614f3-388f-404d-b979-d646654953e7',
		grande: '967b47ac-be33-4b92-954a-6c4a00b7bd91'
	},
	relatifs: {
		petite: 'd891f0d5-41c3-4508-9878-1d5d7f5aed78',
		grande: '2ac906cb-2d06-4651-844e-01eed5eebd4a'
	}
};

// ============================================================================
// FONCTIONS
// ============================================================================

/** Le modèle de question auquel répond une grille des Comptes */
export function modeleDeGrille(grille: GrilleComptes): string {
	const cases = grille.totauxLignes.length * grille.totauxColonnes.length;
	return MODELES_RAYER[grille.sorte][cases <= CASES_PETITE_GRILLE ? 'petite' : 'grande'];
}
