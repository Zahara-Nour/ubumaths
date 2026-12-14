/**
 * Les fiches citées par un travail à faire (ADR 0053, « Fiche citée »)
 * ====================================================================
 *
 * Une ligne du cahier de texte qui cite une fiche, un exercice Blocs ou un contrôle met ce
 * contenu dans « Mon travail ». Son « fait » dépend de ce que la ligne contient :
 *
 * - elle ne fait QUE citer des fiches, des exercices Blocs, des contrôles, des exercices → « fait »
 *   automatique, quand l'élève a positionné les exercices de sa fiche (point 4), réussi
 *   chaque exercice Blocs (mon-travail PR 4), terminé une tentative de chaque contrôle
 *   (mon-travail PR 6), marqué chaque exercice « complété » (mon-travail PR 8), réussi chaque
 *   exercice Python (mon-travail PR 9) et réussi chaque modèle de chaque série depuis la séance
 *   (mon-travail PR 10) ;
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

/** Les contenus dont le site sait dire « fait » : une ligne qui ne cite qu'eux est automatique. */
const TRACKED_KINDS: ReadonlySet<string> = new Set([
	'worksheet',
	'blockly_exercise',
	'assessment',
	'exercise',
	'python_exercise',
	'series'
]);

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

/** Les exercices Blocs cités par le texte d'une ligne (id en minuscules), dans l'ordre, sans doublon. */
export function citedBlocklyExercises(content: string | null | undefined): string[] {
	const ids = new Set<string>();
	for (const reference of extractResourceReferences(content)) {
		if (reference.kind === 'blockly_exercise') ids.add(reference.id.toLowerCase());
	}
	return [...ids];
}

/** Les contrôles cités par le texte d'une ligne (id d'évaluation en minuscules), dans l'ordre, sans doublon. */
export function citedAssessments(content: string | null | undefined): string[] {
	const ids = new Set<string>();
	for (const reference of extractResourceReferences(content)) {
		if (reference.kind === 'assessment') ids.add(reference.id.toLowerCase());
	}
	return [...ids];
}

/** Les exercices cités par le texte d'une ligne (id en minuscules), dans l'ordre, sans doublon. */
export function citedExercises(content: string | null | undefined): string[] {
	const ids = new Set<string>();
	for (const reference of extractResourceReferences(content)) {
		if (reference.kind === 'exercise') ids.add(reference.id.toLowerCase());
	}
	return [...ids];
}

/** Les exercices Python cités par le texte d'une ligne (id en minuscules), dans l'ordre, sans doublon. */
export function citedPythonExercises(content: string | null | undefined): string[] {
	const ids = new Set<string>();
	for (const reference of extractResourceReferences(content)) {
		if (reference.kind === 'python_exercise') ids.add(reference.id.toLowerCase());
	}
	return [...ids];
}

/** Les séries citées par le texte d'une ligne (id en minuscules), dans l'ordre, sans doublon. */
export function citedSeries(content: string | null | undefined): string[] {
	const ids = new Set<string>();
	for (const reference of extractResourceReferences(content)) {
		if (reference.kind === 'series') ids.add(reference.id.toLowerCase());
	}
	return [...ids];
}

/**
 * Les constructions citées par le texte d'une ligne (id en minuscules), dans l'ordre, sans doublon.
 * Une construction n'est PAS un contenu suivi (aucune trace de l'élève, mon-travail PR 11) : la
 * ligne qui la cite garde la coche de l'élève.
 */
export function citedConstructions(content: string | null | undefined): string[] {
	const ids = new Set<string>();
	for (const reference of extractResourceReferences(content)) {
		if (reference.kind === 'construction') ids.add(reference.id.toLowerCase());
	}
	return [...ids];
}

/**
 * La ligne ne fait-elle que citer des fiches, des exercices Blocs, des contrôles, des exercices,
 * des exercices Python et des séries ?
 *
 * Oui quand : elle cite au moins l'un d'eux, aucune autre ressource (hors
 * pastilles de programme), et ce qui reste du texte, références retirées, n'a
 * ni lettre ni chiffre (ponctuation, puces, espaces seulement).
 */
export function isCitationOnly(content: string | null | undefined): boolean {
	if (!content) return false;

	let citesTracked = false;
	for (const match of content.matchAll(REFERENCE_REGEX)) {
		const kind = match[1].toLowerCase();
		if (kind === POINT_KIND) continue;
		if (!TRACKED_KINDS.has(kind)) return false;
		citesTracked = true;
	}
	if (!citesTracked) return false;

	return !TEXT_CHARACTER.test(content.replace(REFERENCE_REGEX, ''));
}
