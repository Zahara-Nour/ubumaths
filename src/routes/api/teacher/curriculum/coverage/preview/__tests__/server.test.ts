/**
 * /api/teacher/curriculum/coverage/preview — bilan calculé à blanc
 * ================================================================
 *
 * Chantier `cahier-de-texte`, PR 4 (David, 2026-12-09) : après une pause de
 * frappe, le bilan et les pastilles automatiques sont calculés sur le texte
 * NON enregistré, sans rien écrire (A1 à A3, E1).
 */
import { describe, it, expect, vi } from 'vitest';
import { createFakeSupabase, type Call } from '#lib/server/__tests__/helpers/fake-supabase.ts';

vi.mock('#lib/server/middleware/auth.ts', () => ({ requireRoles: async () => ({}) }));

import { POST } from '../+server';

const CLASSE = '0c000000-0000-4000-8000-000000000001';
const ENTRY = '44444444-4444-4444-8444-444444444444';
const POINT = '11111111-1111-4111-8111-111111111111';
const EXO = '66666666-6666-4666-8666-666666666666';

function fakeDb(options: { failing?: boolean; noClass?: boolean } = {}) {
	return createFakeSupabase((table, calls: Call[]) => {
		if (options.failing) return { data: null, error: { message: 'panne' } };
		switch (table) {
			case 'classes':
				return { data: options.noClass ? null : { id: CLASSE, grade: '1SPE' } };
			case 'class_journal_entries':
				return { data: { class_id: CLASSE } };
			case 'exercise_curriculum_points':
				return { data: [{ exercise_id: EXO, point_id: POINT }] };
			case 'curriculum_points':
				return {
					data: calls.some((c) => c.method === 'in')
						? [{ id: POINT, archived_at: null, grade: '1SPE' }]
						: []
				};
			default:
				return { data: [] };
		}
	});
}

async function post(body: unknown, options: Parameters<typeof fakeDb>[0] = {}) {
	const request = new Request('http://localhost/api/teacher/curriculum/coverage/preview', {
		method: 'POST',
		body: typeof body === 'string' ? body : JSON.stringify(body)
	});
	return POST({ request, locals: { supabase: fakeDb(options).client } } as never);
}

const BODY = {
	class_id: CLASSE,
	entry_id: ENTRY,
	contents: [`Exercice [[exercise:${EXO}|Dériver]]`]
};

describe('POST coverage/preview', () => {
	it('rend le bilan et les points de chaque référence', async () => {
		const response = await post(BODY);
		expect(response.status).toBe(200);
		expect(await response.json()).toEqual({
			coverage: [{ pointId: POINT, origins: [{ kind: 'reference', label: 'Dériver' }] }],
			pointsByReference: { [`exercise:${EXO}`]: [POINT] }
		});
	});

	it('séance pas encore enregistrée : entry_id null accepté', async () => {
		expect((await post({ ...BODY, entry_id: null })).status).toBe(200);
	});

	it('corps illisible ou invalide : 400', async () => {
		expect((await post('pas du json')).status).toBe(400);
		expect((await post({ ...BODY, class_id: 'x' })).status).toBe(400);
		expect((await post({ ...BODY, contents: [] })).status).toBe(400);
		expect((await post({ ...BODY, contents: ['a'.repeat(50_001)] })).status).toBe(400);
		expect((await post({ ...BODY, contents: Array(52).fill('a') })).status).toBe(400);
	});

	it('plus de 200 références distinctes : 400 (audit de la PR 4)', async () => {
		const many = Array.from({ length: 201 }, (_, i) => `[[worksheet:${EXO}#${i + 1}|Fiche]]`).join(
			' '
		);
		expect((await post({ ...BODY, contents: [many] })).status).toBe(400);
	});

	it('classe illisible : 404', async () => {
		expect((await post(BODY, { noClass: true })).status).toBe(404);
	});

	it('calcul en échec : 500 (E1 : le bilan le dit, rien n’est bloqué)', async () => {
		expect((await post(BODY, { failing: true })).status).toBe(500);
	});
});
