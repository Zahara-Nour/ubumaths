/**
 * Simulacre des numéros d'une déclinaison, pour les tests de routes à base simulée
 * ================================================================================
 *
 * Une fiche sans déclinaison ni exclusion (le cas de toutes les fiches d'avant l'ADR 0050) : toutes
 * les lignes sont dans la déclinaison de l'affectation, et aucun numéro n'est posé, donc la copie se
 * numérote par son rang, comme avant. Les fonctions pures (`keepTrackLines`, `withTrackLabels`)
 * restent les vraies.
 *
 * Usage :
 *
 * ```ts
 * vi.mock('#lib/server/worksheets/track-labels.ts', async (importOriginal) =>
 * 	(await import('#lib/server/worksheets/__tests__/track-labels-mock.ts')).allLinesInTrack(
 * 		await importOriginal()
 * 	)
 * );
 * ```
 */

import type * as TrackLabelsModule from '../track-labels.ts';

/** Toutes les lignes, sans numéro */
class AllLines extends Map<string, string> {
	override has(): boolean {
		return true;
	}
}

export const ALL_LINES: TrackLabelsModule.TrackLabels = new AllLines();

export function allLinesInTrack(actual: typeof TrackLabelsModule): typeof TrackLabelsModule {
	return {
		...actual,
		fetchTrackLabels: async () => ALL_LINES,
		fetchStudentTrackLabels: async () => ALL_LINES
	};
}
