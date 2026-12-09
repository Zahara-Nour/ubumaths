/**
 * Constructions publiées : lisibles sans compte
 * =============================================
 *
 * Question d'accès tranchée par David (2026-12-09, journal
 * `docs/wip/constructions-publiques-progress.md` § 2) : tout le monde, même sans
 * compte, lit les constructions que le prof a publiées (titre, description,
 * script). Rien d'autre ne s'ouvre : ni brouillon, ni écriture, ni colonne en plus.
 *
 * Décision Q4 (§ 5) : la lecture passe par deux fonctions `SECURITY DEFINER` qui ne
 * rendent que les publiées et leurs colonnes sûres ; les policies de la table ne
 * changent pas (un visiteur ne lit toujours rien dans `constructions`).
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import { cleanupAllTestData } from '../helpers/database/trigger-test-helpers';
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

const TITRE = 'zz-construction lecture publique';

/**
 * Colonnes rendues par la liste : ni script, ni état de publication. Niveau, groupe
 * et rang servent au filtre et à l'ordre de la bibliothèque (chantier
 * constructions-bibliotheque, question d'accès tranchée le 2026-12-09 : personne de plus).
 */
const COLONNES_LISTE = [
	'created_at',
	'description',
	'grade',
	'group_label',
	'id',
	'rank',
	'title',
	'updated_at'
];

/** Colonnes rendues par la lecture d'une construction. */
const COLONNES_DETAIL = ['created_at', 'description', 'dsl_script', 'id', 'title', 'updated_at'];

// ============================================================================
// HELPERS
// ============================================================================

function visiteur(): SupabaseClient<Database> {
	return createClient<Database>(SUPABASE_URL, ANON_KEY, {
		auth: { persistSession: false, autoRefreshToken: false }
	});
}

async function clientFor(email: string): Promise<SupabaseClient<Database>> {
	const client = visiteur();
	const { error } = await client.auth.signInWithPassword({
		email,
		password: DEFAULT_TEST_PASSWORD
	});
	if (error) throw new Error(`connexion impossible pour ${email} : ${error.message}`);
	return client;
}

/** Une construction DSL posée par la base (hors RLS). */
async function construction(isPublic: boolean, description: string | null = null): Promise<string> {
	const pg = await getPostgresClient();
	const { rows } = await pg.query<{ id: string }>(
		`insert into constructions (title, description, format, dsl_script, script, is_public)
		 values ($1, $2, 'dsl', 'A = point(0, 0)', '{}', $3) returning id`,
		[TITRE, description, isPublic]
	);
	return rows[0].id;
}

// ============================================================================
// TESTS
// ============================================================================

describe('constructions publiées : lecture sans compte', () => {
	let eleve: { id: string; email: string };
	let publiee: string;
	let brouillon: string;

	beforeAll(async () => {
		await cleanupAllTestData();
		eleve = await TestData.profile().withRole('student').create();
		publiee = await construction(true, 'zz-description publique');
		brouillon = await construction(false, 'zz-description brouillon');
	});

	afterAll(async () => {
		const pg = await getPostgresClient();
		await pg.query('delete from constructions where title = $1', [TITRE]);
		await cleanupAllTestData();
	});

	describe('visiteur', () => {
		it('la liste rend la publiée, pas le brouillon', async () => {
			const { data, error } = await visiteur().rpc('get_public_constructions');
			expect(error).toBeNull();
			const ids = (data ?? []).map((c) => c.id);
			expect(ids).toContain(publiee);
			expect(ids).not.toContain(brouillon);
		});

		it('la liste ne rend que les colonnes sûres', async () => {
			const { data } = await visiteur().rpc('get_public_constructions');
			const ligne = (data ?? []).find((c) => c.id === publiee);
			expect(ligne).toBeDefined();
			expect(Object.keys(ligne ?? {}).sort()).toEqual(COLONNES_LISTE);
			expect(ligne?.description).toBe('zz-description publique');
		});

		it('une publiée se lit par son identifiant, script compris', async () => {
			const { data, error } = await visiteur().rpc('get_public_construction', { p_id: publiee });
			expect(error).toBeNull();
			expect(data).toHaveLength(1);
			expect(Object.keys(data?.[0] ?? {}).sort()).toEqual(COLONNES_DETAIL);
			expect(data?.[0].dsl_script).toBe('A = point(0, 0)');
		});

		it('un brouillon ne rend rien', async () => {
			const { data, error } = await visiteur().rpc('get_public_construction', {
				p_id: brouillon
			});
			expect(error).toBeNull();
			expect(data).toEqual([]);
		});

		it('une construction à publication NULL compte comme brouillon', async () => {
			const pg = await getPostgresClient();
			const { rows } = await pg.query<{ id: string }>(
				`insert into constructions (title, format, dsl_script, script, is_public)
				 values ($1, 'dsl', 'A = point(0, 0)', '{}', null) returning id`,
				[TITRE]
			);
			const id = rows[0].id;
			const { data: liste } = await visiteur().rpc('get_public_constructions');
			expect((liste ?? []).map((c) => c.id)).not.toContain(id);
			const { data: detail } = await visiteur().rpc('get_public_construction', { p_id: id });
			expect(detail).toEqual([]);
		});

		it('un identifiant inconnu ne rend rien', async () => {
			const { data, error } = await visiteur().rpc('get_public_construction', {
				p_id: '00000000-0000-4000-8000-000000000000'
			});
			expect(error).toBeNull();
			expect(data).toEqual([]);
		});

		it('la table elle-même reste fermée (0 ligne)', async () => {
			const { data } = await visiteur().from('constructions').select('id').eq('id', publiee);
			expect(data ?? []).toEqual([]);
		});

		it('création refusée', async () => {
			const { error } = await visiteur().from('constructions').insert({
				title: TITRE,
				format: 'dsl',
				dsl_script: 'A = point(0, 0)',
				script: {},
				is_public: true
			});
			expect(error).not.toBeNull();
		});

		it('modification et suppression sans effet', async () => {
			const client = visiteur();
			const { data: modifiee } = await client
				.from('constructions')
				.update({ title: 'zz-piratée' })
				.eq('id', publiee)
				.select('id');
			expect(modifiee ?? []).toEqual([]);
			const { data: supprimee } = await client
				.from('constructions')
				.delete()
				.eq('id', publiee)
				.select('id');
			expect(supprimee ?? []).toEqual([]);

			const pg = await getPostgresClient();
			const { rows } = await pg.query<{ title: string }>(
				'select title from constructions where id = $1',
				[publiee]
			);
			expect(rows).toEqual([{ title: TITRE }]);
		});
	});

	describe('bibliothèque : niveau, groupe, rang', () => {
		it('la liste rend niveau, groupe et rang d’une publiée', async () => {
			const pg = await getPostgresClient();
			await pg.query(
				`update constructions set grade = '6', group_label = 'zz-Médiatrice', rank = 120 where id = $1`,
				[publiee]
			);
			const { data } = await visiteur().rpc('get_public_constructions');
			const ligne = (data ?? []).find((c) => c.id === publiee);
			expect(ligne?.grade).toBe('6');
			expect(ligne?.group_label).toBe('zz-Médiatrice');
			expect(ligne?.rank).toBe(120);
		});

		it('la liste suit le rang (sans rang : à la fin, par titre)', async () => {
			const pg = await getPostgresClient();
			const { rows } = await pg.query<{ id: string }>(
				`insert into constructions (title, format, dsl_script, script, is_public, rank)
				 values ($1, 'dsl', 'A = point(0, 0)', '{}', true, 5),
				        ($1, 'dsl', 'A = point(0, 0)', '{}', true, null)
				 returning id`,
				[TITRE]
			);
			const [premiere, sansRang] = rows.map((r) => r.id);
			const { data } = await visiteur().rpc('get_public_constructions');
			const ids = (data ?? []).map((c) => c.id);
			expect(ids.indexOf(premiere)).toBeLessThan(ids.indexOf(publiee));
			expect(ids.indexOf(publiee)).toBeLessThan(ids.indexOf(sansRang));
		});

		it('un niveau inconnu est refusé par la base', async () => {
			const pg = await getPostgresClient();
			await expect(
				pg.query(`update constructions set grade = 'zz' where id = $1`, [brouillon])
			).rejects.toThrow(/constructions_grade_check/);
		});

		it('un élève ne change ni niveau, ni groupe, ni rang', async () => {
			const pg = await getPostgresClient();
			await pg.query(`update constructions set grade = '6', rank = 120 where id = $1`, [publiee]);
			const client = await clientFor(eleve.email);
			const { data } = await client
				.from('constructions')
				.update({ grade: '3', group_label: 'zz-pirate', rank: 1 })
				.eq('id', publiee)
				.select('id');
			expect(data ?? []).toEqual([]);
			const { rows } = await pg.query<{ grade: string | null; rank: number | null }>(
				'select grade, rank from constructions where id = $1',
				[publiee]
			);
			expect(rows).toEqual([{ grade: '6', rank: 120 }]);
		});
	});

	describe('élève connecté', () => {
		it('lit les mêmes publiées par les fonctions, jamais le brouillon', async () => {
			const client = await clientFor(eleve.email);
			const { data: liste } = await client.rpc('get_public_constructions');
			const ids = (liste ?? []).map((c) => c.id);
			expect(ids).toContain(publiee);
			expect(ids).not.toContain(brouillon);

			const { data: detail } = await client.rpc('get_public_construction', { p_id: brouillon });
			expect(detail).toEqual([]);
		});
	});
});
