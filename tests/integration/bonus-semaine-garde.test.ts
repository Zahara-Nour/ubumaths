/**
 * Bonus de la semaine : qui peut les déclencher (écart L269)
 * ==========================================================
 *
 * `award_weekly_best_bonuses` est réservée à l'admin et à la tâche planifiée
 * (appel sans utilisateur). Sa garde comparait le rôle par `!=` : pour un compte
 * connecté resté sans profil, le rôle est NULL, la comparaison aussi, et l'appel passait.
 *
 * Ce que le fichier prouve :
 *   1. un compte sans profil est refusé et rien n'est versé (ROUGE avant la migration
 *      `bonus_semaine_garde_sans_profil`) ;
 *   2. un élève, un prof et un visiteur non connecté restent refusés ;
 *   3. témoins : l'admin et l'appel sans utilisateur versent toujours le bonus.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeEach, afterAll } from 'vitest';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import {
	createServiceRoleClient,
	cleanupAllTestData
} from '../helpers/database/trigger-test-helpers';
import { DEFAULT_TEST_PASSWORD } from '../helpers/database/supabase-client';
import { getPostgresClient } from '../helpers/database/postgres-client';
import { TestData } from '../helpers/database/test-data-factory';
import type { Database } from '#lib/types/database.ts';

// ============================================================================
// CONSTANTES
// ============================================================================

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';

/** Semaine fictive, loin dans le passé : aucune autre ligne n'y vit. */
const SEMAINE = { p_week_start: '2001-02-05', p_week_end: '2001-02-11' };
const BONUS = 4;
const REFUS = 'Only admins can award weekly bonuses';

const service = createServiceRoleClient();

// ============================================================================
// HELPERS
// ============================================================================

async function compteConnecte(
	role: 'student' | 'teacher' | 'admin'
): Promise<{ id: string; client: SupabaseClient<Database> }> {
	const profil = await TestData.profile().withRole(role).create();
	const client = createClient<Database>(SUPABASE_URL, ANON_KEY, {
		auth: { persistSession: false, autoRefreshToken: false }
	});
	const { error } = await client.auth.signInWithPassword({
		email: profil.email,
		password: DEFAULT_TEST_PASSWORD
	});
	if (error) throw new Error(`connexion impossible : ${error.message}`);
	return { id: profil.id, client };
}

async function solde(id: string): Promise<number> {
	const { data, error } = await service.from('profiles').select('gidouilles').eq('id', id).single();
	if (error) throw new Error(error.message);
	return Number(data.gidouilles ?? 0);
}

async function bonusVerse(id: string): Promise<boolean> {
	const { data, error } = await service
		.from('weekly_best_rewards')
		.select('bonus_awarded_at')
		.eq('student_id', id)
		.eq('week_start', SEMAINE.p_week_start)
		.single();
	if (error) throw new Error(error.message);
	return data.bonus_awarded_at !== null;
}

async function effacerSemaine(): Promise<void> {
	const pg = await getPostgresClient();
	// Les messages de fin de semaine d'abord : cleanupAllTestData ne les purge pas.
	await pg.query(
		`delete from notifications
		  where system_event_type = 'weekly_best_bonus'
		    and target_user_ids && array(
		      select student_id from weekly_best_rewards where week_start = $1)`,
		[SEMAINE.p_week_start]
	);
	await pg.query('delete from weekly_best_rewards where week_start = $1', [SEMAINE.p_week_start]);
}

// ============================================================================
// TESTS
// ============================================================================

describe('award_weekly_best_bonuses : réservée à l’admin et à la tâche planifiée', () => {
	let gagnantId: string;
	let avant: number;

	beforeEach(async () => {
		await effacerSemaine();
		await cleanupAllTestData();
		gagnantId = (await TestData.profile().withRole('student').create()).id;
		const pg = await getPostgresClient();
		await pg.query(
			`insert into weekly_best_rewards
			   (student_id, week_start, week_end, best_theoretical_reward, best_reward_game_type)
			 values ($1, $2, $3, $4, 'minesweeper')`,
			[gagnantId, SEMAINE.p_week_start, SEMAINE.p_week_end, BONUS]
		);
		avant = await solde(gagnantId);
	}, 120_000);

	afterAll(async () => {
		await effacerSemaine();
		await cleanupAllTestData();
	});

	async function attendreRefus(client: SupabaseClient<Database>): Promise<void> {
		const { error } = await client.rpc('award_weekly_best_bonuses', SEMAINE);
		expect(error?.message).toContain(REFUS);
		expect(await bonusVerse(gagnantId)).toBe(false);
		expect(await solde(gagnantId)).toBe(avant);
	}

	async function attendreVersement(): Promise<void> {
		expect(await bonusVerse(gagnantId)).toBe(true);
		expect(await solde(gagnantId)).toBe(avant + BONUS);
	}

	it('un compte connecté sans profil est refusé, rien n’est versé', async () => {
		const { id, client } = await compteConnecte('student');
		const { data, error } = await service.from('profiles').delete().eq('id', id).select('id');
		expect(error).toBeNull();
		expect(data).toHaveLength(1);
		await attendreRefus(client);
	});

	it.each(['student', 'teacher'] as const)('un compte %s est refusé', async (role) => {
		const { client } = await compteConnecte(role);
		await attendreRefus(client);
	});

	it('un visiteur non connecté n’a pas le droit d’exécuter la fonction', async () => {
		// Sa session n'a pas d'utilisateur, comme la tâche planifiée : seul le droit EXECUTE l'arrête.
		const visiteur = createClient<Database>(SUPABASE_URL, ANON_KEY, {
			auth: { persistSession: false, autoRefreshToken: false }
		});
		const { error } = await visiteur.rpc('award_weekly_best_bonuses', SEMAINE);
		expect(error?.code).toBe('42501');
		expect(await bonusVerse(gagnantId)).toBe(false);
	});

	it('témoin : l’admin verse le bonus', async () => {
		const { client } = await compteConnecte('admin');
		const { data, error } = await client.rpc('award_weekly_best_bonuses', SEMAINE);
		expect(error).toBeNull();
		expect(data).toBe(1);
		await attendreVersement();
	});

	it('témoin : l’appel sans utilisateur (tâche planifiée) verse le bonus', async () => {
		const pg = await getPostgresClient();
		await pg.query('select public.award_weekly_best_bonuses($1, $2)', [
			SEMAINE.p_week_start,
			SEMAINE.p_week_end
		]);
		await attendreVersement();
	});
});
