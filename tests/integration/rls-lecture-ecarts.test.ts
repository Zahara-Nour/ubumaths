/**
 * Lot d'écarts `rls-lecture` : T45, L205, L204 (base locale)
 * ============================================================================
 *
 * Questions d'accès tranchées par David le 2026-12-19
 * (docs/wip/ecarts-rls-lecture-progress.md, § Phase 0) :
 *
 * - Q1 (T45, L205) : l'élève ne lit plus les liens modèle ↔ point des
 *   brouillons, comme il ne lit déjà que les modèles publiés. Le prof et l'admin
 *   lisent tout, comme avant.
 * - Q2 (L204) : le visiteur anonyme perd tous ses droits sur `school_holidays`
 *   (il n'en lisait déjà aucune ligne) ; les policies de l'admin passent
 *   `to authenticated`. L'admin écrit toujours les vacances.
 *
 * Clients connectés réels : un refus RLS rend zéro ligne sans erreur, chaque
 * assertion porte donc sur des lignes rendues (ou relues par `pg`), jamais sur
 * l'absence d'erreur seule. Le décor est posé par `pg` (superutilisateur).
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import type { Client } from 'pg';
import { cleanupAllTestData } from '../helpers/database/trigger-test-helpers';
import { DEFAULT_TEST_PASSWORD } from '../helpers/database/supabase-client';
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
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';

const PUBLISHED_ID = '0a11f0e0-0000-4000-8000-0000000c1001';
const DRAFT_ID = '0a11f0e0-0000-4000-8000-0000000c1002';
const TEMPLATE_IDS = [PUBLISHED_ID, DRAFT_ID];

// ============================================================================
// VARIABLES
// ============================================================================

let pg: Client;
let eleve: SupabaseClient<Database>;
let prof: SupabaseClient<Database>;
let admin: SupabaseClient<Database>;
let pointId: string;
let ecoleId: string;
let anneeId: string;

// ============================================================================
// FUNCTIONS
// ============================================================================

function anonClient(): SupabaseClient<Database> {
	return createClient<Database>(SUPABASE_URL, ANON_KEY, {
		auth: { persistSession: false, autoRefreshToken: false }
	});
}

async function connecte(role: Role): Promise<SupabaseClient<Database>> {
	const profil = await TestData.profile().withRole(role).create();
	if (role === 'student') {
		await pg.query('update public.profiles set school_id = $1 where id = $2', [ecoleId, profil.id]);
	}
	const client = anonClient();
	const { error } = await client.auth.signInWithPassword({
		email: profil.email,
		password: DEFAULT_TEST_PASSWORD
	});
	if (error) throw new Error(`connexion impossible (${role}) : ${error.message}`);
	return client;
}

async function liensLus(client: SupabaseClient<Database>): Promise<string[]> {
	const { data, error } = await client
		.from('question_template_points')
		.select('template_id')
		.in('template_id', TEMPLATE_IDS);
	expect(error).toBeNull();
	return (data ?? []).map((l) => l.template_id).sort();
}

async function vacancesEnBase(): Promise<string[]> {
	const { rows } = await pg.query<{ name: string }>(
		'select name from public.school_holidays where school_year_id = $1 order by name',
		[anneeId]
	);
	return rows.map((r) => r.name);
}

// ============================================================================
// DÉCOR
// ============================================================================

beforeAll(async () => {
	await cleanupAllTestData();
	pg = await getPostgresClient();

	ecoleId = (
		await pg.query<{ id: string }>(
			`insert into public.schools (name, city, country)
			 values ('École ZZ rls-lecture', 'Ville ZZ', 'France') returning id`
		)
	).rows[0].id;
	anneeId = (
		await pg.query<{ id: string }>(
			`insert into public.school_years (school_id, name, start_date, end_date, is_active)
			 values ($1, 'Année ZZ', current_date - 200, current_date + 200, true) returning id`,
			[ecoleId]
		)
	).rows[0].id;
	await pg.query(
		`insert into public.school_holidays (school_year_id, name, start_date, end_date)
		 values ($1, 'Vacances ZZ', current_date + 10, current_date + 20)`,
		[anneeId]
	);

	const point = (
		await pg.query<{ id: string; node_id: string }>(
			'select id, node_id from public.curriculum_points where archived_at is null limit 1'
		)
	).rows[0];
	pointId = point.id;
	for (const [id, status] of [
		[PUBLISHED_ID, 'published'],
		[DRAFT_ID, 'draft']
	] as const) {
		await pg.query(
			`insert into public.question_templates
			   (id, classification_node_id, type, title, level, grades, status, variations)
			 values ($1, $2, 'fill_in_blanks', $3, 1, '{6}', $4, $5)`,
			[
				id,
				point.node_id,
				`RLS lecture — ${status}`,
				status,
				JSON.stringify([
					{ statement: 'Combien font $$1+1$$ ? ____', blanks: [{ expectedAnswer: '2' }] }
				])
			]
		);
		await pg.query(
			'insert into public.question_template_points (template_id, point_id) values ($1, $2)',
			[id, pointId]
		);
	}

	// Le prof d'abord, comme ailleurs dans les tests d'intégration.
	prof = await connecte('teacher');
	eleve = await connecte('student');
	admin = await connecte('admin');
});

afterAll(async () => {
	await pg.query('delete from public.question_template_points where template_id = any($1)', [
		TEMPLATE_IDS
	]);
	await pg.query('delete from public.question_templates where id = any($1)', [TEMPLATE_IDS]);
	await pg.query('delete from public.schools where id = $1', [ecoleId]);
	await cleanupAllTestData();
	await pg.end();
});

// ============================================================================
// Q1 : liens modèle ↔ point (T45, L205)
// ============================================================================

describe('question_template_points : lecture des liens selon le statut du modèle', () => {
	it("l'élève lit le lien du modèle publié, pas celui du brouillon", async () => {
		expect(await liensLus(eleve)).toEqual([PUBLISHED_ID]);
	});

	it('le prof lit les deux liens', async () => {
		expect(await liensLus(prof)).toEqual([...TEMPLATE_IDS].sort());
	});

	it("l'admin lit les deux liens", async () => {
		expect(await liensLus(admin)).toEqual([...TEMPLATE_IDS].sort());
	});

	it("modèle publié repassé en brouillon : l'élève ne lit plus son lien", async () => {
		await pg.query(`update public.question_templates set status = 'draft' where id = $1`, [
			PUBLISHED_ID
		]);
		try {
			expect(await liensLus(eleve)).toEqual([]);
		} finally {
			await pg.query(`update public.question_templates set status = 'published' where id = $1`, [
				PUBLISHED_ID
			]);
		}
	});

	it("par un embed depuis le point, l'élève ne voit pas non plus le lien du brouillon", async () => {
		const { data, error } = await eleve
			.from('curriculum_points')
			.select('id, question_template_points(template_id)')
			.eq('id', pointId)
			.in('question_template_points.template_id', TEMPLATE_IDS);
		expect(error).toBeNull();
		expect(data?.[0]?.question_template_points.map((l) => l.template_id)).toEqual([PUBLISHED_ID]);
	});

	it('le visiteur anonyme lit toujours le lien publié seulement', async () => {
		expect(await liensLus(anonClient())).toEqual([PUBLISHED_ID]);
	});
});

// ============================================================================
// Q2 : droits sur school_holidays (L204)
// ============================================================================

describe('school_holidays : droits et écriture', () => {
	it('anon ne détient plus aucun droit sur la table', async () => {
		const { rows } = await pg.query<{ privilege_type: string }>(
			`select privilege_type from information_schema.role_table_grants
			  where table_schema = 'public' and table_name = 'school_holidays' and grantee = 'anon'`
		);
		expect(rows.map((r) => r.privilege_type)).toEqual([]);
	});

	it('les policies de la table ne visent plus que les comptes connectés', async () => {
		const { rows } = await pg.query<{ polname: string; roles: string[] }>(
			`select polname, array(select rolname::text from pg_roles r where r.oid = any(p.polroles)
			                        order by 1) as roles
			   from pg_policy p
			  where polrelid = 'public.school_holidays'::regclass
			  order by polname`
		);
		expect(rows.length).toBeGreaterThan(0);
		for (const row of rows)
			expect([row.polname, row.roles]).toEqual([row.polname, ['authenticated']]);
	});

	it('le visiteur anonyme ne lit ni ne crée aucune vacance', async () => {
		const { data } = await anonClient()
			.from('school_holidays')
			.select('name')
			.eq('school_year_id', anneeId);
		expect(data ?? []).toEqual([]);

		await anonClient().from('school_holidays').insert({
			school_year_id: anneeId,
			name: 'Intrus',
			start_date: '2027-01-01',
			end_date: '2027-01-02'
		});
		expect(await vacancesEnBase()).toEqual(['Vacances ZZ']);
	});

	it("l'élève lit les vacances de son école, sans pouvoir en créer", async () => {
		const { data, error } = await eleve
			.from('school_holidays')
			.select('name')
			.eq('school_year_id', anneeId);
		expect(error).toBeNull();
		expect(data).toEqual([{ name: 'Vacances ZZ' }]);

		await eleve.from('school_holidays').insert({
			school_year_id: anneeId,
			name: 'Intrus',
			start_date: '2027-01-01',
			end_date: '2027-01-02'
		});
		expect(await vacancesEnBase()).toEqual(['Vacances ZZ']);
	});

	it('le prof lit les vacances sans pouvoir les modifier', async () => {
		const { data } = await prof
			.from('school_holidays')
			.select('name')
			.eq('school_year_id', anneeId);
		expect(data).toEqual([{ name: 'Vacances ZZ' }]);

		const { data: modifiees } = await prof
			.from('school_holidays')
			.update({ name: 'Renommées' })
			.eq('school_year_id', anneeId)
			.select('id');
		expect(modifiees ?? []).toEqual([]);
		expect(await vacancesEnBase()).toEqual(['Vacances ZZ']);
	});

	it("ni l'élève ni le prof ne renomment ou ne suppriment des vacances", async () => {
		for (const client of [eleve, prof]) {
			const { data: renommees } = await client
				.from('school_holidays')
				.update({ name: 'Renommées' })
				.eq('school_year_id', anneeId)
				.select('id');
			expect(renommees ?? []).toEqual([]);

			const { data: supprimees } = await client
				.from('school_holidays')
				.delete()
				.eq('school_year_id', anneeId)
				.select('id');
			expect(supprimees ?? []).toEqual([]);
		}
		expect(await vacancesEnBase()).toEqual(['Vacances ZZ']);
	});

	it("l'admin crée, renomme et supprime des vacances", async () => {
		const { data: creees, error } = await admin
			.from('school_holidays')
			.insert({
				school_year_id: anneeId,
				name: 'Vacances admin',
				start_date: '2027-02-01',
				end_date: '2027-02-10'
			})
			.select('id');
		expect(error).toBeNull();
		expect(creees).toHaveLength(1);
		const id = creees![0].id;

		const { data: renommees } = await admin
			.from('school_holidays')
			.update({ name: 'Vacances admin bis' })
			.eq('id', id)
			.select('id');
		expect(renommees).toHaveLength(1);

		const { data: supprimees } = await admin
			.from('school_holidays')
			.delete()
			.eq('id', id)
			.select('id');
		expect(supprimees).toHaveLength(1);
		expect(await vacancesEnBase()).toEqual(['Vacances ZZ']);
	});
});
