/**
 * Journaux des gains : écrits par le serveur seul (écart D65)
 * ===========================================================
 *
 * Migration `20261226183612_journaux_ecriture_serveur_seul` : les comptes connectés
 * perdent INSERT, UPDATE et DELETE sur `gidouilles_activity`, `reward_events` et
 * `vip_cards_activity`. Avant elle, seule l'absence de policy d'écriture les arrêtait.
 *
 * Ce que le fichier prouve :
 *   1. `authenticated` n'a plus que SELECT (ROUGE avant la migration), par aucune voie
 *      (rôle, PUBLIC, colonne) ; `anon` n'a toujours rien ;
 *   2. élève, prof et admin sont refusés par la base elle-même (42501), y compris en
 *      UPDATE et DELETE, qui rendaient zéro ligne sans erreur (ROUGE avant) ;
 *   3. la lecture ne change pas : l'élève lit les siennes, pas celles d'un camarade,
 *      le prof et l'admin les lisent toutes ;
 *   4. le serveur écrit toujours : fonction SECURITY DEFINER, client service, et les
 *      triggers qui recopient dans `reward_events`.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll } from 'vitest';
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

const JOURNAUX = ['gidouilles_activity', 'reward_events', 'vip_cards_activity'] as const;
const ROLES = ['student', 'teacher', 'admin'] as const;

type Journal = (typeof JOURNAUX)[number];
type Role = (typeof ROLES)[number];

const service = createServiceRoleClient();

// ============================================================================
// AIDES
// ============================================================================

async function clientFor(email: string): Promise<SupabaseClient<Database>> {
	const client = createClient<Database>(SUPABASE_URL, ANON_KEY, {
		auth: { persistSession: false, autoRefreshToken: false }
	});
	const { error } = await client.auth.signInWithPassword({
		email,
		password: DEFAULT_TEST_PASSWORD
	});
	if (error) throw new Error(`connexion impossible pour ${email} : ${error.message}`);
	return client;
}

/** Une ligne valide pour chaque journal : le refus vient du droit, pas d'une contrainte. */
function ligne(journal: Journal, studentId: string): Record<string, unknown> {
	switch (journal) {
		case 'gidouilles_activity':
			return { student_id: studentId, delta: 500, reason: 'Essai' };
		case 'reward_events':
			return {
				student_id: studentId,
				reward_type: 'gidouilles',
				event_type: 'earned',
				amount: 500,
				description: 'Essai',
				source_table: 'essai'
			};
		case 'vip_cards_activity':
			return {
				student_id: studentId,
				card_instance_id: crypto.randomUUID(),
				card_template_id: 'carte-essai',
				action: 'gained'
			};
	}
}

/** Contenu du journal d'un élève, lu en direct dans la base. */
async function contenu(journal: Journal, studentId: string): Promise<unknown[]> {
	const pg = await getPostgresClient();
	const { rows } = await pg.query(
		`select * from public.${journal} where student_id = $1 order by created_at, id`,
		[studentId]
	);
	return rows;
}

// ============================================================================
// TESTS
// ============================================================================

describe('journaux des gains : le serveur seul écrit', () => {
	let eleveId: string;
	let camaradeId: string;
	const clients = {} as Record<Role, SupabaseClient<Database>>;

	beforeAll(async () => {
		await cleanupAllTestData();
		for (const role of ROLES) {
			const profil = await TestData.profile().withRole(role).create();
			if (role === 'student') eleveId = profil.id;
			clients[role] = await clientFor(profil.email);
		}
		camaradeId = (await TestData.profile().withRole('student').create()).id;

		// Une ligne par élève ; les triggers remplissent `reward_events`.
		for (const id of [eleveId, camaradeId]) {
			for (const journal of ['gidouilles_activity', 'vip_cards_activity'] as const) {
				const { error } = await service.from(journal).insert(ligne(journal, id) as never);
				if (error) throw new Error(`${journal} : ${error.message}`);
			}
		}
	});

	afterAll(cleanupAllTestData);

	describe.each(JOURNAUX)('%s', (journal) => {
		it.each([
			['authenticated', ['SELECT']],
			['anon', []]
		])('droits de %s : %j', async (role, attendus) => {
			const pg = await getPostgresClient();
			const { rows } = await pg.query<{ droit: string }>(
				`select a.privilege_type as droit
				 from pg_class c, aclexplode(c.relacl) a
				 where c.oid = $1::regclass and a.grantee = $2::regrole order by 1`,
				[`public.${journal}`, role]
			);
			expect(rows.map((r) => r.droit)).toEqual(attendus);
		});

		it('aucun droit d’écriture effectif, ni par PUBLIC ni par colonne', async () => {
			const pg = await getPostgresClient();
			const { rows } = await pg.query<{ role: string; ecrit: boolean }>(
				`select r as role,
				        has_any_column_privilege(r, $1, 'INSERT, UPDATE')
				        or has_table_privilege(r, $1, 'DELETE') as ecrit
				 from unnest(array['anon', 'authenticated', 'service_role']) r order by 1`,
				[`public.${journal}`]
			);
			expect(rows).toEqual([
				{ role: 'anon', ecrit: false },
				{ role: 'authenticated', ecrit: false },
				{ role: 'service_role', ecrit: true }
			]);
		});

		it.each(ROLES)('%s : ajouter, modifier et supprimer sont refusés', async (role) => {
			const avant = await contenu(journal, eleveId);
			expect(avant.length).toBeGreaterThan(0);

			const table = () => clients[role].from(journal as never);
			const ajout = await table().insert(ligne(journal, eleveId) as never);
			const modif = await table()
				.update({ created_at: '2020-01-01T00:00:00Z' } as never)
				.eq('student_id', eleveId);
			const retrait = await table().delete().eq('student_id', eleveId);

			expect([ajout.error?.code, modif.error?.code, retrait.error?.code]).toEqual([
				'42501',
				'42501',
				'42501'
			]);
			// Refus du droit sur la table, pas de la RLS (même code 42501).
			expect(ajout.error?.message).toContain('permission denied');
			expect(await contenu(journal, eleveId)).toEqual(avant);
		});

		it('la lecture ne change pas', async () => {
			const lus = async (role: Role): Promise<string[]> => {
				const { data, error } = await clients[role]
					.from(journal)
					.select('student_id')
					.in('student_id', [eleveId, camaradeId]);
				expect(error).toBeNull();
				return [...new Set((data ?? []).map((r) => r.student_id))].sort();
			};
			expect(await lus('student')).toEqual([eleveId]);
			expect(await lus('teacher')).toEqual([eleveId, camaradeId].sort());
			expect(await lus('admin')).toEqual([eleveId, camaradeId].sort());
		});
	});

	it('les triggers recopient les gidouilles et les cartes dans reward_events', async () => {
		const rows = (await contenu('reward_events', eleveId)) as { source_table: string }[];
		expect(rows.map((r) => r.source_table).sort()).toEqual([
			'gidouilles_activity',
			'vip_cards_activity'
		]);
	});

	it('un gain donné depuis une session par une fonction du serveur est toujours noté', async () => {
		const pg = await getPostgresClient();
		const { error } = await clients.admin.rpc('update_student_gidouilles', {
			p_student_id: camaradeId,
			// Sans classe : permis à l'admin ; le type généré ne connaît pas ce null.
			p_class_id: null as unknown as string,
			p_delta: 7,
			p_reason: 'Gain du serveur'
		});
		expect(error).toBeNull();

		// La ligne du journal, et sa copie par le trigger.
		const { rows } = await pg.query<{ delta: number; amount: number }>(
			`select a.delta::int as delta, r.amount::int as amount
			 from public.gidouilles_activity a
			 join public.reward_events r
				on r.source_table = 'gidouilles_activity' and r.source_id = a.id
			 where a.student_id = $1 and a.reason = 'Gain du serveur'`,
			[camaradeId]
		);
		expect(rows).toEqual([{ delta: 7, amount: 7 }]);
	});
});
