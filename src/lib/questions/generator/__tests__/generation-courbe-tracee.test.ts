/**
 * Question à courbe à tracer point par point (` ```courbe ` + `tracer: courbe …`,
 * outil 60, `docs/archive/wip/outil-courbe-gestes-progress.md`)
 *
 * Une case pour la courbe ; réponse attendue = `courbe x^2 - 1 sur -3;3 points 7` ;
 * la réponse de l'élève (`x1;y1/x2;y2/…`) est juste si elle a assez de points, tous
 * sur la courbe, du début à la fin de l'intervalle.
 */

import { describe, it, expect } from 'vitest';
import { generateInstance } from '../instance-generator';
import { assignBlankIndices } from '../assign-blank-indices';
import type { QuestionTemplate, QuestionVariation } from '../../types';
import { templateMarkdown } from '#lib/ubumark/index.ts';
import { isBlankValueCorrect, validateAnswer } from '#lib/utils/answer-validator.ts';
import { findUnmaskedAnswers, maskGestureAnswers } from '../../masked-statement';

function template(variation: Omit<QuestionVariation, 'statement'> & { statement: string }) {
	return {
		id: 'test-courbe-tracee',
		title: 'Tracer une courbe',
		status: 'draft',
		variations: [{ ...variation, statement: templateMarkdown(variation.statement) }],
		grades: ['3'],
		level: 1
	} as QuestionTemplate;
}

const courbe = (...body: string[]) => ['```courbe', ...body, '```'].join('\n');
const WINDOW = ['x: -3 ; 3', 'y: -2 ; 8', 'grille: 1'];
const ALL = '-3;8/-2;3/-1;0/0;-1/1;0/2;3/3;8';

function generate(t: QuestionTemplate) {
	const result = generateInstance(t, 42);
	if (!result.success) throw new Error(result.errors.join(' ; '));
	return result.instance;
}

describe('courbe à tracer : la case et sa réponse', () => {
	it('une case, posée dans le bloc', () => {
		const result = assignBlankIndices(courbe(...WINDOW, 'tracer: courbe y = x^2 - 1'));
		expect(result.totalBlanks).toBe(1);
	});

	it('réponse attendue, juste avec tous les points, fausse avec un point faux', () => {
		const instance = generate(
			template({ statement: courbe(...WINDOW, 'tracer: courbe y = x² - 1 sur [-3 ; 3]') })
		);
		expect(instance.blanks?.map((b) => [b.expectedAnswer, b.construire])).toEqual([
			['courbe x^2 - 1 sur -3;3 points 7', 'courbe']
		]);
		expect(validateAnswer([ALL], instance, [ALL]).status).toBe('correct');
		const wrong = ALL.replace('-2;3', '-2;-5');
		expect(isBlankValueCorrect(wrong, instance.blanks![0], instance)).toBe(false);
	});

	it('variables substituées, nom de la fonction, nombre de points demandé', () => {
		const instance = generate(
			template({
				statement: courbe(
					'x: -5 ; 5',
					'y: -5 ; 5',
					'grille: 1',
					'tracer: courbe f(x) = {{a}}x + {{b}} sur [-2 ; 2] avec 3 points'
				),
				variables: [
					{ name: 'a', expression: '2' },
					{ name: 'b', expression: '-1' }
				]
			})
		);
		expect(instance.blanks?.[0].expectedAnswer).toBe('courbe nom f 2x -1 sur -2;2 points 3');
		expect(isBlankValueCorrect('-2;-5/0;-1/2;3', instance.blanks![0], instance)).toBe(true);
	});
});

describe('évaluation notée : rien à masquer, l’expression est la tâche', () => {
	const STATEMENT = `Trace la courbe.\n\n${courbe(...WINDOW, 'tracer: courbe y = x^2 - 1')}`;

	it('le bloc reste tel quel et la garde se tait', () => {
		expect(maskGestureAnswers(STATEMENT)).toContain('tracer: courbe y = x^2 - 1');
		expect(findUnmaskedAnswers(STATEMENT)).toEqual([]);
	});
});
