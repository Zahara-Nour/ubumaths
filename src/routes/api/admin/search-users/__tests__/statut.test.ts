/**
 * Recherche d'utilisateurs : chaque profil porte son statut (V320).
 * ================================================================
 *
 * La fiche de l'utilisateur montre « Réinitialiser le mot de passe » à un élève
 * **approuvé** seulement. `search_users_unaccent` ne rend pas `status` : un élève trouvé
 * par la recherche n'avait jamais le bouton.
 *
 * @module routes/api/admin/search-users/statut.test
 */

import { describe, it, expect, vi, beforeEach } from 'vitest';
import {
	createWriteVerdictSupabase,
	expectHttpStatus
} from '#tests/helpers/write-verdict-supabase.ts';

const ADMIN_ID = '550e8400-e29b-41d4-a716-446655440001';
const ELEVE_A = '550e8400-e29b-41d4-a716-446655440010';
const ELEVE_B = '550e8400-e29b-41d4-a716-446655440011';

function event(client: unknown) {
	return {
		url: new URL('http://localhost/api/admin/search-users?q=alice&limit=50'),
		locals: {
			supabase: client,
			user: { id: ADMIN_ID },
			profile: { id: ADMIN_ID, role: 'admin' }
		}
	};
}

function trouve(id: string) {
	return {
		id,
		email: `${id}@exemple.test`,
		firstname: 'Alice',
		role: 'student',
		school_name: null
	};
}

describe('GET /api/admin/search-users : statut', () => {
	beforeEach(() => {
		vi.resetModules();
	});

	it('chaque utilisateur trouvé porte le statut de son profil', async () => {
		const { client } = createWriteVerdictSupabase(
			{
				profiles: {
					awaited: {
						// Ordre inverse de la recherche : l'appariement se fait par identifiant
						data: [
							{ id: ELEVE_B, status: 'pending' },
							{ id: ELEVE_A, status: 'approved' }
						],
						error: null
					}
				}
			},
			{ data: [trouve(ELEVE_A), trouve(ELEVE_B)], error: null }
		);
		const { GET } = await import('../+server');
		const response = await GET(event(client) as never);
		const { users } = (await response.json()) as { users: { id: string; status?: string }[] };
		expect(users.map((u) => [u.id, u.status])).toEqual([
			[ELEVE_A, 'approved'],
			[ELEVE_B, 'pending']
		]);

		const chain = (client.from as ReturnType<typeof vi.fn>).mock.results[0].value as {
			select: ReturnType<typeof vi.fn>;
			in: ReturnType<typeof vi.fn>;
		};
		expect(client.from).toHaveBeenCalledWith('profiles');
		expect(chain.select).toHaveBeenCalledWith('id, status, full_name');
		expect(chain.in).toHaveBeenCalledWith('id', [ELEVE_A, ELEVE_B]);
	});

	it('chaque utilisateur trouvé porte son nom complet (à retaper pour le supprimer)', async () => {
		const { client } = createWriteVerdictSupabase(
			{
				profiles: {
					awaited: {
						data: [{ id: ELEVE_A, status: 'approved', full_name: 'Alice Exemple' }],
						error: null
					}
				}
			},
			{ data: [trouve(ELEVE_A)], error: null }
		);
		const { GET } = await import('../+server');
		const response = await GET(event(client) as never);
		const { users } = (await response.json()) as { users: { full_name?: string | null }[] };
		expect(users[0].full_name).toBe('Alice Exemple');
	});

	it('profil absent de la lecture des statuts → status null (pas de bouton)', async () => {
		const { client } = createWriteVerdictSupabase(
			{ profiles: { awaited: { data: [], error: null } } },
			{ data: [trouve(ELEVE_A)], error: null }
		);
		const { GET } = await import('../+server');
		const response = await GET(event(client) as never);
		const { users } = (await response.json()) as { users: { status?: string | null }[] };
		expect(users[0].status).toBeNull();
	});

	it('aucun résultat → aucune lecture des statuts', async () => {
		const { client } = createWriteVerdictSupabase({}, { data: [], error: null });
		const { GET } = await import('../+server');
		await GET(event(client) as never);
		expect(client.from).not.toHaveBeenCalled();
	});

	it('panne de la lecture des statuts → 500, pas une fiche sans bouton', async () => {
		const { client } = createWriteVerdictSupabase(
			{ profiles: { awaited: { data: null, error: { code: '57014', message: 'timeout' } } } },
			{ data: [trouve(ELEVE_A)], error: null }
		);
		const { GET } = await import('../+server');
		await expectHttpStatus(() => GET(event(client) as never), 500);
	});
});
