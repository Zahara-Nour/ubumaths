/**
 * Integration Tests: Curriculum tracking — alimentation & coverage (Phase 1, brique 2)
 * ====================================================================================
 *
 * Exercises the tagging + cahier-de-texte alimentation endpoints:
 *   - /api/teacher/curriculum/exercise-tags             (GET, POST, DELETE)
 *   - /api/teacher/curriculum/activities                (GET, POST)
 *   - /api/teacher/curriculum/activities/[activityId]   (DELETE)
 *   - /api/teacher/curriculum/coverage                  (GET : bilan, lecture seule)
 *   - /api/teacher/curriculum/coverage/preview          (POST : calcul à blanc, PR 4)
 *
 * Core behaviour: AUTO coverage is materialized from tagged exercise activities
 * and cited resources (reconcileCoverage). Depuis la PR 3 du chantier
 * `cahier-de-texte` (2026-12-08), la couche MANUELLE vient des pastilles
 * `[[point:…]]` du texte : plus de case cochée.
 *
 * Requires local Supabase (`pnpm db:start` + `pnpm db:reset`).
 *
 * @vitest-environment node
 */

import { describe, it, expect, beforeAll, afterAll, beforeEach, vi } from 'vitest';
import { present } from '../helpers/present';
import type { SupabaseClient, User } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';

import {
	GET as tagsGET,
	POST as tagsPOST,
	DELETE as tagsDELETE
} from '../../src/routes/api/teacher/curriculum/exercise-tags/+server';
import {
	GET as actGET,
	POST as actPOST
} from '../../src/routes/api/teacher/curriculum/activities/+server';
import { DELETE as actDELETE } from '../../src/routes/api/teacher/curriculum/activities/[activityId]/+server';
import { GET as covGET } from '../../src/routes/api/teacher/curriculum/coverage/+server';
import { POST as previewPOST } from '../../src/routes/api/teacher/curriculum/coverage/preview/+server';

import {
	computeEntryCoverage,
	EntryNotReadableError,
	reconcileCoverage
} from '#lib/server/curriculum-coverage.ts';
import { fetchWorksheetCitations } from '#lib/server/worksheets/citations.ts';
import { latestTestVersionId } from '../helpers/database/trigger-test-helpers';
import {
	createServiceRoleClient,
	createAuthenticatedClient,
	TestData,
	cleanupCompetenceTestData
} from '../helpers/competence-referentiel.helpers';

// Grade dédié aux fixtures : les seeds du programme peuplent la 6ᵉ et la 1ʳᵉ spé, donc
// poser les tests sur '5' les isole du référentiel réel (et de sa purge).
const TEST_GRADE = '5';

let service: SupabaseClient<Database>;
const createdNodeIds: string[] = [];

beforeAll(() => {
	service = createServiceRoleClient();
});

afterAll(async () => {
	await cleanupCurriculum();
	await cleanupCompetenceTestData();
});

beforeEach(async () => {
	await cleanupCurriculum();
	await cleanupCompetenceTestData();
});

async function cleanupCurriculum() {
	// Ordre imposé par les clés étrangères : `question_template_points.point_id`
	// est ON DELETE RESTRICT, donc un point encore tagué par une question bloque
	// la purge du thème qui le porte. Les templates partent d'abord (leurs tags
	// tombent en cascade), les points ensuite.
	// Évaluations d'abord (leur série refuse la suppression tant qu'elles existent)
	const { data: testSeries } = await service
		.from('series' as never)
		.select('id')
		.eq('grade', TEST_GRADE);
	const seriesIds = ((testSeries ?? []) as { id: string }[]).map((s) => s.id);
	if (seriesIds.length > 0) {
		await service
			.from('evaluations' as never)
			.delete()
			.in('series_id', seriesIds);
		await service
			.from('series' as never)
			.delete()
			.in('id', seriesIds);
	}
	await service
		.from('question_templates' as never)
		.delete()
		.contains('grades', [TEST_GRADE]);
	// Points NEUFS puis nœuds (les modèles sont déjà partis : leur rangement et leurs tags aussi).
	if (createdNodeIds.length > 0) {
		// Tags et rangements d'exercices d'abord : ils tiennent les points et les nœuds.
		const { data: testPoints } = await service
			.from('curriculum_points')
			.select('id')
			.in('node_id', createdNodeIds);
		const testPointIds = (testPoints ?? []).map((p) => p.id);
		if (testPointIds.length > 0) {
			await service.from('exercise_curriculum_points').delete().in('point_id', testPointIds);
			// Supprimer un point travaillé ou couvert est refusé (L112) : son travail d'abord
			await service.from('journal_entry_points').delete().in('point_id', testPointIds);
			await service.from('student_point_state').delete().in('point_id', testPointIds);
		}
		await service.from('exercise_classifications').delete().in('node_id', createdNodeIds);
		await service.from('curriculum_points').delete().in('node_id', createdNodeIds);
		// Enfants d'abord : parent_id est en RESTRICT.
		for (const kind of ['notion', 'branch']) {
			await service.from('classification_nodes').delete().in('id', createdNodeIds).eq('kind', kind);
		}
		createdNodeIds.length = 0;
	}
}

// ---------------------------------------------------------------------------
// Fixtures
// ---------------------------------------------------------------------------

/**
 * Une notion neuve (branche > notion) : porte les points NEUFS et range les modèles.
 * Renvoie l'id de la notion.
 */
async function makeNotion(): Promise<string> {
	const tag = crypto.randomUUID().slice(0, 8);
	const { data: branch, error: bErr } = await service
		.from('classification_nodes')
		.insert({ kind: 'branch', name: `TEST branche ${tag}`, parent_id: null, position: 900 })
		.select('id')
		.single();
	if (bErr) throw new Error(`branche : ${bErr.message}`);
	createdNodeIds.push(branch.id);
	const { data: notion, error: nErr } = await service
		.from('classification_nodes')
		.insert({ kind: 'notion', name: `TEST notion ${tag}`, parent_id: branch.id, position: 0 })
		.select('id')
		.single();
	if (nErr) throw new Error(`notion : ${nErr.message}`);
	createdNodeIds.push(notion.id);
	return notion.id;
}

/**
 * Un point NEUF sur une notion. Un modèle ne peut porter qu'un point neuf par
 * programme : deux points d'un même modèle ont donc deux `grade` différents.
 */
async function svcNewPoint(notionId: string, name: string, grade = TEST_GRADE): Promise<string> {
	const { data, error } = await service
		.from('curriculum_points')
		.insert({
			code: `TST-${crypto.randomUUID().slice(0, 8)}`,
			name,
			kind: 'savoir_faire',
			grade,
			display_order: 0,
			node_id: notionId
		})
		.select('id')
		.single();
	if (error) throw new Error(`point neuf : ${error.message}`);
	return data.id;
}

interface Ctx {
	teacher: { id: string; email: string };
	teacherUser: User;
	classId: string;
	entryId: string;
}

async function setup(): Promise<Ctx> {
	const teacher = await TestData.profile().withRole('teacher').create();
	const klass = await TestData.class().create();
	const { data: entry, error } = await service
		.from('class_journal_entries' as never)
		.insert({ class_id: (klass as { id: string }).id, entry_date: '2026-01-15' } as never)
		.select('id')
		.single();
	if (error) throw new Error(`journal entry: ${error.message}`);
	return {
		teacher,
		teacherUser: { id: teacher.id } as User,
		classId: (klass as { id: string }).id,
		entryId: (entry as { id: string }).id
	};
}

/** Create an exercise owned by `teacherId`, tagged with the given points. */
/**
 * Un exercice tagué avec ces points. La base n'accepte un point neuf que sur un
 * exercice rangé sur son nœud (règle 1) : l'exercice est donc rangé sur le nœud
 * de chaque point neuf, et sur `rangeOn` en plus.
 */
async function makeTaggedExercise(
	teacherId: string,
	pointIds: string[],
	rangeOn: string[] = []
): Promise<string> {
	const exercise = await TestData.exercise(teacherId).create();
	const exId = (exercise as { id: string }).id;
	const { data: points, error: pErr } =
		pointIds.length > 0
			? await service.from('curriculum_points').select('node_id').in('id', pointIds)
			: { data: [], error: null };
	if (pErr) throw new Error(`points de l'exercice : ${pErr.message}`);
	const nodeIds = [
		...new Set([
			...rangeOn,
			...(points ?? []).map((p) => p.node_id).filter((id): id is string => id !== null)
		])
	];
	if (nodeIds.length > 0) {
		const { error } = await service
			.from('exercise_classifications')
			.insert(nodeIds.map((node_id, position) => ({ exercise_id: exId, node_id, position })));
		if (error) throw new Error(`rangement de l'exercice : ${error.message}`);
	}
	if (pointIds.length > 0) {
		const { error } = await service
			.from('exercise_curriculum_points' as never)
			.insert(pointIds.map((p) => ({ exercise_id: exId, point_id: p })) as never);
		if (error) throw new Error(`tag exercise: ${error.message}`);
	}
	return exId;
}

/**
 * Un template de questions tagué sur les points donnés.
 *
 * Publié par défaut : c'est le statut qu'exige la résolution d'une évaluation.
 */
async function makeTaggedTemplate(
	pointIds: string[],
	opts?: { status?: 'draft' | 'published'; notionId?: string }
): Promise<{ id: string }> {
	const { data, error } = await service
		.from('question_templates' as never)
		.insert({
			title: 'Question de test',
			status: opts?.status ?? 'published',
			type: 'fill_in_blanks',
			grades: [TEST_GRADE],
			classification_node_id: opts?.notionId ?? null,
			level: 1,
			variations: [{ blanks: [{ expectedAnswer: '2' }], statement: 'Calculer $1 + 1 = ?$' }]
		} as never)
		.select('id')
		.single();
	if (error) throw new Error(`template: ${error.message}`);

	const id = (data as { id: string }).id;
	if (pointIds.length > 0) {
		const { error: tagErr } = await service
			.from('question_template_points' as never)
			.insert(pointIds.map((point_id) => ({ template_id: id, point_id })) as never);
		if (tagErr) throw new Error(`tag template: ${tagErr.message}`);
	}
	return { id };
}

/** Une série du niveau de test qui porte les modèles donnés. Rend son identifiant. */
async function makeSeries(teacherId: string, templateIds: string[]): Promise<string> {
	const { data, error } = await service
		.from('series' as never)
		.insert({
			title: 'Série de test',
			grade: TEST_GRADE,
			created_by: teacherId,
			items: templateIds.map((templateId) => ({ templateId, quantity: 1, delay: 20 }))
		} as never)
		.select('id')
		.single();
	if (error) throw new Error(`series: ${error.message}`);
	return (data as { id: string }).id;
}

/**
 * Une évaluation dont la SÉRIE porte les modèles donnés (un par template
 * attendu). Rend l'identifiant de l'ÉVALUATION (Q29).
 */
async function makeAssessment(teacherId: string, templateIds: string[]): Promise<string> {
	const seriesId = await makeSeries(teacherId, templateIds);
	const { data, error } = await service
		.from('evaluations' as never)
		.insert({
			series_id: seriesId,
			form: 'interactive',
			status: 'published',
			created_by: teacherId
		} as never)
		.select('id')
		.single();
	if (error) throw new Error(`evaluation: ${error.message}`);
	return (data as { id: string }).id;
}

// ---------------------------------------------------------------------------
// Locals / request helpers
// ---------------------------------------------------------------------------

function buildLocals(userOrNull: User | null): App.Locals {
	return {
		supabase: service as unknown as App.Locals['supabase'],
		safeGetSession: vi.fn().mockResolvedValue({ user: userOrNull }),
		user: userOrNull,
		profile: null,
		requestId: crypto.randomUUID()
	} as unknown as App.Locals;
}

function req(body: unknown, method: 'POST' = 'POST'): Request {
	return new Request('http://localhost/api/teacher/curriculum', {
		method,
		headers: { 'Content-Type': 'application/json' },
		body: JSON.stringify(body)
	});
}

function urlWith(query: Record<string, string>): URL {
	const u = new URL('http://localhost/api/teacher/curriculum');
	for (const [k, v] of Object.entries(query)) u.searchParams.set(k, v);
	return u;
}

/** Lignes de couverture écrites pour la séance, en Map<point_id, source>. */
async function coverageMap(ctx: Ctx): Promise<Map<string, string>> {
	const { data, error } = await service
		.from('journal_entry_points')
		.select('point_id, source')
		.eq('entry_id', ctx.entryId);
	if (error) throw new Error(`lecture de la couverture : ${error.message}`);
	return new Map((data ?? []).map((c) => [c.point_id, c.source]));
}

/**
 * Donne à la classe de la séance le niveau des points de test : une pastille
 * ne compte que pour un point du programme de la classe (ou de sa liste
 * d'automatismes), et une classe sans niveau n'en a pas (revue F10 de la PR 3).
 */
async function setClassGrade(ctx: Ctx): Promise<void> {
	const { error } = await service
		.from('classes')
		.update({ grade: TEST_GRADE })
		.eq('id', ctx.classId);
	if (error) throw new Error(`niveau de la classe : ${error.message}`);
}

/**
 * Ajoute une pastille `[[point:…]]` au texte de la séance, puis réconcilie comme
 * l'enregistrement (la couche manuelle depuis la PR 3 du chantier cahier-de-texte).
 */
async function addPastille(ctx: Ctx, pointId: string): Promise<void> {
	await setClassGrade(ctx);
	const { data, error } = await service
		.from('class_journal_entries')
		.select('lesson_content')
		.eq('id', ctx.entryId)
		.single();
	if (error) throw new Error(`lecture du contenu : ${error.message}`);
	const content = `${data.lesson_content ?? ''} [[point:${pointId}|Point]]`;
	const { error: upErr } = await service
		.from('class_journal_entries')
		.update({ lesson_content: content })
		.eq('id', ctx.entryId);
	if (upErr) throw new Error(`écriture du contenu : ${upErr.message}`);
	await reconcileCoverage(service, ctx.entryId);
}

async function addExerciseActivity(ctx: Ctx, exerciseId: string): Promise<string> {
	const res = await actPOST({
		request: req({ entry_id: ctx.entryId, kind: 'exercise', exercise_id: exerciseId }),
		locals: buildLocals(ctx.teacherUser)
	} as never);
	const data = await res.json();
	return data.activity.id as string;
}

/** Ajoute une activité d'un type quelconque et renvoie la réponse brute. */
async function addActivity(ctx: Ctx, body: Record<string, unknown>): Promise<Response> {
	return actPOST({
		request: req({ entry_id: ctx.entryId, ...body }),
		locals: buildLocals(ctx.teacherUser)
	} as never);
}

/** Idem, mais renvoie directement l'identifiant de l'activité créée. */
async function addActivityId(ctx: Ctx, body: Record<string, unknown>): Promise<string> {
	const res = await addActivity(ctx, body);
	const data = await res.json();
	if (res.status !== 201) throw new Error(`activité refusée (${res.status}) : ${data.error}`);
	return data.activity.id as string;
}

// ============================================================================
// 1. Exercise tagging
// ============================================================================

describe('Exercise tagging', () => {
	it('tags an exercise with a point (201) and is idempotent', async () => {
		expect.assertions(2);
		const ctx = await setup();
		const notion = await makeNotion();
		const point = await svcNewPoint(notion, 'P');
		const exId = { id: await makeTaggedExercise(ctx.teacher.id, [], [notion]) };

		const r1 = await tagsPOST({
			request: req({ exercise_id: exId.id, point_id: point }),
			locals: buildLocals(ctx.teacherUser)
		} as never);
		expect(r1.status).toBe(201);

		const r2 = await tagsPOST({
			request: req({ exercise_id: exId.id, point_id: point }),
			locals: buildLocals(ctx.teacherUser)
		} as never);
		expect(r2.status).toBe(200); // already tagged
	});

	it('lists and removes a tag', async () => {
		expect.assertions(2);
		const ctx = await setup();
		const point = await svcNewPoint(await makeNotion(), 'P');
		const exId = await makeTaggedExercise(ctx.teacher.id, [point]);

		const list = await tagsGET({
			url: urlWith({ exercise_id: exId }),
			locals: buildLocals(ctx.teacherUser)
		} as never);
		expect((await list.json()).tags).toHaveLength(1);

		await tagsDELETE({
			url: urlWith({ exercise_id: exId, point_id: point }),
			locals: buildLocals(ctx.teacherUser)
		} as never);
		const list2 = await tagsGET({
			url: urlWith({ exercise_id: exId }),
			locals: buildLocals(ctx.teacherUser)
		} as never);
		expect((await list2.json()).tags).toHaveLength(0);
	});

	it('returns 400 when tagging with an unknown exercise (FK)', async () => {
		expect.assertions(1);
		const ctx = await setup();
		const point = await svcNewPoint(await makeNotion(), 'P');
		const res = await tagsPOST({
			request: req({ exercise_id: crypto.randomUUID(), point_id: point }),
			locals: buildLocals(ctx.teacherUser)
		} as never);
		expect(res.status).toBe(400);
	});

	it('retirer un tag absent : 404, pas un faux succès', async () => {
		expect.assertions(1);
		const ctx = await setup();
		const point = await svcNewPoint(await makeNotion(), 'P');
		const exId = await makeTaggedExercise(ctx.teacher.id, []);
		const res = await tagsDELETE({
			url: urlWith({ exercise_id: exId, point_id: point }),
			locals: buildLocals(ctx.teacherUser)
		} as never);
		expect(res.status).toBe(404);
	});

	it('rejects 403 for a student', async () => {
		expect.assertions(1);
		const s = await TestData.profile().withRole('student').create();
		const point = await svcNewPoint(await makeNotion(), 'P');
		await expect(
			tagsPOST({
				request: req({ exercise_id: crypto.randomUUID(), point_id: point }),
				locals: buildLocals({ id: s.id } as User)
			} as never)
		).rejects.toMatchObject({ status: 403 });
	});
});

// ============================================================================
// 2. Activities
// ============================================================================

describe('Journal entry activities', () => {
	it('adds an exercise activity (201)', async () => {
		expect.assertions(2);
		const ctx = await setup();
		const exId = await makeTaggedExercise(ctx.teacher.id, []);
		const res = await actPOST({
			request: req({ entry_id: ctx.entryId, kind: 'exercise', exercise_id: exId }),
			locals: buildLocals(ctx.teacherUser)
		} as never);
		expect(res.status).toBe(201);
		expect((await res.json()).activity).toMatchObject({ kind: 'exercise', exercise_id: exId });
	});

	it('adds a course activity with a free label (201)', async () => {
		expect.assertions(1);
		const ctx = await setup();
		const res = await actPOST({
			request: req({ entry_id: ctx.entryId, kind: 'course', label: 'Définition d’une fraction' }),
			locals: buildLocals(ctx.teacherUser)
		} as never);
		expect(res.status).toBe(201);
	});

	it('returns 400 for a course activity without chapter nor label', async () => {
		expect.assertions(1);
		const ctx = await setup();
		const res = await actPOST({
			request: req({ entry_id: ctx.entryId, kind: 'course' }),
			locals: buildLocals(ctx.teacherUser)
		} as never);
		expect(res.status).toBe(400);
	});

	it('adds a textbook activity with a reference (201)', async () => {
		expect.assertions(1);
		const ctx = await setup();
		const res = await actPOST({
			request: req({
				entry_id: ctx.entryId,
				kind: 'textbook',
				textbook_ref: { label: 'Sésamath 6e p.42 n°12', page: '42', numero: '12' }
			}),
			locals: buildLocals(ctx.teacherUser)
		} as never);
		expect(res.status).toBe(201);
	});

	it('returns 400 for a textbook activity without a reference', async () => {
		expect.assertions(1);
		const ctx = await setup();
		const res = await actPOST({
			request: req({ entry_id: ctx.entryId, kind: 'textbook' }),
			locals: buildLocals(ctx.teacherUser)
		} as never);
		expect(res.status).toBe(400);
	});

	it('lists activities of an entry', async () => {
		expect.assertions(1);
		const ctx = await setup();
		await actPOST({
			request: req({ entry_id: ctx.entryId, kind: 'course', label: 'A' }),
			locals: buildLocals(ctx.teacherUser)
		} as never);
		const res = await actGET({
			url: urlWith({ entry_id: ctx.entryId }),
			locals: buildLocals(ctx.teacherUser)
		} as never);
		expect((await res.json()).activities).toHaveLength(1);
	});

	it('returns 404 when deleting a missing activity', async () => {
		expect.assertions(1);
		const ctx = await setup();
		const res = await actDELETE({
			locals: buildLocals(ctx.teacherUser),
			params: { activityId: crypto.randomUUID() }
		} as never);
		expect(res.status).toBe(404);
	});
});

// ============================================================================
// 3. Auto coverage reconciliation (the core)
// ============================================================================

describe('Auto coverage reconciliation', () => {
	it('materializes auto coverage from tagged exercises and reconciles on add/remove', async () => {
		expect.assertions(8);
		const ctx = await setup();
		const notion = await makeNotion();
		const [p1, p2, p3, p4] = [
			await svcNewPoint(notion, 'P1'),
			await svcNewPoint(notion, 'P2'),
			await svcNewPoint(notion, 'P3'),
			await svcNewPoint(await makeNotion(), 'P4')
		];

		const e1 = await makeTaggedExercise(ctx.teacher.id, [p1, p2]);
		const e2 = await makeTaggedExercise(ctx.teacher.id, [p2, p3]);

		// Add E1 → coverage {P1, P2} auto
		const a1 = await addExerciseActivity(ctx, e1);
		let cov = await coverageMap(ctx);
		expect(cov.size).toBe(2);
		expect(cov.get(p1)).toBe('auto');
		expect(cov.get(p2)).toBe('auto');

		// Add E2 → coverage {P1, P2, P3} (P2 deduped)
		await addExerciseActivity(ctx, e2);
		cov = await coverageMap(ctx);
		expect(cov.size).toBe(3);
		expect(cov.get(p3)).toBe('auto');

		// Remove E1 → P1 dropped (no longer backed), P2 kept (E2), P3 kept
		await actDELETE({ locals: buildLocals(ctx.teacherUser), params: { activityId: a1 } } as never);
		cov = await coverageMap(ctx);
		expect(cov.has(p1)).toBe(false);
		expect(cov.size).toBe(2);

		// Manual P4 + remove E2 → only P4 (manual) remains
		await addPastille(ctx, p4);
		const acts = await actGET({
			url: urlWith({ entry_id: ctx.entryId }),
			locals: buildLocals(ctx.teacherUser)
		} as never);
		const e2act = (await acts.json()).activities.find(
			(a: { exercise_id: string | null; id: string }) => a.exercise_id === e2
		);
		await actDELETE({
			locals: buildLocals(ctx.teacherUser),
			params: { activityId: e2act.id }
		} as never);
		cov = await coverageMap(ctx);
		expect([...cov.entries()]).toEqual([[p4, 'manual']]);
	});
});

// ============================================================================
// 3bis. Références citées DANS LE CONTENU de la séance
// ============================================================================

/**
 * Ce que le prof écrit vaut désignation.
 *
 * Le sujet de ces tests : demander la même information deux fois — une fois dans
 * le texte, une fois dans une carte « activités » — est la friction qui fait que
 * le suivi n'est pas rempli. Citer `[[exercice]]` dans la séance doit donc suffire
 * à faire remonter les points travaillés.
 */
describe('Références dans le contenu de la séance', () => {
	/** Écrit le contenu de la séance, puis réconcilie comme le fait l'action de sauvegarde. */
	async function writeLesson(ctx: Ctx, html: string): Promise<void> {
		const { error } = await service
			.from('class_journal_entries' as never)
			.update({ lesson_content: html } as never)
			.eq('id', ctx.entryId);
		if (error) throw new Error(`écriture du contenu : ${error.message}`);
		await reconcileCoverage(service, ctx.entryId);
	}

	/** Une fiche vide, prête à recevoir des exercices. */
	async function makeWorksheet(teacherId: string): Promise<string> {
		const { data, error } = await service
			.from('worksheets' as never)
			.insert({
				title: `Fiche ${crypto.randomUUID().slice(0, 8)}`,
				type: 'worksheet',
				status: 'published',
				created_by: teacherId
			} as never)
			.select('id')
			.single();
		if (error) throw new Error(`fiche : ${error.message}`);
		return (data as { id: string }).id;
	}

	/** Ajoute un exercice à la fin d'une fiche. */
	async function addToWorksheet(worksheetId: string, exerciseId: string): Promise<void> {
		const { count } = await service
			.from('worksheet_exercises' as never)
			.select('id', { count: 'exact', head: true })
			.eq('worksheet_id', worksheetId);
		const { error } = await service.from('worksheet_exercises' as never).insert({
			worksheet_id: worksheetId,
			exercise_id: exerciseId,
			exercise_version_id: await latestTestVersionId(exerciseId),
			position: (count ?? 0) + 1
		} as never);
		if (error) throw new Error(`jonction : ${error.message}`);
	}

	/** Place un exercice dans une fiche et renvoie l'identifiant de la JONCTION. */
	async function putInWorksheet(teacherId: string, exerciseId: string): Promise<string> {
		const { data: ws, error: wsError } = await service
			.from('worksheets' as never)
			.insert({
				title: `Fiche ${crypto.randomUUID().slice(0, 8)}`,
				type: 'worksheet',
				status: 'published',
				created_by: teacherId
			} as never)
			.select('id')
			.single();
		if (wsError) throw new Error(`fiche : ${wsError.message}`);

		const { data: link, error: linkError } = await service
			.from('worksheet_exercises' as never)
			.insert({
				worksheet_id: (ws as { id: string }).id,
				exercise_id: exerciseId,
				exercise_version_id: await latestTestVersionId(exerciseId),
				position: 3
			} as never)
			.select('id')
			.single();
		if (linkError) throw new Error(`jonction : ${linkError.message}`);
		return (link as { id: string }).id;
	}

	it('un exercice cité dans le contenu apporte ses points, sans aucune activité', async () => {
		expect.assertions(3);
		const ctx = await setup();
		const notion = await makeNotion();
		const point = await svcNewPoint(notion, 'P-contenu');
		const exercise = await makeTaggedExercise(ctx.teacher.id, [point]);

		await writeLesson(ctx, `<p>Faire [[exercise:${exercise}|Fractions]] en classe.</p>`);

		const cov = await coverageMap(ctx);
		expect(cov.size).toBe(1);
		expect(cov.has(point)).toBe(true);
		expect(cov.get(point)).toBe('auto');
	});

	it('un exercice cité dans un TRAVAIL À FAIRE apporte ses points', async () => {
		expect.assertions(3);
		// Le devoir compte autant que le cours : un exercice donné à faire à la
		// maison a bien été travaillé. Les travaux vivant dans leur propre table,
		// les oublier ici ferait disparaître de la couverture tout exercice cité
		// UNIQUEMENT dans un devoir — en silence, puisque la réconciliation retire
		// ce qu'elle ne voit plus.
		const ctx = await setup();
		const notion = await makeNotion();
		const point = await svcNewPoint(notion, 'P-devoir');
		const exercise = await makeTaggedExercise(ctx.teacher.id, [point]);

		const { error } = await service.from('journal_entry_homework' as never).insert({
			entry_id: ctx.entryId,
			content: `<p>Pour jeudi : [[exercise:${exercise}|Fractions]]</p>`,
			due_date: null
		} as never);
		expect(error).toBeNull();

		await reconcileCoverage(service, ctx.entryId);

		const cov = await coverageMap(ctx);
		expect(cov.has(point)).toBe(true);
		expect(cov.get(point)).toBe('auto');
	});

	it('retirer la citation d’un travail retire son point', async () => {
		expect.assertions(2);
		// La réconciliation est un calcul, pas un cumul : effacer le devoir doit
		// défaire la couverture qu'il avait apportée, comme pour le contenu de
		// séance.
		const ctx = await setup();
		const notion = await makeNotion();
		const point = await svcNewPoint(notion, 'P-devoir-retire');
		const exercise = await makeTaggedExercise(ctx.teacher.id, [point]);

		const { data: travail } = await service
			.from('journal_entry_homework')
			.insert({
				entry_id: ctx.entryId,
				content: `<p>[[exercise:${exercise}|Fractions]]</p>`,
				due_date: null
			} as never)
			.select('id')
			.single();
		await reconcileCoverage(service, ctx.entryId);
		expect((await coverageMap(ctx)).get(point)).toBe('auto');

		await service
			.from('journal_entry_homework' as never)
			.delete()
			.eq('id', present(travail, 'devoir inséré').id);
		await reconcileCoverage(service, ctx.entryId);

		expect((await coverageMap(ctx)).has(point)).toBe(false);
	});

	it('un EXERCICE DE FICHE cité apporte les points de l’exercice sous-jacent', async () => {
		expect.assertions(2);
		const ctx = await setup();
		const notion = await makeNotion();
		const point = await svcNewPoint(notion, 'P-fiche');
		const exercise = await makeTaggedExercise(ctx.teacher.id, [point]);
		// La citation porte l'identifiant de la JONCTION, pas celui de l'exercice :
		// c'est ce qui permet à l'élève de savoir quelle fiche ouvrir.
		const junction = await putInWorksheet(ctx.teacher.id, exercise);
		expect(junction).not.toBe(exercise);

		await writeLesson(ctx, `<p>Exercice 3 : [[worksheet_exercise:${junction}|Exercice 3]]</p>`);

		expect((await coverageMap(ctx)).get(point)).toBe('auto');
	});

	it('une FICHE citée avec `#3,4` apporte les points de ces exercices', async () => {
		expect.assertions(3);
		const ctx = await setup();
		const notion = await makeNotion();
		const [p3, p4, p5] = [
			await svcNewPoint(notion, 'P3'),
			await svcNewPoint(notion, 'P4'),
			await svcNewPoint(notion, 'P5')
		];

		// Trois exercices dans une fiche, un point chacun.
		const fiche = await makeWorksheet(ctx.teacher.id);
		for (const point of [p3, p4, p5]) {
			await addToWorksheet(fiche, await makeTaggedExercise(ctx.teacher.id, [point]));
		}

		await writeLesson(ctx, `<p>[[worksheet:${fiche}#1,2|Fiche — ex. 1 et 2]]</p>`);

		const cov = await coverageMap(ctx);
		expect(cov.has(p3)).toBe(true);
		expect(cov.has(p4)).toBe(true);
		// Le troisième n'est PAS cité : il ne doit rien apporter.
		expect(cov.has(p5)).toBe(false);
	});

	it('une fiche citée SANS sélection n’apporte aucun point', async () => {
		expect.assertions(1);
		const ctx = await setup();
		const point = await svcNewPoint(await makeNotion(), 'P-fiche-entiere');
		const fiche = await makeWorksheet(ctx.teacher.id);
		await addToWorksheet(fiche, await makeTaggedExercise(ctx.teacher.id, [point]));

		await writeLesson(ctx, `<p>[[worksheet:${fiche}|La fiche entière]]</p>`);

		// Rien ne dit lesquels de ses exercices ont été faits.
		expect((await coverageMap(ctx)).size).toBe(0);
	});

	it('une plage `#1-3` prend les bornes incluses', async () => {
		expect.assertions(1);
		const ctx = await setup();
		const notion = await makeNotion();
		const points = [
			await svcNewPoint(notion, 'A'),
			await svcNewPoint(notion, 'B'),
			await svcNewPoint(notion, 'C')
		];
		const fiche = await makeWorksheet(ctx.teacher.id);
		for (const point of points) {
			await addToWorksheet(fiche, await makeTaggedExercise(ctx.teacher.id, [point]));
		}

		await writeLesson(ctx, `<p>[[worksheet:${fiche}#1-3|Fiche — ex. 1 à 3]]</p>`);

		expect([...(await coverageMap(ctx)).keys()].sort()).toEqual([...points].sort());
	});

	it('signale un numéro qui n’existe pas, sans perdre les autres', async () => {
		expect.assertions(3);
		const ctx = await setup();
		const point = await svcNewPoint(await makeNotion(), 'P-unique');
		const fiche = await makeWorksheet(ctx.teacher.id);
		await addToWorksheet(fiche, await makeTaggedExercise(ctx.teacher.id, [point]));

		// La fiche n'a qu'un exercice : `#1,7` cite un numéro inexistant.
		await service
			.from('class_journal_entries' as never)
			.update({ lesson_content: `<p>[[worksheet:${fiche}#1,7|Fiche]]</p>` } as never)
			.eq('id', ctx.entryId);
		const rapport = await reconcileCoverage(service, ctx.entryId);

		// Le numéro valide compte quand même : une coquille ne doit pas tout perdre.
		expect((await coverageMap(ctx)).has(point)).toBe(true);
		expect(rapport.numerosIntrouvables).toHaveLength(1);
		expect(rapport.numerosIntrouvables[0].numeros).toEqual([7]);
	});

	it('retirer la citation du texte retire le point', async () => {
		expect.assertions(2);
		const ctx = await setup();
		const notion = await makeNotion();
		const point = await svcNewPoint(notion, 'P-retire');
		const exercise = await makeTaggedExercise(ctx.teacher.id, [point]);

		await writeLesson(ctx, `<p>[[exercise:${exercise}|Fractions]]</p>`);
		expect((await coverageMap(ctx)).has(point)).toBe(true);

		// Une référence `[[…]]` n'est pas de la prose : la retirer est un geste
		// aussi explicite que décocher une case.
		await writeLesson(ctx, '<p>Finalement, cours magistral.</p>');
		expect((await coverageMap(ctx)).has(point)).toBe(false);
	});

	it('le texte fait foi : une pastille effacée du texte retire son point', async () => {
		expect.assertions(2);
		const ctx = await setup();
		const point = await svcNewPoint(await makeNotion(), 'P-pastille');

		await addPastille(ctx, point);
		expect((await coverageMap(ctx)).get(point)).toBe('manual');

		await writeLesson(ctx, '<p>Aucune citation ici.</p>');
		expect((await coverageMap(ctx)).size).toBe(0);
	});

	it('dédoublonne un exercice cité deux fois, et cité en plus comme activité', async () => {
		expect.assertions(1);
		const ctx = await setup();
		const notion = await makeNotion();
		const point = await svcNewPoint(notion, 'P-doublon');
		const exercise = await makeTaggedExercise(ctx.teacher.id, [point]);

		await addExerciseActivity(ctx, exercise);
		await writeLesson(
			ctx,
			`<p>[[exercise:${exercise}|Une fois]] puis [[exercise:${exercise}|deux fois]]</p>`
		);

		// La couverture dit qu'un point a été travaillé, pas combien de fois il a
		// été mentionné.
		expect([...(await coverageMap(ctx)).keys()]).toEqual([point]);
	});
});

// ============================================================================
// 4. Manual coverage
// ============================================================================

describe('Pastilles de points (chantier cahier-de-texte, PR 3)', () => {
	it('une pastille écrit son point en manual, une fois même citée deux fois', async () => {
		expect.assertions(2);
		const ctx = await setup();
		const point = await svcNewPoint(await makeNotion(), 'P');

		await addPastille(ctx, point);
		await addPastille(ctx, point);
		const cov = await coverageMap(ctx);
		expect(cov.get(point)).toBe('manual');
		expect(cov.size).toBe(1);
	});

	it('pastille sur un point auto : manual, et survit au retrait de la ressource', async () => {
		expect.assertions(2);
		const ctx = await setup();
		const p1 = await svcNewPoint(await makeNotion(), 'P1');
		const e1 = await makeTaggedExercise(ctx.teacher.id, [p1]);

		const a1 = await addExerciseActivity(ctx, e1);
		expect((await coverageMap(ctx)).get(p1)).toBe('auto');

		await addPastille(ctx, p1);
		await actDELETE({ locals: buildLocals(ctx.teacherUser), params: { activityId: a1 } } as never);
		expect((await coverageMap(ctx)).get(p1)).toBe('manual');
	});

	it('une pastille de point archivé ne compte pas', async () => {
		expect.assertions(1);
		const ctx = await setup();
		const point = await svcNewPoint(await makeNotion(), 'P-archive');
		const { error } = await service
			.from('curriculum_points')
			.update({ archived_at: new Date().toISOString() })
			.eq('id', point);
		if (error) throw new Error(`archivage : ${error.message}`);

		await addPastille(ctx, point);
		expect((await coverageMap(ctx)).size).toBe(0);
	});

	it('une ancienne case cochée sans pastille part à la réconciliation', async () => {
		expect.assertions(1);
		const ctx = await setup();
		const point = await svcNewPoint(await makeNotion(), 'P-coche');
		const { error } = await service
			.from('journal_entry_points')
			.insert({ entry_id: ctx.entryId, point_id: point, source: 'manual' });
		if (error) throw new Error(`case cochée : ${error.message}`);

		await reconcileCoverage(service, ctx.entryId);
		expect((await coverageMap(ctx)).size).toBe(0);
	});

	it('GET rend le bilan : chaque point avec ses origines', async () => {
		expect.assertions(1);
		const ctx = await setup();
		const point = await svcNewPoint(await makeNotion(), 'P-origine');
		const exercise = await makeTaggedExercise(ctx.teacher.id, [point]);
		await addExerciseActivity(ctx, exercise);
		await addPastille(ctx, point);

		const res = await covGET({
			url: urlWith({ entry_id: ctx.entryId }),
			locals: buildLocals(ctx.teacherUser)
		} as never);
		expect(await res.json()).toEqual({
			coverage: [
				{
					pointId: point,
					origins: [{ kind: 'pastille' }, { kind: 'activity', label: 'activité Exercice' }]
				}
			]
		});
	});

	it('une pastille d’un point d’un autre niveau que la classe ne compte pas (revue F10)', async () => {
		expect.assertions(1);
		const ctx = await setup();
		const ailleurs = await svcNewPoint(await makeNotion(), 'P-ailleurs', '6');
		await addPastille(ctx, ailleurs);
		expect((await coverageMap(ctx)).size).toBe(0);
	});

	/** Audit de sécurité de la PR 3 : le chemin sous la RLS, pas en service-role. */
	describe('sous la RLS (comptes réels)', () => {
		async function clientOf(email: string): Promise<App.Locals['supabase']> {
			return (await createAuthenticatedClient(email)) as unknown as App.Locals['supabase'];
		}

		async function writeAs(client: App.Locals['supabase'], ctx: Ctx, content: string) {
			const { data, error } = await client
				.from('class_journal_entries')
				.update({ lesson_content: content })
				.eq('id', ctx.entryId)
				.select('id');
			if (error) throw new Error(`écriture du contenu : ${error.message}`);
			if ((data ?? []).length !== 1) throw new Error('écriture du contenu refusée (RLS)');
		}

		it('le prof : pastille écrite puis effacée, la couverture suit ; GET la rend', async () => {
			expect.assertions(4);
			const ctx = await setup();
			await setClassGrade(ctx);
			const point = await svcNewPoint(await makeNotion(), 'P-rls');
			const prof = await clientOf(ctx.teacher.email);

			await writeAs(prof, ctx, `Tangente [[point:${point}|Tangente]]`);
			await reconcileCoverage(prof, ctx.entryId);
			expect((await coverageMap(ctx)).get(point)).toBe('manual');

			const res = await covGET({
				url: urlWith({ entry_id: ctx.entryId }),
				locals: { ...buildLocals(ctx.teacherUser), supabase: prof } as App.Locals
			} as never);
			expect(res.status).toBe(200);
			expect(await res.json()).toEqual({
				coverage: [{ pointId: point, origins: [{ kind: 'pastille' }] }]
			});

			await writeAs(prof, ctx, 'Plus de pastille.');
			await reconcileCoverage(prof, ctx.entryId);
			expect((await coverageMap(ctx)).size).toBe(0);
		});

		it('un élève : la séance lui est illisible, rien n’est calculé ni effacé (revue F3)', async () => {
			expect.assertions(3);
			const ctx = await setup();
			await setClassGrade(ctx);
			const point = await svcNewPoint(await makeNotion(), 'P-eleve');
			await addPastille(ctx, point);
			expect((await coverageMap(ctx)).get(point)).toBe('manual');

			const student = await TestData.profile().withRole('student').create();
			const eleve = await clientOf(student.email);
			await expect(computeEntryCoverage(eleve, ctx.entryId)).rejects.toBeInstanceOf(
				EntryNotReadableError
			);
			await expect(reconcileCoverage(eleve, ctx.entryId)).rejects.toBeInstanceOf(
				EntryNotReadableError
			);
		});

		it('un élève : GET du bilan refusé (403), rien effacé', async () => {
			expect.assertions(2);
			const ctx = await setup();
			const point = await svcNewPoint(await makeNotion(), 'P-eleve-get');
			await addPastille(ctx, point);

			const student = await TestData.profile().withRole('student').create();
			await expect(
				covGET({
					url: urlWith({ entry_id: ctx.entryId }),
					locals: {
						...buildLocals({ id: student.id } as User),
						supabase: await clientOf(student.email)
					} as App.Locals
				} as never)
			).rejects.toMatchObject({ status: 403 });
			expect((await coverageMap(ctx)).get(point)).toBe('manual');
		});
	});
});

describe('Calcul à blanc (chantier cahier-de-texte, PR 4)', () => {
	async function clientOf(email: string): Promise<App.Locals['supabase']> {
		return (await createAuthenticatedClient(email)) as unknown as App.Locals['supabase'];
	}

	function previewRequest(body: unknown): Request {
		return new Request('http://localhost/api/teacher/curriculum/coverage/preview', {
			method: 'POST',
			body: JSON.stringify(body)
		});
	}

	it('le prof : texte NON enregistré → bilan et points de la référence, rien d’écrit', async () => {
		expect.assertions(3);
		const ctx = await setup();
		await setClassGrade(ctx);
		const point = await svcNewPoint(await makeNotion(), 'P-blanc');
		const exercise = await makeTaggedExercise(ctx.teacher.id, [point]);
		const prof = await clientOf(ctx.teacher.email);

		const res = await previewPOST({
			request: previewRequest({
				class_id: ctx.classId,
				entry_id: ctx.entryId,
				contents: [`Exercice [[exercise:${exercise}|Dériver]]`]
			}),
			locals: { ...buildLocals(ctx.teacherUser), supabase: prof } as App.Locals
		} as never);
		expect(res.status).toBe(200);
		expect(await res.json()).toEqual({
			coverage: [{ pointId: point, origins: [{ kind: 'reference', label: 'Dériver' }] }],
			pointsByReference: { [`exercise:${exercise}`]: [point] }
		});
		// A3 : rien n'est écrit avant « Enregistrer »
		expect((await coverageMap(ctx)).size).toBe(0);
	});

	it('séance d’une autre classe : 404, ses activités ne fuient pas', async () => {
		expect.assertions(1);
		const ctx = await setup();
		const autre = await TestData.class().create();
		const prof = await clientOf(ctx.teacher.email);

		const res = await previewPOST({
			request: previewRequest({ class_id: autre.id, entry_id: ctx.entryId, contents: [''] }),
			locals: { ...buildLocals(ctx.teacherUser), supabase: prof } as App.Locals
		} as never);
		expect(res.status).toBe(404);
	});

	it('un élève : refusé (403)', async () => {
		expect.assertions(1);
		const ctx = await setup();
		const student = await TestData.profile().withRole('student').create();
		await expect(
			previewPOST({
				request: previewRequest({ class_id: ctx.classId, entry_id: null, contents: [''] }),
				locals: {
					...buildLocals({ id: student.id } as User),
					supabase: await clientOf(student.email)
				} as App.Locals
			} as never)
		).rejects.toMatchObject({ status: 403 });
	});
});

// ============================================================================
// 5. RLS & constraints (defense in depth)
// ============================================================================

describe('RLS & constraints', () => {
	it('forbids a student from inserting coverage (RLS 42501)', async () => {
		expect.assertions(1);
		const student = await TestData.profile().withRole('student').create();
		const client = (await createAuthenticatedClient(
			student.email
		)) as unknown as SupabaseClient<Database>;
		const { error } = await client.from('journal_entry_points' as never).insert({
			entry_id: crypto.randomUUID(),
			point_id: crypto.randomUUID(),
			source: 'manual'
		} as never);
		expect(error?.code).toBe('42501');
	});

	it('forbids a student from tagging exercises (RLS 42501)', async () => {
		expect.assertions(1);
		const student = await TestData.profile().withRole('student').create();
		const client = (await createAuthenticatedClient(
			student.email
		)) as unknown as SupabaseClient<Database>;
		const { error } = await client
			.from('exercise_curriculum_points' as never)
			.insert({ exercise_id: crypto.randomUUID(), point_id: crypto.randomUUID() } as never);
		expect(error?.code).toBe('42501');
	});

	it('rejects an activity with an inconsistent kind shape (CHECK)', async () => {
		expect.assertions(1);
		const ctx = await setup();
		// kind='exercise' but no exercise_id → kind_shape CHECK violation
		const { error } = await service
			.from('journal_entry_activities' as never)
			.insert({ entry_id: ctx.entryId, kind: 'exercise', exercise_id: null } as never);
		expect(error?.code).toBe('23514');
	});

	it('rejects an invalid coverage source (CHECK)', async () => {
		expect.assertions(1);
		const ctx = await setup();
		const point = await svcNewPoint(await makeNotion(), 'P');
		const { error } = await service
			.from('journal_entry_points' as never)
			.insert({ entry_id: ctx.entryId, point_id: point, source: 'bogus' } as never);
		expect(error?.code).toBe('23514');
	});
});

// ============================================================================
// 6. Questions comme activités
// ============================================================================

describe('Question activities', () => {
	it('materializes the question’s points and drops them on removal', async () => {
		expect.assertions(6);
		const ctx = await setup();
		const notion = await makeNotion();
		const [p1, p2] = [await svcNewPoint(notion, 'P1', '5'), await svcNewPoint(notion, 'P2', '4')];
		const { id: template } = await makeTaggedTemplate([p1, p2], { notionId: notion });

		const activity = await addActivityId(ctx, {
			kind: 'question',
			question_template_id: template
		});
		let cov = await coverageMap(ctx);
		expect(cov.size).toBe(2);
		expect(cov.get(p1)).toBe('auto');
		expect(cov.get(p2)).toBe('auto');

		await actDELETE({
			locals: buildLocals(ctx.teacherUser),
			params: { activityId: activity }
		} as never);
		cov = await coverageMap(ctx);
		expect(cov.size).toBe(0);
		expect(cov.has(p1)).toBe(false);
		expect(cov.has(p2)).toBe(false);
	});

	it('accepts an untagged question without covering anything', async () => {
		expect.assertions(2);
		const ctx = await setup();
		const { id: template } = await makeTaggedTemplate([]);

		const res = await addActivity(ctx, { kind: 'question', question_template_id: template });
		expect(res.status).toBe(201);
		expect((await coverageMap(ctx)).size).toBe(0);
	});

	it('counts a point once when the same question is added twice', async () => {
		expect.assertions(2);
		const ctx = await setup();
		const notion = await makeNotion();
		const point = await svcNewPoint(notion, 'P-unique');
		const { id: template } = await makeTaggedTemplate([point], { notionId: notion });

		await addActivityId(ctx, { kind: 'question', question_template_id: template });
		await addActivityId(ctx, { kind: 'question', question_template_id: template });

		const cov = await coverageMap(ctx);
		expect(cov.size).toBe(1);
		expect(cov.get(point)).toBe('auto');
	});

	// Décision de spécification : on stocke tous les points tagués, y compris ceux
	// d'un autre niveau que la classe. L'information est vraie ; c'est l'arbre
	// affiché qui filtre, pas l'écriture.
	it('stores points from another referential than the class grade', async () => {
		expect.assertions(2);
		const ctx = await setup();
		const notion = await makeNotion();
		const own = await svcNewPoint(notion, 'Niveau de la classe', '5');
		const foreign = await svcNewPoint(notion, 'Autre programme', '4');

		const { id: template } = await makeTaggedTemplate([own, foreign], { notionId: notion });
		await addActivityId(ctx, { kind: 'question', question_template_id: template });

		const cov = await coverageMap(ctx);
		expect(cov.size).toBe(2);
		expect(cov.get(foreign)).toBe('auto');
	});

	it('rejects an unknown question template (400)', async () => {
		expect.assertions(2);
		const ctx = await setup();
		const res = await addActivity(ctx, {
			kind: 'question',
			question_template_id: crypto.randomUUID()
		});
		expect(res.status).toBe(400);
		expect((await coverageMap(ctx)).size).toBe(0);
	});

	it('rejects kind=question without a template, at the database level (CHECK)', async () => {
		expect.assertions(1);
		const ctx = await setup();
		const { error } = await service
			.from('journal_entry_activities' as never)
			.insert({ entry_id: ctx.entryId, kind: 'question', question_template_id: null } as never);
		expect(error?.code).toBe('23514');
	});
});

// ============================================================================
// 7. Évaluations comme activités
// ============================================================================

describe('Assessment activities', () => {
	it('unions the points of every question its categories designate', async () => {
		expect.assertions(5);
		const ctx = await setup();
		const notion = await makeNotion();
		// p1 et p3 : même programme, donc sur deux modèles différents ; p2 est partagé.
		const [p1, p2, p3] = [
			await svcNewPoint(notion, 'P1', '5'),
			await svcNewPoint(notion, 'P2', '4'),
			await svcNewPoint(notion, 'P3', '5')
		];
		const t1 = await makeTaggedTemplate([p1, p2], { notionId: notion });
		const t2 = await makeTaggedTemplate([p2, p3], { notionId: notion });
		const assessment = await makeAssessment(ctx.teacher.id, [t1.id, t2.id]);

		const activity = await addActivityId(ctx, { kind: 'assessment', evaluation_id: assessment });
		let cov = await coverageMap(ctx);
		expect(cov.size).toBe(3);
		expect(cov.get(p1)).toBe('auto');
		expect(cov.get(p3)).toBe('auto');

		await actDELETE({
			locals: buildLocals(ctx.teacherUser),
			params: { activityId: activity }
		} as never);
		cov = await coverageMap(ctx);
		expect(cov.size).toBe(0);
		expect(cov.has(p2)).toBe(false);
	});

	// Une catégorie ne désigne un template que par le quadruplet
	// (thème, domaine, sous-domaine, niveau) et seulement s'il est publié. Une
	// catégorie devenue muette ne doit pas emporter les autres avec elle.
	it('ignores a category matching no published template', async () => {
		expect.assertions(2);
		const ctx = await setup();
		const notion = await makeNotion();
		const [p1, p2] = [await svcNewPoint(notion, 'P1'), await svcNewPoint(notion, 'P2')];
		const live = await makeTaggedTemplate([p1], { notionId: notion });
		const draft = await makeTaggedTemplate([p2], { status: 'draft', notionId: notion });
		const assessment = await makeAssessment(ctx.teacher.id, [live.id, draft.id]);

		await addActivityId(ctx, { kind: 'assessment', evaluation_id: assessment });
		const cov = await coverageMap(ctx);
		expect(cov.size).toBe(1);
		expect(cov.get(p1)).toBe('auto');
	});

	it('rejects an unknown assessment (400)', async () => {
		expect.assertions(1);
		const ctx = await setup();
		const res = await addActivity(ctx, { kind: 'assessment', evaluation_id: crypto.randomUUID() });
		expect(res.status).toBe(400);
	});
});

// ============================================================================
// 7bis. Séries comme activités (outil 108)
// ============================================================================

/**
 * David, 2026-11-30 : dans le cahier de texte, on note une SÉRIE travaillée
 * (jamais les questions une par une). Ses modèles publiés apportent leurs
 * points, y compris ceux d'un autre niveau que la classe (automatismes de 2de
 * travaillés en 1re).
 */
describe('Series activities', () => {
	it('apporte les points des modèles publiés de la série, et les retire avec elle', async () => {
		expect.assertions(5);
		const ctx = await setup();
		const notion = await makeNotion();
		const [own, older] = [
			await svcNewPoint(notion, 'Niveau de la classe', '5'),
			await svcNewPoint(notion, 'Automatisme d’un autre niveau', '6')
		];
		const t1 = await makeTaggedTemplate([own], { notionId: notion });
		const t2 = await makeTaggedTemplate([older], { notionId: notion });
		const series = await makeSeries(ctx.teacher.id, [t1.id, t2.id]);

		const activity = await addActivityId(ctx, { kind: 'series', series_id: series });
		let cov = await coverageMap(ctx);
		expect(cov.size).toBe(2);
		expect(cov.get(own)).toBe('auto');
		expect(cov.get(older)).toBe('auto');

		await actDELETE({
			locals: buildLocals(ctx.teacherUser),
			params: { activityId: activity }
		} as never);
		cov = await coverageMap(ctx);
		expect(cov.size).toBe(0);
		expect(cov.has(older)).toBe(false);
	});

	it('un brouillon de la série n’apporte rien, comme pour une évaluation', async () => {
		expect.assertions(2);
		const ctx = await setup();
		const notion = await makeNotion();
		const [p1, p2] = [await svcNewPoint(notion, 'P1'), await svcNewPoint(notion, 'P2')];
		const live = await makeTaggedTemplate([p1], { notionId: notion });
		const draft = await makeTaggedTemplate([p2], { status: 'draft', notionId: notion });
		const series = await makeSeries(ctx.teacher.id, [live.id, draft.id]);

		await addActivityId(ctx, { kind: 'series', series_id: series });
		const cov = await coverageMap(ctx);
		expect(cov.size).toBe(1);
		expect(cov.get(p1)).toBe('auto');
	});

	it('la liste des activités rend la série', async () => {
		expect.assertions(2);
		const ctx = await setup();
		// Une série ne peut pas être vide (CHECK `series_items_non_empty`)
		const { id: template } = await makeTaggedTemplate([]);
		const series = await makeSeries(ctx.teacher.id, [template]);
		await addActivityId(ctx, { kind: 'series', series_id: series });

		const res = await actGET({
			url: urlWith({ entry_id: ctx.entryId }),
			locals: buildLocals(ctx.teacherUser)
		} as never);
		const { activities } = (await res.json()) as {
			activities: { kind: string; series_id: string | null }[];
		};
		expect(activities).toHaveLength(1);
		expect(activities[0]).toMatchObject({ kind: 'series', series_id: series });
	});

	it('série supprimée : sa ligne part du cahier, et ses points avec elle', async () => {
		expect.assertions(2);
		const ctx = await setup();
		const notion = await makeNotion();
		const point = await svcNewPoint(notion, 'P');
		const template = await makeTaggedTemplate([point], { notionId: notion });
		const series = await makeSeries(ctx.teacher.id, [template.id]);
		await addActivityId(ctx, { kind: 'series', series_id: series });

		const { error } = await service
			.from('series' as never)
			.delete()
			.eq('id', series);
		if (error) throw new Error(`suppression de la série : ${error.message}`);

		const { data } = await service
			.from('journal_entry_activities')
			.select('id')
			.eq('entry_id', ctx.entryId);
		expect(data ?? []).toHaveLength(0);
		// La couverture se recalcule au prochain enregistrement de la séance
		await reconcileCoverage(service as unknown as App.Locals['supabase'], ctx.entryId);
		expect((await coverageMap(ctx)).size).toBe(0);
	});

	it('refuse une série inconnue (400)', async () => {
		expect.assertions(1);
		const ctx = await setup();
		const res = await addActivity(ctx, { kind: 'series', series_id: crypto.randomUUID() });
		expect(res.status).toBe(400);
	});

	/**
	 * Revue de code (2026-12-01) : un modèle rattaché à la fois au niveau de la
	 * classe et à un point de 2de de la liste d'automatismes de la classe. La
	 * règle des cartes partagées (`keepLinksOfGrade`) écartait le point de 2de,
	 * alors que la liste d'automatismes le montre à cocher.
	 */
	it('garde le point d’un autre niveau quand il est dans la liste d’automatismes de la classe', async () => {
		expect.assertions(3);
		const ctx = await setup();
		await service
			.from('classes' as never)
			.update({ grade: TEST_GRADE } as never)
			.eq('id', ctx.classId);
		const notion = await makeNotion();
		const [own, listed, foreign] = [
			await svcNewPoint(notion, 'Niveau de la classe', TEST_GRADE),
			await svcNewPoint(notion, 'Automatisme de la classe', '6'),
			await svcNewPoint(notion, 'Autre programme, hors liste', '4')
		];
		const { error } = await service
			.from('curriculum_point_automatismes')
			.insert({ point_id: listed, grade: TEST_GRADE });
		if (error) throw new Error(`liste d'automatismes : ${error.message}`);
		const template = await makeTaggedTemplate([own, listed, foreign], { notionId: notion });
		const series = await makeSeries(ctx.teacher.id, [template.id]);

		await addActivityId(ctx, { kind: 'series', series_id: series });
		const cov = await coverageMap(ctx);
		expect(cov.get(own)).toBe('auto');
		expect(cov.get(listed)).toBe('auto');
		// La règle des cartes partagées tient pour un point hors liste
		expect(cov.has(foreign)).toBe(false);
	});

	/** Audit de sécurité (2026-12-01) : prouver le chemin sous la RLS, pas en service-role. */
	describe('sous la RLS (comptes réels)', () => {
		async function asUser(email: string, id: string): Promise<App.Locals> {
			const client = await createAuthenticatedClient(email);
			return {
				supabase: client as unknown as App.Locals['supabase'],
				safeGetSession: vi.fn().mockResolvedValue({ user: { id } }),
				user: { id } as User,
				profile: null,
				requestId: crypto.randomUUID()
			} as unknown as App.Locals;
		}

		it('le prof propriétaire de la série obtient ses points', async () => {
			expect.assertions(2);
			const ctx = await setup();
			const notion = await makeNotion();
			const point = await svcNewPoint(notion, 'P');
			const template = await makeTaggedTemplate([point], { notionId: notion });
			const series = await makeSeries(ctx.teacher.id, [template.id]);

			const res = await actPOST({
				request: req({ entry_id: ctx.entryId, kind: 'series', series_id: series }),
				locals: await asUser(ctx.teacher.email, ctx.teacher.id)
			} as never);
			expect(res.status).toBe(201);
			expect((await coverageMap(ctx)).get(point)).toBe('auto');
		});

		// Mono-professeur : un seul compte prof existe ; la série d'un AUTRE compte est
		// donc celle d'un admin, que le prof ne lit pas (`series_select_owner`).
		it('une série que le prof ne peut pas lire est refusée (400) et n’apporte rien', async () => {
			expect.assertions(2);
			const ctx = await setup();
			const other = await TestData.profile().withRole('admin').create();
			const notion = await makeNotion();
			const point = await svcNewPoint(notion, 'P');
			const template = await makeTaggedTemplate([point], { notionId: notion });
			const series = await makeSeries(other.id, [template.id]);

			const res = await actPOST({
				request: req({ entry_id: ctx.entryId, kind: 'series', series_id: series }),
				locals: await asUser(ctx.teacher.email, ctx.teacher.id)
			} as never);
			expect(res.status).toBe(400);
			expect((await coverageMap(ctx)).size).toBe(0);
		});

		it('un élève ne peut pas noter une série dans une séance (RLS 42501)', async () => {
			expect.assertions(1);
			const ctx = await setup();
			const template = await makeTaggedTemplate([]);
			const series = await makeSeries(ctx.teacher.id, [template.id]);
			const student = await TestData.profile().withRole('student').create();
			const client = (await createAuthenticatedClient(
				student.email
			)) as unknown as SupabaseClient<Database>;
			const { error } = await client
				.from('journal_entry_activities' as never)
				.insert({ entry_id: ctx.entryId, kind: 'series', series_id: series } as never);
			expect(error?.code).toBe('42501');
		});
	});

	it('refuse kind=series sans série, en base (CHECK)', async () => {
		expect.assertions(1);
		const ctx = await setup();
		const { error } = await service
			.from('journal_entry_activities' as never)
			.insert({ entry_id: ctx.entryId, kind: 'series' } as never);
		expect(error?.code).toBe('23514');
	});
});

// ============================================================================
// 8. Les trois sources cohabitent
// ============================================================================

describe('Mixed sources', () => {
	it('unions exercise, question and assessment, and keeps the manual layer', async () => {
		expect.assertions(6);
		const ctx = await setup();
		// Exercice et coche manuelle : points neufs (Q2, B2 ; B3 : la couverture auto les filtre aussi).
		const [pe, pm] = [
			await svcNewPoint(await makeNotion(), 'Exercice'),
			await svcNewPoint(await makeNotion(), 'Manuel')
		];
		// Question et évaluation : points NEUFS, deux programmes pour le modèle qui en porte deux.
		const notion = await makeNotion();
		const [pq, pa] = [
			await svcNewPoint(notion, 'Question', '5'),
			await svcNewPoint(notion, 'Évaluation', '4')
		];

		const exercise = await makeTaggedExercise(ctx.teacher.id, [pe]);
		const question = await makeTaggedTemplate([pq], { notionId: notion });
		const inAssessment = await makeTaggedTemplate([pa, pq], { notionId: notion });
		const assessment = await makeAssessment(ctx.teacher.id, [inAssessment.id]);

		await addExerciseActivity(ctx, exercise);
		const qAct = await addActivityId(ctx, {
			kind: 'question',
			question_template_id: question.id
		});
		await addActivityId(ctx, { kind: 'assessment', evaluation_id: assessment });
		// La pastille donne à la classe le niveau des points (5) : le modèle de
		// l'évaluation, qui porte un point de 5 et un de 4, ne garde que celui de 5
		// (`keepLinksOfGrade`). Restent pe, pq, pm.
		await addPastille(ctx, pm);

		let cov = await coverageMap(ctx);
		expect(cov.size).toBe(3);
		expect(cov.get(pm)).toBe('manual');

		// La question part, mais son point reste : l'évaluation le porte aussi.
		await actDELETE({
			locals: buildLocals(ctx.teacherUser),
			params: { activityId: qAct }
		} as never);
		cov = await coverageMap(ctx);
		expect(cov.size).toBe(3);
		expect(cov.get(pq)).toBe('auto');
		expect(cov.get(pe)).toBe('auto');
		expect(cov.get(pm)).toBe('manual');
	});
});

// ============================================================================
// 3ter. Quelles séances citent une fiche PAR NUMÉRO
// ============================================================================

/**
 * La contrepartie visible du choix « la référence porte des numéros ».
 *
 * Réordonner une fiche change ce que les séances qui la citent désignent. Le
 * professeur ne peut l'accepter que s'il le voit AU MOMENT où il réorganise :
 * ces tests vérifient que la liste affichée sur la page de la fiche est exacte,
 * et surtout qu'elle ne signale QUE ce qui peut casser.
 */
describe('fetchWorksheetCitations', () => {
	/**
	 * Une école de test.
	 *
	 * Nommée `TEST-…` pour être purgeable : la purge générale efface les classes,
	 * pas les écoles.
	 */
	async function makeSchool(): Promise<string> {
		const { data, error } = await service
			.from('schools' as never)
			.insert({
				name: `TEST-${crypto.randomUUID().slice(0, 8)}`,
				city: 'Doha',
				country: 'QA'
			} as never)
			.select('id')
			.single();
		if (error) throw new Error(`école : ${error.message}`);
		return (data as { id: string }).id;
	}

	afterAll(async () => {
		await service
			.from('schools' as never)
			.delete()
			.like('name', 'TEST-%');
	});

	/**
	 * Une fiche vide, rattachée à une école.
	 *
	 * L'école n'est pas un détail de fixture : c'est elle qui délimite les séances
	 * que la garde a le droit de montrer.
	 */
	async function makeWorksheet(teacherId: string, schoolId: string): Promise<string> {
		const { data, error } = await service
			.from('worksheets' as never)
			.insert({
				title: `Fiche ${crypto.randomUUID().slice(0, 8)}`,
				type: 'worksheet',
				status: 'published',
				created_by: teacherId,
				school_id: schoolId
			} as never)
			.select('id')
			.single();
		if (error) throw new Error(`fiche : ${error.message}`);
		return (data as { id: string }).id;
	}

	/**
	 * Une séance dans une classe nommée d'une école donnée, à une date donnée.
	 *
	 * `contents.homework` écrit un TRAVAIL À FAIRE dans `journal_entry_homework` :
	 * l'ancienne colonne unique de `class_journal_entries` a été supprimée.
	 */
	async function makeEntry(
		className: string,
		entryDate: string,
		contents: { lesson?: string; homework?: string },
		schoolId: string
	): Promise<{ classId: string; entryId: string }> {
		const klass = await TestData.class().withName(className).create();
		const { error: rattachement } = await service
			.from('classes' as never)
			.update({ school_id: schoolId } as never)
			.eq('id', klass.id);
		if (rattachement) throw new Error(`rattachement : ${rattachement.message}`);

		const { data, error } = await service
			.from('class_journal_entries' as never)
			.insert({
				class_id: klass.id,
				entry_date: entryDate,
				lesson_content: contents.lesson ?? null
			} as never)
			.select('id')
			.single();
		if (error) throw new Error(`séance : ${error.message}`);
		const entryId = (data as { id: string }).id;

		if (contents.homework) {
			const { error: travailError } = await service.from('journal_entry_homework' as never).insert({
				entry_id: entryId,
				content: contents.homework,
				due_date: null
			} as never);
			if (travailError) throw new Error(`travail : ${travailError.message}`);
		}

		return { classId: klass.id, entryId };
	}

	it('liste la séance qui cite la fiche par numéro, avec sa classe et sa date', async () => {
		expect.assertions(4);
		const teacher = await TestData.profile().withRole('teacher').create();
		const ecole = await makeSchool();
		const fiche = await makeWorksheet(teacher.id, ecole);
		const { classId } = await makeEntry(
			'5ᵉ B',
			'2026-03-12',
			{
				lesson: `<p>[[worksheet:${fiche}#3,5-7|Produit scalaire — ex. 3 et 5 à 7]]</p>`
			},
			ecole
		);

		const { citations } = await fetchWorksheetCitations(service, fiche);

		expect(citations).toHaveLength(1);
		expect(citations[0].classId).toBe(classId);
		expect(citations[0].entryDate).toBe('2026-03-12');
		// Le libellé est reconstruit depuis les NUMÉROS, pas recopié du texte :
		// c'est ce qui rend la liste juste même si le libellé écrit était faux.
		expect(citations[0].selections).toEqual(['ex. 3 et 5 à 7']);
	});

	it('trouve une fiche citée UNIQUEMENT dans un travail à faire', async () => {
		expect.assertions(3);
		// Les travaux vivent dans leur propre table depuis qu'une séance peut en
		// porter plusieurs. Un seul `ilike` sur `class_journal_entries` les
		// raterait, et le panneau se tairait sur une séance qui cite bien la fiche
		// — le professeur réorganiserait sans être averti.
		const teacher = await TestData.profile().withRole('teacher').create();
		const ecole = await makeSchool();
		const fiche = await makeWorksheet(teacher.id, ecole);
		const { classId, entryId } = await makeEntry('5ᵉ B', '2026-03-12', {}, ecole);

		const { error } = await service.from('journal_entry_homework' as never).insert({
			entry_id: entryId,
			content: `<p>Pour jeudi : [[worksheet:${fiche}#2,4|Fiche — ex. 2 et 4]]</p>`,
			due_date: '2026-03-19'
		} as never);
		expect(error).toBeNull();

		const { citations } = await fetchWorksheetCitations(service, fiche);

		expect(citations).toHaveLength(1);
		expect(citations[0].classId).toBe(classId);
	});

	it('ne compte qu’une séance quand le cours ET le travail citent la fiche', async () => {
		expect.assertions(3);
		// Deux sources, une seule ligne dans le panneau : sinon la même séance
		// s'afficherait deux fois, et le compte annoncé serait faux. Et cette
		// ligne doit porter les sélections des DEUX sources — sans quoi le test
		// passerait aussi avec un code qui ignore les travaux, puisque le cours
		// seul suffirait à faire apparaître la séance.
		const teacher = await TestData.profile().withRole('teacher').create();
		const ecole = await makeSchool();
		const fiche = await makeWorksheet(teacher.id, ecole);
		const { entryId } = await makeEntry(
			'5ᵉ B',
			'2026-03-12',
			{ lesson: `<p>[[worksheet:${fiche}#3|Fiche — ex. 3]]</p>` },
			ecole
		);

		const { error } = await service.from('journal_entry_homework' as never).insert({
			entry_id: entryId,
			content: `<p>[[worksheet:${fiche}#7|Fiche — ex. 7]]</p>`,
			due_date: '2026-03-19'
		} as never);
		expect(error).toBeNull();

		const { citations } = await fetchWorksheetCitations(service, fiche);

		expect(citations).toHaveLength(1);
		expect(citations[0].selections.sort()).toEqual(['ex. 3', 'ex. 7']);
	});

	it('ignore une fiche citée SANS sélection — rien ne peut y casser', async () => {
		expect.assertions(1);
		const teacher = await TestData.profile().withRole('teacher').create();
		const ecole = await makeSchool();
		const fiche = await makeWorksheet(teacher.id, ecole);
		await makeEntry(
			'5ᵉ B',
			'2026-03-12',
			{
				lesson: `<p>[[worksheet:${fiche}|La fiche entière]]</p>`
			},
			ecole
		);

		expect((await fetchWorksheetCitations(service, fiche)).citations).toEqual([]);
	});

	it('n’attribue pas à cette fiche les numéros d’une AUTRE citée dans la même séance', async () => {
		expect.assertions(2);
		const teacher = await TestData.profile().withRole('teacher').create();
		const ecole = await makeSchool();
		const [fiche, autre] = [
			await makeWorksheet(teacher.id, ecole),
			await makeWorksheet(teacher.id, ecole)
		];

		// La séance cite les deux fiches : la présélection SQL la retient donc, et
		// c'est le tri par identifiant qui doit faire le partage. Une séance ne
		// citant QUE l'autre fiche ne prouverait rien — le SQL l'écarterait déjà.
		await makeEntry(
			'5ᵉ B',
			'2026-03-12',
			{
				lesson: `<p>[[worksheet:${fiche}#2|Celle-ci]] et [[worksheet:${autre}#9|L'autre]]</p>`
			},
			ecole
		);

		const { citations } = await fetchWorksheetCitations(service, fiche);

		expect(citations).toHaveLength(1);
		expect(citations[0].selections).toEqual(['ex. 2']);
	});

	it('trouve une fiche citée UNIQUEMENT dans les devoirs', async () => {
		expect.assertions(2);
		// C'est le cas le plus fréquent — « pour jeudi, les exercices 4 à 6 » — et
		// il dépend d'une présélection SQL qui interroge les DEUX colonnes. Une
		// séance citant la fiche dans le cours ne le prouverait pas.
		const teacher = await TestData.profile().withRole('teacher').create();
		const ecole = await makeSchool();
		const fiche = await makeWorksheet(teacher.id, ecole);
		await makeEntry(
			'5ᵉ B',
			'2026-03-12',
			{
				lesson: '<p>Correction du contrôle.</p>',
				homework: `<p>Pour jeudi : [[worksheet:${fiche}#4-6|Fiche — ex. 4 à 6]]</p>`
			},
			ecole
		);

		const { citations } = await fetchWorksheetCitations(service, fiche);

		expect(citations).toHaveLength(1);
		expect(citations[0].selections).toEqual(['ex. 4 à 6']);
	});

	it('réunit les deux citations d’une même séance — en classe ET en devoirs', async () => {
		expect.assertions(2);
		const teacher = await TestData.profile().withRole('teacher').create();
		const ecole = await makeSchool();
		const fiche = await makeWorksheet(teacher.id, ecole);
		await makeEntry(
			'5ᵉ B',
			'2026-03-12',
			{
				lesson: `<p>[[worksheet:${fiche}#1|Fiche — ex. 1]]</p>`,
				homework: `<p>[[worksheet:${fiche}#4-6|Fiche — ex. 4 à 6]]</p>`
			},
			ecole
		);

		const { citations } = await fetchWorksheetCitations(service, fiche);

		// Une séance, une ligne : le professeur veut savoir QUELLES séances rompre,
		// pas combien de fois chacune cite la fiche.
		expect(citations).toHaveLength(1);
		expect(citations[0].selections.sort()).toEqual(['ex. 1', 'ex. 4 à 6']);
	});

	it('trouve la fiche même si l’identifiant est écrit en MAJUSCULES', async () => {
		expect.assertions(1);
		// L'identifiant vient de l'URL, où un uuid peut s'écrire dans les deux
		// casses, tandis que l'extracteur rend toujours des minuscules. Comparer
		// sans normaliser rendrait une liste vide — un avertissement muet, la pire
		// des pannes pour une garde.
		const teacher = await TestData.profile().withRole('teacher').create();
		const ecole = await makeSchool();
		const fiche = await makeWorksheet(teacher.id, ecole);
		await makeEntry(
			'5ᵉ B',
			'2026-03-12',
			{
				lesson: `<p>[[worksheet:${fiche}#2|Fiche — ex. 2]]</p>`
			},
			ecole
		);

		expect((await fetchWorksheetCitations(service, fiche.toUpperCase())).citations).toHaveLength(1);
	});

	it('n’est pas noyée par les citations de la fiche ENTIÈRE, même bien plus récentes', async () => {
		expect.assertions(2);
		// LE cas que la garde existe pour couvrir. Une fiche liée en entier chaque
		// semaine — un cahier d'exercices de trimestre — produit des dizaines de
		// citations sans sélection. Si la fenêtre SQL les retient, la troncature
		// s'applique avant le tri : les récentes remplissent la fenêtre et la seule
		// séance citant par numéro tombe dehors. Le panneau se tairait.
		const teacher = await TestData.profile().withRole('teacher').create();
		const ecole = await makeSchool();
		const fiche = await makeWorksheet(teacher.id, ecole);

		const { classId } = await makeEntry(
			'5ᵉ B',
			'2026-01-05',
			{
				lesson: `<p>[[worksheet:${fiche}#3|Fiche — ex. 3]]</p>`
			},
			ecole
		);

		// 60 séances POSTÉRIEURES citant la fiche entière : plus que `MAX_CITATIONS`.
		const bruit = Array.from({ length: 60 }, (_, i) => {
			// Deux mois de 30 jours : le cahier a une contrainte d'unicité par
			// (classe, date), et `2026-03-32` n'est pas une date.
			const jour = new Date(2026, 2, 1 + i);
			return {
				class_id: classId,
				entry_date: `${jour.getFullYear()}-${String(jour.getMonth() + 1).padStart(2, '0')}-${String(jour.getDate()).padStart(2, '0')}`,
				lesson_content: `<p>[[worksheet:${fiche}|La fiche entière]]</p>`
			};
		});
		const { error: bruitError } = await service
			.from('class_journal_entries' as never)
			.insert(bruit as never);
		if (bruitError) throw new Error(`bruit : ${bruitError.message}`);

		const { citations } = await fetchWorksheetCitations(service, fiche);

		expect(citations).toHaveLength(1);
		expect(citations[0].entryDate).toBe('2026-01-05');
	});

	it('n’affiche pas deux fois la même sélection écrite de deux façons', async () => {
		expect.assertions(1);
		// `#3-5` et `#3,4,5` sont deux écritures du même ensemble : l'extracteur en
		// garde deux (son dédoublonnage porte sur la forme brute), mais la ligne ne
		// doit pas afficher « ex. 3 à 5 · ex. 3 à 5 ».
		const teacher = await TestData.profile().withRole('teacher').create();
		const ecole = await makeSchool();
		const fiche = await makeWorksheet(teacher.id, ecole);
		await makeEntry(
			'5ᵉ B',
			'2026-03-12',
			{
				lesson: `<p>[[worksheet:${fiche}#3-5|En classe]]</p>`,
				homework: `<p>[[worksheet:${fiche}#3,4,5|À refaire]]</p>`
			},
			ecole
		);

		const { citations } = await fetchWorksheetCitations(service, fiche);

		expect(citations[0].selections).toEqual(['ex. 3 à 5']);
	});

	it('distingue « rien à signaler » de « je n’ai pas pu lire le cahier »', async () => {
		expect.assertions(4);
		// Les deux états rendaient la même liste vide, donc le même écran muet — au
		// moment précis où le professeur s'apprête à réordonner. Une garde qui ne
		// sait pas doit le dire.
		const teacher = await TestData.profile().withRole('teacher').create();
		const ecole = await makeSchool();
		const fiche = await makeWorksheet(teacher.id, ecole);

		const saine = await fetchWorksheetCitations(service, fiche);
		expect(saine.citations).toEqual([]);
		expect(saine.verifie).toBe(true);

		// Un client dont la lecture DU CAHIER échoue — la fiche, elle, se lit :
		// c'est bien la panne du cahier qu'on veut voir ressortir, pas une fiche
		// introuvable, qui a déjà son propre chemin.
		const silencieux = vi.spyOn(console, 'error').mockImplementation(() => {});

		// La citation peut vivre dans la séance OU dans l'un de ses travaux à
		// faire : la fonction fait donc DEUX lectures. Ce double les distingue,
		// pour vérifier que chacune, en tombant, suffit à rendre `verifie: false`.
		const panne = { data: null, error: { message: 'cahier indisponible' } };
		const vide = { data: [], error: null };
		const clientAvec = (seances: unknown, travaux: unknown) =>
			({
				from: (table: string) => {
					if (table === 'worksheets') {
						return {
							select: () => ({
								eq: () => ({
									maybeSingle: () => Promise.resolve({ data: { school_id: ecole }, error: null })
								})
							})
						};
					}
					if (table === 'journal_entry_homework') {
						return {
							select: () => ({
								eq: () => ({
									ilike: () => ({ order: () => ({ limit: () => Promise.resolve(travaux) }) })
								})
							})
						};
					}
					// `ilike` et non plus `or` : le balayage des séances ne porte plus
					// que sur `lesson_content`, l'ancienne colonne de devoir ayant été
					// supprimée au profit de `journal_entry_homework`.
					return {
						select: () => ({
							eq: () => ({
								ilike: () => ({ order: () => ({ limit: () => Promise.resolve(seances) }) })
							})
						})
					};
				}
			}) as unknown as typeof service;

		// Le cahier ne se lit pas.
		expect((await fetchWorksheetCitations(clientAvec(panne, vide), fiche)).verifie).toBe(false);

		// Les TRAVAUX ne se lisent pas. Dire « aucune citation » serait affirmer
		// plus qu'on ne sait : une fiche citée uniquement dans un devoir se
		// tairait, et le professeur réorganiserait sa fiche sans être averti.
		expect((await fetchWorksheetCitations(clientAvec(vide, panne), fiche)).verifie).toBe(false);

		silencieux.mockRestore();
	});

	it('ne montre PAS la séance d’une classe d’une autre école', async () => {
		expect.assertions(2);
		// L'école est la frontière sociale de l'application. Nommer la classe et la
		// date d'une séance de l'autre école, fût-ce pour avertir, la franchirait.
		const teacher = await TestData.profile().withRole('teacher').create();
		const [ecole, ailleurs] = [await makeSchool(), await makeSchool()];
		const fiche = await makeWorksheet(teacher.id, ecole);

		await makeEntry(
			'1SPE 1',
			'2026-03-12',
			{ lesson: `<p>[[worksheet:${fiche}#3|Fiche — ex. 3]]</p>` },
			ecole
		);
		await makeEntry(
			'Terminale ailleurs',
			'2026-03-13',
			{ lesson: `<p>[[worksheet:${fiche}#5|Fiche — ex. 5]]</p>` },
			ailleurs
		);

		const { citations } = await fetchWorksheetCitations(service, fiche);

		expect(citations).toHaveLength(1);
		expect(citations[0].className).toBe('1SPE 1');
	});

	it('dit qu’il n’a pas pu vérifier quand la fiche n’a aucune école', async () => {
		expect.assertions(2);
		// Sans école, le périmètre n'a pas de sens — et on ne le remplace surtout
		// pas par « toutes les écoles ». Se taire laisserait croire que personne ne
		// cite la fiche.
		const teacher = await TestData.profile().withRole('teacher').create();
		const ecole = await makeSchool();
		const { data, error } = await service
			.from('worksheets' as never)
			.insert({
				title: 'Fiche sans école',
				type: 'worksheet',
				status: 'published',
				created_by: teacher.id
			} as never)
			.select('id')
			.single();
		if (error) throw new Error(`fiche : ${error.message}`);
		const fiche = (data as { id: string }).id;

		await makeEntry(
			'5ᵉ B',
			'2026-03-12',
			{ lesson: `<p>[[worksheet:${fiche}#3|Fiche — ex. 3]]</p>` },
			ecole
		);

		const rapport = await fetchWorksheetCitations(service, fiche);

		expect(rapport.citations).toEqual([]);
		expect(rapport.verifie).toBe(false);
	});

	it('un identifiant mal formé ne descend JAMAIS jusqu’à la base', async () => {
		expect.assertions(2);
		// Le filtre PostgREST est construit par concaténation : une valeur portant
		// une virgule en sortirait et ajouterait ses propres conditions — ici
		// `id.not.is.null`, qui ferait remonter TOUTES les séances du cahier.
		//
		// L'assertion porte sur l'absence de requête, pas sur le résultat : le
		// filtrage par identifiant qui suit masquerait l'injection dans la valeur
		// de retour, et le test passerait sur du code cassé.
		const spy = vi.spyOn(service, 'from');

		const { citations } = await fetchWorksheetCitations(service, '%,id.not.is.null');

		expect(spy).not.toHaveBeenCalled();
		expect(citations).toEqual([]);
		spy.mockRestore();
	});
});
