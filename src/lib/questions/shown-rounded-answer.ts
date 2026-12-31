/**
 * Bonne réponse montrée d'une case à arrondir
 * ===========================================
 *
 * L'attendu d'une case à arrondir (`precision` decimal / significant) peut être la
 * valeur EXACTE (972/3125) : le juge arrondit lui-même, et refuse cette valeur à
 * l'élève. La réponse montrée (correction, corrigé d'une fiche) est donc l'arrondi
 * demandé, zéros utiles compris (décision de David, 2026-12-31, écart V435 ; même
 * règle que le QCM depuis le 2026-11-22).
 *
 * Le juge de la case décide : l'arrondi ne remplace l'attendu que s'il est MIEUX
 * jugé (une forme exigée, notation scientifique par exemple, reste donc telle que
 * l'auteur l'a écrite). Un attendu en pourcentage ou avec une unité n'est pas touché.
 *
 * @module questions/shown-rounded-answer
 */

import { evaluateExpression } from '#lib/math/index.ts';
import { validateAnswerDetailed } from '#lib/utils/answer-validator.ts';
import { MIN_DIGITS_FOR_GROUPING } from '#lib/mathAST/digit-grouping.ts';
import { withDigitGrouping } from '#lib/utils/french-math.ts';
import { isRounding, roundedWriting } from './rounding';
import type { InstanceBlank, QuestionInstance, ValidationStatus } from './types';

// Constantes

/** `12,3 %` vaut 0,123 (arrondi au dixième : 0,1) ; une grandeur perdrait son unité */
const PERCENT_OR_UNIT = /%|\\unit|\\text|\\mathrm/;

// Functions

/** Rang d'un verdict : juste, juste avec réserve, le reste */
function rankOf(status: ValidationStatus | undefined): number {
	if (status === 'correct') return 2;
	return status === 'unoptimal_form' ? 1 : 0;
}

/** Verdict de cette écriture, comme si l'élève l'avait tapée dans la case (seule) */
function judgedRank(writing: string, blank: InstanceBlank, instance: QuestionInstance): number {
	const grouped = withDigitGrouping(writing, MIN_DIGITS_FOR_GROUPING);
	const alone: QuestionInstance = { ...instance, blanks: [blank] };
	return rankOf(
		validateAnswerDetailed(alone, { values: [grouped], latex: [grouped] }).blanks[0]?.status
	);
}

/** L'arrondi à montrer, `null` si l'attendu de l'auteur se montre tel quel */
function roundedAnswer(blank: InstanceBlank, instance: QuestionInstance): string | null {
	if (blank.type !== 'math' || blank.answerKind !== undefined || blank.construire !== undefined) {
		return null;
	}
	if (!blank.precision || !isRounding(blank.precision)) return null;
	if (blank.unit?.expected || PERCENT_OR_UNIT.test(blank.expectedAnswer)) return null;
	try {
		const value = evaluateExpression(blank.expectedAnswer);
		if (typeof value !== 'number' || !Number.isFinite(value)) return null;
		const writing = roundedWriting(value, blank.precision);
		const current = blank.expectedAnswerLatex ?? blank.expectedAnswer;
		if (writing === current) return null;
		return judgedRank(writing, blank, instance) > judgedRank(current, blank, instance)
			? writing
			: null;
	} catch {
		// Attendu que le calcul ne sait pas lire (pas une valeur : unité, lettre…)
		return null;
	}
}

/**
 * La question tirée, ses cases à arrondir montrant l'arrondi (`expectedAnswerLatex`).
 * `expectedAnswer`, que lit le juge, ne change pas. La question reçue n'est pas modifiée.
 */
export function withShownRoundedAnswers(instance: QuestionInstance): QuestionInstance {
	const { blanks } = instance;
	if (!blanks?.some((blank) => blank?.precision && isRounding(blank.precision))) return instance;
	return {
		...instance,
		blanks: blanks.map((blank) => {
			const rounded = blank ? roundedAnswer(blank, instance) : null;
			if (rounded === null) return blank;
			return {
				...blank,
				expectedAnswerLatex: rounded,
				exactAnswerLatex: blank.expectedAnswerLatex ?? blank.expectedAnswer
			};
		})
	};
}
