/**
 * Bloc ```schema-barres — types
 * =============================
 *
 * Schéma en barres (pré-algèbre, 6e ; CM1-063, CM2-066) : des barres l'une sous
 * l'autre, découpées en segments dont la longueur est écrite par le prof, avec
 * accolades (phase 0 : `docs/archive/wip/schema-barres-progress.md`). Nombres à écrire
 * par l'élève (outil n° 32) : `?12` = valeur cachée, une case de réponse (12) ; `?` seul
 * = l'inconnue, dessinée « ? » ; `??` = valeur cachée masquée (énoncé d'évaluation).
 *
 * ```schema-barres
 * Or : ? (4) ; 70 (2)
 * Argent : ? (4)
 * Bronze : ? (2,5) ; -80 (1,5)
 * total : 320 €
 * ```
 *
 * Le nœud porte les barres ; le dessin est calculé par
 * `utils/schema-barres-scene.ts`, partagé écran / PDF.
 *
 * @module ubumark/types/schema-barres
 */

import type { BaseNode } from './ast';

// ============================================================================
// VALEURS
// ============================================================================

/** Nombre de barres d'un schéma */
export const SCHEMA_BARRES_BARS = { min: 1, max: 6 } as const;

/** Nombre de segments d'une barre */
export const SCHEMA_BARRES_SEGMENTS = { min: 1, max: 12 } as const;

/** Longueur d'un segment, en unités */
export const SCHEMA_BARRES_LENGTH = { min: 0.1, max: 50 } as const;

/** Nombre de valeurs cachées (cases) d'un schéma */
export const SCHEMA_BARRES_CASES = { max: 8 } as const;

/** Message à l'élève (et dans le PDF) pour un bloc en erreur */
export const SCHEMA_BARRES_UNAVAILABLE = 'Schéma en barres indisponible';

// ============================================================================
// NŒUD
// ============================================================================

/**
 * Valeur cachée d'un texte du schéma (outil n° 32) : `?12 €` → { value: '12', after: ' €' }.
 * Le texte affiché rempli (`label`, `brace`, `total`) reste `value + after`.
 */
export interface SchemaBarresCase {
	/** Rang de la case dans le schéma, ordre de lecture (barres de haut en bas, parts de gauche à droite, accolade de la barre, puis total) */
	rank: number;
	/** Nombre attendu, tel qu'écrit (`2,5`, `1 000`) ; vide si masqué (`??`) */
	value: string;
	/** Texte écrit après la case (` €`), espace compris ; vide sinon */
	after: string;
}

export interface SchemaBarresSegment {
	/** Texte écrit au centre du segment (`?`, `70`, `70 €`), sans le signe `-` d'une partie manquante */
	label: string;
	/** Longueur en unités (1 par défaut) */
	length: number;
	/** Partie manquante : rectangle en pointillés, sans fond */
	missing: boolean;
	/** Valeur cachée (`?12`) : l'élève l'écrit */
	case?: SchemaBarresCase;
}

export interface SchemaBarresBar {
	/** Nom écrit à gauche (peut être vide) */
	name: string;
	segments: SchemaBarresSegment[];
	/** Texte de l'accolade sous la barre (`= 9 €`), sans le signe `=` */
	brace?: string;
	/**
	 * Segments couverts par l'accolade (rangs à partir de 0, inclus), écrits entre
	 * crochets : `? ; [? ; ?] = 48` → { from: 1, to: 2 }. Absent : toute la barre.
	 */
	braceSegments?: { from: number; to: number };
	/** Valeur cachée du texte de l'accolade (`= ?48`) */
	braceCase?: SchemaBarresCase;
}

export interface SchemaBarresSpec {
	bars: SchemaBarresBar[];
	/** Texte de l'accolade verticale à droite de toutes les barres (`total : 320 €`) */
	total?: string;
	/** Valeur cachée du total (`total : ?84`) */
	totalCase?: SchemaBarresCase;
	/** Valeurs cachées, rang par rang (vide : schéma sans case) */
	cases: string[];
}

export interface SchemaBarresNode extends BaseNode {
	type: 'schema-barres';
	/** Texte du bloc, sans les clôtures (aller-retour de l'éditeur riche) */
	source: string;
	/** null si le bloc est en erreur */
	spec: SchemaBarresSpec | null;
	/** Phrases pour l'AUTEUR (jamais montrées à l'élève), « Ligne N : … » */
	errors: string[];
	/** Première case de réponse (`case: N`, posée par le générateur ; question seulement) */
	caseIndex?: number;
	/** `solution: oui` : les valeurs cachées écrites (corrigé imprimé) */
	solution?: boolean;
}

export interface SchemaBarresBlockRange {
	startIndex: number;
	endIndex: number;
}
