/**
 * Bloc ```rayer — types
 * =====================
 *
 * Grille de nombres à rayer (chantier `comptes-mere-ubu`, journal
 * `docs/archive/wip/comptes-mere-ubu-progress.md`, outil n° 126). Au bout de chaque ligne et sous chaque
 * colonne, un total ; l'élève raye des nombres jusqu'à ce que chaque ligne et chaque colonne,
 * sans ses cases rayées, donne son total.
 *
 * ```rayer
 * grille: 4 x 4
 * nombres: relatifs de -9 à 9
 * rayer: oui
 * ```
 *
 * Les nombres et les cases à rayer sont tirés d'une graine (`graine:`, posée par le générateur
 * dans une question ; sinon tirée du texte du bloc) : même texte, même grille. Le tirage est
 * refait tant que la grille a plus d'une façon d'être rayée.
 *
 * @module ubumark/types/rayer
 */

import type { BaseNode } from './ast';

// ============================================================================
// VALEURS
// ============================================================================

/** Colonnes et lignes : 3 à 6 */
export const RAYER_MIN = 3;
export const RAYER_MAX = 6;

/** Nombres possibles d'une plage, au moins (sinon la solution unique devient rare) */
export const RAYER_MIN_VALEURS = 5;

/** Message à l'élève (et dans le PDF) pour un bloc en erreur */
export const RAYER_UNAVAILABLE = 'Grille indisponible';

// ============================================================================
// NOMBRES ET GRILLE
// ============================================================================

export type NombresKind = 'entiers' | 'relatifs' | 'decimaux';

/**
 * Les nombres de la grille : leur sorte et leurs bornes, en unités de l'échelle (1 pour les
 * entiers et les relatifs, 10 pour les décimaux à un chiffre après la virgule : 0,1 → 1)
 */
export interface Nombres {
	kind: NombresKind;
	min: number;
	max: number;
	echelle: 1 | 10;
}

/** Une case : ligne (1 = en haut) et colonne (1 = à gauche) */
export interface Case {
	ligne: number;
	col: number;
}

/** Une grille tirée ; valeurs et totaux en unités de l'échelle (entiers, jamais 0) */
export interface GrilleRayer {
	/** Par ligne puis par colonne (`valeurs[ligne - 1][col - 1]`) */
	valeurs: number[][];
	/** Les cases à rayer, la seule solution (`rayees[ligne - 1][col - 1]`) */
	rayees: boolean[][];
	/** Total de chaque ligne, sans ses cases rayées */
	totauxLignes: number[];
	/** Total de chaque colonne, sans ses cases rayées */
	totauxColonnes: number[];
}

// ============================================================================
// NŒUD
// ============================================================================

export interface RayerSpec extends GrilleRayer {
	colonnes: number;
	lignes: number;
	nombres: Nombres;
	/** `rayer: oui` : une question, l'élève raye */
	rayer: boolean;
	/** `solution: oui` : la grille déjà rayée (corrigé imprimé, cours) */
	solution: boolean;
}

/** Message situé, à destination de l'AUTEUR (jamais montré à l'élève) */
export interface RayerIssue {
	message: string;
	/** Ligne du bloc, 1 = première ligne après ```rayer */
	line?: number;
}

export interface RayerNode extends BaseNode {
	type: 'rayer';
	/** Texte du bloc, sans les clôtures (aller-retour de l'éditeur riche) */
	source: string;
	/** null si le bloc est en erreur */
	spec: RayerSpec | null;
	errors: RayerIssue[];
	/** Sa case, posée par le générateur (`case: N`), question seulement */
	caseIndex?: number;
}

export interface RayerBlockRange {
	startIndex: number;
	endIndex: number;
}
