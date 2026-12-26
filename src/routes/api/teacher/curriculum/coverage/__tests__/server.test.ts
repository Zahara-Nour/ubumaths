/**
 * /api/teacher/curriculum/coverage — bilan en lecture seule
 * =========================================================
 *
 * Chantier `cahier-de-texte`, PR 3 (David, 2026-12-08) : plus de case à cocher,
 * l'API ne fait que LIRE le bilan, chaque point avec ses origines. Plus de POST
 * ni de DELETE : un point automatique ne s'écarte pas (décision 8).
 */
import { describe, it, expect, vi } from 'vitest';
import { createFakeSupabase } from '#lib/server/__tests__/helpers/fake-supabase.ts';

vi.mock('#lib/server/middleware/auth.ts', () => ({ requireRoles: async () => ({}) }));

import * as api from '../+server';

const ENTRY = '44444444-4444-4444-8444-444444444444';
const POINT = '11111111-1111-4111-8111-111111111111';
const URL_BASE = 'http://localhost/api/teacher/curriculum/coverage';

function fakeDb(failing = false, unreadable = false) {
	return createFakeSupabase((table) => {
		if (failing) return { data: null, error: { message: 'panne' } };
		switch (table) {
			case 'class_journal_entries':
				// RLS : une séance illisible rend zéro ligne, sans erreur
				if (unreadable) return { data: null };
				return {
					data: { lesson_content: `[[point:${POINT}|Tangente]]`, classes: { grade: '1SPE' } }
				};
			case 'curriculum_points':
				return { data: [{ id: POINT, archived_at: null, grade: '1SPE' }] };
			default:
				return { data: [] };
		}
	});
}

async function get(entryId: string, failing = false, unreadable = false) {
	const url = new URL(`${URL_BASE}?entry_id=${entryId}`);
	return api.GET({ url, locals: { supabase: fakeDb(failing, unreadable).client } } as never);
}

describe('GET coverage', () => {
	it('rend chaque point avec ses origines', async () => {
		const response = await get(ENTRY);
		expect(response.status).toBe(200);
		expect(await response.json()).toEqual({
			coverage: [{ pointId: POINT, origins: [{ kind: 'pastille' }] }]
		});
	});

	it('identifiant de séance invalide : 400', async () => {
		expect((await get('pas-un-uuid')).status).toBe(400);
	});

	it('lecture en échec : 500, jamais un bilan vide présenté comme juste', async () => {
		expect((await get(ENTRY, true)).status).toBe(500);
	});

	it('séance introuvable ou illisible : 404, pas un bilan vide (revue F3)', async () => {
		expect((await get(ENTRY, false, true)).status).toBe(404);
	});

	it('plus de cochage à la main : ni POST ni DELETE', () => {
		expect('POST' in api).toBe(false);
		expect('DELETE' in api).toBe(false);
	});
});
