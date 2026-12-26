/**
 * Lire la question d'un signalement : une ligne par case (réponse, attendu, verdict), pour la page
 * de l'admin et pour l'export.
 */

import type { WorkInProgress, WorkVerdict } from '#lib/types/bug-reports.ts';

// Types
export interface WorkCase {
	answer?: string;
	expected?: string;
	verdict?: string;
}

// Constantes
export const WORK_VERDICT_LABELS: Record<WorkVerdict, string> = {
	correct: 'juste',
	half: '½ point',
	incorrect: 'faux'
};

// Functions
export function workCases(work: WorkInProgress): WorkCase[] {
	const { answer = [], correction } = work;
	const expected = correction?.expected ?? [];
	const cases = correction?.cases ?? [];
	const count = Math.max(answer.length, expected.length);
	return Array.from({ length: count }, (_, index) => {
		const verdict = cases[index];
		return {
			...(answer[index] !== undefined && { answer: answer[index] }),
			...(expected[index] !== undefined && { expected: expected[index] }),
			...(verdict && {
				verdict: verdict === 'ungraded' ? 'non notée' : WORK_VERDICT_LABELS[verdict]
			})
		};
	});
}

/** La question peut-elle être rejouée ? Il faut son tirage, ou l'endroit où le serveur le garde. */
export function canReplay(work: WorkInProgress): boolean {
	return work.kind === 'question' && ((!!work.id && work.seed !== undefined) || !!work.source);
}
