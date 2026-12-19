/**
 * Sujets d'évaluation cachés — côté serveur, pour l'élève avec compte
 * ===================================================================
 *
 * L'élève lit ses séances sous la RLS : le texte brut lui arrive avec les
 * références aux sujets. Avant l'envoi, on retire celles des sujets encore
 * cachés. L'heure dépend des séances des AUTRES classes, que l'élève ne lit
 * pas : la base la calcule (`hidden_assessment_worksheets`, SECURITY DEFINER).
 *
 * Le lien public, lui, est masqué EN BASE (`get_class_journal_by_share_token`).
 *
 * @module server/journal-assessments
 */

import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import {
	citedWorksheetIds,
	stripAllWorksheetReferences,
	stripWorksheetReferences
} from '#lib/resources/assessment-subjects.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('server/journal-assessments');

/** Même borne que la fonction SQL. */
const MAX_IDS_PER_CALL = 500;

/** Retire d'un texte ce que l'élève ne doit pas encore voir. */
export type AssessmentMask = (content: string) => string;

/**
 * Le masque à appliquer aux textes donnés (séances et travaux d'une page).
 *
 * Échec de lecture → TOUTES les références à des fiches sont retirées : un
 * lien manquant se rattrape, un sujet montré avant l'évaluation non.
 */
export async function assessmentMaskFor(
	supabase: SupabaseClient<Database>,
	contents: (string | null | undefined)[]
): Promise<AssessmentMask> {
	const ids = citedWorksheetIds(...contents);
	if (ids.length === 0) return (content) => content;

	const hidden = new Set<string>();
	for (let start = 0; start < ids.length; start += MAX_IDS_PER_CALL) {
		const { data, error } = await supabase.rpc('hidden_assessment_worksheets', {
			p_ids: ids.slice(start, start + MAX_IDS_PER_CALL)
		});
		if (error || !Array.isArray(data)) {
			logger.error('[journal-assessments] sujets illisibles:', error?.message);
			return stripAllWorksheetReferences;
		}
		for (const id of data) hidden.add(String(id).toLowerCase());
	}

	return (content) => stripWorksheetReferences(content, hidden);
}

/** Message de refus d'une fiche encore sujet d'une évaluation à venir (L188). */
export const UNRELEASED_ASSESSMENT_REFUSAL =
	'Cette fiche est le sujet d’une évaluation pas encore passée : elle pourra être ouverte après.';

/** Refus d'une distribution : le message est montrable au professeur tel quel (L191). */
export class UnreleasedAssessmentError extends Error {
	constructor() {
		super(UNRELEASED_ASSESSMENT_REFUSAL);
		this.name = 'UnreleasedAssessmentError';
	}
}

/**
 * La fiche est-elle le sujet d'un encadré Évaluation pas encore passé, dans
 * n'importe quelle classe (L188) ?
 *
 * Réservée au prof et à l'admin (`is_unreleased_assessment_worksheet`, booléen
 * seul). Lecture en échec → exception : l'appelant refuse d'ouvrir plutôt que
 * de montrer un sujet avant l'heure.
 */
export async function isUnreleasedAssessmentWorksheet(
	supabase: SupabaseClient<Database>,
	worksheetId: string
): Promise<boolean> {
	const { data, error } = await supabase.rpc('is_unreleased_assessment_worksheet', {
		p_worksheet_id: worksheetId
	});
	if (error || typeof data !== 'boolean') {
		logger.error('[journal-assessments] sujet illisible:', error?.message);
		throw new Error('Sujet d’évaluation illisible');
	}
	return data;
}
