/**
 * Remarques de présentation sur une écriture exacte juste (outils-manquants n° 95)
 * ===============================================================================
 *
 * Phase 0 du 2026-11-29 (journal `outil-remarques-ecritures-exactes`, David : « je te suis ») :
 *
 * - Q1 : « La fraction peut être simplifiée » seulement quand elle se réduit vraiment (6√2/4,
 *   4x/6) ; (−3√2)/2 n'a plus de remarque, (3 × √2)/2 reçoit celle du × ;
 * - Q2 : le × devant une fraction n'est jamais signalé (√2 × 3/2, 3 × √2/2, 3 × 1/2 : sans lui,
 *   « 3 ½ » se lirait comme un nombre mixte) ; 3/2 × x reste signalé ;
 * - Q3 (a) : le × devant un nombre (x × 2, √2 × 3, (π − 1) × 0,5) garde une remarque, avec son
 *   propre message : écrire le nombre devant.
 */

import { describe, it, expect } from 'vitest';
import { cosmeticViolations } from '../../cosmetic-transforms';
import { SUPERFLU_RULES } from '../rules';
import { runAllTestSpecs } from '../../../questions/test-spec-runner';
import type { QuestionTemplate } from '../../../questions/types';

/** Les remarques, sans réglage de modèle */
function remarks(latex: string): string[] {
	return cosmeticViolations(latex, {}).map((v) => v.id);
}

describe('Q1 : fraction signalée seulement si elle se réduit', () => {
	it.each([
		'\\frac{-3\\sqrt{2}}{2}',
		'\\frac{3\\sqrt{2}}{2}',
		'\\frac{-2x}{3}',
		'\\frac{3}{2}',
		'\\frac{\\sqrt{5}}{x}'
	])('%s : aucune remarque', (latex) => {
		expect(remarks(latex)).toEqual([]);
	});

	it.each([
		'\\frac{6\\sqrt{2}}{4}',
		'\\frac{4x}{6}',
		'\\frac{4}{6}',
		'\\frac{3x}{1}',
		'\\frac{1{,}2}{0{,}6}'
	])('%s : « La fraction peut être simplifiée »', (latex) => {
		expect(remarks(latex)).toEqual(['reducedFractions']);
	});

	it('(3 × √2)/2 et (2 × x)/3 : la remarque du ×, pas celle de la fraction', () => {
		expect(remarks('\\frac{3\\times\\sqrt{2}}{2}')).toEqual(['products']);
		expect(remarks('\\frac{2\\times x}{3}')).toEqual(['products']);
	});
});

describe('Q2 : × devant une fraction, jamais signalé', () => {
	it.each([
		'\\sqrt{2}\\times\\frac{3}{2}',
		'3\\times\\frac{\\sqrt{2}}{2}',
		'3\\times\\frac{1}{2}',
		'x\\times\\frac{3}{2}',
		'3\\times\\frac{1}{2}x'
	])('%s : aucune remarque', (latex) => {
		expect(remarks(latex)).toEqual([]);
	});

	it('3/2 × x et 3 × √2 restent signalés', () => {
		expect(remarks('\\frac{3}{2}\\times x')).toEqual(['products']);
		expect(remarks('3\\times\\sqrt{2}')).toEqual(['products']);
	});
});

describe('Q3 : × devant un nombre, message « écris le nombre devant »', () => {
	it.each(['x\\times2', '\\sqrt{2}\\times3', '(\\pi-1)\\times0{,}5', 'x^2\\times3', '2^n\\times3'])(
		'%s : remarque numberFirst',
		(latex) => {
			expect(remarks(latex)).toEqual(['numberFirst']);
		}
	);

	it('2 × 3 et 3 × 2^n : pas de remarque (rien à mettre devant)', () => {
		expect(remarks('2\\times3')).toEqual([]);
		expect(remarks('3\\times2^n')).toEqual([]);
	});

	it('le message dit de mettre le nombre devant', () => {
		const rule = SUPERFLU_RULES.find((r) => r.id === 'numberFirst');
		expect(rule?.feedback.single).toMatch(/nombre devant/);
	});

	it('un modèle qui coupe `products` coupe aussi le nombre devant (réglage hérité)', () => {
		expect(cosmeticViolations('x\\times2', { products: 'off' })).toEqual([]);
		expect(cosmeticViolations('x\\times2', { products: 'strict' })).toEqual([
			{ id: 'numberFirst', severity: 'strict' }
		]);
		expect(cosmeticViolations('x\\times2', { products: 'off', numberFirst: 'warn' })).toEqual([
			{ id: 'numberFirst', severity: 'warn' }
		]);
	});
});

describe('2de, rationaliser un dénominateur (c2-07, attendue 3√2/2)', () => {
	function verdicts(expected: string, answers: string[]) {
		const template = {
			id: 't',
			type: 'fill_in_blanks',
			title: 't',
			grades: ['2'],
			level: 1,
			delay: 20,
			status: 'draft',
			variations: [
				{
					statement: '$\\frac{3}{\\sqrt{2}}=?$',
					blanks: [{ expectedAnswer: expected, requiredForm: 'exactNoRadicalDenominator' }]
				}
			],
			testSpecs: answers.map((answer) => ({
				answers: [answer],
				expected: { status: 'correct' },
				description: answer,
				variationIndex: 0
			}))
		} as unknown as QuestionTemplate;
		return Object.fromEntries(
			runAllTestSpecs(template).map((r) => [
				r.spec.description,
				[r.actual?.status, ...(r.actual?.constraintViolations ?? [])]
			])
		);
	}

	it('√2 × 3/2, 3 × √2/2 justes ; (3 × √2)/2 perfectible par le × ; (−3√2)/2 juste', () => {
		expect(
			verdicts('\\frac{3\\sqrt{2}}{2}', [
				'\\sqrt{2}\\times\\frac{3}{2}',
				'3\\times\\frac{\\sqrt{2}}{2}',
				'\\frac{3\\times\\sqrt{2}}{2}'
			])
		).toEqual({
			'\\sqrt{2}\\times\\frac{3}{2}': ['correct'],
			'3\\times\\frac{\\sqrt{2}}{2}': ['correct'],
			'\\frac{3\\times\\sqrt{2}}{2}': ['unoptimal_form', 'products']
		});
		expect(verdicts('-\\frac{3\\sqrt{2}}{2}', ['\\frac{-3\\sqrt{2}}{2}'])).toEqual({
			'\\frac{-3\\sqrt{2}}{2}': ['correct']
		});
	});
});

describe('cas relevés sur les specs des modèles', () => {
	it('10 × 9 × 8 × 7, (5 + 3) × 2 : un calcul entre nombres, pas de « nombre devant »', () => {
		expect(remarks('10\\times9\\times8\\times7')).not.toContain('numberFirst');
		expect(remarks('(5+3)\\times2')).not.toContain('numberFirst');
	});

	it('(5 × 180)/6 se réduit (900/6) : remarque de fraction ; (9 × 6)/(5 × 5) non', () => {
		expect(remarks('\\frac{5\\times180}{6}')).toContain('reducedFractions');
		expect(remarks('\\frac{9\\times6}{5\\times5}')).not.toContain('reducedFractions');
	});
});

describe('restes de la revue (2026-11-29)', () => {
	it('(−3 × √2)/2 : la remarque du ×, comme (3 × √2)/2', () => {
		expect(remarks('\\frac{-3\\times\\sqrt{2}}{2}')).not.toContain('reducedFractions');
		expect(remarks('\\frac{-3\\times\\sqrt{2}}{2}')).toContain('products');
		expect(remarks('\\frac{-5}{2\\sqrt{x}}')).toEqual(['reducedFractions']);
	});

	it('2√3 × 5, 2x × 3 : un calcul à faire, pas « écris le nombre devant »', () => {
		expect(remarks('2\\sqrt{3}\\times5')).not.toContain('numberFirst');
		expect(remarks('2x\\times3')).not.toContain('numberFirst');
	});

	it('½√3 s’écrit comme √3/2 (√ d’un nombre rangée comme une lettre) : aucune remarque', () => {
		expect(remarks('\\frac{1}{2}\\sqrt{3}')).toEqual([]);
		expect(remarks('\\frac{-\\sqrt{3}}{2}')).toEqual([]);
	});
});
