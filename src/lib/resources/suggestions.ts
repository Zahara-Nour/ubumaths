/**
 * Suggestions du sélecteur `[[` avant toute frappe
 * ================================================
 *
 * Ce que la page d'une séance fournit à l'éditeur pour qu'il propose quelque
 * chose dès `[[`, sans requête réseau :
 *
 *   - les CHAPITRES de la classe, chacun avec les exercices et fiches qui lui
 *     sont rattachés : l'éditeur ne montre que ceux des chapitres cités dans le
 *     texte (« le chapitre se cite en tête de séance », David, 2026-12-08), et
 *     la liste des chapitres tant qu'aucun n'est cité ;
 *   - les ressources citées dans les DERNIÈRES séances de la classe, de la plus
 *     récente à la plus ancienne.
 *
 * Module PUR, partagé : le serveur le remplit, l'extension le lit.
 *
 * @module resources/suggestions
 */

import type { ResourceKind } from './kinds';
import { extractResourceReferences, type ResourceReference } from './references';

// ============================================================================
// TYPES
// ============================================================================

/** Une ressource proposée, sous la forme d'une ligne de recherche. */
export interface SuggestedResource {
	kind: ResourceKind;
	id: string;
	title: string;
	subtitle: string | null;
}

export interface ChapterSuggestions {
	chapterId: string;
	title: string;
	items: SuggestedResource[];
}

export interface ResourceSuggestions {
	/** Chapitres de la classe, dans l'ordre du cours. */
	chapters: ChapterSuggestions[];
	/** Références des dernières séances, la plus récente d'abord, sans doublon. */
	recent: ResourceReference[];
}

// ============================================================================
// CONSTANTES
// ============================================================================

/** Au-delà, la liste ne se lit plus : on retrouve le reste en tapant. */
export const MAX_RECENT_REFERENCES = 12;

// ============================================================================
// FONCTIONS
// ============================================================================

/**
 * Les références citées dans des séances, de la plus récente à la plus ancienne.
 *
 * `contents` arrive DÉJÀ trié, séance la plus récente d'abord. Une ressource
 * citée dans plusieurs séances garde sa place la plus récente ; une même fiche
 * citée avec deux sélections différentes reste deux références (ce sont deux
 * choses différentes, comme pour la couverture).
 */
export function recentReferences(
	contents: readonly (string | null | undefined)[],
	max = MAX_RECENT_REFERENCES
): ResourceReference[] {
	const seen = new Set<string>();
	const recent: ResourceReference[] = [];

	for (const content of contents) {
		for (const reference of extractResourceReferences(content)) {
			const key = referenceKey(reference);
			if (seen.has(key)) continue;
			seen.add(key);
			recent.push(reference);
			if (recent.length >= max) return recent;
		}
	}
	return recent;
}

/** Identifiants des chapitres cités dans un texte, dans l'ordre du texte. */
export function citedChapterIds(text: string): string[] {
	// Un `Set` : un chapitre cité deux fois (avec et sans `#…`) n'est qu'un chapitre.
	const ids = extractResourceReferences(text)
		.filter((reference) => reference.kind === 'chapter')
		.map((reference) => reference.id);
	return [...new Set(ids)];
}

export function referenceKey(reference: ResourceReference): string {
	return `${reference.kind}:${reference.id}${reference.selection ? `#${reference.selection}` : ''}`;
}
