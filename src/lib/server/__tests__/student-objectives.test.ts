/**
 * Objectifs d'un chapitre, côté élève (objectifs-chapitre, étape 3, PR 3)
 * =======================================================================
 *
 * Phase 0 validée par David le 2026-12-27 : état calculé à la place de la case,
 * « M'entraîner » et « Me tester », brouillons jamais montrés, réponses
 * illisibles → « Progression indisponible » mais les boutons restent.
 */

import { describe, it, expect } from 'vitest';
import { loadStudentObjectives } from '../objective-mastery';
import { resolveTestLaunch } from '#lib/utils/test-launch.ts';
import { practiceReturn } from '#lib/navigation/return-links.ts';

// Données fictives
const T1 = '11111111-1111-4111-8111-111111111111';
const T2 = '22222222-2222-4222-8222-222222222222';
const DRAFT = '33333333-3333-4333-8333-333333333333';
const COURSE_CARD = '55555555-5555-4555-8555-555555555555';
const CHAPTER = '99999999-9999-4999-8999-999999999999';

type Row = Record<string, unknown>;
type Result = { data: Row[] | null; error: { message: string } | null };

/** Client factice : applique `eq` et `in` aux lignes de chaque table. */
function client(tables: Record<string, Result>) {
	return {
		from: (table: string) => {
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
const PANNE: Result = { data: null, error: { message: 'boom' } };

function answer(
	template: string,
	day: string,
	success: boolean,
	help = false,
	student = 'e-1',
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

function objective(id: string, practice: string[], test: string[]) {
	return { id, practiceTemplateIds: practice, testTemplateIds: test };
}

function load(attempts: Result, items: ReturnType<typeof objective>[], templates = TEMPLATES) {
	const supabase = client({ question_templates: templates, skill_attempts: attempts });
	return loadStudentObjectives(
		// @ts-expect-error -- client réduit aux appels utilisés
		supabase,
		{ items, studentId: 'e-1', chapterId: CHAPTER }
	);
}

function launchOf(href: string | null | undefined) {
	const params = new URL(href!, 'http://localhost').searchParams;
	const launch = resolveTestLaunch(params);
	if (launch.kind !== 'start') throw new Error(`lien qui ne se lance pas : ${launch.kind}`);
	return { launch, params };
}

describe('loadStudentObjectives', () => {
	it('état calculé sur les réponses de cet élève, coup de pouce ignoré', async () => {
		const [o] = await load(
			{
				data: [
					answer(T1, '20', true),
					answer(T1, '21', true),
					answer(T1, '22', false, true),
					answer(T2, '20', true),
					answer(T2, '21', true, true),
					answer(T2, '21', true, false, 'e-2')
				],
				error: null
			},
			[objective('o-1', [], [T1, T2])]
		);
		expect(o.study.mastery).toEqual({ mastered: 1, total: 2, started: true });
	});

	it('réponses auto-évaluées (flash-cards, révision) ignorées, réussies ou ratées', async () => {
		const self = (template: string, day: string, success: boolean, source = 'student_self') =>
			answer(template, day, success, false, 'e-1', source);
		const [o, vert] = await load(
			{
				data: [
					self(T2, '20', true),
					self(T2, '21', true, 'srs'),
					answer(T1, '20', true),
					answer(T1, '21', true),
					self(T1, '22', false)
				],
				error: null
			},
			[objective('o-1', [], [T2]), objective('o-2', [], [T1])]
		);
		expect(o.study.mastery).toEqual({ mastered: 0, total: 1, started: false });
		expect(vert.study.mastery).toEqual({ mastered: 1, total: 1, started: true });
	});

	it('« Me tester » : Saisie, une question par modèle publié, sans coup de pouce, retour au chapitre', async () => {
		const [o] = await load({ data: [], error: null }, [objective('o-1', [], [T1, DRAFT, T2])]);
		const { launch, params } = launchOf(o.study.testHref);
		expect(launch.mode).toBe('typing');
		expect(launch.noHint).toBe(true);
		expect(launch.lines.map((l) => [l.templateId, l.quantity])).toEqual([
			[T1, 1],
			[T2, 1]
		]);
		expect(practiceReturn(params)).toEqual({
			href: `/dashboard/student/cours/${CHAPTER}`,
			label: 'Retour au chapitre'
		});
		expect(o.study.practiceHref).toBeNull();
	});

	it('« M’entraîner » : Saisie avec coup de pouce, au moins cinq questions', async () => {
		const [un, deux] = await load({ data: [], error: null }, [
			objective('o-1', [T1], []),
			objective('o-2', [T1, T2], [])
		]);
		const first = launchOf(un.study.practiceHref).launch;
		expect(first.mode).toBe('typing');
		expect(first.noHint).toBeUndefined();
		expect(first.lines.map((l) => l.quantity)).toEqual([5]);
		expect(launchOf(deux.study.practiceHref).launch.lines.map((l) => l.quantity)).toEqual([3, 3]);
	});

	it('« Me tester » vide ou tout en brouillon : pas de bouton, la case reste', async () => {
		const items = await load({ data: [], error: null }, [
			objective('o-1', [T1], []),
			objective('o-2', [DRAFT], [DRAFT])
		]);
		expect(items.map((o) => o.study.mastery)).toEqual([null, null]);
		expect(items.map((o) => o.study.testHref)).toEqual([null, null]);
		expect(items[1].study.practiceHref).toBeNull();
	});

	it('carte de cours (auto-évaluée) : jamais dans « me tester », gardée dans « m’entraîner »', async () => {
		const [seule, mixte] = await load({ data: [], error: null }, [
			objective('o-1', [COURSE_CARD], [COURSE_CARD]),
			objective('o-2', [], [T1, COURSE_CARD])
		]);
		expect(seule.study.mastery).toBeNull();
		expect(seule.study.testHref).toBeNull();
		expect(seule.study.practiceHref).toContain(COURSE_CARD);
		expect(mixte.study.mastery).toEqual({ mastered: 0, total: 1, started: false });
		expect(mixte.study.testHref).not.toContain(COURSE_CARD);
	});

	it('aucun brouillon ni disparu ne part vers l’élève', async () => {
		const [o] = await load({ data: [], error: null }, [objective('o-1', [DRAFT, T1], [T2, DRAFT])]);
		expect(o.practiceTemplateIds).toEqual([T1]);
		expect(o.testTemplateIds).toEqual([T2]);
		expect(JSON.stringify(o)).not.toContain(DRAFT);
	});

	it('réponses illisibles : indisponible, les boutons restent', async () => {
		const [o] = await load(PANNE, [objective('o-1', [T1], [T1])]);
		expect(o.study.mastery).toBe('unavailable');
		expect(o.study.testHref).not.toBeNull();
		expect(o.study.practiceHref).not.toBeNull();
	});

	it('modèles illisibles : indisponible, jamais « à cocher toi-même », les boutons restent', async () => {
		const [o, sans] = await load(
			{ data: [], error: null },
			[objective('o-1', [T1], [T1]), objective('o-2', [], [])],
			PANNE
		);
		expect(o.study.mastery).toBe('unavailable');
		expect(o.study.testHref).not.toBeNull();
		expect(sans.study.mastery).toBeNull();
	});
});
