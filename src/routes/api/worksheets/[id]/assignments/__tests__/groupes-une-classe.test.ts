/**
 * POST /api/worksheets/[id]/assignments — des groupes pour UNE classe seulement (ADR 0054)
 * ========================================================================================
 *
 * Plusieurs classes cochées font une distribution par classe ; les groupes d'une classe n'ont pas
 * de sens dans celle d'une autre, ni pour des élèves choisis (point 9). Refusé avant toute lecture.
 */

import { describe, it, expect, vi } from 'vitest';
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';

const FICHE = '550e8400-e29b-41d4-a716-446655440000';
const PROF = '550e8400-e29b-41d4-a716-446655440001';
const CLASSE_A = '550e8400-e29b-41d4-a716-446655440002';
const CLASSE_B = '550e8400-e29b-41d4-a716-446655440003';
const ELEVE = '550e8400-e29b-41d4-a716-446655440004';
const SOUTIEN = '550e8400-e29b-41d4-a716-446655440005';

const GROUPE = {
	name: 'Soutien',
	worksheet_track_id: SOUTIEN,
	guidance_level: 'autonomous',
	student_ids: []
};

async function appeler(body: Record<string, unknown>) {
	// Seul le profil (authentification) est lu : le refus tombe à la validation, avant la fiche
	const from = vi.fn((table: string) => {
		if (table !== 'profiles') throw new Error(`table lue : ${table}`);
		return {
			select: () => ({
				eq: () => ({
					single: () => Promise.resolve({ data: { role: 'teacher' }, error: null })
				})
			})
		};
	});
	const { POST } = await import('../+server');
	return POST({
		params: { id: FICHE },
		locals: {
			safeGetSession: async () => ({ user: { id: PROF }, session: {} }),
			supabase: { from } as unknown as SupabaseClient<Database>
		} as unknown as App.Locals,
		request: { json: async () => ({ status: 'active', ...body }) }
	} as never);
}

describe('POST /api/worksheets/[id]/assignments — groupes', () => {
	it('deux classes et des groupes : 400', async () => {
		await expect(
			appeler({ class_ids: [CLASSE_A, CLASSE_B], groups: [GROUPE] })
		).rejects.toMatchObject({
			status: 400,
			body: { message: expect.stringMatching(/une seule classe/) }
		});
	});

	it('des élèves choisis et des groupes : 400', async () => {
		await expect(appeler({ student_ids: [ELEVE], groups: [GROUPE] })).rejects.toMatchObject({
			status: 400
		});
	});

	it('deux groupes du même nom : 400', async () => {
		await expect(
			appeler({ class_ids: [CLASSE_A], groups: [GROUPE, { ...GROUPE, name: 'soutien' }] })
		).rejects.toMatchObject({
			status: 400,
			body: { message: 'Deux groupes portent le même nom.' }
		});
	});
});
