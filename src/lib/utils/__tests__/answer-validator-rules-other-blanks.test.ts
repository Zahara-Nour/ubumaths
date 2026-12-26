/**
 * Règle qui lit les autres cases (outil 80)
 * =========================================
 *
 * Dans une règle `custom`, `case1`, `case2`… valent la réponse des cases de la
 * question (numérotées à partir de 1, dans l'ordre du modèle). Sert à accepter
 * tout encadrement d'amplitude donnée : « ? < √2 < ? », amplitude 0,5.
 * Phase 0 validée par David le 2026-12-01 (journal outil-encadrements § Outil 80).
 */

import { describe, it, expect } from 'vitest';
import { validateAnswer, validateAnswerDetailed } from '../answer-validator';
import type { InstanceBlank, QuestionInstance, ValidationRule } from '#lib/questions/types.ts';
import type { ResolvedMarkdown } from '#lib/ubumark/index.ts';

// ============================================================================
// HELPERS
// ============================================================================

const LOWER_RULES: ValidationRule[] = [
	{
		type: 'custom',
		expression: 'answer < {{x}}',
		description: 'Ta première borne doit être plus petite que le nombre.'
	}
];

const UPPER_RULES: ValidationRule[] = [
	{
		type: 'custom',
		expression: 'answer > {{x}}',
		description: 'Ta deuxième borne doit être plus grande que le nombre.'
	},
	{
		type: 'custom',
		expression: 'answer - case1 == {{h}}',
		description: "L'écart entre tes deux bornes doit être 0,5."
	}
];

function bound(expectedAnswer: string, validationRules: ValidationRule[]): InstanceBlank {
	return { expectedAnswer, type: 'math', validationRules, rulesSuffice: true };
}

/** « Donne un encadrement de √2 d'amplitude 0,5 : ? < √2 < ? » */
function createInstance(blanks?: InstanceBlank[]): QuestionInstance {
	return {
		templateId: 'test-rules-other-blanks',
		statement: "Donne un encadrement de $\\sqrt{2}$ d'amplitude $0{,}5$." as ResolvedMarkdown,
		blanks: blanks ?? [bound('1', LOWER_RULES), bound('1.5', UPPER_RULES)],
		grades: ['2'],
		level: 9,
		generatedAt: new Date().toISOString(),
		resolvedVariables: [
			{ name: 'x', value: '1.41421356' },
			{ name: 'h', value: '0.5' }
		]
	};
}

function detail(low: string, high: string, instance = createInstance()) {
	return validateAnswerDetailed(instance, { values: [low, high], latex: [low, high] });
}

function statuses(low: string, high: string) {
	return detail(low, high).blanks.map((b) => b.status);
}

// ============================================================================
// NOMINAL
// ============================================================================

describe('règle sur deux cases — encadrement d’amplitude donnée', () => {
	it.each([
		['1', '1.5'],
		['1{,}2', '1{,}7'],
		['1{,}4', '1{,}9']
	])('accepte %s < √2 < %s', (low, high) => {
		expect(validateAnswer([low, high], createInstance(), [low, high])).toMatchObject({
			isCorrect: true
		});
		expect(statuses(low, high)).toEqual(['correct', 'correct']);
	});

	it('1,5 < √2 < 2 : la première case est fausse, avec le message de l’auteur', () => {
		const verdict = detail('1{,}5', '2');
		expect(verdict.status).toBe('incorrect');
		expect(verdict.blanks[0].status).toBe('incorrect');
		expect(verdict.blanks[0].remarks).toContain(
			'Ta première borne doit être plus petite que le nombre.'
		);
		expect(verdict.blanks[1].status).toBe('correct');
	});

	it('1 < √2 < 1,6 : la deuxième case est fausse (écart 0,6)', () => {
		const verdict = detail('1', '1{,}6');
		expect(verdict.blanks.map((b) => b.status)).toEqual(['correct', 'incorrect']);
		expect(verdict.blanks[1].remarks).toContain("L'écart entre tes deux bornes doit être 0,5.");
	});
});

// ============================================================================
// LIMITES
// ============================================================================

describe('règle sur deux cases — limites', () => {
	it('1,3 < √2 < 1,5 : écart 0,2, la deuxième case est fausse (amplitude exacte)', () => {
		expect(statuses('1{,}3', '1{,}5')).toEqual(['correct', 'incorrect']);
	});

	it('1,7 < √2 < 1,2 : bornes échangées, les deux cases sont fausses', () => {
		expect(statuses('1{,}7', '1{,}2')).toEqual(['incorrect', 'incorrect']);
	});

	it('bornes en fraction acceptées : 5/4 < √2 < 7/4', () => {
		expect(statuses('\\frac{5}{4}', '\\frac{7}{4}')).toEqual(['correct', 'correct']);
	});

	it('première case vide : la deuxième n’est pas jugée juste', () => {
		const verdict = detail('', '1{,}5');
		expect(verdict.status).not.toBe('correct');
		expect(verdict.blanks[1].status).not.toBe('correct');
	});

	it('première case illisible : la deuxième n’est pas jugée juste', () => {
		expect(statuses('abc', '1{,}5')[1]).not.toBe('correct');
	});

	it('les cases sont numérotées dans l’ordre du modèle, `case2` lu depuis la case 1', () => {
		const instance = createInstance([
			bound('1', [{ type: 'custom', expression: 'case2 - answer == {{h}}' }]),
			bound('1.5', [{ type: 'custom', expression: 'answer > {{x}}' }])
		]);
		expect(detail('1{,}2', '1{,}7', instance).blanks.map((b) => b.status)).toEqual([
			'correct',
			'correct'
		]);
		expect(detail('1{,}1', '1{,}7', instance).blanks.map((b) => b.status)).toEqual([
			'incorrect',
			'correct'
		]);
	});

	it('« x = 1 » recopié dans la case 1 : `case1` vaut 1 (revue)', () => {
		expect(statuses('x=1', '1{,}5')).toEqual(['correct', 'correct']);
	});

	it('LaTeX vide pour une case : sa valeur tapée sert à `case1`', () => {
		const verdict = validateAnswerDetailed(createInstance(), {
			values: ['1', '1.5'],
			latex: ['', '1{,}5']
		});
		expect(verdict.blanks.map((b) => b.status)).toEqual(['correct', 'correct']);
	});

	it('une règle sans `caseN` ne change pas (une seule case)', () => {
		const instance = createInstance([bound('1', LOWER_RULES)]);
		expect(validateAnswer(['1'], instance, ['1'])).toMatchObject({ isCorrect: true });
		expect(validateAnswer(['2'], instance, ['2'])).toMatchObject({ isCorrect: false });
	});
});

// ============================================================================
// ERREURS
// ============================================================================

describe('règle sur deux cases — erreurs', () => {
	it('`case3` d’une question à deux cases : règle non évaluable, case fausse', () => {
		const instance = createInstance([
			bound('1', LOWER_RULES),
			bound('1.5', [{ type: 'custom', expression: 'answer - case3 == {{h}}' }])
		]);
		expect(detail('1', '1{,}5', instance).blanks[1].status).toBe('incorrect');
	});
});
