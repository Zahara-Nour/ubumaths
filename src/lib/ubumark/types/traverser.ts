/**
 * Bloc ```traverser — types
 * =========================
 *
 * Grille à traverser (chantier `peages`, journal `docs/wip/peages-progress.md`). Un nombre part
 * d'une valeur de départ, entre par la case en haut à gauche et sort par celle en bas à droite.
 * Une case le change (« + 4 », « × (−3) », « au carré ») ou le contrôle (« passe si > 3 ») ;
 * l'élève trace le chemin qui donne la valeur demandée à la sortie.
 *
 * ```traverser
 * grille: 3 x 3
 * opérations: +, −, ×
 * contrôles: comparaison
 * traverser: oui
 * ```
 *
 * La grille est tirée d'une graine (`graine:`, posée par le générateur dans une question ; sinon
 * tirée du texte du bloc) : même texte, même grille. Le tirage est refait tant que la grille n'a
 * pas exactement un chemin juste.
 *
 * @module ubumark/types/traverser
 */

import type { BaseNode } from './ast';

// ============================================================================
// VALEURS
// ============================================================================

/** Colonnes et lignes : 2 à 4 */
export const TRAVERSER_MIN = 2;
export const TRAVERSER_MAX = 4;

/** Sur le bon chemin, aucune valeur plus loin de 0 */
export const TRAVERSER_VALEUR_MAX = 100;

/** Sur tout autre chemin, jusqu'au contrôle qui bloque : l'élève l'explore de tête */
export const TRAVERSER_EXPLORATION_MAX = 200;

/** Cases « au carré » d'une grille, au plus */
export const TRAVERSER_CARRES_MAX = 2;

/** Message à l'élève (et dans le PDF) pour un bloc en erreur */
export const TRAVERSER_UNAVAILABLE = 'Grille indisponible';

// ============================================================================
// CASES ET GRILLE
// ============================================================================

/** Sortes de cases que l'auteur choisit */
export type SorteOperation = '+' | '-' | '×' | 'carré';
export type SorteControle = 'comparaison' | 'distance' | 'multiple';

/** Une case qui change le nombre */
export type Operation =
	/** `n` négatif : « − 7 » */
	{ kind: 'ajouter'; n: number } | { kind: 'multiplier'; n: number } | { kind: 'carre' };

/** Une case qui laisse passer le nombre, ou le bloque, sans le changer */
export type Controle =
	| { kind: 'comparer'; signe: '>' | '<' | '⩾' | '⩽'; n: number }
	/** |x − centre| < rayon */
	| { kind: 'distance'; centre: number; rayon: number }
	/** 2 : « pair » */
	| { kind: 'multiple'; n: number };

export type CaseTraverser = Operation | Controle;

/** Une case : ligne (1 = en haut) et colonne (1 = à gauche) */
export interface Case {
	ligne: number;
	col: number;
}

/** Une grille : de quoi refaire le calcul d'un chemin */
export interface GrilleTraverser {
	colonnes: number;
	lignes: number;
	depart: number;
	/** Valeur demandée à la sortie */
	cible: number;
	/** Dans l'ordre de lecture : `cases[(ligne - 1) * colonnes + col - 1]` */
	cases: CaseTraverser[];
	/** Le seul chemin juste */
	chemin: Case[];
}

/** Les réglages de l'auteur */
export interface ReglagesTraverser {
	colonnes: number;
	lignes: number;
	operations: SorteOperation[];
	/** Vide : aucun contrôle */
	controles: SorteControle[];
	/** Le bon chemin est plus long que le plus court */
	detour: boolean;
}

// ============================================================================
// NŒUD
// ============================================================================

export interface TraverserSpec extends GrilleTraverser {
	reglages: ReglagesTraverser;
	/** `traverser: oui` : une question, l'élève trace */
	traverser: boolean;
	/** `solution: oui` : le bon chemin déjà tracé (corrigé imprimé, cours) */
	solution: boolean;
}

/** Message situé, à destination de l'AUTEUR (jamais montré à l'élève) */
export interface TraverserIssue {
	message: string;
	/** Ligne du bloc, 1 = première ligne après ```traverser */
	line?: number;
}

export interface TraverserNode extends BaseNode {
	type: 'traverser';
	/** Texte du bloc, sans les clôtures (aller-retour de l'éditeur riche) */
	source: string;
	/** null si le bloc est en erreur */
	spec: TraverserSpec | null;
	errors: TraverserIssue[];
	/** Sa case, posée par le générateur (`case: N`), question seulement */
	caseIndex?: number;
}

export interface TraverserBlockRange {
	startIndex: number;
	endIndex: number;
}
