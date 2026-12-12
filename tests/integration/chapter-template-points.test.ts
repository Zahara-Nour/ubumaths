/**
 * Points du programme d'un modèle de chapitre (ADR 0055)
 * ======================================================
 *
 * `chapter_template_points` relie un modèle de chapitre aux points du programme
 * qu'il traite. Question d'accès tranchée par David (2026-12-12) : personne ne
 * gagne rien. Un lien se lit et s'écrit exactement comme le modèle qui le porte :
 * son auteur et l'admin ; aucun élève, aucun autre auteur.
 *
 * Le « second auteur » est l'ADMIN : le déclencheur mono-professeur interdit un
 * second compte prof.
 *
 * Requiert Supabase local (`pnpm db:start`).
 *
 * @vitest-environment node
 */

import { describe, it, expect, beforeAll, afterAll, beforeEach, vi } from 'vitest';
import { createClient, type SupabaseClient, type User } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import { present } from '../helpers/present';
import {
	cleanupAllTestData,
	createServiceRoleClient
} from '../helpers/database/trigger-test-helpers';
import { createAuthenticatedClient } from '../helpers/database/supabase-client';
import { TestData } from '../helpers/database/test-data-factory';

import {
	GET as pointsGET,
	POST as pointsPOST,
	DELETE as pointsDELETE
} from '../../src/routes/api/teacher/chapter-templates/[id]/points/+server';

// Constantes
const TEST_GRADE = '5';
const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
// Clé anon de démonstration de la pile locale (publique, la même dans tous les tests anon).
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';
const TITLE_PREFIX = 'Modèle test-points';

// Variables
let service: SupabaseClient<Database>;
const createdNodeIds: string[] = [];
let notionId: string | null = null;

// Functions
async function cleanup() {
	await service.from('chapter_templates').delete().like('title', `${TITLE_PREFIX}%`);
	if (createdNodeIds.length > 0) {
		await service.from('curriculum_points').delete().in('node_id', createdNodeIds);
		for (const kind of ['notion', 'branch']) {
			await service.from('classification_nodes').delete().in('id', createdNodeIds).eq('kind', kind);
		}
		createdNodeIds.length = 0;
	}
	notionId = null;
}

async function svcNotion(): Promise<string> {
	if (notionId) return notionId;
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
	notionId = notion.id;
	return notion.id;
}

async function svcPoint(archived = false): Promise<{ id: string }> {
	const { data, error } = await service
		.from('curriculum_points')
		.insert({
			code: `TST-${crypto.randomUUID().slice(0, 8)}`,
			name: `Point ${crypto.randomUUID().slice(0, 8)}`,
			kind: 'savoir_faire',
			grade: TEST_GRADE,
			display_order: 0,
			node_id: await svcNotion(),
			archived_at: archived ? new Date().toISOString() : null
		})
		.select('id')
		.single();
	if (error) throw new Error(error.message);
	return present(data, 'point');
}

async function svcTemplate(createdBy: string): Promise<{ id: string }> {
	const { data, error } = await service
		.from('chapter_templates')
		.insert({
			created_by: createdBy,
			title: `${TITLE_PREFIX} ${crypto.randomUUID().slice(0, 8)}`,
			grades: [TEST_GRADE],
			status: 'draft'
		})
		.select('id')
		.single();
	if (error) throw new Error(error.message);
	return present(data, 'modèle');
}

async function svcLink(templateId: string, pointId: string) {
	const { error } = await service
		.from('chapter_template_points')
		.insert({ template_id: templateId, point_id: pointId });
	if (error) throw new Error(error.message);
}

function buildLocals(user: User | null): App.Locals {
	return {
		supabase: service as unknown as App.Locals['supabase'],
		safeGetSession: vi.fn().mockResolvedValue({ user }),
		user,
		profile: null,
		requestId: crypto.randomUUID()
	} as unknown as App.Locals;
}

function postReq(templateId: string, body: unknown): Request {
	return new Request(`http://localhost/api/teacher/chapter-templates/${templateId}/points`, {
		method: 'POST',
		headers: { 'Content-Type': 'application/json' },
		body: JSON.stringify(body)
	});
}

function urlWith(templateId: string, query: Record<string, string> = {}): URL {
	const u = new URL(`http://localhost/api/teacher/chapter-templates/${templateId}/points`);
	for (const [k, v] of Object.entries(query)) u.searchParams.set(k, v);
	return u;
}

beforeAll(() => {
	service = createServiceRoleClient();
});

beforeEach(async () => {
	await cleanup();
	await cleanupAllTestData();
});

afterAll(async () => {
	await cleanup();
	await cleanupAllTestData();
});

// ============================================================================
// RLS — personne ne gagne d'accès
// ============================================================================

describe('chapter_template_points — accès (RLS)', () => {
	it("l'auteur du modèle relie un point et relit le lien", async () => {
		expect.assertions(2);
		const teacher = await TestData.profile().withRole('teacher').create();
		const tpl = await svcTemplate(teacher.id);
		const pt = await svcPoint();
		const client = await createAuthenticatedClient(teacher.email);

		const { error } = await client
			.from('chapter_template_points')
			.insert({ template_id: tpl.id, point_id: pt.id });
		expect(error).toBeNull();

		const { data } = await client
			.from('chapter_template_points')
			.select('point_id')
			.eq('template_id', tpl.id);
		expect(data).toEqual([{ point_id: pt.id }]);
	});

	it("le prof ne lit ni n'écrit les points du modèle d'un autre auteur", async () => {
		expect.assertions(3);
		const teacher = await TestData.profile().withRole('teacher').create();
		const admin = await TestData.profile().withRole('admin').create();
		const tpl = await svcTemplate(admin.id);
		const pt = await svcPoint();
		await svcLink(tpl.id, pt.id);
		const client = await createAuthenticatedClient(teacher.email);

		const { data } = await client
			.from('chapter_template_points')
			.select('point_id')
			.eq('template_id', tpl.id);
		expect(data).toEqual([]);

		const other = await svcPoint();
		const { error } = await client
			.from('chapter_template_points')
			.insert({ template_id: tpl.id, point_id: other.id });
		expect(error?.code).toBe('42501');

		// Un refus RLS de suppression rend zéro ligne, sans erreur.
		const { data: deleted } = await client
			.from('chapter_template_points')
			.delete()
			.eq('template_id', tpl.id)
			.select('point_id');
		expect(deleted).toEqual([]);
	});

	it("l'admin lit et écrit les points du modèle du prof", async () => {
		expect.assertions(2);
		const teacher = await TestData.profile().withRole('teacher').create();
		const admin = await TestData.profile().withRole('admin').create();
		const tpl = await svcTemplate(teacher.id);
		const pt = await svcPoint();
		await svcLink(tpl.id, pt.id);
		const client = await createAuthenticatedClient(admin.email);

		const { data } = await client
			.from('chapter_template_points')
			.select('point_id')
			.eq('template_id', tpl.id);
		expect(data).toEqual([{ point_id: pt.id }]);

		const other = await svcPoint();
		const { error } = await client
			.from('chapter_template_points')
			.insert({ template_id: tpl.id, point_id: other.id });
		expect(error).toBeNull();
	});

	it("un élève ne lit aucun lien et n'en écrit aucun", async () => {
		expect.assertions(2);
		const teacher = await TestData.profile().withRole('teacher').create();
		const student = await TestData.profile().withRole('student').create();
		const tpl = await svcTemplate(teacher.id);
		const pt = await svcPoint();
		await svcLink(tpl.id, pt.id);
		const client = await createAuthenticatedClient(student.email);

		const { data } = await client.from('chapter_template_points').select('point_id');
		expect(data ?? []).toEqual([]);

		const other = await svcPoint();
		const { error } = await client
			.from('chapter_template_points')
			.insert({ template_id: tpl.id, point_id: other.id });
		expect(error?.code).toBe('42501');
	});
});

describe('chapter_template_points — anonyme et modification', () => {
	it("un visiteur sans compte ne lit ni n'écrit aucun lien", async () => {
		expect.assertions(2);
		const teacher = await TestData.profile().withRole('teacher').create();
		const tpl = await svcTemplate(teacher.id);
		const pt = await svcPoint();
		await svcLink(tpl.id, pt.id);
		const anon = createClient<Database>(SUPABASE_URL, ANON_KEY, {
			auth: { persistSession: false, autoRefreshToken: false }
		});

		const read = await anon.from('chapter_template_points').select('point_id');
		expect(read.error?.code).toBe('42501');

		const write = await anon
			.from('chapter_template_points')
			.insert({ template_id: tpl.id, point_id: (await svcPoint()).id });
		expect(write.error?.code).toBe('42501');
	});

	it("l'auteur ne déplace pas un lien d'un modèle à l'autre (UPDATE refusé)", async () => {
		expect.assertions(1);
		const teacher = await TestData.profile().withRole('teacher').create();
		const [a, b] = [await svcTemplate(teacher.id), await svcTemplate(teacher.id)];
		const pt = await svcPoint();
		await svcLink(a.id, pt.id);
		const client = await createAuthenticatedClient(teacher.email);

		const { error } = await client
			.from('chapter_template_points')
			.update({ template_id: b.id })
			.eq('template_id', a.id);
		expect(error?.code).toBe('42501');
	});
});

// ============================================================================
// Cycle de vie
// ============================================================================

describe('chapter_template_points — cycle de vie', () => {
	it('supprimer le modèle emporte ses liens', async () => {
		expect.assertions(1);
		const teacher = await TestData.profile().withRole('teacher').create();
		const tpl = await svcTemplate(teacher.id);
		const pt = await svcPoint();
		await svcLink(tpl.id, pt.id);

		await service.from('chapter_templates').delete().eq('id', tpl.id);
		const { data } = await service
			.from('chapter_template_points')
			.select('point_id')
			.eq('point_id', pt.id);
		expect(data).toEqual([]);
	});

	it('la garde de suppression compte les modèles de chapitre qui relient le point', async () => {
		expect.assertions(1);
		const teacher = await TestData.profile().withRole('teacher').create();
		const pt = await svcPoint();
		await svcLink((await svcTemplate(teacher.id)).id, pt.id);
		await svcLink((await svcTemplate(teacher.id)).id, pt.id);

		const { data } = await service.rpc('curriculum_point_reference_counts', {
			p_point_id: pt.id
		});
		expect(data).toEqual({ chapter_templates: 2 });
	});

	it('un même point se relie à plusieurs modèles', async () => {
		expect.assertions(1);
		const teacher = await TestData.profile().withRole('teacher').create();
		const pt = await svcPoint();
		await svcLink((await svcTemplate(teacher.id)).id, pt.id);
		await expect(svcLink((await svcTemplate(teacher.id)).id, pt.id)).resolves.toBeUndefined();
	});
});

// ============================================================================
// API /api/teacher/chapter-templates/[id]/points
// ============================================================================

describe('API des points du modèle — cas nominal', () => {
	it('relie un point, le relit, puis le retire', async () => {
		expect.assertions(4);
		const teacher = await TestData.profile().withRole('teacher').create();
		const locals = buildLocals({ id: teacher.id } as User);
		const tpl = await svcTemplate(teacher.id);
		const pt = await svcPoint();
		const params = { id: tpl.id };

		const res = await pointsPOST({
			request: postReq(tpl.id, { point_id: pt.id }),
			locals,
			params
		} as never);
		expect(res.status).toBe(201);

		const list = await (await pointsGET({ url: urlWith(tpl.id), locals, params } as never)).json();
		expect(list.points).toEqual([{ point_id: pt.id }]);

		const del = await pointsDELETE({
			url: urlWith(tpl.id, { point_id: pt.id }),
			locals,
			params
		} as never);
		expect(del.status).toBe(200);

		const after = await (await pointsGET({ url: urlWith(tpl.id), locals, params } as never)).json();
		expect(after.points).toEqual([]);
	});

	it('relier deux fois le même point : sans effet, sans erreur', async () => {
		expect.assertions(2);
		const teacher = await TestData.profile().withRole('teacher').create();
		const locals = buildLocals({ id: teacher.id } as User);
		const tpl = await svcTemplate(teacher.id);
		const pt = await svcPoint();
		const call = () =>
			pointsPOST({
				request: postReq(tpl.id, { point_id: pt.id }),
				locals,
				params: { id: tpl.id }
			} as never);

		await call();
		const second = await call();
		expect(second.status).toBe(200);
		expect((await second.json()).alreadyLinked).toBe(true);
	});

	it('retirer un point qui ne l’est plus : succès, rien retiré', async () => {
		expect.assertions(2);
		const teacher = await TestData.profile().withRole('teacher').create();
		const tpl = await svcTemplate(teacher.id);
		const pt = await svcPoint();
		const res = await pointsDELETE({
			url: urlWith(tpl.id, { point_id: pt.id }),
			locals: buildLocals({ id: teacher.id } as User),
			params: { id: tpl.id }
		} as never);
		expect(res.status).toBe(200);
		expect((await res.json()).removed).toBe(false);
	});

	it('retirer un point d’un modèle disparu : 404, jamais un succès', async () => {
		expect.assertions(1);
		const teacher = await TestData.profile().withRole('teacher').create();
		const ghost = crypto.randomUUID();
		await expect(
			pointsDELETE({
				url: urlWith(ghost, { point_id: crypto.randomUUID() }),
				locals: buildLocals({ id: teacher.id } as User),
				params: { id: ghost }
			} as never)
		).rejects.toMatchObject({ status: 404 });
	});
});

describe('API des points du modèle — limites et erreurs', () => {
	it('refuse un point archivé à l’ajout, mais permet de le retirer', async () => {
		expect.assertions(2);
		const teacher = await TestData.profile().withRole('teacher').create();
		const locals = buildLocals({ id: teacher.id } as User);
		const tpl = await svcTemplate(teacher.id);
		const pt = await svcPoint(true);

		const res = await pointsPOST({
			request: postReq(tpl.id, { point_id: pt.id }),
			locals,
			params: { id: tpl.id }
		} as never);
		expect(res.status).toBe(400);

		await svcLink(tpl.id, pt.id);
		const del = await pointsDELETE({
			url: urlWith(tpl.id, { point_id: pt.id }),
			locals,
			params: { id: tpl.id }
		} as never);
		expect(del.status).toBe(200);
	});

	it('refuse un point inconnu (400) et un identifiant malformé (400)', async () => {
		expect.assertions(2);
		const teacher = await TestData.profile().withRole('teacher').create();
		const locals = buildLocals({ id: teacher.id } as User);
		const tpl = await svcTemplate(teacher.id);
		const params = { id: tpl.id };

		const ghost = await pointsPOST({
			request: postReq(tpl.id, { point_id: crypto.randomUUID() }),
			locals,
			params
		} as never);
		expect(ghost.status).toBe(400);

		await expect(
			pointsPOST({
				request: postReq(tpl.id, { point_id: 'pas-un-uuid' }),
				locals,
				params
			} as never)
		).rejects.toMatchObject({ status: 400 });
	});

	it('refuse 403 le modèle d’un autre auteur', async () => {
		expect.assertions(1);
		const teacher = await TestData.profile().withRole('teacher').create();
		const admin = await TestData.profile().withRole('admin').create();
		const tpl = await svcTemplate(admin.id);
		const pt = await svcPoint();
		await expect(
			pointsPOST({
				request: postReq(tpl.id, { point_id: pt.id }),
				locals: buildLocals({ id: teacher.id } as User),
				params: { id: tpl.id }
			} as never)
		).rejects.toMatchObject({ status: 403 });
	});

	it('refuse 403 un élève', async () => {
		expect.assertions(1);
		const teacher = await TestData.profile().withRole('teacher').create();
		const student = await TestData.profile().withRole('student').create();
		const tpl = await svcTemplate(teacher.id);
		await expect(
			pointsGET({
				url: urlWith(tpl.id),
				locals: buildLocals({ id: student.id } as User),
				params: { id: tpl.id }
			} as never)
		).rejects.toMatchObject({ status: 403 });
	});
});
