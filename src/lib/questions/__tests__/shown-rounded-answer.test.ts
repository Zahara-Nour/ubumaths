/**
 * Bonne réponse montrée d'une case à arrondir (écart V435)
 *
 * Phase 0 validée par David le 2026-12-31 : le site ne montre plus 972/3125 à qui
 * devait écrire 0,311. L'attendu (celui que lit le juge) ne change pas.
 */
import { describe, it, expect } from 'vitest';
import { generateInstance } from '../generator/instance-generator';
import { buildSimpleCorrection } from '../simple-correction';
import { blankErrorGuess } from '../error-kinds';
import { validateAnswerDetailed, type StudentAnswer } from '#lib/utils/answer-validator.ts';
import type { QuestionInstance, QuestionTemplate, TemplateBlank } from '../types';

function generate(blanks: TemplateBlank[], statement = '$P=?$'): QuestionInstance {
	const result = generateInstance(
		{
			id: 't',
			level: 1,
			grades: ['T_SPE'],
			title: 't',
			variations: [{ statement, blanks, variables: [] }]
		} as unknown as QuestionTemplate,
		1
	);
	if (!result.success) throw new Error(JSON.stringify(result.errors));
	return result.instance;
}

const decimal = (digits: number) => ({ precision: { type: 'decimal' as const, digits } });
const significant = (digits: number) => ({ precision: { type: 'significant' as const, digits } });

function shown(expectedAnswer: string, extra: Partial<TemplateBlank> = {}): string | undefined {
	return generate([{ expectedAnswer, ...extra }]).blanks?.[0].expectedAnswerLatex;
}

describe('arrondi montré à la place de la valeur exacte', () => {
	it.each([
		['fraction calculée', '{{eval:972/3125}}', decimal(3), '0.311'],
		['racine', '\\sqrt{2}', decimal(2), '1.41'],
		['négatif', '-\\frac{2}{3}', decimal(2), '-0.67'],
		['à l’unité', '{{eval:22/7}}', decimal(0), '3'],
		['zéros utiles', '{{eval:7/2}}', decimal(2), '3.50'],
		['zéros utiles d’un décimal', '3.5', decimal(2), '3.50'],
		['décimal trop long', '0.31104', decimal(3), '0.311'],
		['chiffres significatifs', '{{eval:972/3125}}', significant(2), '0.31'],
		['grand nombre', '{{eval:123456789/1000}}', decimal(2), '123456.79']
	])('%s', (_name, expected, precision, latex) => {
		expect(shown(expected, precision)).toBe(latex);
	});

	it('la valeur que lit le juge reste exacte, les verdicts aussi', () => {
		const instance = generate([{ expectedAnswer: '{{eval:972/3125}}', ...decimal(3) }]);
		expect(instance.blanks?.[0].expectedAnswer).toBe('\\dfrac{972}{3125}');
		const status = (value: string) =>
			validateAnswerDetailed(instance, { values: [value], latex: [value] }).status;
		expect(status('0{,}311')).toBe('correct');
		expect(status('0{,}31104')).toBe('bad_form');
		expect(status('\\frac{972}{3125}')).toBe('incorrect');
	});

	it('correction de l’élève : la solution est l’arrondi', () => {
		const instance = generate([{ expectedAnswer: '{{eval:972/3125}}', ...decimal(3) }]);
		const answer = { values: ['0{,}5'], latex: ['0{,}5'] } as StudentAnswer;
		const correction = buildSimpleCorrection(
			instance,
			answer,
			validateAnswerDetailed(instance, answer)
		);
		expect(correction?.lines).toContainEqual(
			expect.objectContaining({ kind: 'solution', latex: '0.311' })
		);
	});

	it('plusieurs cases : seule celle à arrondir change', () => {
		const instance = generate(
			[{ expectedAnswer: '\\frac{1}{3}' }, { expectedAnswer: '\\frac{1}{3}', ...decimal(2) }],
			'$a=?$ et $b=?$'
		);
		expect(instance.blanks?.map((blank) => blank.expectedAnswerLatex)).toEqual([
			'\\frac{1}{3}',
			'0.33'
		]);
	});
});

describe('valeur montrée inchangée', () => {
	it.each([
		['sans arrondi', '\\frac{1}{3}', {}],
		[
			'tolérance',
			'\\frac{1}{3}',
			{ precision: { type: 'tolerance', tolerance: 0.1, mode: 'absolute' } }
		],
		['ordre de grandeur', '\\frac{1}{3}', { precision: { type: 'magnitude', digits: 1 } }],
		['arrondi déjà écrit', '0.311', decimal(3)],
		[
			'notation scientifique exigée',
			'1.23\\times 10^{5}',
			{ ...significant(3), requiredForm: 'scientific' }
		],
		['pourcentage', '12.34\\%', decimal(1)],
		['avec une unité', '\\frac{7}{3}\\unit{cm}', decimal(1)]
	] as [string, string, Partial<TemplateBlank>][])('%s', (_name, expected, extra) => {
		const { precision: _precision, ...rest } = extra;
		expect(shown(expected, extra)).toBe(shown(expected, rest));
	});
});

describe('type d’erreur deviné : sur l’arrondi, sinon sur la valeur exacte', () => {
	function guessKind(expected: string, digits: number, value: string): string | undefined {
		const instance = generate([{ expectedAnswer: expected, ...decimal(digits) }]);
		const verdict = validateAnswerDetailed(instance, { values: [value], latex: [value] });
		return blankErrorGuess(instance, verdict.blanks[0])?.kind;
	}

	it.each([
		['carré en trop', '\\sqrt{2}', 2, '2'],
		['inverse', '\\frac{1}{3}', 2, '3'],
		['double', '\\frac{5}{2}', 0, '5'],
		['carré oublié', '\\frac{4}{9}', 2, '\\frac23']
	])('%s, visible sur la valeur exacte seulement', (_name, expected, digits, value) => {
		expect(guessKind(expected, digits, value)).toBeDefined();
	});

	it('× 10 sur l’arrondi', () => {
		expect(guessKind('\\sqrt{2}', 2, '14.1')).toBe('power-of-ten');
	});
});
