/**
 * Questions de cours (Q110 b)
 * ===========================
 *
 * Intention Cours ou Méthode (`options.intent`, ADR 0057) : la question vérifie
 * une connaissance ou la compréhension du cours (définition, propriété, méthode).
 * Une carte de cours (`options.courseCard`) est TOUJOURS une question de cours.
 * L'ancien marqueur `options.courseQuestion` n'est plus lu (PR 3), mais le
 * schéma l'accepte encore tant qu'il reste en base.
 *
 * L'intention est portée par le modèle et recopiée sur l'instance générée.
 */

import { describe, it, expect } from 'vitest';
import { isCourseQuestion, type QuestionTemplate } from '../types';
import { optionsSchema, questionTemplateSchema } from '../template-schema';
import { generateInstance } from '../generator/instance-generator';
import { templateMarkdown } from '#lib/ubumark/index.ts';

// ============================================================================
// FIXTURES
// ============================================================================

function question(overrides: Partial<QuestionTemplate> = {}): QuestionTemplate {
	return {
		id: 'definition',
		title: 'Définition du discriminant',
		status: 'draft',
		variations: [
			{
				statement: templateMarkdown(
					'Le discriminant de $$ax^2+bx+c$$ vaut :\n\n```choix\n- $$b^2-4ac$$\n- $$b^2+4ac$$\n```'
				),
				blanks: [{ expectedAnswer: '0' }]
			}
		],
		grades: ['1_SPE'],
		level: 1,
		...overrides
	};
}

// ============================================================================
// isCourseQuestion
// ============================================================================

describe('isCourseQuestion', () => {
	it('intention Cours ou Méthode → question de cours', () => {
		expect(isCourseQuestion({ options: { intent: 'course' } })).toBe(true);
		expect(isCourseQuestion({ options: { intent: 'method' } })).toBe(true);
	});

	it('ancien marqueur courseQuestion seul → plus une question de cours (R1)', () => {
		expect(isCourseQuestion({ options: { courseQuestion: true } })).toBe(false);
	});

	it('une carte de cours est toujours une question de cours', () => {
		expect(isCourseQuestion({ options: { courseCard: true } })).toBe(true);
	});

	it('sans marqueur → pas une question de cours', () => {
		expect(isCourseQuestion({ options: {} })).toBe(false);
		expect(isCourseQuestion({ options: undefined })).toBe(false);
		expect(isCourseQuestion({ options: null })).toBe(false);
		expect(isCourseQuestion({})).toBe(false);
	});

	it('courseQuestion: false explicite → pas une question de cours', () => {
		expect(isCourseQuestion({ options: { courseQuestion: false } })).toBe(false);
	});

	it('valeur non booléenne (jsonb mal formé) → pas une question de cours', () => {
		expect(isCourseQuestion({ options: { courseQuestion: 'true' } })).toBe(false);
		expect(isCourseQuestion({ options: { courseQuestion: 1 } })).toBe(false);
	});

	it("l'intention est recopiée sur l'instance générée", () => {
		const result = generateInstance(question({ options: { intent: 'course' } }), 3);
		expect(result.success).toBe(true);
		if (!result.success) return;
		expect(isCourseQuestion(result.instance)).toBe(true);
	});

	it('instance sans marqueur → pas une question de cours', () => {
		const result = generateInstance(question(), 3);
		expect(result.success).toBe(true);
		if (!result.success) return;
		expect(isCourseQuestion(result.instance)).toBe(false);
	});
});

// ============================================================================
// SCHÉMAS ZOD
// ============================================================================

describe('schémas : ancien marqueur options.courseQuestion (retiré, ADR 0057)', () => {
	it('le schéma strict du modèle (fichiers JSON, checkTemplate) le refuse', () => {
		const { id: _id, ...rest } = question({
			options: { intent: 'course', courseQuestion: true } as never
		});
		const parsed = questionTemplateSchema.safeParse(rest);
		expect(parsed.success).toBe(false);
		expect(JSON.stringify(parsed.error?.issues)).toContain('courseQuestion');
		// Témoin : le même modèle sans la clé passe
		const sans = questionTemplateSchema.safeParse({ ...rest, options: { intent: 'course' } });
		expect(sans.success, JSON.stringify(sans.error?.issues)).toBe(true);
	});

	it('le schéma des options (routes de modèles) le retire sans le garder', () => {
		const parsed = optionsSchema.safeParse({ courseQuestion: true });
		expect(parsed.success).toBe(true);
		if (!parsed.success) return;
		expect(parsed.data).toEqual({});
	});
});

// Éditeur : lecture et écriture de l'intention → template-intent.test.ts (ADR 0057)
