/**
 * Ubumark Parser - Type Definitions
 * ==========================================
 *
 * Types for parser configuration, results, and internal structures.
 *
 * @module ubumark/types/parser
 */

// ============================================================================
// PARSE OPTIONS
// ============================================================================

/**
 * Options for markdown parsing
 */
export interface ParseOptions {
	/**
	 * Whether to parse math expressions ($...$ and $$...$$)
	 * @default true
	 */
	parseMath?: boolean;

	/**
	 * Whether to parse images
	 * @default true
	 */
	parseImages?: boolean;

	/**
	 * Whether to parse tables
	 * @default true
	 */
	parseTables?: boolean;

	/**
	 * Whether to preserve whitespace
	 * @default false
	 */
	preserveWhitespace?: boolean;

	/**
	 * Base URL for resolving relative image paths
	 * @default ''
	 */
	baseImageUrl?: string;

	/**
	 * Encadrés d'activité du cahier de texte (`> [!cours]`, `> [!exercices]`…) :
	 * lus seulement quand l'option est vraie ; sinon citation ordinaire, texte
	 * intact (décision de David du 2026-12-08 : ces mots ne valent que dans le
	 * cahier).
	 * @default false
	 */
	activityCallouts?: boolean;

	/**
	 * Pastilles de points du programme `[[point:…|…]]` (cahier de texte) : lues
	 * seulement quand l'option est vraie. Sinon le texte tapé reste visible :
	 * une pastille ne rend rien, et ailleurs (chat) elle cacherait du texte au
	 * prof qui modère (audit de la PR 3 du chantier `cahier-de-texte`).
	 * @default false
	 */
	curriculumPoints?: boolean;
}

// ============================================================================
// PARSE RESULT
// ============================================================================

/**
 * Result of a parse operation
 */
export type ParseResult<T> =
	| {
			success: true;
			data: T;
	  }
	| {
			success: false;
			error: string;
			details?: unknown;
	  };

// ============================================================================
// MATH PLACEHOLDER
// ============================================================================

/**
 * Math placeholder for extraction/replacement during parsing
 */
export interface MathPlaceholder {
	placeholder: string; // Unique placeholder string (e.g., "§M:0§")
	/** Math expression in its original syntax (LaTeX or custom) */
	expression: string;
	isBlock: boolean; // true for $$...$$ (block), false for $...$ (inline)
	/** Syntax used: 'latex' for $/$$ or 'custom' for ~/~~ */
	syntax: 'latex' | 'custom';
	/**
	 * Le texte exact remplacé, délimiteurs et espaces compris (Q62) — il peut
	 * contenir d'autres placeholders (`~~ … $$a$$ … ~~`), cf. `restoreRawMath`
	 */
	raw?: string;
	/** Position dans le morceau de texte extrait (hors blocs, Q60), pas dans tout le document */
	startIndex: number;
	endIndex: number;
}

// ============================================================================
// RENDER OPTIONS
// ============================================================================

/**
 * Options for web rendering
 */
export interface RenderOptions {
	/**
	 * Whether to show images
	 * @default true
	 */
	showImages?: boolean;

	/**
	 * Base URL for resolving relative image paths
	 */
	baseImageUrl?: string;

	/**
	 * Additional CSS classes for the container
	 */
	className?: string;

	/**
	 * Whether to use MathLive for math rendering
	 * @default true
	 */
	useMathLive?: boolean;
}
