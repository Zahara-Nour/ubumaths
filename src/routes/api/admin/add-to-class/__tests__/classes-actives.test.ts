/**
 * POST /api/admin/add-to-class : les classes renvoyées sont celles d'aujourd'hui.
 * ==============================================================================
 *
 * Une classe quittée garde son inscription, archivée. La relire avec les autres
 * remettait son étiquette dans la fiche de l'élève.
 *
 * @module routes/api/admin/add-to-class/classes-actives.test
 */

import { describe, it, expect, vi, beforeEach } from 'vitest';
import { createWriteVerdictSupabase } from '#tests/helpers/write-verdict-supabase.ts';

const ADMIN_ID = '550e8400-e29b-41d4-a716-446655440001';
const STUDENT_ID = '550e8400-e29b-41d4-a716-446655440003';
const CLASSE_QUITTEE = '550e8400-e29b-41d4-a716-446655440020';
const CLASSE_AJOUTEE = '550e8400-e29b-41d4-a716-446655440021';

describe('add-to-class : classes renvoyées', () => {
	beforeEach(() => {
		vi.resetModules();
	});

	it('la classe ajoutée y est, la classe quittée (archivée) n’y est pas', async () => {
		const { client } = createWriteVerdictSupabase({
			// Pas encore inscrit dans la classe visée : lecture vide, puis insertion.
			class_members: {
				single: { data: null, error: { code: 'PGRST116' } },
				awaited: { data: null, error: null }
			},
			profiles: {
				single: {
					data: {
						id: STUDENT_ID,
						class_members: [
							{ class_id: CLASSE_QUITTEE, status: 'archived' },
							{ class_id: CLASSE_AJOUTEE, status: 'active' }
						]
					},
					error: null
				}
			}
		});
		const { POST } = await import('../+server');

		const response = await POST({
			request: new Request('http://localhost', {
				method: 'POST',
				headers: { 'Content-Type': 'application/json' },
				body: JSON.stringify({ userId: STUDENT_ID, classId: CLASSE_AJOUTEE })
			}),
			locals: {
				supabase: client,
				user: { id: ADMIN_ID },
				profile: { id: ADMIN_ID, role: 'admin' }
			}
		} as never);

		expect(response.status).toBe(200);
		const body = (await response.json()) as { profile: { class_ids: string[] } };
		expect(body.profile.class_ids).toEqual([CLASSE_AJOUTEE]);
	});
});
