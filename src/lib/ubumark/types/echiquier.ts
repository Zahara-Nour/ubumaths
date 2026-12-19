/**
 * Bloc ```echiquier — types
 * =========================
 *
 * L'échiquier d'un problème (chantier `outil-echiquier`, journal
 * `docs/archive/wip/outil-echiquier-progress.md`, outil n° 67 ; méthode de l'IREM de Lorraine, « La
 * lecture d'énoncés et le sens des opérations ») : un tableau dont les lignes sont des
 * grandeurs (prix unitaire, masse…) et les colonnes des objets (pommes, total…), les données
 * de l'énoncé dans ses cases.
 *
 * ```echiquier
 * lignes: prix unitaire ; masse totale ; prix total
 * colonnes: pommes
 * cases: 3 €/kg ; 5 kg ; ?
 * autres lignes: nombre de fruits ; durée
 * autres colonnes: oranges ; total
 * construire: oui
 * griser: oranges
 * ```
 *
 * Avec `construire: oui`, l'élève construit le tableau : il choisit les en-têtes dans des
 * listes, ajoute ou retire des lignes et des colonnes, place les données dans les cases.
 * Avec `griser:` (PR 2, 6N5-15), il grise en plus les lignes et colonnes qui ne servent pas.
 *
 * @module ubumark/types/echiquier
 */

import type { BaseNode } from './ast';

// ============================================================================
// VALEURS
// ============================================================================

/** Au plus 5 lignes et 5 colonnes dans le tableau attendu */
export const ECHIQUIER_MAX = 5;

/** Au plus 8 en-têtes proposés par direction (attendus et autres) */
export const ECHIQUIER_MAX_CHOIX = 8;

/** Longueur maximale d'un en-tête ou d'une donnée */
export const ECHIQUIER_MAX_TEXTE = 40;

/** Message à l'élève (et dans le PDF) pour un bloc en erreur */
export const ECHIQUIER_UNAVAILABLE = 'Échiquier indisponible';

/** Consigne du grisage sur papier (fiche PDF, aperçu hors question) : hachurer (G4) */
export const ECHIQUIER_CONSIGNE_HACHURE =
	'Puis hachure les lignes et les colonnes qui ne servent pas.';

// ============================================================================
// SPEC
// ============================================================================

export interface EchiquierSpec {
	/** En-têtes des lignes attendues (grandeurs), dans l'ordre de l'auteur ; vide si masqué */
	lignes: string[];
	/** En-têtes des colonnes attendues (objets) ; vide si masqué */
	colonnes: string[];
	/** Données, `cases[ligne][colonne]` ; '' = case vide ; vide si masqué */
	cases: string[][];
	/** En-têtes de lignes proposés à l'élève (attendus et autres), dans l'ordre alphabétique */
	choixLignes: string[];
	/** En-têtes de colonnes proposés, dans l'ordre alphabétique */
	choixColonnes: string[];
	/** Données proposées pour les cases (sans doublon), dans l'ordre alphabétique */
	donnees: string[];
	/** `construire: oui` : l'élève construit le tableau (une case de réponse) */
	construire: boolean;
	/** `griser:` : l'élève grise les lignes et colonnes inutiles (`griser: ?` dans l'énoncé masqué) */
	griser: boolean;
	/** Lignes à griser (en-têtes de `lignes`, écrits comme l'auteur) ; vide si masqué */
	lignesGrises: string[];
	/** Colonnes à griser (en-têtes de `colonnes`) ; vide si masqué */
	colonnesGrises: string[];
	/** `solution: oui` : le tableau attendu montré (corrigé imprimé, cours) */
	solution: boolean;
	/** Énoncé masqué d'une évaluation : les choix seulement, sans le tableau attendu */
	masque: boolean;
}

// ============================================================================
// NŒUD
// ============================================================================

/** Message situé, à destination de l'AUTEUR (jamais montré à l'élève) */
export interface EchiquierIssue {
	message: string;
	/** Ligne du bloc, 1 = première ligne après ```echiquier */
	line?: number;
}

export interface EchiquierNode extends BaseNode {
	type: 'echiquier';
	/** Texte du bloc, sans les clôtures (aller-retour de l'éditeur riche) */
	source: string;
	/** null si le bloc est en erreur */
	spec: EchiquierSpec | null;
	errors: EchiquierIssue[];
	/** Sa case, posée par le générateur (`case: N`), question seulement */
	caseIndex?: number;
}

export interface EchiquierBlockRange {
	startIndex: number;
	endIndex: number;
}
