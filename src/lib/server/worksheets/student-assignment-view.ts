/**
 * Ce que l'élève lit d'une affectation (ADR 0050, point 3, Q30)
 * =============================================================
 *
 * Un élève de la classe, ou nommé, lit la version ACTUELLE de l'affectation, et la déclinaison et
 * le niveau de guidage de SON groupe (ADR 0054), sinon ceux de l'affectation (le reste de la
 * classe). Un ancien membre (parti de la classe) lit la version du jour de son départ, même si le
 * prof a passé l'affectation à une autre version ensuite ; départ de date inconnue : la première ;
 * et le réglage de son groupe à ce départ (Q8). La base en décide (`student_assignment_views`) :
 * une route de l'élève ne lit jamais `worksheet_assignments.worksheet_version_id`,
 * `worksheet_track_id` ni `guidance_level` pour choisir ce qu'elle montre. Aucun nom ni
 * identifiant de groupe n'en sort.
 *
 * @module server/worksheets/student-assignment-view
 */

import { error } from '@sveltejs/kit';
import { createServerLogger } from '#lib/utils/logger.ts';
import type { AssignmentTrack } from './track-labels.ts';

const logger = createServerLogger('server/worksheets/student-assignment-view');

type Sb = App.Locals['supabase'];

/** Plafond de la fonction en base */
const MAX_ASSIGNMENTS = 500;

/** Ce que l'élève lit d'une affectation : version, déclinaison et guidage (de son groupe) */
export interface StudentAssignmentView extends AssignmentTrack {
	guidance_level: string;
}

/**
 * La version, la déclinaison et le guidage que l'élève connecté lit pour chacune des affectations
 * données.
 * Une affectation qu'il n'atteint pas est absente de la carte. Lecture en échec : 500 (mieux vaut
 * une erreur qu'une copie de la mauvaise version).
 */
export async function fetchStudentAssignmentViews(
	supabase: Sb,
	assignmentIds: readonly string[]
): Promise<ReadonlyMap<string, StudentAssignmentView>> {
	const ids = [...new Set(assignmentIds)];
	const views = new Map<string, StudentAssignmentView>();
	for (let start = 0; start < ids.length; start += MAX_ASSIGNMENTS) {
		const { data, error: readError } = await supabase.rpc('student_assignment_views', {
			p_assignment_ids: ids.slice(start, start + MAX_ASSIGNMENTS)
		});
		if (readError) {
			logger.error('[student-assignment-view] vues illisibles:', readError);
			throw error(500, 'Impossible de charger les fiches');
		}
		for (const row of data ?? []) {
			views.set(row.assignment_id, {
				worksheet_version_id: row.worksheet_version_id,
				worksheet_track_id: row.worksheet_track_id,
				guidance_level: row.guidance_level
			});
		}
	}
	return views;
}

/** La vue d'une seule affectation ; `null` si l'élève ne l'atteint pas */
export async function fetchStudentAssignmentView(
	supabase: Sb,
	assignmentId: string
): Promise<StudentAssignmentView | null> {
	return (await fetchStudentAssignmentViews(supabase, [assignmentId])).get(assignmentId) ?? null;
}
