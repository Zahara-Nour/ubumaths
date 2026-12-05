/**
 * Forme exigée « sans racine au dénominateur » (outils-manquants n° 77)
 * ====================================================================
 *
 * Phase 0 du 2026-11-29 (journal `outil-ecritures-exactes`, David : « oui » aux deux questions) :
 *
 * - nominal : la forme de l'outil 62 (rien à calculer, fraction et racine réduites), plus
 *   aucune racine sous une barre de fraction ; 3√2/2, 3/2 × √2, √2 × 3/2 justes ;
 * - Q1 : un décimal exact est juste (1,5√2) ;
 * - Q2 : libellé de l'éditeur « Toute écriture exacte réduite, sans racine au dénominateur » ;
 * - limite : racine au dénominateur ET autre défaut (6/(2√2)) → message de la racine d'abord ;
 * - erreur : une autre valeur est fausse (juge de valeur), pas « mauvaise forme ».
 */

import { describe, it, expect } from 'vitest';
import { generateInstance } from '../generator/instance-generator';
import { questionTemplateSchema, requiredFormSchema } from '../template-schema';
import { judgeRequiredForm, REQUIRED_FORM_FEEDBACK } from '../required-form-validator';
import {
	EXACT_NO_RADICAL_DENOMINATOR_FEEDBACK,
	EXACT_REDUCED_FEEDBACK
} from '../exact-reduced-form';
import { REQUIRED_FORM_OPTIONS } from '../form-options';
import { validateAnswer } from '#lib/utils/answer-validator.ts';
import type { QuestionInstance, QuestionTemplate, TemplateBlank } from '../types';

// Fixtures

function template(blanks: TemplateBlank[], statement: string): QuestionTemplate {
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

const FORM = 'exactNoRadicalDenominator';

/** 3/√2 = 3√2/2 */
const SQRT_CASE = generate(
	template(
		[{ expectedAnswer: '\\frac{3\\sqrt{2}}{2}', requiredForm: FORM }],
		'$\\dfrac{3}{\\sqrt{2}}=?$'
	)
);

/** 1/(√5 − 2) = √5 + 2 */
const CONJUGATE_CASE = generate(
	template([{ expectedAnswer: '\\sqrt{5}+2', requiredForm: FORM }], '$\\dfrac{1}{\\sqrt{5}-2}=?$')
);

/** Une réponse à la case unique : statut et message lu par l'élève */
function judge(instance: QuestionInstance, latex: string) {
	const r = validateAnswer([latex], instance, [latex]);
	return { isCorrect: r.isCorrect, status: r.status, feedback: r.feedback };
}

const verdict = (latex: string) => judgeRequiredForm(latex, FORM);

// =============================================================================
// Schéma et éditeur
// =============================================================================

describe('sans racine au dénominateur : schéma et éditeur', () => {
	it('forme acceptée par le schéma (souple et strict)', () => {
		expect(requiredFormSchema.parse(FORM)).toBe(FORM);
		const parsed = questionTemplateSchema.safeParse({
			title: 'Rationaliser',
			status: 'draft',
			variations: [
				{
					statement: '$\\dfrac{3}{\\sqrt{2}}=?$',
					blanks: [{ expectedAnswer: '\\frac{3\\sqrt{2}}{2}', requiredForm: FORM }]
				}
			],
			grades: ['2'],
			level: 1
		});
		expect(parsed.success).toBe(true);
	});

	it('Q2 : libellé de l’éditeur', () => {
		expect(REQUIRED_FORM_OPTIONS).toContainEqual({
			value: FORM,
			label: 'Toute écriture exacte réduite, sans racine au dénominateur'
		});
	});
});

// =============================================================================
// Juge de forme seul
// =============================================================================

describe('sans racine au dénominateur : juge de forme', () => {
	it.each([
		'\\frac{3\\sqrt{2}}{2}',
		'\\frac{3}{2}\\sqrt{2}',
		'\\sqrt{2}\\times\\frac{3}{2}',
		'1,5\\sqrt{2}',
		'3\\times\\frac{\\sqrt{2}}{2}',
		'-\\frac{3\\sqrt{2}}{2}',
		'\\frac{\\sqrt{2}}{2}',
		'\\frac{\\sqrt{6}}{6}',
		'\\sqrt{5}+2',
		'2+\\sqrt{5}',
		'\\frac{1+\\sqrt{5}}{2}',
		'\\frac{2\\sqrt{3}-3}{3}',
		'\\sqrt{7}',
		'\\frac{3}{2}'
	])('nominal : %s juste', (latex) => {
		expect(verdict(latex)).toEqual({ verdict: 'ok' });
	});

	it.each([
		'\\frac{3}{\\sqrt{2}}',
		'\\frac{1}{2\\sqrt{3}}',
		'\\frac{1}{\\sqrt{5}-2}',
		'\\frac{\\sqrt{6}}{\\sqrt{3}}',
		'\\frac{3\\sqrt{2}}{\\sqrt{4}}',
		'3\\div\\sqrt{2}',
		'\\frac{1}{\\sqrt[3]{2}}',
		'1+\\frac{1}{\\sqrt{2}}',
		'\\frac{1}{1+\\frac{1}{\\sqrt{2}}}',
		'\\frac{1}{(\\sqrt{2})}',
		'\\frac{6}{2\\sqrt{2}}'
	])('racine au dénominateur : %s refusé', (latex) => {
		expect(verdict(latex)).toEqual({
			verdict: 'violated',
			feedback: EXACT_NO_RADICAL_DENOMINATOR_FEEDBACK
		});
	});

	it('message lu par l’élève', () => {
		expect(EXACT_NO_RADICAL_DENOMINATOR_FEEDBACK).toBe('Il reste une racine au dénominateur.');
	});

	it.each([
		['\\frac{6\\sqrt{2}}{4}', EXACT_REDUCED_FEEDBACK.fraction],
		['\\frac{\\sqrt{18}}{2}', EXACT_REDUCED_FEEDBACK.radical],
		['\\frac{\\sqrt{5}+2}{1}', EXACT_REDUCED_FEEDBACK.calculation],
		['\\frac{\\sqrt{5}+2}{5-4}', EXACT_REDUCED_FEEDBACK.calculation],
		['\\frac{3\\sqrt{2}}{2}\\times1', EXACT_REDUCED_FEEDBACK.calculation],
		['\\sqrt{2}+3\\sqrt{2}', EXACT_REDUCED_FEEDBACK.likeTerms]
	])('défaut de l’outil 62 : %s refusé avec son message', (latex, feedback) => {
		expect(verdict(latex)).toEqual({ verdict: 'violated', feedback });
	});

	// E95 (David, 2026-12-05) : la racine d'une fraction cache une racine au dénominateur ;
	// la valeur est juste, la forme est à améliorer (½ point), pas « faux »
	it.each(['\\sqrt{\\frac{9}{2}}', '3\\sqrt{\\frac{1}{2}}'])(
		'racine d’une fraction : %s acceptable, « pas sous la forme demandée »',
		(latex) => {
			expect(verdict(latex)).toEqual({
				verdict: 'acceptable',
				feedback: REQUIRED_FORM_FEEDBACK.acceptable
			});
		}
	);

	it('réponse illisible : refusée pour la forme', () => {
		expect(verdict('\\frac{').verdict).toBe('violated');
	});
});

// =============================================================================
// Case complète (valeur + forme)
// =============================================================================

describe('sans racine au dénominateur : case', () => {
	it.each(['\\frac{3\\sqrt{2}}{2}', '\\frac{3}{2}\\sqrt{2}', '1,5\\sqrt{2}'])(
		'3/√2 → %s : juste',
		(latex) => {
			expect(judge(SQRT_CASE, latex)).toMatchObject({ isCorrect: true, status: 'correct' });
		}
	);

	it('3/√2 → 3 × √2/2 : juste, plus refusé (× perfectible, règle « produits »)', () => {
		const r = judge(SQRT_CASE, '3\\times\\frac{\\sqrt{2}}{2}');
		expect(r.isCorrect).toBe(true);
		expect(r.status).not.toBe('bad_form');
	});

	it('3/√2 → 3/√2 : refusé, « Il reste une racine au dénominateur »', () => {
		const r = judge(SQRT_CASE, '\\frac{3}{\\sqrt{2}}');
		expect(r.status).toBe('bad_form');
		expect(r.feedback).toContain(EXACT_NO_RADICAL_DENOMINATOR_FEEDBACK);
	});

	it('3/√2 → 6√2/4 : refusé, « Réduis la fraction »', () => {
		const r = judge(SQRT_CASE, '\\frac{6\\sqrt{2}}{4}');
		expect(r.status).toBe('bad_form');
		expect(r.feedback).toContain(EXACT_REDUCED_FEEDBACK.fraction);
	});

	it.each(['\\sqrt{5}+2', '2+\\sqrt{5}'])('1/(√5 − 2) → %s : juste', (latex) => {
		expect(judge(CONJUGATE_CASE, latex)).toMatchObject({ isCorrect: true, status: 'correct' });
	});

	it('1/(√5 − 2) → (√5 + 2)/1 : refusé, « Il reste un calcul à faire »', () => {
		const r = judge(CONJUGATE_CASE, '\\frac{\\sqrt{5}+2}{1}');
		expect(r.status).toBe('bad_form');
		expect(r.feedback).toContain(EXACT_REDUCED_FEEDBACK.calculation);
	});

	it('E95 : 3/√2 → 3√(1/2) : juste, forme à améliorer (pas « faux »)', () => {
		const r = judge(SQRT_CASE, '3\\sqrt{\\frac{1}{2}}');
		expect(r).toMatchObject({ isCorrect: true, status: 'unoptimal_form' });
		expect(r.feedback).toBe(REQUIRED_FORM_FEEDBACK.acceptable);
	});

	it('erreur : dénominateur oublié (3√2) → faux', () => {
		const r = judge(SQRT_CASE, '3\\sqrt{2}');
		expect(r.isCorrect).toBe(false);
		expect(r.status).not.toBe('bad_form');
	});

	it('erreur : conjuguée de mauvais signe (√5 − 2) → faux', () => {
		const r = judge(CONJUGATE_CASE, '\\sqrt{5}-2');
		expect(r.isCorrect).toBe(false);
		expect(r.status).not.toBe('bad_form');
	});
});
