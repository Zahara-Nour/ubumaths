/**
 * Bloc ```motif — types
 * =====================
 *
 * Motif évolutif à continuer (chantier `outil-motif-suivant`, journal
 * `docs/archive/wip/outil-motif-suivant-progress.md`, outil n° 72). L'auteur dessine toutes les
 * étapes ; la DERNIÈRE est celle que l'élève construit dans une grille vide (jetons à poser,
 * allumettes entre des points, hauteurs des piles de cubes sur une vue de dessus). Juste à une
 * translation près.
 *
 * ```motif
 * pieces: jetons
 * etape:
 *   o o
 * etape:
 *   o o o
 * ```
 *
 * Une étape se lit en « grille fine » : pour `jetons`, une case par jeton possible ; pour
 * `allumettes`, le dessin lui-même (coins aux rangées et colonnes paires, allumette
 * horizontale en rangée paire et colonne impaire, verticale en rangée impaire et colonne
 * paire) ; pour `cubes`, une case par pile (vue de dessus, la première rangée AU FOND, comme
 * ```cubes), sa hauteur dans `hauteurs`. Une pièce est une case de cette grille (une pile pour
 * les cubes, qui en compte autant que sa hauteur).
 *
 * @module ubumark/types/motif
 */

import type { BaseNode } from './ast';

// ============================================================================
// VALEURS
// ============================================================================

export const MOTIF_PIECES = ['jetons', 'allumettes', 'cubes'] as const;

export type MotifPieces = (typeof MOTIF_PIECES)[number];

/**
 * Bornes (phase 0) : 2 à 5 étapes ; une étape tient dans 8 jetons de large (7 carrés
 * d'allumettes) : la grille de l'élève, un carreau de plus de chaque côté, tient sur un
 * téléphone à 34 px la case. Cubes : les bornes de ```cubes (6 × 6 piles, 6 cubes de haut).
 */
export const MOTIF_LIMITS = {
	etapesMin: 2,
	etapesMax: 5,
	jetons: { colonnes: 8, rangees: 10 },
	allumettes: { colonnes: 7, rangees: 8 },
	cubes: { colonnes: 6, rangees: 6, hauteur: 6 }
} as const;

/** Message à l'élève (et dans le PDF) pour un bloc en erreur */
export const MOTIF_UNAVAILABLE = 'Motif indisponible';

// ============================================================================
// ÉTAPES
// ============================================================================

/** Une étape en grille fine : `cases[rangée][colonne]`, vrai = une pièce */
export interface MotifGrille {
	rows: number;
	cols: number;
	cases: boolean[][];
	/** Cubes seulement : la hauteur de chaque pile (0 : pas de pile, `cases` faux) */
	hauteurs?: number[][];
}

export interface MotifSpec {
	pieces: MotifPieces;
	/** Les étapes données, dessinées (toutes sauf la dernière) */
	donnees: MotifGrille[];
	/** La dernière étape, à construire ; null dans l'énoncé masqué d'une évaluation */
	attendue: MotifGrille | null;
	/**
	 * Taille de la boîte de l'étape attendue, en unités de l'auteur (jetons : cases ;
	 * allumettes : points ; cubes : piles) : écrite `etape: ? 3x5` dans l'énoncé masqué
	 */
	boite: { rows: number; cols: number };
	/** Taille, en grille fine, de la grille vide de l'élève (la boîte + 1 de chaque côté) */
	grille: { rows: number; cols: number };
	/** `solution: oui` : l'étape attendue dessinée (corrigé imprimé, cours) */
	solution: boolean;
}

// ============================================================================
// NŒUD
// ============================================================================

/** Message situé, à destination de l'AUTEUR (jamais montré à l'élève) */
export interface MotifIssue {
	message: string;
	/** Ligne du bloc, 1 = première ligne après ```motif */
	line?: number;
}

export interface MotifNode extends BaseNode {
	type: 'motif';
	/** Texte du bloc, sans les clôtures (aller-retour de l'éditeur riche) */
	source: string;
	/** null si le bloc est en erreur */
	spec: MotifSpec | null;
	errors: MotifIssue[];
	/** Sa case, posée par le générateur (`case: N`), question seulement */
	caseIndex?: number;
}

export interface MotifBlockRange {
	startIndex: number;
	endIndex: number;
}
