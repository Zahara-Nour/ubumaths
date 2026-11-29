/**
 * Forme exigée « toute écriture exacte réduite » (outils-manquants n° 62)
 * ======================================================================
 *
 * Phase 0 du 2026-11-29 (journal `outil-ecritures-exactes`, David : « je te suis » sur les
 * trois recommandations) :
 *
 * - nominal : l'attendue ne sert plus de modèle de forme ; toute écriture de même valeur où il
 *   ne reste rien à calculer est juste : π/2 − 1/2, (π − 1)/2, ½(π − 1), −1/2 + π/2 ;
 * - Q1 : un décimal exact est juste (π/2 − 0,5) ;
 * - Q2 : une écriture non réduite est REFUSÉE, avec un message qui dit quoi faire : fraction à
 *   réduire, calcul entre nombres non fait, termes semblables non regroupés, racine à simplifier ;
 * - Q3 : libellé de l'éditeur « Toute écriture exacte réduite » ;
 * - erreur : une valeur approchée (1,07) est fausse (juge de valeur).
 */

import { describe, it, expect } from 'vitest';
import { generateInstance } from '../generator/instance-generator';
import { questionTemplateSchema, requiredFormSchema } from '../template-schema';
import { judgeRequiredForm } from '../required-form-validator';
import { EXACT_REDUCED_FEEDBACK } from '../exact-reduced-form';
import { validateAnswer } from '#lib/utils/answer-validator.ts';
import type { QuestionInstance, QuestionTemplate, TemplateBlank } from '../types';

// Fixtures

function template(blanks: TemplateBlank[], statement = '$h(\\frac{\\pi}{2})=?$'): QuestionTemplate {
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

const PI_CASE = generate(
	template([{ expectedAnswer: '\\frac{\\pi}{2}-\\frac{1}{2}', requiredForm: 'exactReduced' }])
);

/** Une réponse à la case unique : statut et message lu par l'élève */
function judge(instance: QuestionInstance, latex: string) {
	const r = validateAnswer([latex], instance, [latex]);
	return { isCorrect: r.isCorrect, status: r.status, feedback: r.feedback };
}

const verdict = (latex: string) => judgeRequiredForm(latex, 'exactReduced');

// =============================================================================
// Schéma
// =============================================================================

describe('écriture exacte réduite : schéma', () => {
	it('exactReduced accepté (souple et strict)', () => {
		expect(requiredFormSchema.parse('exactReduced')).toBe('exactReduced');
		const parsed = questionTemplateSchema.safeParse({
			title: 'Calculer',
			status: 'draft',
			variations: [
				{
					statement: '$h(\\frac{\\pi}{2})=?$',
					blanks: [{ expectedAnswer: '\\frac{\\pi}{2}-\\frac{1}{2}', requiredForm: 'exactReduced' }]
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

describe('écriture exacte réduite : juge de forme', () => {
	it.each([
		'\\frac{\\pi}{2}-\\frac{1}{2}',
		'-\\frac{1}{2}+\\frac{\\pi}{2}',
		'\\frac{\\pi-1}{2}',
		'\\frac{1}{2}(\\pi-1)',
		'\\frac{1}{2}\\left(\\pi-1\\right)',
		'(\\pi-1)\\times0,5',
		'\\frac{\\pi}{2}-0,5',
		'\\frac{3\\sqrt{2}}{2}',
		'\\frac{3}{2}\\sqrt{2}',
		'2\\sqrt{3}-1',
		'\\frac{1}{\\sqrt{2}}',
		'e^{2}+1',
		'\\ln(2)',
		'\\frac{\\pi^{2}}{4}',
		'\\pi+\\pi^{2}',
		'-\\frac{5}{3}',
		'\\frac{-5}{3}',
		'\\frac{-\\pi}{2}',
		'-\\frac{\\pi}{2}',
		'\\frac{1+\\sqrt{5}}{2}',
		'\\frac{\\ln(2)}{2}',
		'\\frac{1}{e}',
		'e^{-1}',
		'\\sqrt{7}',
		'10^{-3}',
		'10^{6}',
		'-10^{-2}',
		'3\\times10^{-3}',
		'2,5\\times10^{6}',
		'-3\\times10^{-3}',
		'3,2\\cdot10^{-3}',
		'\\pi\\times10^{-3}',
		'7',
		'0,25',
		// Entier × fraction sans rien à simplifier (David, 2026-11-29, « je te suis »)
		'3\\times\\frac{\\sqrt{2}}{2}',
		'3\\cdot\\frac{\\sqrt{2}}{2}',
		'\\frac{\\sqrt{2}}{2}\\times3',
		'3\\times\\frac{\\pi}{2}',
		'-3\\times\\frac{\\sqrt{2}}{2}',
		'3\\times\\frac{\\pi-1}{2}',
		'3\\times\\left(-\\frac{\\pi}{2}\\right)',
		'\\frac{\\sqrt{2}}{2}\\times(-3)'
	])('nominal : %s juste', (latex) => {
		expect(verdict(latex)).toEqual({ verdict: 'ok' });
	});

	it.each([
		'\\frac{\\pi}{2}-\\frac{2}{4}',
		'\\frac{2\\pi-2}{4}',
		'\\frac{2\\pi}{4}',
		'\\frac{6}{4}'
	])('fraction à réduire : %s refusé', (latex) => {
		expect(verdict(latex)).toEqual({
			verdict: 'violated',
			feedback: EXACT_REDUCED_FEEDBACK.fraction
		});
	});

	it.each([
		'\\frac{\\pi}{2}-\\frac{1}{4}-\\frac{1}{4}',
		'2\\times3\\pi',
		'3\\times\\frac{1}{2}\\pi',
		'2^{3}+\\pi',
		'\\sqrt{2}\\times\\sqrt{2}',
		'\\sqrt{2}\\times\\sqrt{3}',
		'\\pi\\times\\pi',
		'\\ln(1)+\\pi',
		'\\cos(\\frac{\\pi}{3})',
		'e^{0}\\pi',
		'\\pi+0',
		'1\\times\\pi',
		'\\frac{\\pi}{1}',
		'\\frac{\\frac{\\pi}{2}}{3}',
		'\\frac{\\pi}{2}\\times2',
		'\\frac{\\pi}{2}\\cdot4',
		'\\frac{1}{2}\\times\\frac{\\pi}{3}',
		'2\\times\\frac{\\pi}{4}',
		'3\\times\\frac{2\\sqrt{2}}{5}',
		'1,5\\times\\frac{\\sqrt{2}}{2}',
		'4\\times\\frac{\\pi-1}{2}',
		'3\\times\\frac{2\\pi-2}{5}',
		'2\\times\\left(-\\frac{\\pi}{4}\\right)',
		'-\\frac{\\pi}{4}\\times2',
		'-3\\times\\left(-\\frac{\\pi}{2}\\right)',
		'3\\times\\frac{\\sqrt{2}}{2}\\times\\sqrt{3}',
		'3\\sqrt{3}\\times\\frac{\\sqrt{2}}{2}',
		'\\pi^{1}',
		'e^{1}',
		'\\frac{\\pi^{2}}{\\pi}',
		'\\frac{e^{2}}{e}',
		'--\\pi',
		'-(-\\pi)',
		'\\frac{\\pi}{-2}',
		'\\frac{-\\pi}{-2}',
		'2^{10}',
		'3^{-1}',
		'10^{1}',
		'10^{0}',
		'1+10^{-3}',
		'10^{2}\\times10^{-3}',
		'0\\times10^{3}',
		'1\\times10^{3}',
		'10^{-0}',
		'12\\times10^{3}',
		'0,5\\times10^{-3}',
		'3\\times10^{99999999}+1'
	])('calcul non fait : %s refusé', (latex) => {
		expect(verdict(latex)).toEqual({
			verdict: 'violated',
			feedback: EXACT_REDUCED_FEEDBACK.calculation
		});
	});

	it.each(['\\frac{\\pi}{4}+\\frac{\\pi}{4}-\\frac{1}{2}', '\\pi+2\\pi', '\\sqrt{2}+3\\sqrt{2}'])(
		'termes semblables : %s refusé',
		(latex) => {
			expect(verdict(latex)).toEqual({
				verdict: 'violated',
				feedback: EXACT_REDUCED_FEEDBACK.likeTerms
			});
		}
	);

	it.each(['\\sqrt{8}', '\\frac{\\sqrt{8}}{2}', '\\sqrt{4}+\\pi', '\\sqrt{\\frac{1}{2}}'])(
		'racine à simplifier : %s refusé',
		(latex) => {
			expect(verdict(latex)).toEqual({
				verdict: 'violated',
				feedback: EXACT_REDUCED_FEEDBACK.radical
			});
		}
	);

	it('racine d’un très grand entier : jugée vite, sans bloquer', () => {
		const start = performance.now();
		verdict('\\sqrt{100000000000000000000000000000000000001}');
		verdict('\\sqrt{100000000000031}');
		expect(performance.now() - start).toBeLessThan(1000);
	});

	it('réponse illisible : refusée pour la forme', () => {
		expect(verdict('\\frac{').verdict).toBe('violated');
	});
});

// =============================================================================
// Case complète (valeur + forme)
// =============================================================================

describe('écriture exacte réduite : case', () => {
	it.each([
		'\\frac{\\pi}{2}-\\frac{1}{2}',
		'\\frac{\\pi-1}{2}',
		'\\frac{1}{2}(\\pi-1)',
		'\\frac{\\pi}{2}-0,5'
	])('%s : juste', (latex) => {
		expect(judge(PI_CASE, latex)).toMatchObject({ isCorrect: true, status: 'correct' });
	});

	it('π/2 − 2/4 : refusé, avec « Réduis la fraction »', () => {
		const r = judge(PI_CASE, '\\frac{\\pi}{2}-\\frac{2}{4}');
		expect(r.status).toBe('bad_form');
		expect(r.feedback).toContain(EXACT_REDUCED_FEEDBACK.fraction);
	});

	it('π/4 + π/4 − 1/2 : refusé, avec le message des termes semblables', () => {
		const r = judge(PI_CASE, '\\frac{\\pi}{4}+\\frac{\\pi}{4}-\\frac{1}{2}');
		expect(r.status).toBe('bad_form');
		expect(r.feedback).toContain(EXACT_REDUCED_FEEDBACK.likeTerms);
	});

	it('erreur : valeur approchée 1,07 → faux', () => {
		const r = judge(PI_CASE, '1,07');
		expect(r.isCorrect).toBe(false);
		expect(r.status).not.toBe('bad_form');
	});

	it('erreur : autre valeur exacte réduite → faux', () => {
		const r = judge(PI_CASE, '\\frac{\\pi+1}{2}');
		expect(r.isCorrect).toBe(false);
		expect(r.status).not.toBe('bad_form');
	});
});
