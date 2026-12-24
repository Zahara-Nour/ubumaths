/**
 * Les Épures d'Achras — la campagne, sans le moteur de géométrie
 * ==============================================================
 *
 * Module léger : la validation de la route et l'avancement l'importent sans charger le juge
 * (`epures.ts`).
 *
 * @module games/epures/campagne
 */

// ============================================================================
// TYPES
// ============================================================================

export type VerdictEpure = 'gagnee' | 'trop_longue' | 'fausse';

// ============================================================================
// CONSTANTES
// ============================================================================

export const NOMBRE_EPURES = 20;

/** Valeur de l'épure du jour pour le bonus de la semaine, comme le Compte du jour (David, 2026-12-24) */
export const VALEUR_EPURE_DU_JOUR = 4;

// ============================================================================
// FONCTIONS
// ============================================================================

/** Valeur de l'épure pour le bonus de la semaine (David, 2026-12-23) */
export function valeurEpure(numero: number): number {
	if (numero <= 6) return 2;
	if (numero <= 12) return 3;
	if (numero <= 14) return 4;
	return 5;
}
