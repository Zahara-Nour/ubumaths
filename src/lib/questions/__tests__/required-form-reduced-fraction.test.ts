/**
 * Forme exigée « fraction irréductible » (outils-manquants n° 113)
 * ================================================================
 *
 * Phase 0 du 2026-12-02 (journal `outil-fraction-signe`, David : « je te suis » sur les quatre
 * propositions) :
 *
 * - nominal : −12/5, signe devant la barre, est juste (`-12/5` en ligne aussi : le signe y est
 *   devant toute l'écriture) ;
 * - Q1-Q2 (reprises par David après coup) : signe au numérateur (−12 sur 5) ou au dénominateur
 *   (12 sur −5) → ½ point, « Écris le signe moins devant la fraction. » ;
 * - `−12 ÷ 5`, `12 : 5` : une division à faire, refusée (« Il reste un calcul à faire. ») ;
 * - Q3 : réponse entière : `2` juste ; 10/5 « Réduis la fraction. », 2/1 « Il reste un calcul à faire. » ;
 * - Q4 : parenthèses inutiles −(12/5) → ½ point (remarque des parenthèses) ;
 * - refus : le décimal de même valeur (−2,4), « Écris le résultat sous forme de fraction. » ;
 *   fraction à réduire (−24/10), calcul à faire (−2 − 2/5) ;
 * - erreur : mauvais signe (12/5) → faux, pas un défaut de forme.
 */

import { describe, it, expect } from 'vitest';
import { generateInstance } from '../generator/instance-generator';
import { questionTemplateSchema, requiredFormSchema } from '../template-schema';
import { judgeRequiredForm, requiredFormVerdict } from '../required-form-validator';
import { REDUCED_FRACTION_FEEDBACK } from '../reduced-fraction-form';
import { validateAnswer } from '#lib/utils/answer-validator.ts';
import type { QuestionInstance, QuestionTemplate, TemplateBlank } from '../types';

// Fixtures

function template(blanks: TemplateBlank[], statement = '$$A=?$$'): QuestionTemplate {
	return {
		id: 't',
		type: 'fill_in_blanks',
		level: 1,
		grades: ['2'],
		title: 't',
		variations: [{ statement, blanks }]
	} as unknown as QuestionTemplate;
}

function generate(t: QuestionTemplate, seed = 1): QuestionInstance {
	const r = generateInstance(t, seed);
	if (!r.success) throw new Error(JSON.stringify(r.errors));
	return r.instance;
}

const NEGATIVE_CASE = generate(
	template([{ expectedAnswer: '-\\frac{12}{5}', requiredForm: 'reducedFraction' }])
);
const INTEGER_CASE = generate(template([{ expectedAnswer: '2', requiredForm: 'reducedFraction' }]));

/** Une réponse à la case unique : statut et message lu par l'élève */
function judge(instance: QuestionInstance, latex: string) {
	const r = validateAnswer([latex], instance, [latex]);
	return { isCorrect: r.isCorrect, status: r.status, feedback: r.feedback };
}

const verdict = (latex: string) => judgeRequiredForm(latex, 'reducedFraction');

// =============================================================================
// Schéma
// =============================================================================

describe('fraction irréductible : schéma', () => {
	it('reducedFraction accepté (souple et strict)', () => {
		expect(requiredFormSchema.parse('reducedFraction')).toBe('reducedFraction');
		const parsed = questionTemplateSchema.safeParse({
			title: 'Lire',
			status: 'draft',
			variations: [
				{
					statement: '$$A=?$$',
					blanks: [{ expectedAnswer: '-\\frac{12}{5}', requiredForm: 'reducedFraction' }]
				}
			],
			grades: ['2'],
			level: 1
		});
		expect(parsed.success).toBe(true);
	});
});

// =============================================================================
// Juge de forme seul
// =============================================================================

describe('fraction irréductible : juge de forme', () => {
	it.each(['-\\frac{12}{5}', '\\frac{12}{5}', '-12/5', '\\frac{1}{4}', '2', '-2', '0'])(
		'%s : forme respectée',
		(latex) => {
			expect(verdict(latex)).toEqual({ verdict: 'ok' });
		}
	);

	it.each(['-2{,}4', '-2.4', '0{,}25', '2{,}0', '3\\times10^{-1}'])(
		'%s : décimal refusé',
		(latex) => {
			expect(verdict(latex)).toEqual({
				verdict: 'violated',
				feedback: REDUCED_FRACTION_FEEDBACK.decimal
			});
		}
	);

	it.each(['-\\frac{24}{10}', '\\frac{10}{5}', '\\frac{24}{-10}', '\\frac{-24}{10}'])(
		'%s : fraction à réduire',
		(latex) => {
			expect(verdict(latex)).toEqual({
				verdict: 'violated',
				feedback: REDUCED_FRACTION_FEEDBACK.fraction
			});
		}
	);

	it.each([
		'-2-\\frac{2}{5}',
		'\\frac{2}{1}',
		'-\\frac{-12}{-5}',
		'\\frac{-12}{-5}',
		'\\frac{1{,}2}{0{,}5}',
		'\\frac{12}{5}\\times1',
		'-0',
		'-12\\div5',
		'12\\div5',
		'12:5',
		'\\frac{0}{5}',
		'10^{3}',
		'1{,}2\\times10^{3}'
	])('%s : calcul à faire', (latex) => {
		expect(verdict(latex)).toEqual({
			verdict: 'violated',
			feedback: REDUCED_FRACTION_FEEDBACK.calculation
		});
	});

	it.each(['\\frac{12}{-5}', '\\frac{-12}{5}'])('%s : ½ point, signe à écrire devant', (latex) => {
		expect(verdict(latex)).toEqual({
			verdict: 'acceptable',
			feedback: REDUCED_FRACTION_FEEDBACK.misplacedSign
		});
	});

	it('saisie illisible : refusée avec la phrase de repli', () => {
		expect(verdict('\\frac{')).toEqual({
			verdict: 'violated',
			feedback: 'La réponse doit être écrite sous forme de fraction irréductible.'
		});
	});

	it('requiredFormVerdict dit comme le juge : 12 sur −5 perfectible', () => {
		expect(requiredFormVerdict('\\frac{12}{-5}', 'reducedFraction')).toBe('acceptable');
		expect(requiredFormVerdict('-2{,}4', 'reducedFraction')).toBe('violated');
	});
});

// =============================================================================
// Case complète (valeur + forme + remarques)
// =============================================================================

describe('fraction irréductible : case', () => {
	it.each(['-\\frac{12}{5}', '-12/5'])('%s : juste', (latex) => {
		expect(judge(NEGATIVE_CASE, latex)).toMatchObject({ isCorrect: true, status: 'correct' });
	});

	it('−2,4 : refusé, « Écris le résultat sous forme de fraction. »', () => {
		const r = judge(NEGATIVE_CASE, '-2{,}4');
		expect(r.status).toBe('bad_form');
		expect(r.feedback).toContain(REDUCED_FRACTION_FEEDBACK.decimal);
	});

	it('−24/10 : refusé, « Réduis la fraction. »', () => {
		const r = judge(NEGATIVE_CASE, '-\\frac{24}{10}');
		expect(r.status).toBe('bad_form');
		expect(r.feedback).toContain(REDUCED_FRACTION_FEEDBACK.fraction);
	});

	it.each(['\\frac{12}{-5}', '\\frac{-12}{5}'])(
		'%s : ½ point, avec le message du signe',
		(latex) => {
			const r = judge(NEGATIVE_CASE, latex);
			expect(r.status).toBe('unoptimal_form');
			expect(r.feedback).toContain(REDUCED_FRACTION_FEEDBACK.misplacedSign);
		}
	);

	it('−(12/5) : ½ point, parenthèses inutiles', () => {
		const r = judge(NEGATIVE_CASE, '-\\left(\\frac{12}{5}\\right)');
		expect(r.status).toBe('unoptimal_form');
	});

	it('erreur : 12/5 (signe perdu) → faux, pas un défaut de forme', () => {
		const r = judge(NEGATIVE_CASE, '\\frac{12}{5}');
		expect(r.isCorrect).toBe(false);
		expect(r.status).not.toBe('bad_form');
	});

	it('deux cases : 12 sur −5 → ½ point avec le message du signe', () => {
		const instance = generate(
			template(
				[
					{ expectedAnswer: '-\\frac{12}{5}', requiredForm: 'reducedFraction' },
					{ expectedAnswer: '\\frac{1}{3}', requiredForm: 'reducedFraction' }
				],
				'$A(?\\,;\\,?)$'
			)
		);
		const answers = ['\\frac{12}{-5}', '\\frac{1}{3}'];
		const r = validateAnswer(answers, instance, answers);
		expect(r.status).toBe('unoptimal_form');
		expect(r.feedback).toContain(REDUCED_FRACTION_FEEDBACK.misplacedSign);
	});

	it('réponse entière : 2 juste', () => {
		expect(judge(INTEGER_CASE, '2')).toMatchObject({ isCorrect: true, status: 'correct' });
	});

	it('réponse entière : 10/5 refusé, « Réduis la fraction. »', () => {
		const r = judge(INTEGER_CASE, '\\frac{10}{5}');
		expect(r.status).toBe('bad_form');
		expect(r.feedback).toContain(REDUCED_FRACTION_FEEDBACK.fraction);
	});

	it('réponse entière : 2/1 refusé, « Il reste un calcul à faire. »', () => {
		const r = judge(INTEGER_CASE, '\\frac{2}{1}');
		expect(r.status).toBe('bad_form');
		expect(r.feedback).toContain(REDUCED_FRACTION_FEEDBACK.calculation);
	});
});
