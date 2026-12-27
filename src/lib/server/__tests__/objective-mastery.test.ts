/**
 * État calculé des objectifs, côté prof (objectifs-chapitre, étape 3, PR 2)
 * =========================================================================
 *
 * Phase 0 validée par David le 2026-12-27 : un objectif qui a des modèles
 * « me tester » PUBLIÉS n'a plus de case, son état se calcule ; un brouillon ne
 * compte pas ; toute réponse donnée coup de pouce ouvert est ignorée.
 */

import { describe, it, expect } from 'vitest';
import { loadObjectiveMastery } from '../objective-mastery';

// Données fictives
const T1 = '11111111-1111-4111-8111-111111111111';
const T2 = '22222222-2222-4222-8222-222222222222';
const COURSE_CARD = '55555555-5555-4555-8555-555555555555';
const DRAFT = '33333333-3333-4333-8333-333333333333';

type Row = Record<string, unknown>;
type Result = { data: Row[] | null; error: { message: string } | null };

/** Client factice : applique `eq` et `in` aux lignes de chaque table. */
function client(tables: Record<string, Result>) {
	const read: string[] = [];
	return {
		read,
		supabase: {
			from: (table: string) => {
				read.push(table);
				const result = tables[table];
				let rows = result.data;
				const chain = {
					select: () => chain,
					eq: (col: string, value: unknown) => {
						rows = rows?.filter((r) => r[col] === value) ?? null;
						return chain;
					},
					in: (col: string, values: unknown[]) => {
						rows = rows?.filter((r) => values.includes(r[col])) ?? null;
						return chain;
					},
					not: () => chain,
					order: () => chain,
					range: (from: number, to: number) =>
						Promise.resolve({ ...result, data: rows?.slice(from, to + 1) ?? null })
				};
				return chain;
			}
		}
	};
}

const TEMPLATES: Result = {
	data: [
		{ id: T1, status: 'published' },
		{ id: T2, status: 'published' },
		{ id: DRAFT, status: 'draft' },
		{ id: COURSE_CARD, status: 'published', options: { courseCard: true } }
	],
	error: null
};

function answer(
	student: string,
	template: string,
	day: string,
	success: boolean,
	help = false,
	source = 'auto'
) {
	return {
		student_id: student,
		template_id: template,
		created_at: `2026-12-${day}T09:00:00Z`,
		success,
		with_help: help,
		source
	};
}

function load(
	tables: Record<string, Result>,
	items: { id: string; testTemplateIds: string[] }[],
	students = ['e-1', 'e-2']
) {
	const c = client(tables);
	// @ts-expect-error -- client réduit aux appels utilisés
	return { ...c, result: loadObjectiveMastery(c.supabase, { items, studentIds: students }) };
}

describe('loadObjectiveMastery', () => {
	it('compte les modèles réussis de chaque élève', async () => {
		const { result } = load(
			{
				question_templates: TEMPLATES,
				skill_attempts: {
					data: [
						answer('e-1', T1, '20', true),
						answer('e-1', T1, '21', true),
						answer('e-2', T2, '21', false)
					],
					error: null
				}
			},
			[{ id: 'o-1', testTemplateIds: [T1, T2] }]
		);
		const m = await result;
		expect(m.computedIds).toEqual(['o-1']);
		expect(m.unavailable).toBe(false);
		expect(m.byStudent['e-1']['o-1']).toEqual({ mastered: 1, total: 2, started: true });
		expect(m.byStudent['e-2']['o-1']).toEqual({ mastered: 0, total: 2, started: true });
	});

	it('ignore toute réponse donnée coup de pouce ouvert, juste ou fausse', async () => {
		const { result } = load(
			{
				question_templates: TEMPLATES,
				skill_attempts: {
					data: [
						// Une juste avec aide ne valide pas
						answer('e-1', T1, '20', true),
						answer('e-1', T1, '21', true, true),
						// Une fausse avec aide n'efface rien
						answer('e-2', T1, '20', true),
						answer('e-2', T1, '21', true),
						answer('e-2', T1, '22', false, true)
					],
					error: null
				}
			},
			[{ id: 'o-1', testTemplateIds: [T1] }]
		);
		const m = await result;
		expect(m.byStudent['e-1']['o-1'].mastered).toBe(0);
		expect(m.byStudent['e-2']['o-1'].mastered).toBe(1);
	});

	it('ignore les réponses auto-évaluées', async () => {
		const { result } = load(
			{
				question_templates: TEMPLATES,
				skill_attempts: {
					data: [
						answer('e-1', T1, '20', true, false, 'student_self'),
						answer('e-1', T1, '21', true, false, 'student_self')
					],
					error: null
				}
			},
			[{ id: 'o-1', testTemplateIds: [T1] }]
		);
		expect((await result).byStudent['e-1']['o-1']).toEqual({
			mastered: 0,
			total: 1,
			started: false
		});
	});

	it('un brouillon ne compte pas ; tout en brouillon ou supprimé → case à cocher', async () => {
		const { result } = load(
			{ question_templates: TEMPLATES, skill_attempts: { data: [], error: null } },
			[
				{ id: 'o-1', testTemplateIds: [T1, DRAFT] },
				{ id: 'o-2', testTemplateIds: [DRAFT] },
				{ id: 'o-3', testTemplateIds: ['44444444-4444-4444-8444-444444444444'] },
				{ id: 'o-4', testTemplateIds: [] },
				// Une carte de cours s'auto-évalue : elle ne compte pas non plus
				{ id: 'o-5', testTemplateIds: [COURSE_CARD] }
			]
		);
		const m = await result;
		expect(m.computedIds).toEqual(['o-1']);
		expect(m.byStudent['e-1']).toEqual({ 'o-1': { mastered: 0, total: 1, started: false } });
	});

	it('sans modèle « me tester », rien ne se lit', async () => {
		const { result, read } = load({}, [{ id: 'o-1', testTemplateIds: [] }]);
		expect(await result).toEqual({ computedIds: [], byStudent: {}, unavailable: false });
		expect(read).toEqual([]);
	});

	it('réponses illisibles → indisponible, les objectifs restent calculés', async () => {
		const { result } = load(
			{
				question_templates: TEMPLATES,
				skill_attempts: { data: null, error: { message: 'boom' } }
			},
			[{ id: 'o-1', testTemplateIds: [T1] }]
		);
		expect(await result).toEqual({ computedIds: ['o-1'], byStudent: {}, unavailable: true });
	});

	it('modèles illisibles → indisponible, jamais « case non cochée »', async () => {
		const { result } = load(
			{
				question_templates: { data: null, error: { message: 'boom' } },
				skill_attempts: { data: [], error: null }
			},
			[
				{ id: 'o-1', testTemplateIds: [T1] },
				{ id: 'o-2', testTemplateIds: [] }
			]
		);
		expect(await result).toEqual({ computedIds: ['o-1'], byStudent: {}, unavailable: true });
	});
});
