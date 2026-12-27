/**
 * Classement des succès : fermé à tout compte connecté
 * ====================================================
 *
 * Décision de David (2026-12-27) : `get_achievement_leaderboard` n'est lue par aucune page et ne
 * se bornait pas à l'école. Seul le serveur (`service_role`) garde le droit de l'appeler.
 *
 * Sans la migration `classement_succes_ferme`, les cas élève et prof sont rouges.
 *
 * @vitest-environment node
 */
import { afterAll, beforeAll, describe, expect, it } from 'vitest';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import {
	cleanupAllTestData,
	createServiceRoleClient
} from '../helpers/database/trigger-test-helpers';
import { DEFAULT_TEST_PASSWORD } from '../helpers/database/supabase-client';
import { TestData } from '../helpers/database/test-data-factory';
import type { Database } from '#lib/types/database.ts';

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';

const anonyme = () =>
	createClient<Database>(SUPABASE_URL, ANON_KEY, {
		auth: { persistSession: false, autoRefreshToken: false }
	});

const appeler = (c: SupabaseClient<Database>, contexte?: string) =>
	c.rpc('get_achievement_leaderboard', contexte ? { p_context: contexte } : {});

describe('Classement des succès', () => {
	const clients = {} as Record<'student' | 'teacher', SupabaseClient<Database>>;

	beforeAll(async () => {
		await cleanupAllTestData();
		for (const role of ['student', 'teacher'] as const) {
			const compte = await TestData.profile().withRole(role).create();
			const c = anonyme();
			const { error } = await c.auth.signInWithPassword({
				email: compte.email,
				password: DEFAULT_TEST_PASSWORD
			});
			if (error) throw new Error(`connexion ${role} : ${error.message}`);
			clients[role] = c;
		}
	}, 60_000);

	afterAll(async () => {
		await cleanupAllTestData();
	});

	it.each(['student', 'teacher'] as const)('%s : refusé, avec ou sans contexte', async (role) => {
		expect((await appeler(clients[role])).error?.code).toBe('42501');
		expect((await appeler(clients[role], 'minesweeper')).error?.code).toBe('42501');
	});

	it('anon : refusé', async () => {
		expect((await appeler(anonyme())).error?.code).toBe('42501');
	});

	it('le serveur garde le droit de l’appeler', async () => {
		// Avec un contexte : sans, la fonction lit une vue matérialisée jamais remplie sur la pile de test
		const service = createServiceRoleClient() as SupabaseClient<Database>;
		const { error } = await appeler(service, 'minesweeper');
		expect(error).toBeNull();
	});
});
