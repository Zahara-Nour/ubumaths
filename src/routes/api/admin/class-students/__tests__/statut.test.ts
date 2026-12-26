/**
 * Élèves d'une classe : chaque profil porte son statut (V320).
 * ===========================================================
 *
 * Même défaut que la recherche : sans `status`, la fiche d'un élève ouverte depuis le
 * filtre par classe ne montrait pas « Réinitialiser le mot de passe ».
 *
 * @module routes/api/admin/class-students/statut.test
 */

import { describe, it, expect, vi, beforeEach } from 'vitest';
import { createWriteVerdictSupabase } from '#tests/helpers/write-verdict-supabase.ts';

const ADMIN_ID = '550e8400-e29b-41d4-a716-446655440001';
const CLASSE = '550e8400-e29b-41d4-a716-446655440020';
const ELEVE = '550e8400-e29b-41d4-a716-446655440010';

describe('GET /api/admin/class-students : statut', () => {
	beforeEach(() => {
		vi.resetModules();
	});

	it('demande le statut du profil et le rend', async () => {
		const { client } = createWriteVerdictSupabase({
			class_members: {
				awaited: {
					data: [
						{
							student_id: ELEVE,
							profiles: {
								id: ELEVE,
								firstname: 'Alice',
								role: 'student',
								status: 'approved',
								class_members: [{ class_id: CLASSE, status: 'active' }]
							}
						}
					],
					error: null
				}
			}
		});
		const { GET } = await import('../+server');
		const response = await GET({
			url: new URL(`http://localhost/api/admin/class-students?class_id=${CLASSE}`),
			locals: { supabase: client, user: { id: ADMIN_ID }, profile: { id: ADMIN_ID, role: 'admin' } }
		} as never);
		const { users } = (await response.json()) as { users: { status?: string }[] };
		expect(users[0].status).toBe('approved');

		const chain = (client.from as ReturnType<typeof vi.fn>).mock.results[0].value as {
			select: ReturnType<typeof vi.fn>;
		};
		const colonnes = String(chain.select.mock.calls[0][0]);
		// Le statut du profil, pas seulement celui des inscriptions (class_members)
		expect(colonnes.replace(/class_members \(class_id, status\)/, '')).toMatch(/\bstatus\b/);
	});
});
