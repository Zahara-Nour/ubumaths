/**
 * Les constructions citées par les travaux à faire (ADR 0053 ; mon-travail PR 11)
 * ===============================================================================
 *
 * Une ligne du cahier qui cite une construction (`[[construction:…]]`) la met dans « Mon
 * travail » avec l'échéance de la ligne. Rien n'est suivi (aucune trace de l'élève : la
 * construction n'est pas un contenu « suivi », la ligne garde la coche) ; on ne lit que
 * l'ouverture :
 *
 * - **Ouverte** : la construction est publiée. L'élève ne lit pas la table : il passe par la
 *   fonction `get_public_constructions`, qui ne rend que les publiées (sans le script). Le lien
 *   de la carte ne mène donc jamais à une 404.
 * - **Pas disponible** : brouillon, effacée ou illisible : titre sans lien (référence inerte).
 *
 * Aucun pouvoir nouveau : cette fonction est déjà ouverte à tous, visiteurs compris.
 *
 * @module server/journal-homework-constructions
 */

import { resolve } from '$app/paths';
import { citedConstructions } from '#lib/journal/homework-citations.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

// ============================================================================
// TYPES
// ============================================================================

type Sb = App.Locals['supabase'];

/** Ce que « Mon travail » de l'élève sait des constructions citées par une ligne. */
export interface StudentHomeworkConstructions {
	/** Où mène chaque construction citée (id en minuscules) ; `null` : pas publiée. */
	links: Record<string, string | null>;
	/** Une construction citée au moins n'est pas disponible. */
	notOpen: boolean;
}

/** Une ligne du cahier vue par l'élève, ce qu'il faut pour ses constructions. */
export interface StudentHomeworkConstructionLine {
	homeworkId: string;
	content: string;
}

// ============================================================================
// CONSTANTS
// ============================================================================

const logger = createServerLogger('server/journal-homework-constructions');

// ============================================================================
// FUNCTIONS
// ============================================================================

/** L'adresse d'une construction (la même pour tous les rôles). */
function constructionPath(constructionId: string): string {
	return resolve('/(public)/constructions/[id]', { id: constructionId });
}

/**
 * Pour l'élève connecté : où mène chaque construction citée par ces lignes.
 *
 * Les lignes sans construction citée sont absentes. Échec de lecture : journalisé, carte rendue
 * sans ces informations (« Mon travail » reste utilisable).
 */
export async function readStudentHomeworkConstructions(
	supabase: Sb,
	lines: readonly StudentHomeworkConstructionLine[]
): Promise<Map<string, StudentHomeworkConstructions>> {
	const out = new Map<string, StudentHomeworkConstructions>();
	const cited = lines.map((line) => ({ line, ids: citedConstructions(line.content) }));
	if (cited.every((c) => c.ids.length === 0)) return out;

	const { data, error } = await supabase.rpc('get_public_constructions');
	if (error) {
		logger.error('[construction citée] Constructions publiées illisibles :', error.message);
		return out;
	}
	const openIds = new Set((data ?? []).map((row) => row.id.toLowerCase()));

	for (const { line, ids } of cited) {
		if (ids.length === 0) continue;
		const entry: StudentHomeworkConstructions = { links: {}, notOpen: false };
		for (const id of ids) {
			const open = openIds.has(id);
			entry.links[id] = open ? constructionPath(id) : null;
			if (!open) entry.notOpen = true;
		}
		out.set(line.homeworkId, entry);
	}
	return out;
}
