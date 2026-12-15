/**
 * Versions d'une fiche : composition d'une version prête figée hors brouillon — (Supabase local requis)
 * ===================================================================================================
 *
 * ADR 0050, chantier versions-fiches. Migration `20261204133101_versions_fiche_lignes_figees`.
 *
 * Ce que le test prouve (validé par David le 2026-12-04) :
 * 1. Reprise : le rollback écrit en commentaire rend l'écriture d'avant ; la migration rejouée
 *    depuis son fichier la ferme.
 * 2. L'auteur, par PostgREST, n'ajoute, ne retire ni ne déplace un exercice d'une version prête
 *    d'une fiche publiée (VF012) ; les coquilles (points, consigne) et le passage à une autre
 *    version de l'exercice (ADR 0044) restent permis.
 * 3. Version en préparation, fiche au brouillon (Q28) : tout se modifie.
 * 4. Cascades : fiche supprimée, version prête inutilisée supprimée. Un exercice cité par la
 *    version prête ne se supprime plus (L144, VF014 :
 *    tests/integration/fiches-exercice-cite-et-affectations.test.ts).
 * 5. Le service et les migrations (sans rôle connecté) ne sont pas gardés.
 * 6. Remplacer l'exercice d'une ligne par un autre est refusé comme un retrait plus un ajout.
 *
 * Décor par `pg` (superutilisateur) ; écritures de l'auteur par un client CONNECTÉ.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import { readFileSync } from 'node:fs';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import type { Client } from 'pg';
import { cleanupAllTestData } from '../helpers/database/trigger-test-helpers';
import { DEFAULT_TEST_PASSWORD } from '../helpers/database/supabase-client';
import { getPostgresClient } from '../helpers/database/postgres-client';
import { TestData } from '../helpers/database/test-data-factory';
import { extractRollback } from '../helpers/database/migration-rollback';

// ============================================================================
// TYPES
// ============================================================================

/** Une fiche publiée, v1 prête et distribuée : une section, lignes A (dans la section) et B */
interface Fiche {
	id: string;
	v1: string;
	section: string;
	ligneA: string;
	ligneB: string;
}

// ============================================================================
// CONSTANTES
// ============================================================================

const MIGRATION = 'supabase/migrations/20261204133101_versions_fiche_lignes_figees.sql';

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';
const CLIENT_OPTIONS = { auth: { persistSession: false, autoRefreshToken: false } };

const RUN = `itest-lignes-figees-${Date.now().toString(36)}`;

// ============================================================================
// VARIABLES
// ============================================================================

let pg: Client;
let profId: string;
let prof: SupabaseClient;
let exo: { id: string; v1: string; v2: string };
/** Un autre exercice du prof, pour le remplacement d'un exercice par un autre */
let autreExo: { id: string; v1: string };

// ============================================================================
// FONCTIONS
// ============================================================================

async function sql<T = Record<string, unknown>>(
	query: string,
	params: unknown[] = []
): Promise<T[]> {
	return (await pg.query(query, params)).rows as T[];
}

async function un<T = Record<string, unknown>>(query: string, params: unknown[] = []): Promise<T> {
	const rows = await sql<T>(query, params);
	expect(rows).toHaveLength(1);
	return rows[0];
}

async function connecte(email: string): Promise<SupabaseClient> {
	const client = createClient(SUPABASE_URL, ANON_KEY, CLIENT_OPTIONS);
	const { error } = await client.auth.signInWithPassword({
		email,
		password: DEFAULT_TEST_PASSWORD
	});
	if (error) throw new Error(`connexion impossible pour ${email} : ${error.message}`);
	return client;
}

async function nouvelleFiche(): Promise<Fiche> {
	// Contenu écrit au brouillon, puis publication et affectation
	const fiche = await un<{ id: string }>(
		`insert into public.worksheets (title, type, status, created_by)
		 values ($1, 'worksheet', 'draft', $2) returning id`,
		[RUN, profId]
	);
	const v1 = await un<{ id: string }>(
		'select id from public.worksheet_versions where worksheet_id = $1',
		[fiche.id]
	);
	const section = await un<{ id: string }>(
		`insert into public.worksheet_sections (worksheet_id, title, position)
		 values ($1, 'Partie 1', 0) returning id`,
		[fiche.id]
	);
	const ligne = async (position: number, sectionId: string | null): Promise<string> =>
		(
			await un<{ id: string }>(
				`insert into public.worksheet_exercises (worksheet_id, exercise_id, exercise_version_id, position, points, section_id)
				 values ($1, $2, $3, $4, 2, $5) returning id`,
				[fiche.id, exo.id, exo.v1, position, sectionId]
			)
		).id;
	const ligneA = await ligne(0, section.id);
	const ligneB = await ligne(1, null);
	await sql(`update public.worksheets set status = 'published' where id = $1`, [fiche.id]);
	await sql(
		`insert into public.worksheet_assignments (worksheet_id, created_by, status)
		 values ($1, $2, 'active')`,
		[fiche.id, profId]
	);
	return { id: fiche.id, v1: v1.id, section: section.id, ligneA, ligneB };
}

/** Code d'erreur d'une écriture de l'auteur, ou le nombre de lignes rendues */
async function issue(
	ecriture: PromiseLike<{
		data: unknown[] | null;
		error: { code?: string; message: string } | null;
	}>
): Promise<string> {
	const { data, error } = await ecriture;
	return error ? (error.code ?? error.message) : `${(data ?? []).length} ligne(s)`;
}

function ajouter(fiche: Fiche, version: string, position: number) {
	return prof
		.from('worksheet_exercises')
		.insert({
			worksheet_id: fiche.id,
			worksheet_version_id: version,
			exercise_id: exo.id,
			exercise_version_id: exo.v1,
			position,
			points: 1
		})
		.select('id');
}

function retirer(ligne: string) {
	return prof.from('worksheet_exercises').delete().eq('id', ligne).select('id');
}

function modifier(ligne: string, champs: Record<string, unknown>) {
	return prof.from('worksheet_exercises').update(champs).eq('id', ligne).select('id');
}

async function lignesDe(version: string): Promise<string[]> {
	return (
		await sql<{ id: string; position: number; section_id: string | null }>(
			`select id, position, section_id from public.worksheet_exercises
			 where worksheet_version_id = $1 order by position`,
			[version]
		)
	).map((l) => `${l.id}:${l.position}:${l.section_id ?? '-'}`);
}

// ============================================================================
// DÉCOR
// ============================================================================

beforeAll(async () => {
	await cleanupAllTestData();
	pg = await getPostgresClient();

	const p = await TestData.profile().withRole('teacher').create();
	profId = p.id;
	const e = await un<{ id: string }>(
		`insert into public.exercises (title, category, created_by, is_public)
		 values ($1, 'automatisme', $2, false) returning id`,
		[`${RUN}-exo`, profId]
	);
	const versions = await sql<{ id: string }>(
		`insert into public.exercise_versions (exercise_id, number, created_by)
		 values ($1, 1, $2), ($1, 2, $2) returning id`,
		[e.id, profId]
	);
	exo = { id: e.id, v1: versions[0].id, v2: versions[1].id };
	const e2 = await un<{ id: string }>(
		`insert into public.exercises (title, category, created_by, is_public)
		 values ($1, 'automatisme', $2, false) returning id`,
		[`${RUN}-autre-exo`, profId]
	);
	const v2 = await un<{ id: string }>(
		`insert into public.exercise_versions (exercise_id, number, created_by)
		 values ($1, 1, $2) returning id`,
		[e2.id, profId]
	);
	autreExo = { id: e2.id, v1: v2.id };
	prof = await connecte(p.email);
});

afterAll(async () => {
	await sql('delete from public.worksheets where created_by = $1', [profId]);
	await sql('delete from public.exercises where created_by = $1', [profId]);
	await cleanupAllTestData();
});

// ============================================================================
// 1. REPRISE
// ============================================================================

describe('reprise : rollback documenté, puis migration rejouée depuis son fichier', () => {
	it('sans la migration, un exercice d’une version prête se retire ou se remplace ; rejouée, refusé (VF012)', async () => {
		const fiche = await nouvelleFiche();
		const retrait = 'delete from public.worksheet_exercises where id = $1';
		const remplacement = `update public.worksheet_exercises
			set exercise_id = $2, exercise_version_id = $3 where id = $1`;
		const issueSql = (query: string, params: unknown[]): Promise<string> =>
			pg.query(query, params).then(
				(r) => `${r.rowCount} ligne(s)`,
				(e: unknown) => (e as { code?: string }).code ?? 'erreur'
			);
		await pg.query('begin');
		try {
			await pg.query(extractRollback(MIGRATION));
			await pg.query('savepoint avant');
			expect(await issueSql(retrait, [fiche.ligneB])).toBe('1 ligne(s)');
			expect(await issueSql(remplacement, [fiche.ligneA, autreExo.id, autreExo.v1])).toBe(
				'1 ligne(s)'
			);
			await pg.query('rollback to savepoint avant');

			await pg.query(readFileSync(MIGRATION, 'utf-8'));
			// La garde vise un compte connecté : l'auteur, comme par PostgREST (le décor reste en
			// superutilisateur, sans rôle, que la garde laisse passer)
			await pg.query(`select set_config('request.jwt.claims', $1, true)`, [
				JSON.stringify({ sub: profId, role: 'authenticated' })
			]);
			await pg.query('savepoint apres');
			expect(await issueSql(retrait, [fiche.ligneB])).toBe('VF012');
			await pg.query('rollback to savepoint apres');
			expect(await issueSql(remplacement, [fiche.ligneA, autreExo.id, autreExo.v1])).toBe('VF012');
		} finally {
			await pg.query('rollback');
		}
	});
});

// ============================================================================
// 2. L'AUTEUR, PAR POSTGREST, SUR UNE VERSION PRÊTE DISTRIBUÉE
// ============================================================================

describe('l’auteur : composition d’une version prête figée hors brouillon', () => {
	it('ni ajout, ni retrait, ni déplacement (VF012) ; rien ne change', async () => {
		const fiche = await nouvelleFiche();
		const avant = await lignesDe(fiche.v1);
		expect(await issue(ajouter(fiche, fiche.v1, 2))).toBe('VF012');
		expect(await issue(retirer(fiche.ligneA))).toBe('VF012');
		expect(await issue(modifier(fiche.ligneB, { position: 5 }))).toBe('VF012');
		expect(await issue(modifier(fiche.ligneB, { section_id: fiche.section }))).toBe('VF012');
		expect(await issue(modifier(fiche.ligneA, { section_id: null }))).toBe('VF012');
		expect(await lignesDe(fiche.v1)).toEqual(avant);
	});

	it('un exercice ne se remplace pas par un autre (retrait + ajout déguisés, VF012)', async () => {
		const fiche = await nouvelleFiche();
		const avant = await sql(
			'select exercise_id, exercise_version_id from public.worksheet_exercises where id = $1',
			[fiche.ligneA]
		);
		expect(
			await issue(
				modifier(fiche.ligneA, { exercise_id: autreExo.id, exercise_version_id: autreExo.v1 })
			)
		).toBe('VF012');
		expect(
			await sql(
				'select exercise_id, exercise_version_id from public.worksheet_exercises where id = $1',
				[fiche.ligneA]
			)
		).toEqual(avant);
	});

	it('une section qui contient un exercice ne se supprime pas (l’exercice serait déplacé)', async () => {
		const fiche = await nouvelleFiche();
		const { error } = await prof
			.from('worksheet_sections')
			.delete()
			.eq('id', fiche.section)
			.select('id');
		expect(error?.code).toBe('VF012');
	});

	it('coquilles permises : points, consigne ; position réécrite à l’identique', async () => {
		const fiche = await nouvelleFiche();
		expect(
			await issue(modifier(fiche.ligneA, { points: 3, custom_instructions: 'Sans calculatrice.' }))
		).toBe('1 ligne(s)');
		expect(await issue(modifier(fiche.ligneB, { position: 1 }))).toBe('1 ligne(s)');
	});

	it('passage à une autre version de l’exercice permis (ADR 0044)', async () => {
		const fiche = await nouvelleFiche();
		expect(await issue(modifier(fiche.ligneA, { exercise_version_id: exo.v2 }))).toBe('1 ligne(s)');
	});
});

// ============================================================================
// 3. VERSION EN PRÉPARATION, BROUILLON
// ============================================================================

describe('ce qui se modifie toujours', () => {
	it('version en préparation : ajout, déplacement, retrait acceptés ; la v1 ne bouge pas', async () => {
		const fiche = await nouvelleFiche();
		const avant = await lignesDe(fiche.v1);
		const { data, error } = await prof
			.rpc('create_worksheet_version', { p_worksheet_id: fiche.id })
			.single();
		expect(error).toBeNull();
		const v2 = (data as { id: string }).id;
		const [copieA, copieB] = (
			await sql<{ id: string }>(
				'select id from public.worksheet_exercises where worksheet_version_id = $1 order by position',
				[v2]
			)
		).map((l) => l.id);

		const fiche2 = { ...fiche, v1: v2 };
		expect(await issue(ajouter(fiche2, v2, 2))).toBe('1 ligne(s)');
		expect(await issue(modifier(copieB, { position: 7 }))).toBe('1 ligne(s)');
		expect(await issue(retirer(copieA))).toBe('1 ligne(s)');
		expect(await lignesDe(fiche.v1)).toEqual(avant);
	});

	it('fiche repassée au brouillon (Q28) : la version prête se modifie', async () => {
		const fiche = await nouvelleFiche();
		await sql(`update public.worksheets set status = 'draft' where id = $1`, [fiche.id]);
		expect(await issue(modifier(fiche.ligneB, { position: 4 }))).toBe('1 ligne(s)');
		expect(await issue(retirer(fiche.ligneA))).toBe('1 ligne(s)');
		expect(await issue(ajouter(fiche, fiche.v1, 0))).toBe('1 ligne(s)');
	});
});

// ============================================================================
// 4. CASCADES
// ============================================================================

describe('le service et les migrations ne sont pas gardés', () => {
	it('sans rôle connecté (script de contenu, migration), une version prête se modifie', async () => {
		const fiche = await nouvelleFiche();
		await sql(
			`insert into public.worksheet_exercises (worksheet_id, exercise_id, exercise_version_id, position, points)
			 values ($1, $2, $3, 2, 1)`,
			[fiche.id, exo.id, exo.v1]
		);
		await sql('update public.worksheet_exercises set position = 7 where id = $1', [fiche.ligneB]);
		await sql('delete from public.worksheet_exercises where id = $1', [fiche.ligneA]);
		expect(await lignesDe(fiche.v1)).toHaveLength(2);
	});
});

describe('cascades : elles passent sur une version prête', () => {
	it('une fiche publiée se supprime avec ses exercices', async () => {
		const fiche = await nouvelleFiche();
		// La RLS ne laisse pas l'auteur supprimer une fiche publiée : la cascade est jouée en base
		await sql('delete from public.worksheet_assignments where worksheet_id = $1', [fiche.id]);
		await sql('delete from public.worksheets where id = $1', [fiche.id]);
		expect(await lignesDe(fiche.v1)).toEqual([]);
	});

	it('un exercice cité par la version prête ne se supprime plus (L144, VF014)', async () => {
		const fiche = await nouvelleFiche();
		const autre = await un<{ id: string }>(
			`insert into public.exercises (title, category, created_by, is_public)
			 values ($1, 'automatisme', $2, false) returning id`,
			[`${RUN}-exo-supprime`, profId]
		);
		const autreVersion = await un<{ id: string }>(
			`insert into public.exercise_versions (exercise_id, number, created_by)
			 values ($1, 1, $2) returning id`,
			[autre.id, profId]
		);
		await sql(`update public.worksheets set status = 'draft' where id = $1`, [fiche.id]);
		await sql(
			`insert into public.worksheet_exercises (worksheet_id, exercise_id, exercise_version_id, position, points)
			 values ($1, $2, $3, 2, 1)`,
			[fiche.id, autre.id, autreVersion.id]
		);
		await sql(`update public.worksheets set status = 'published' where id = $1`, [fiche.id]);
		expect(await lignesDe(fiche.v1)).toHaveLength(3);

		// Par l'auteur CONNECTÉ : la suppression est refusée avant la cascade
		const { error } = await prof.from('exercises').delete().eq('id', autre.id).select('id');
		expect(error?.code).toBe('VF014');
		expect(await lignesDe(fiche.v1)).toHaveLength(3);
	});

	it('une version prête qu’aucune affectation n’utilise se supprime avec sections et exercices', async () => {
		const fiche = await nouvelleFiche();
		const { data } = await prof
			.rpc('create_worksheet_version', { p_worksheet_id: fiche.id })
			.single();
		const v2 = (data as { id: string }).id;
		await sql(`update public.worksheet_versions set status = 'ready' where id = $1`, [v2]);
		expect(await lignesDe(v2)).toHaveLength(2);

		const { data: supprimee, error } = await prof
			.from('worksheet_versions')
			.delete()
			.eq('id', v2)
			.select('id');
		expect(error).toBeNull();
		expect(supprimee).toHaveLength(1);
		expect(await lignesDe(v2)).toEqual([]);
	});
});
