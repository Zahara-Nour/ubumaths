/**
 * Un modèle lu en base passe le schéma strict (L226)
 *
 * `toQuestionTemplate` garde les colonnes portées par la base (`created_at`,
 * `updated_at`, `created_by`) ; le schéma strict de l'éditeur ne les connaît pas.
 * `pnpm question:specs --template <uuid>` jugeait donc tout modèle lu en base
 * « NON importable » (Unrecognized keys), même vert partout ailleurs.
 */

import { describe, it, expect } from 'vitest';
import { checkTemplate } from '../check-template';
import type { QuestionTemplate } from '#lib/questions/types.ts';
import { templateMarkdown } from '#lib/ubumark/index.ts';

// ============================================================================
// FIXTURES
// ============================================================================

/** Somme de deux entiers, avec les colonnes qu'ajoute la lecture en base */
function templateFromDatabase(): QuestionTemplate {
	return {
		id: '00000000-0000-4000-8000-000000000001',
		title: 'Somme',
		status: 'published',
		variations: [
			{
				statement: templateMarkdown('Calculer $${{a}} + {{b}}$$ : $?$'),
				variables: [
					{ name: 'a', expression: '1..5' },
					{ name: 'b', expression: '1..5' }
				],
				blanks: [{ expectedAnswer: '{{eval:a+b}}' }],
				correction: { steps: [] }
			}
		],
		grades: ['CP'],
		level: 1,
		testSpecs: [
			{
				description: 'bonne réponse',
				variables: { a: '2', b: '3' },
				answers: ['5'],
				expected: { status: 'correct' }
			}
		],
		created_at: '2026-12-19T10:00:00Z',
		updated_at: '2026-12-19T11:00:00Z',
		created_by: '00000000-0000-4000-8000-000000000002'
	};
}

// ============================================================================
// TESTS
// ============================================================================

describe('checkTemplate : modèle lu en base', () => {
	it('les colonnes de la base ne font pas échouer le schéma strict', () => {
		const rapport = checkTemplate(templateFromDatabase());
		expect(rapport.reasons.filter((r) => /Unrecognized/i.test(r))).toEqual([]);
		expect(rapport.passed).toBe(true);
	});
});
