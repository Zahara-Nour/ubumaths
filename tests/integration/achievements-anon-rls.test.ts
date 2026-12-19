/**
 * RLS — catalogue des succès lu par un visiteur sans compte (écart L153)
 * ======================================================================
 *
 * La policy « Admins can manage achievements » (FOR ALL, sans `TO`) s'appliquait
 * aussi à anon ; sa sous-requête sur `profiles`, que anon ne peut pas lire,
 * faisait échouer toute lecture anonyme de `achievements` (« permission denied
 * for table profiles »), comme l'incident /automaths.
 *
 * Question d'accès tranchée par David le 2026-12-13 (option a) : le catalogue
 * est réservé aux comptes connectés. Un visiteur reçoit « aucun succès », sans
 * erreur ; un élève connecté lit toujours les succès actifs ; l'admin les gère.
 *
 * Migration : 20261213*_achievements_policies_authenticated.sql
 *
 * Client anon réel, sans session : chaque assertion porte sur des lignes
 * rendues, jamais sur l'absence d'erreur seule.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import {
	cleanupAllTestData,
	createServiceRoleClient
} from '../helpers/database/trigger-test-helpers';
import { createAuthenticatedClient } from '../helpers/database/supabase-client';
import { TestData } from '../helpers/database/test-data-factory';
import type { Database } from '#lib/types/database.ts';

// ============================================================================
// CONSTANTS
// ============================================================================

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';

const ACH_ID = 'test-ach-l153-anon';

// ============================================================================
// HELPERS
// ============================================================================

/** Un client anon sans session — exactement ce dont dispose un inconnu. */
function anonClient(): SupabaseClient<Database> {
	return createClient<Database>(SUPABASE_URL, ANON_KEY, {
		auth: { persistSession: false, autoRefreshToken: false }
	});
}

// ============================================================================
// TESTS
// ============================================================================

describe('RLS — achievements, visiteur sans compte (L153)', () => {
	const service = createServiceRoleClient();

	beforeAll(async () => {
		await cleanupAllTestData();
		await service.from('achievements').delete().eq('id', ACH_ID);
		const { error } = await service.from('achievements').insert({
			id: ACH_ID,
			context: 'meta',
			name: 'Succès L153',
			description: 'Témoin de lecture',
			icon: '🏆',
			unlock_type: 'manual',
			is_active: true
		});
		expect(error).toBeNull();
	});

	afterAll(async () => {
		await service.from('achievements').delete().eq('id', ACH_ID);
		await cleanupAllTestData();
	});

	it('un visiteur sans compte lit « aucun succès », sans erreur', async () => {
		const { data, error } = await anonClient().from('achievements').select('id').eq('id', ACH_ID);

		expect(error).toBeNull();
		expect(data).toEqual([]);
	});

	it('témoin : un élève connecté lit le succès actif', async () => {
		const eleve = await TestData.profile().withRole('student').create();
		const client = await createAuthenticatedClient(eleve.email);

		const { data, error } = await client.from('achievements').select('id').eq('id', ACH_ID);

		expect(error).toBeNull();
		expect(data).toEqual([{ id: ACH_ID }]);
	});

	it('témoin : l’admin modifie toujours un succès', async () => {
		const admin = await TestData.profile().withRole('admin').create();
		const client = await createAuthenticatedClient(admin.email);

		const { data, error } = await client
			.from('achievements')
			.update({ description: 'Modifié par l’admin' })
			.eq('id', ACH_ID)
			.select('id');

		expect(error).toBeNull();
		expect(data).toEqual([{ id: ACH_ID }]);
	});
});
