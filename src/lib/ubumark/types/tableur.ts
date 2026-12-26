/**
 * Bloc ```tableur — types
 * =======================
 *
 * Formule de tableur jugée en la recalculant (outil n° 105, chantier `outil-formule-tableur`,
 * journal `docs/archive/wip/outil-formule-tableur-progress.md`). La grille s'affiche comme une feuille
 * de calcul ; chaque cellule `?` est une case où l'élève tape une formule.
 *
 * ```tableur
 *   | A      | B
 * 1 | Nombre | Double
 * 2 | {{n}}  | ?
 * attendu B2: =A2*2
 * ```
 *
 * La formule de l'élève et celle de l'auteur sont calculées par le calculateur du bloc
 * (`utils/tableur-calcul.ts`) sur la grille affichée puis sur d'autres grilles où les nombres
 * changent : mêmes valeurs partout → juste.
 *
 * @module ubumark/types/tableur
 */

import type { BaseNode } from './ast';

// ============================================================================
// VALEURS
// ============================================================================

/** Message à l'élève (et dans le PDF) pour un bloc en erreur */
export const TABLEUR_UNAVAILABLE = 'Tableur indisponible';

/** Une cellule à remplir par l'élève, dans la grille de l'auteur */
export const TABLEUR_CASE = '?';

/** Au plus 8 colonnes (A à H) : la feuille doit tenir sur un téléphone */
export const TABLEUR_MAX_COLONNES = 8;

/** Au plus 30 lignes */
export const TABLEUR_MAX_LIGNES = 30;

// ============================================================================
// GRILLE
// ============================================================================

export interface TableurSpec {
	/** Lettres des colonnes, depuis A (`['A', 'B']`) */
	colonnes: string[];
	/** Numéros des lignes, croissants (`[1, 2]`) */
	lignes: number[];
	/** Texte de chaque cellule écrite, hors cellules `?` (`A2` → `7`, `A1` → `Nombre`) */
	cellules: Record<string, string>;
	/** Les cellules `?`, dans l'ordre de lecture (ligne par ligne, de gauche à droite) */
	cases: string[];
	/**
	 * La formule de l'auteur de chaque cellule `?` (`B2` → `=A2*2`) ; null dans l'énoncé
	 * d'une évaluation notée (`attendu B2: ?`, `masked-statement.ts`)
	 */
	attendus: Record<string, string | null>;
	/** `solution: oui` : la formule de l'auteur écrite dans chaque cellule `?` (corrigé imprimé, cours) */
	solution: boolean;
}

// ============================================================================
// NŒUD
// ============================================================================

/** Message situé, à destination de l'AUTEUR (jamais montré à l'élève) */
export interface TableurIssue {
	message: string;
	/** Ligne du bloc, 1 = première ligne après ```tableur */
	line?: number;
}

export interface TableurNode extends BaseNode {
	type: 'tableur';
	/** Texte du bloc, sans les clôtures (aller-retour de l'éditeur riche) */
	source: string;
	/** null si le bloc est en erreur */
	spec: TableurSpec | null;
	errors: TableurIssue[];
	/** Sa première case, posée par le générateur (`case: N`) : une case par cellule `?` */
	caseIndex?: number;
}

export interface TableurBlockRange {
	startIndex: number;
	endIndex: number;
}
