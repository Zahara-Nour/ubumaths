/**
 * Simulacre de la vue de l'élève sur une affectation, pour les tests de routes à base simulée
 * ==========================================================================================
 *
 * L'élève atteint toute affectation demandée et en lit une version et une déclinaison fixes
 * (`MOCK_VIEW`) : les routes filtrent leurs lignes sur cette version, que la base simulée ignore.
 * Le guidage (celui de son groupe, ADR 0054) est `MOCK_GUIDANCE.level`, que le test règle.
 * Les vraies règles (ancien membre, Q30 ; groupes, Q8) sont prouvées par
 * `tests/integration/versions-fiche-ancien-membre.test.ts` et
 * `tests/integration/groupes-de-la-distribution.test.ts`.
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

/** Le guidage que lit l'élève, lu à chaque appel : le test le règle avant d'appeler la route */
export const MOCK_GUIDANCE = { level: 'guided' };

/** `view` : la version et la déclinaison lues (celles du décor quand le code les recoupe) */
export function reachesEveryAssignment(view: AssignmentTrack = MOCK_VIEW): typeof ViewModule {
	const read = () => ({ ...view, guidance_level: MOCK_GUIDANCE.level });
	return {
		fetchStudentAssignmentViews: async (_supabase, ids) => new Map(ids.map((id) => [id, read()])),
		fetchStudentAssignmentView: async () => read()
	};
}
