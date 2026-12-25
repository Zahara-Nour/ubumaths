/**
 * Fin d'une série donnée par le prof (chantier `donner-serie`) : le passage terminé part au
 * serveur, qui met la série « faite » dans « Mon travail ».
 */
import { isCourseCard } from '#lib/questions/course-card.ts';
import type { TestResult } from '#lib/types/test.ts';
import { computeTestScore } from '#lib/utils/test-score.ts';

export interface SeriesRunPayload {
	runId: string;
	total: number;
	correct: number;
	missedTemplateIds: string[];
}

/** Ce qui part au serveur. Les cartes de cours, auto-évaluées, ne comptent pas. */
export function buildSeriesRun(result: TestResult, runId: string): SeriesRunPayload {
	const { gradedQuestions, correctAnswers } = computeTestScore(result.answers);
	const missed = result.answers.flatMap((answer) =>
		!answer.isCorrect && !isCourseCard(answer.instance) && answer.instance.templateId
			? [answer.instance.templateId]
			: []
	);
	return {
		runId,
		total: gradedQuestions,
		correct: correctAnswers,
		missedTemplateIds: [...new Set(missed)]
	};
}

/**
 * - `saved` : enregistré (ou déjà reçu) ;
 * - `gone` : la série n'est plus donnée à cet élève, renvoyer ne servirait à rien ;
 * - `retry` : panne ou réseau coupé, à renvoyer avec le même `runId`.
 */
export type SeriesRunOutcome = 'saved' | 'gone' | 'retry';

export async function sendSeriesRun(
	assignmentId: string,
	run: SeriesRunPayload
): Promise<SeriesRunOutcome> {
	try {
		const response = await fetch(`/api/series/dons/${assignmentId}/passages`, {
			method: 'POST',
			headers: { 'Content-Type': 'application/json' },
			body: JSON.stringify(run)
		});
		if (response.ok) return 'saved';
		return response.status === 403 || response.status === 404 ? 'gone' : 'retry';
	} catch {
		return 'retry';
	}
}
