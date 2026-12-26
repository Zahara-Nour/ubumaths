/**
 * Une question, telle que « Un souci ? » la joint au signalement
 * ==============================================================
 *
 * Importé par les cartes de question seulement : il tire la correction des réponses et mathAST,
 * que le bouton, présent sur toutes les pages, ne doit pas charger (`work-in-progress.svelte.ts`).
 */

import { readPythonAnswer } from '#lib/questions/python/python-answer.ts';
import { parseChoiceAnswer } from '#lib/questions/choice-case.ts';
import { isAnsweredAsChoice } from '#lib/questions/choice-from-errors.ts';
import { globalVerdictOf } from '#lib/questions/correction-card-verdict.ts';
import type { InstanceBlank, QuestionInstance } from '#lib/questions/types.ts';
import type { CorrectedDetail } from '#lib/types/evaluation-attempt.ts';
import {
	MAX_WORK_ANSWER_CHARS,
	type QuestionSource,
	type WorkCorrection,
	type WorkInProgress
} from '#lib/types/bug-reports.ts';
import { boundedAnswer } from './work-in-progress.svelte.ts';

// Functions

/** Case telle qu'on la relira : texte des choix cochés, code sans son emballage */
function readableValue(value: string, blank: InstanceBlank | undefined): string {
	if (blank?.choice) {
		const { choices } = blank.choice;
		const picked = parseChoiceAnswer(value, choices.length);
		return picked ? picked.map((index) => choices[index]).join(' ; ') : value;
	}
	return readPythonAnswer(value)?.code ?? value;
}

/** Verdict détaillé tel que la carte l'a montré : global, puis case par case s'il est connu */
function shownVerdict(detail: CorrectedDetail): Pick<WorkCorrection, 'verdict' | 'cases'> {
	const verdict = globalVerdictOf(detail.status).kind;
	if ('unavailable' in detail || detail.blanks.length === 0) return { verdict };
	return {
		verdict,
		cases: detail.blanks.map((blank) =>
			blank.ungraded ? 'ungraded' : globalVerdictOf(blank.status).kind
		)
	};
}

function readableCases(instance: QuestionInstance, values: string[]): string[] {
	return boundedAnswer(
		values.map((value, index) => readableValue(value, instance.blanks?.[index]))
	);
}

/** Correction affichée ; `detail` : son verdict, si l'élève avait répondu */
function correctionOf(instance: QuestionInstance, detail?: CorrectedDetail): WorkCorrection {
	const expected = readableCases(
		instance,
		(instance.blanks ?? []).map((blank) => blank.expectedAnswer ?? '')
	);
	return {
		...(expected.some((value) => value !== '') && { expected }),
		...(detail && shownVerdict(detail))
	};
}

/**
 * Question affichée ; `values` : ses cases, si l'élève a commencé à répondre. ⚠️ Seulement SA
 * réponse : jamais celle d'un élève dont on regarde la copie.
 */
export function questionWork(
	instance: QuestionInstance,
	values?: string[],
	shown: {
		source?: QuestionSource;
		/** La correction est à l'écran, avec ce verdict si l'élève a répondu */
		correction?: { detail?: CorrectedDetail };
	} = {}
): WorkInProgress {
	const answer = values && readableCases(instance, values);
	// Coupée, une réponse brute ne se rejouerait pas : tout ou rien
	const replayable = values && values.join('').length <= MAX_WORK_ANSWER_CHARS;
	return {
		kind: 'question',
		// Contrôle, Grand Prix, Czar : le serveur cache le modèle, l'énoncé dit la question
		...(instance.templateId
			? { id: instance.templateId }
			: { statement: instance.statement.slice(0, 500) }),
		...(instance.title && { title: instance.title.slice(0, 200) }),
		...(instance.seed !== undefined && { seed: instance.seed }),
		...(instance.selectedVariationIndex !== undefined && {
			variation: instance.selectedVariationIndex
		}),
		...(isAnsweredAsChoice(instance) && { asChoice: true as const }),
		...(answer && { answer }),
		...(replayable && { values: [...values] }),
		...(shown.correction && { correction: correctionOf(instance, shown.correction.detail) }),
		...(shown.source && { source: { ...shown.source } })
	};
}
