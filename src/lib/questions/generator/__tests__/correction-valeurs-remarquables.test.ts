/**
 * Corrections d'exercices : les valeurs remarquables d'abord, avec leur étape,
 * comme dans l'Atelier (écarts D31 et D32, tranchés par David le 2026-11-24).
 */

import { describe, it, expect } from 'vitest';
import { generateCorrection } from '../correction-generator';
import { resolvedMarkdown } from '#lib/ubumark/index.ts';
import type { GeneratedSteps, QuestionInstance } from '../../types';
import type { GradeCode } from '#lib/types/grades.ts';

function steps(generatedSteps: GeneratedSteps, grades: readonly GradeCode[] = ['1_SPE']) {
	const instance: QuestionInstance = {
		templateId: 'test-template',
		statement: resolvedMarkdown('Test'),
		resolvedVariables: [],
		grades: [...grades],
		level: 1,
		generatedAt: '2026-12-24T00:00:00Z',
		correction: { generatedSteps }
	};
	return generateCorrection(instance).correction?._renderedSteps ?? [];
}

const last = (rendered: ReturnType<typeof steps>) => rendered[rendered.length - 1];

describe('generateCorrection — valeurs remarquables', () => {
	const cases: readonly [string, GeneratedSteps, string][] = [
		['équation du premier degré', { kind: 'linear-equation', equation: 'cos(π/3)*x=1' }, 'x = 2'],
		['équation du second degré', { kind: 'quadratic-equation', equation: 'x^2-cos(0)=0' }, '-1'],
		[
			'inéquation du premier degré',
			{ kind: 'linear-inequality', inequality: 'cos(π/3)*x<1' },
			'x < 2'
		],
		[
			'inéquation du second degré',
			{ kind: 'quadratic-inequality', inequality: 'x^2-cos(0)<0' },
			']-1 ; 1['
		],
		[
			'inéquation rationnelle',
			{ kind: 'rational-inequality', inequality: '(x-cos(π/3))/(x+1)>0' },
			'\\dfrac{1}{2}'
		],
		[
			'ensemble de définition',
			{ kind: 'domain', expression: '\\frac{1}{x-\\cos(\\pi/3)}' },
			'\\dfrac{1}{2}'
		]
	];

	it.each(cases)('%s : l’étape de valeur d’abord', (_, generated, conclusion) => {
		const rendered = steps(generated);
		expect(rendered[0]?.title).toContain('valeur remarquable');
		expect(rendered.map((s) => s.id)).toEqual(rendered.map((_s, i) => i + 1));
		expect(last(rendered).expressionLatex).toContain(conclusion);
		expect(last(rendered).expressionLatex).not.toContain('\\cos');
	});

	it('une valeur nulle au dénominateur ne fait pas perdre la correction', () => {
		const expression = '\\sqrt{x-\\frac{1}{\\cos(\\pi/2)}}';
		expect(steps({ kind: 'domain', expression }).length).toBeGreaterThan(0);
	});

	it('sans valeur remarquable, la première étape reste celle de l’équation', () => {
		const rendered = steps({ kind: 'linear-equation', equation: '2x=6' }, ['4']);
		expect(rendered[0].title).toBe('Équation du premier degré');
		expect(rendered[0].id).toBe(1);
	});
});
