/**
 * Simulacre de la vue de l'élève sur une affectation, pour les tests de routes à base simulée
 * ==========================================================================================
 *
 * L'élève atteint toute affectation demandée et en lit une version et une déclinaison fixes
 * (`MOCK_VIEW`) : les routes filtrent leurs lignes sur cette version, que la base simulée ignore.
 * La vraie règle (ancien membre, Q30) est prouvée par
 * `tests/integration/versions-fiche-ancien-membre.test.ts`.
 *
 * Usage :
 *
 * ```ts
 * vi.mock('#lib/server/worksheets/student-assignment-view.ts', async () =>
 * 	(await import('#lib/server/worksheets/__tests__/student-assignment-view-mock.ts')).reachesEveryAssignment()
 * );
 * ```
 */

import type * as ViewModule from '../student-assignment-view.ts';
import type { AssignmentTrack } from '../track-labels.ts';

export const MOCK_VIEW: AssignmentTrack = {
	worksheet_version_id: 'version-de-la-vue',
	worksheet_track_id: 'declinaison-de-la-vue'
};

/** `view` : la version et la déclinaison lues (celles du décor quand le code les recoupe) */
export function reachesEveryAssignment(view: AssignmentTrack = MOCK_VIEW): typeof ViewModule {
	return {
		fetchStudentAssignmentViews: async (_supabase, ids) => new Map(ids.map((id) => [id, view])),
		fetchStudentAssignmentView: async () => view
	};
}
