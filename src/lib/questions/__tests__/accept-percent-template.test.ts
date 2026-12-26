/**
 * `acceptPercent` côté template : propagation par le générateur, schéma Zod
 * (souple et strict) et specs de test (proportion d'une proportion, 11f91d46).
 */

import { describe, it, expect } from 'vitest';
import { generateInstance } from '../generator/instance-generator';
import { questionTemplateSchema, blankSchema, blankDefaultsSchema } from '../template-schema';
import { runTestSpec } from '../test-spec-runner';
import type { QuestionTemplate, QuestionVariation } from '../types';
import { templateMarkdown } from '#lib/ubumark/index.ts';

// ============================================================================
// HELPERS
// ============================================================================

/** Un quart, puis la moitié de ce quart : attendu `\dfrac{1}{8}` */
function proportionTemplate(
	variation: Partial<QuestionVariation> = {},
	shared?: QuestionTemplate['shared']
): QuestionTemplate {
	return {
		id: 'test-accept-percent',
		title: 'Proportion d’une proportion',
		status: 'draft',
		shared,
		options: { constraints: { reducedFractions: 'strict' } },
		variations: [
			{
				statement: templateMarkdown('La moitié du quart : $?$'),
				variables: [{ name: 'd', expression: '8' }],
				blanks: [{ expectedAnswer: '\\dfrac{1}{ {{d}} }', acceptPercent: true }],
				...variation
			}
		],
		grades: ['2'],
		level: 1
	};
}

// ============================================================================
// GÉNÉRATEUR
// ============================================================================

describe('acceptPercent — propagation par le générateur', () => {
	it('recopie le réglage de la case', () => {
		const result = generateInstance(proportionTemplate(), 1);
		expect(result.success).toBe(true);
		if (!result.success) return;
		expect(result.instance.blanks![0].acceptPercent).toBe(true);
	});

	it('hérite de blankDefaults partagé', () => {
		const template = proportionTemplate(
			{ blanks: [{ expectedAnswer: '\\dfrac{1}{ {{d}} }' }] },
			{ blankDefaults: { acceptPercent: true } }
		);
		const result = generateInstance(template, 1);
		expect(result.success).toBe(true);
		if (!result.success) return;
		expect(result.instance.blanks![0].acceptPercent).toBe(true);
	});

	it('absent : aucune clé sur la case générée', () => {
		const template = proportionTemplate({ blanks: [{ expectedAnswer: '\\dfrac{1}{ {{d}} }' }] });
		const result = generateInstance(template, 1);
		expect(result.success).toBe(true);
		if (!result.success) return;
		expect(result.instance.blanks![0]).not.toHaveProperty('acceptPercent');
	});
});

// ============================================================================
// SCHÉMAS ZOD
// ============================================================================

describe('acceptPercent — schémas Zod', () => {
	it('schéma strict : accepte la clé sur la case et dans blankDefaults', () => {
		const { id: _id, ...withoutId } = proportionTemplate();
		expect(questionTemplateSchema.safeParse(withoutId).success).toBe(true);
		const withDefaults = {
			...withoutId,
			variations: [{ ...withoutId.variations[0], blankDefaults: { acceptPercent: true } }]
		};
		expect(questionTemplateSchema.safeParse(withDefaults).success).toBe(true);
	});

	it('schéma strict : refuse une valeur non booléenne', () => {
		const { id: _id, ...withoutId } = proportionTemplate({
			blanks: [{ expectedAnswer: '1', acceptPercent: 'oui' as unknown as boolean }]
		});
		expect(questionTemplateSchema.safeParse(withoutId).success).toBe(false);
	});

	it('schémas souples : conservent la clé', () => {
		expect(blankSchema.parse({ expectedAnswer: '1', acceptPercent: true }).acceptPercent).toBe(
			true
		);
		expect(blankDefaultsSchema.parse({ acceptPercent: true }).acceptPercent).toBe(true);
	});
});

// ============================================================================
// SPECS DE TEST — de bout en bout
// ============================================================================

describe('acceptPercent — specs de test', () => {
	it.each([
		['12{,}5\\%', 'correct'],
		['12.5\\%', 'correct'],
		['\\frac{1}{8}', 'correct'],
		['12{,}50\\%', 'unoptimal_form'],
		['\\frac{2}{16}', 'bad_form'],
		['125\\%', 'incorrect']
	] as const)('réponse %s → %s', (answer, status) => {
		const result = runTestSpec(proportionTemplate(), {
			description: `réponse ${answer}`,
			variables: { d: '8' },
			answers: [answer],
			expected: { status }
		});
		expect(result.error).toBeUndefined();
		expect(result.actual.status).toBe(status);
	});

	it('sans l’option : 12{,}5\\% → bad_form', () => {
		const template = proportionTemplate({ blanks: [{ expectedAnswer: '\\dfrac{1}{ {{d}} }' }] });
		const result = runTestSpec(template, {
			description: 'sans option',
			variables: { d: '8' },
			answers: ['12{,}5\\%'],
			expected: { status: 'bad_form' }
		});
		expect(result.actual.status).toBe('bad_form');
	});
});
