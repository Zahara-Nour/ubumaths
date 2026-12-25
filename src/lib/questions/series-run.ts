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

/** `true` : enregistré (ou déjà reçu). `false` : à renvoyer, avec le même `runId`. */
export async function sendSeriesRun(assignmentId: string, run: SeriesRunPayload): Promise<boolean> {
	try {
		const response = await fetch(`/api/series/dons/${assignmentId}/passages`, {
			method: 'POST',
			headers: { 'Content-Type': 'application/json' },
			body: JSON.stringify(run)
		});
		return response.ok;
	} catch {
		return false;
	}
}
