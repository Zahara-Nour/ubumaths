/**
 * Lot d'écarts `rls-lecture-2` : T48, L229 (base locale)
 * ============================================================================
 *
 * Décisions de David du 2026-12-21 (docs/wip/ecarts-rls-lecture-2-progress.md,
 * § Phase 0) :
 *
 * - Q1 (T48) : plus aucun compte connecté (élève, prof, admin) n'appelle
 *   `curriculum_point_reference_counts` ; l'appli ne s'en sert pas, seuls les
 *   blocs de suppression des migrations et le client service l'appellent.
 * - Q3 (L229) : la fonction compte les Bêtes d'élève qui portent le point
 *   (`student_beasts.point_id`, vidé en silence à la suppression du point).
 *
 * Le décor est posé par `pg` (superutilisateur) ; les appels passent par de
 * vrais clients connectés et par le client service.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import type { Client } from 'pg';
import {
	cleanupAllTestData,
	createServiceRoleClient
} from '../helpers/database/trigger-test-helpers';
import { createAuthenticatedClient } from '../helpers/database/supabase-client';
import { getPostgresClient } from '../helpers/database/postgres-client';
import { TestData } from '../helpers/database/test-data-factory';
import type { Database } from '#lib/types/database.ts';

// ============================================================================
// TYPES
// ============================================================================

type Role = 'student' | 'teacher' | 'admin';

// ============================================================================
// CONSTANTS
// ============================================================================

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
// Clé anon de démonstration de la pile locale (publique, la même dans tous les tests anon).
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';

// ============================================================================
// VARIABLES
// ============================================================================

let pg: Client;
let service: SupabaseClient<Database>;
let pointId: string;
let eleveId: string;

// ============================================================================
// FUNCTIONS
// ============================================================================

async function connecte(role: Role): Promise<SupabaseClient<Database>> {
	const profil = await TestData.profile().withRole(role).create();
	return createAuthenticatedClient(profil.email);
}

// ============================================================================
// DÉCOR
// ============================================================================

beforeAll(async () => {
	await cleanupAllTestData();
	pg = await getPostgresClient();
	service = createServiceRoleClient();

	const notion = (
		await pg.query<{ id: string }>(
			// Notion active seulement : un rangement vers un nœud archivé est refusé
			// (classification_target_is_leafish), et d'autres fichiers de la suite
			// archivent des notions en parallèle sur la même base.
			`select id from public.classification_nodes
			  where kind = 'notion' and archived_at is null
			  order by id limit 1`
		)
	).rows[0];
	if (!notion) throw new Error('décor : aucune notion dans classification_nodes');
	pointId = (
		await pg.query<{ id: string }>(
			`insert into public.curriculum_points (code, name, kind, grade, display_order, node_id)
			 values ('TST-RLS2-' || substr(gen_random_uuid()::text, 1, 8), 'Point ZZ rls-lecture-2',
			         'savoir_faire', '5', 0, $1)
			 returning id`,
			[notion.id]
		)
	).rows[0].id;

	eleveId = (await TestData.profile().withRole('student').create()).id;
});

afterAll(async () => {
	await pg.query('delete from public.student_beasts where point_id = $1', [pointId]);
	await pg.query('delete from public.curriculum_points where id = $1', [pointId]);
	await cleanupAllTestData();
	await pg.end();
});

// ============================================================================
// Q1 : qui appelle la fonction (T48)
// ============================================================================

describe('curriculum_point_reference_counts : appelants', () => {
	it.each<Role>(['student', 'teacher', 'admin'])(
		'un compte connecté (%s) ne peut pas l’appeler',
		async (role) => {
			const client = await connecte(role);
			const { data, error } = await client.rpc('curriculum_point_reference_counts', {
				p_point_id: pointId
			});
			expect(data).toBeNull();
			expect(error?.code).toBe('42501');
		}
	);

	it('un visiteur sans connexion (anon) ne peut pas l’appeler', async () => {
		const client = createClient<Database>(SUPABASE_URL, ANON_KEY, {
			auth: { persistSession: false, autoRefreshToken: false }
		});
		const { data, error } = await client.rpc('curriculum_point_reference_counts', {
			p_point_id: pointId
		});
		expect(data).toBeNull();
		expect(error?.code).toBe('42501');
	});

	it('le client service l’appelle toujours', async () => {
		const { data, error } = await service.rpc('curriculum_point_reference_counts', {
			p_point_id: pointId
		});
		expect(error).toBeNull();
		expect(data).toEqual({});
	});
});

// ============================================================================
// Q3 : les Bêtes d'élève comptées (L229)
// ============================================================================

describe('curriculum_point_reference_counts : Bêtes d’élève', () => {
	it('compte les Bêtes qui portent le point', async () => {
		for (const key of ['bete-zz-une', 'bete-zz-deux']) {
			await pg.query(
				`insert into public.student_beasts
				   (student_id, beast_key, kind, province, point_id, max_hp, hp)
				 values ($1, $2, 'ordinary', 'nombrilie', $3, 10, 10)`,
				[eleveId, key, pointId]
			);
		}
		try {
			const { data, error } = await service.rpc('curriculum_point_reference_counts', {
				p_point_id: pointId
			});
			expect(error).toBeNull();
			expect(data).toEqual({ student_beasts: 2 });
		} finally {
			await pg.query('delete from public.student_beasts where point_id = $1', [pointId]);
		}
	});
});
