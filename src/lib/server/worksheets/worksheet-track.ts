/**
 * Déclinaisons d'une fiche (ADR 0050, points 8 à 13) : laquelle désigner.
 *
 * Une fiche a une déclinaison PRINCIPALE, sans nom, créée avec elle (base de données), et d'autres
 * nommées par le prof. Une ligne est dans toutes les déclinaisons sauf celles d'où elle est exclue
 * (`worksheet_exercise_track_exclusions`). Une affectation désigne une déclinaison
 * (`worksheet_assignments.worksheet_track_id`) : la principale par défaut, une autre si le prof la
 * choisit (point 11, Q31).
 *
 * Lectures soumises à la RLS de l'appelant : un élève ne lit aucune déclinaison (le nom peut
 * nommer un élève, D6) ; ces fonctions sont pour le prof et l'admin.
 *
 * @module server/worksheets/worksheet-track
 */

import { error } from '@sveltejs/kit';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('server/worksheets/worksheet-track');

type Sb = App.Locals['supabase'];

/** La déclinaison principale d'une fiche. `null` : illisible (l'appelant refuse d'affecter). */
export async function mainWorksheetTrackId(
	supabase: Sb,
	worksheetId: string
): Promise<string | null> {
	const { data, error } = await supabase
		.from('worksheet_tracks')
		.select('id')
		.eq('worksheet_id', worksheetId)
		.eq('is_main', true)
		.maybeSingle();
	if (error) {
		logger.error('[worksheet-track] déclinaison principale illisible:', error);
		return null;
	}
	return data?.id ?? null;
}

/**
 * La déclinaison demandée pour une affectation : une déclinaison de CETTE fiche (B14), sinon 400.
 * Vérifiée avant toute écriture ; la clé composée de la base la refuserait aussi, mais trop tard
 * pour un message lisible (et après l'écriture des classes et des élèves au PATCH).
 */
export async function assertAssignableWorksheetTrack(
	supabase: Sb,
	worksheetId: string,
	trackId: string
): Promise<void> {
	const { data, error: readError } = await supabase
		.from('worksheet_tracks')
		.select('id')
		.eq('id', trackId)
		.eq('worksheet_id', worksheetId)
		.maybeSingle();
	if (readError) {
		logger.error('[worksheet-track] déclinaison illisible:', readError);
		throw error(500, 'Impossible de lire la déclinaison');
	}
	if (!data) throw error(400, 'Cette déclinaison n’est pas une déclinaison de la fiche');
}
