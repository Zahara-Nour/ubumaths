/**
 * PATCH /api/worksheets/assignments/[assignmentId] — le mode choisi règle les corrections (L241)
 * ==============================================================================================
 *
 * L'élève ne reçoit une correction que si `show_corrections` est vrai. Enregistrer « Immédiat » ou
 * « Programmé » l'allume ; toute autre modification (titre, dates) n'y touche pas. Phase 0 validée
 * par David le 2026-12-23.
 */
import { beforeEach, describe, expect, it, vi } from 'vitest';
import { tableMock } from '#lib/server/worksheets/__tests__/table-mock.ts';
import { PATCH } from '../+server';

const AFFECTATION = '550e8400-e29b-41d4-a716-446655440020';
const PROF = '550e8400-e29b-41d4-a716-446655440001';
const DATE = '2027-01-10T08:00:00.000Z';

/** Les colonnes écrites sur l'affectation */
async function written(body: Record<string, unknown>): Promise<unknown> {
	const mock = tableMock({
		profiles: { data: { role: 'teacher' }, error: null },
		worksheet_assignments: {
			data: { id: AFFECTATION, created_by: PROF, worksheet_id: 'fiche', status: 'active' },
			error: null
		}
	});
	// La suite de la réponse n'est pas le sujet : seule l'écriture compte
	await Promise.resolve(
		PATCH({
			params: { assignmentId: AFFECTATION },
			locals: {
				safeGetSession: async () => ({ user: { id: PROF }, session: {} }),
				supabase: mock.client
			} as unknown as App.Locals,
			request: { json: async () => body }
		} as never)
	).catch(() => undefined);
	const writes = mock.writes.filter((w) => w.table === 'worksheet_assignments');
	expect(writes).toHaveLength(1);
	return writes[0].values;
}

beforeEach(() => {
	vi.spyOn(console, 'error').mockImplementation(() => {});
});

describe('PATCH : le mode de correction', () => {
	it.each([
		['immediate', null, true],
		['scheduled', DATE, true],
		['scheduled', null, true],
		['manual', null, false],
		['manual', DATE, true]
	])('mode %s, date %s → show_corrections %s', async (mode, at, expected) => {
		expect(
			await written({ correction_release_mode: mode, correction_release_at: at })
		).toMatchObject({ correction_release_mode: mode, show_corrections: expected });
	});

	it('changer le titre ne touche pas aux corrections, même si la requête le demande', async () => {
		const values = await written({ title: 'Contrôle', show_corrections: false });
		expect(values).toMatchObject({ title: 'Contrôle' });
		expect(values).not.toHaveProperty('show_corrections');
	});
});
