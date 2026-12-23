/**
 * Bloc ```tri — types
 * ===================
 *
 * Des barres portant leur nombre, triées pas à pas (outil n° 127) :
 *
 * ```tri
 * valeurs: 5 ; 2 ; 4 ; 1 ; 3
 * méthode: bulles
 * légende: Chaque barre est un Palotin.
 * ```
 *
 * Animé partout où il est écrit, énoncé compris (décision de David,
 * 2026-12-23) ; dans le PDF, les barres restent dans l'ordre de départ.
 *
 * @module ubumark/types/tri
 */

import type { BaseNode } from './ast';

// ============================================================================
// VALEURS
// ============================================================================

/** Nombre de barres */
export const TRI_COUNT = { min: 2, max: 12 } as const;

/** Valeur d'une barre (entière) */
export const TRI_VALUE = { min: 1, max: 100 } as const;

/** Longueur maximale de la légende, en caractères */
export const TRI_CAPTION_MAX = 120;

/** Méthodes de tri connues ; la première est celle par défaut */
export const TRI_METHODS = ['bulles'] as const;

/** Message à l'élève (et dans le PDF) pour un bloc en erreur */
export const TRI_UNAVAILABLE = 'Tri indisponible';

// ============================================================================
// NŒUD
// ============================================================================

export type TriMethod = (typeof TRI_METHODS)[number];

/** Message situé, à destination de l'AUTEUR (jamais montré à l'élève, Q48) */
export interface TriIssue {
	message: string;
	/** Ligne du bloc, 1 = première ligne après ```tri */
	line?: number;
}

export interface TriNode extends BaseNode {
	type: 'tri';
	/** Texte du bloc, sans les clôtures (aller-retour de l'éditeur riche) */
	source: string;
	/** Valeurs dans l'ordre de départ ; null si le bloc est en erreur */
	values: number[] | null;
	method: TriMethod;
	caption: string | null;
	errors: TriIssue[];
}

export interface TriBlockRange {
	startIndex: number;
	endIndex: number;
}
