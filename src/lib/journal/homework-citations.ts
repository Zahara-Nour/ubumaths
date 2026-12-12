/**
 * Les fiches citées par un travail à faire (ADR 0053, « Fiche citée »)
 * ====================================================================
 *
 * Une ligne du cahier de texte qui cite une fiche met cette fiche dans
 * « Mon travail ». Son « fait » dépend de ce que la ligne contient :
 *
 * - elle ne fait QUE citer des fiches → « fait » automatique, quand l'élève a
 *   positionné les exercices de sa fiche (point 4) ;
 * - elle contient aussi du texte (« Finir … », « + exercices 12 et 13 p. 45 »)
 *   → l'élève coche lui-même, la carte montre l'avancement (points 5 et 8).
 *
 * Une seule définition de « ne fait que citer », lue par « Mon travail » de
 * l'élève comme par le compte du prof : les deux ne peuvent pas diverger.
 *
 * Fonctions pures, sans base.
 *
 * @module journal/homework-citations
 */

import { extractResourceReferences, REFERENCE_REGEX } from '#lib/resources/references.ts';
import { parseExerciseSelection } from '#lib/resources/exercise-selection.ts';

// ============================================================================
// TYPES
// ============================================================================

/** Une fiche citée par une ligne. */
export interface CitedWorksheet {
	worksheetId: string;
	/**
	 * Numéros d'exercices désignés (`#3,5-7`), triés ; `null` : toute la fiche
	 * (une citation sans sélection l'emporte sur les sélections).
	 */
	numbers: number[] | null;
}

// ============================================================================
// CONSTANTS
// ============================================================================

/** Ressource qui n'est pas du travail : la pastille de programme. */
const POINT_KIND = 'point';

/** Une lettre ou un chiffre, de toute langue : du texte que l'élève doit lire. */
const TEXT_CHARACTER = /[\p{L}\p{N}]/u;

// ============================================================================
// FUNCTIONS
// ============================================================================

/** Les fiches citées par le texte d'une ligne, dans l'ordre du texte, sans doublon. */
export function citedWorksheets(content: string | null | undefined): CitedWorksheet[] {
	const byId = new Map<string, number[] | null>();
	for (const reference of extractResourceReferences(content)) {
		if (reference.kind !== 'worksheet') continue;
		const numbers = parseExerciseSelection(reference.selection);
		const known = byId.get(reference.id);
		// Sans sélection (ou sélection illisible) : toute la fiche, qui l'emporte
		if (numbers.length === 0 || known === null) {
			byId.set(reference.id, null);
			continue;
		}
		byId.set(
			reference.id,
			[...new Set([...(known ?? []), ...numbers])].sort((a, b) => a - b)
		);
	}
	return [...byId].map(([worksheetId, numbers]) => ({ worksheetId, numbers }));
}

/**
 * La ligne ne fait-elle que citer des fiches ?
 *
 * Oui quand : elle cite au moins une fiche, aucune autre ressource (hors
 * pastilles de programme), et ce qui reste du texte, références retirées, n'a
 * ni lettre ni chiffre (ponctuation, puces, espaces seulement).
 */
export function isCitationOnly(content: string | null | undefined): boolean {
	if (!content) return false;

	let citesWorksheet = false;
	for (const match of content.matchAll(REFERENCE_REGEX)) {
		const kind = match[1].toLowerCase();
		if (kind === POINT_KIND) continue;
		if (kind !== 'worksheet') return false;
		citesWorksheet = true;
	}
	if (!citesWorksheet) return false;

	return !TEXT_CHARACTER.test(content.replace(REFERENCE_REGEX, ''));
}
