/**
 * Encadrement écrit à l'envers (outils-manquants n° 81, phase 0 validée par David le
 * 2026-12-01). Modèle b720edd7 v5 : « Traduis x ∈ ]−2 ; 3] par un encadrement de x ».
 *
 * Mesuré avant : `3 ⩾ x > −2` refusé (« pas écrite sous la forme demandée ») alors que
 * `−2 < x ⩽ 3` est juste ; `3 ⩾ x` refusé de même pour l'attendu `x ⩽ 3`. La valeur était
 * jugée juste, c'est la comparaison d'écriture avec l'attendu qui refusait.
 */

import { describe, it, expect } from 'vitest';
import { validateAnswer, validateAnswerDetailed } from '../answer-validator';
import { expectedErrorOf } from '#lib/questions/expected-errors.ts';
import type { InstanceBlank, QuestionInstance } from '#lib/questions/types.ts';
import type { ResolvedMarkdown } from '#lib/ubumark/index.ts';

const SIGNE_DE_DROITE = 'Revois le signe du côté de 3.';

function instanceOf(blank: InstanceBlank): QuestionInstance {
	return {
		templateId: 'test-encadrement-envers',
		statement: 'Test' as ResolvedMarkdown,
		blanks: [blank],
		grades: ['2'],
		level: 1,
		generatedAt: new Date().toISOString(),
		resolvedVariables: []
	};
}

/** La case de b720edd7 v5 pour x ∈ ]−2 ; 3], avec une erreur prévue de l'auteur */
const encadrement = instanceOf({
	expectedAnswer: '-2<x\\leqslant 3',
	type: 'math',
	expectedErrors: [{ answer: '-2<x<3', answerLatex: '-2<x<3', message: SIGNE_DE_DROITE }]
});

const verdict = (instance: QuestionInstance, answer: string) =>
	validateAnswer([answer], instance, [answer]);

describe('encadrement écrit à l’envers', () => {
	it('nominal : 3 ⩾ x > −2 est juste, comme −2 < x ⩽ 3', () => {
		expect(verdict(encadrement, '-2<x\\leqslant 3').isCorrect).toBe(true);
		expect(verdict(encadrement, '3\\geqslant x>-2').isCorrect).toBe(true);
		expect(verdict(encadrement, '3\\ge x>-2').isCorrect).toBe(true);
	});

	it('inégalité simple : 3 ⩾ x est juste pour l’attendu x ⩽ 3', () => {
		const simple = instanceOf({ expectedAnswer: 'x\\leqslant 3', type: 'math' });
		expect(verdict(simple, '3\\geqslant x').isCorrect).toBe(true);
	});

	it('limite : 3 > x > −2 est faux, et fait l’erreur prévue −2 < x < 3 (même message)', () => {
		expect(verdict(encadrement, '3>x>-2').isCorrect).toBe(false);
		const erreurPrevue = (answer: string) => {
			const detail = validateAnswerDetailed(encadrement, { values: [answer], latex: [answer] });
			return expectedErrorOf(encadrement, detail.blanks[0])?.message;
		};
		expect(erreurPrevue('-2<x<3')).toBe(SIGNE_DE_DROITE);
		expect(erreurPrevue('3>x>-2')).toBe(SIGNE_DE_DROITE);
		expect(erreurPrevue('3\\leqslant x<-2')).toBeUndefined();
	});

	it('erreur : 3 ⩽ x < −2 (signes dans le mauvais sens) est faux', () => {
		expect(verdict(encadrement, '3\\leqslant x<-2').isCorrect).toBe(false);
		expect(verdict(encadrement, '-2>x\\geqslant 3').isCorrect).toBe(false);
	});
});
