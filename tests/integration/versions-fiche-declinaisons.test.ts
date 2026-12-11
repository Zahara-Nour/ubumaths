/**
 * Déclinaisons d'une fiche : le socle — (Supabase local requis)
 * =============================================================
 *
 * ADR 0050, chantier versions-fiches, PR 2a. Migration `20261204063208_declinaisons_fiche_socle`.
 *
 * Ce que le test prouve :
 * 1. Reprise : le rollback écrit en commentaire retire les déclinaisons ; la migration rejouée donne
 *    à chaque fiche sa principale et à chaque affectation cette principale.
 * 2. Déclinaisons : une principale par fiche, créée seule, ni supprimée ni changée (VF008) ; nom
 *    unique dans la fiche, casse ignorée, jamais vide (B15).
 * 3. Exclusions : une ligne reste dans au moins une déclinaison (B12, VF009, VF010) ; déclinaison
 *    d'une autre fiche refusée (B14) ; déclinaison utilisée par une affectation non supprimable
 *    (B11) ; « Nouvelle version » recopie les exclusions (B7).
 * 4. L'élève ne lit que les lignes de la déclinaison de son affectation (B10), une section
 *    seulement si l'une de ses lignes lui est lisible (Q17), jamais une déclinaison ni une
 *    exclusion (D6) ; même règle pour l'exercice lu par une fiche.
 * 5. Lien de partage : les lignes de la principale.
 *
 * Décor par `pg` (superutilisateur) ; appels du prof, de l'élève et du visiteur par des clients
 * CONNECTÉS (ou anonyme).
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import { readFileSync } from 'node:fs';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import type { Client } from 'pg';
import { cleanupAllTestData } from '../helpers/database/trigger-test-helpers';
import { DEFAULT_TEST_PASSWORD } from '../helpers/database/supabase-client';
import { connectPostgresClient, getPostgresClient } from '../helpers/database/postgres-client';
import { TestData } from '../helpers/database/test-data-factory';
import { extractRollback } from '../helpers/database/migration-rollback';

// ============================================================================
// TYPES
// ============================================================================

/**
 * Une fiche publiée, une affectation à la classe de l'élève (principale) :
 * - section S1 : ligne A (toutes les déclinaisons), ligne C (exclue des « Autonomes ») ;
 * - section S2 : ligne B seule, exercice en plus (exclue de la principale).
 */
interface Fiche {
	id: string;
	v1: string;
	principale: string;
	autonomes: string;
	s1: string;
	s2: string;
	ligneA: string;
	ligneB: string;
	ligneC: string;
	affectation: string;
}

interface Exo {
	id: string;
	version: string;
}

// ============================================================================
// CONSTANTES
// ============================================================================

const MIGRATION = 'supabase/migrations/20261204063208_declinaisons_fiche_socle.sql';
/** Les correctifs d'avant la 2b, après la 2a : leur rollback tout en premier, rejoués en dernier */
const MIGRATION_CORRECTIFS = 'supabase/migrations/20261204101645_versions_fiche_correctifs.sql';
/** La 2b-1 (exclusions figées), après les correctifs : son rollback avant le leur, rejouée en dernier */
const MIGRATION_2B1 = 'supabase/migrations/20261204110232_declinaisons_fiche_2b1.sql';
/** Pas de « + » en tête (VF013), après la 2b-1 : son rollback tout en premier, rejouée en dernier */
const MIGRATION_TETE = 'supabase/migrations/20261204155155_declinaisons_fiche_tete.sql';
/** L'ancien membre garde sa version (Q30), après VF013 : son rollback tout en premier, rejouée en dernier */
const MIGRATION_ANCIEN_MEMBRE =
	'supabase/migrations/20261204230956_versions_fiche_ancien_membre.sql';
/** Groupes d'une distribution (ADR 0054), après Q30 : leurs clés visent `worksheet_tracks` */
const MIGRATION_GROUPES = 'supabase/migrations/20261211125342_groupes_de_la_distribution.sql';

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';
const CLIENT_OPTIONS = { auth: { persistSession: false, autoRefreshToken: false } };

const RUN = `itest-declinaisons-${Date.now().toString(36)}`;
const JOURNAL_TOKEN = `declinaisons${Date.now().toString(36)}abcdefghijklmn`.slice(0, 32);

// ============================================================================
// VARIABLES
// ============================================================================

let pg: Client;
let profId: string;
let prof: SupabaseClient;
let eleve: SupabaseClient;
let visiteur: SupabaseClient;

let classeId: string;
let exoA: Exo;
let exoB: Exo;
let exoC: Exo;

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

/** Joue `query` dans une transaction annulée ; rend le code d'erreur Postgres, ou « accepté » */
async function essayer(query: string, params: unknown[] = []): Promise<string> {
	await pg.query('begin');
	const issue = await pg.query(query, params).then(
		() => 'accepté',
		(e: unknown) => (e as { code?: string }).code ?? String(e)
	);
	await pg.query('rollback');
	return issue;
}

async function nouvelExercice(suffixe: string): Promise<Exo> {
	const e = await un<{ id: string }>(
		`insert into public.exercises (title, category, created_by, is_public)
		 values ($1, 'automatisme', $2, false) returning id`,
		[`${RUN}-${suffixe}`, profId]
	);
	const v = await un<{ id: string }>(
		`insert into public.exercise_versions (exercise_id, number, created_by)
		 values ($1, 1, $2) returning id`,
		[e.id, profId]
	);
	return { id: e.id, version: v.id };
}

async function nouvelleFiche(): Promise<Fiche> {
	const fiche = await un<{ id: string }>(
		`insert into public.worksheets (title, type, status, created_by)
		 values ($1, 'worksheet', 'draft', $2) returning id`,
		[RUN, profId]
	);
	const v1 = await un<{ id: string }>(
		'select id from public.worksheet_versions where worksheet_id = $1',
		[fiche.id]
	);
	const principale = await un<{ id: string }>(
		'select id from public.worksheet_tracks where worksheet_id = $1 and is_main',
		[fiche.id]
	);
	const autonomes = await un<{ id: string }>(
		`insert into public.worksheet_tracks (worksheet_id, name, position)
		 values ($1, 'Autonomes', 1) returning id`,
		[fiche.id]
	);
	const section = async (position: number): Promise<string> =>
		(
			await un<{ id: string }>(
				`insert into public.worksheet_sections (worksheet_id, title, position)
				 values ($1, $2, $3) returning id`,
				[fiche.id, `Partie ${position}`, position]
			)
		).id;
	const s1 = await section(0);
	const s2 = await section(1);
	const ligne = async (sectionId: string, exo: Exo, position: number): Promise<string> =>
		(
			await un<{ id: string }>(
				`insert into public.worksheet_exercises (worksheet_id, section_id, exercise_id, exercise_version_id, position, points)
				 values ($1, $2, $3, $4, $5, 2) returning id`,
				[fiche.id, sectionId, exo.id, exo.version, position]
			)
		).id;
	const ligneA = await ligne(s1, exoA, 0);
	const ligneC = await ligne(s1, exoC, 1);
	const ligneB = await ligne(s2, exoB, 0);
	const exclure = (ligneId: string, trackId: string) =>
		sql(
			`insert into public.worksheet_exercise_track_exclusions (worksheet_exercise_id, track_id)
			 values ($1, $2)`,
			[ligneId, trackId]
		);
	await exclure(ligneB, principale.id);
	await exclure(ligneC, autonomes.id);
	// Exclusions écrites au brouillon, puis la fiche est publiée : une version prête d'une fiche
	// publiée ne change plus de composition (VF011, 2b-1)
	await sql(`update public.worksheets set status = 'published' where id = $1`, [fiche.id]);

	const affectation = await un<{ id: string }>(
		`insert into public.worksheet_assignments (worksheet_id, created_by, status)
		 values ($1, $2, 'active') returning id`,
		[fiche.id, profId]
	);
	await sql(
		'insert into public.worksheet_assignment_classes (assignment_id, class_id) values ($1, $2)',
		[affectation.id, classeId]
	);
	return {
		id: fiche.id,
		v1: v1.id,
		principale: principale.id,
		autonomes: autonomes.id,
		s1,
		s2,
		ligneA,
		ligneB,
		ligneC,
		affectation: affectation.id
	};
}

async function lignesLues(client: SupabaseClient, ficheId: string): Promise<string[]> {
	const { data, error } = await client
		.from('worksheet_exercises')
		.select('id')
		.eq('worksheet_id', ficheId);
	expect(error).toBeNull();
	return (data ?? []).map((l) => l.id as string).sort();
}

async function sectionsLues(client: SupabaseClient, ficheId: string): Promise<string[]> {
	const { data, error } = await client
		.from('worksheet_sections')
		.select('id')
		.eq('worksheet_id', ficheId);
	expect(error).toBeNull();
	return (data ?? []).map((s) => s.id as string).sort();
}

/** La fiche repasse au brouillon : ses exclusions se modifient de nouveau (Q19, VF011) */
async function brouillon(ficheId: string): Promise<void> {
	await sql(`update public.worksheets set status = 'draft' where id = $1`, [ficheId]);
}

async function changerDeclinaison(affectation: string, trackId: string): Promise<void> {
	await sql('update public.worksheet_assignments set worksheet_track_id = $1 where id = $2', [
		trackId,
		affectation
	]);
}

// ============================================================================
// DÉCOR
// ============================================================================

beforeAll(async () => {
	await cleanupAllTestData();
	pg = await getPostgresClient();

	const p = await TestData.profile().withRole('teacher').create();
	const s = await TestData.profile().withRole('student').create();
	profId = p.id;

	classeId = ((await TestData.class().create()) as { id: string }).id;
	await sql('insert into public.class_members (class_id, student_id) values ($1, $2)', [
		classeId,
		s.id
	]);
	exoA = await nouvelExercice('A');
	exoB = await nouvelExercice('B');
	exoC = await nouvelExercice('C');

	prof = await connecte(p.email);
	eleve = await connecte(s.email);
	visiteur = createClient(SUPABASE_URL, ANON_KEY, CLIENT_OPTIONS);
});

afterAll(async () => {
	await sql('delete from public.class_journal_entries where class_id = $1', [classeId]);
	await sql('delete from public.class_journal_share_tokens where class_id = $1', [classeId]);
	await sql('delete from public.worksheets where created_by = $1', [profId]);
	await sql('delete from public.exercises where created_by = $1', [profId]);
	await cleanupAllTestData();
});

// ============================================================================
// 1. REPRISE
// ============================================================================

describe('reprise : rollback documenté, puis migration rejouée depuis son fichier', () => {
	it('sans la migration, pas de déclinaison ; rejouée, chaque fiche a sa principale et chaque affectation la désigne', async () => {
		await pg.query('begin');
		try {
			// La base de TEST garde des affectations orphelines (nettoyages en mode `replica`, sans
			// cascade) : sans fiche, la reprise ne leur trouve pas de principale. Retirées ici, dans la
			// transaction annulée ; la prod n'en a pas (clés étrangères tenues).
			await pg.query(
				`delete from public.worksheet_assignments wa
				  where not exists (select 1 from public.worksheets w where w.id = wa.worksheet_id)`
			);
			// Une fiche et une affectation d'avant les déclinaisons, faites après le rollback
			await pg.query(extractRollback(MIGRATION_GROUPES));
			await pg.query(extractRollback(MIGRATION_ANCIEN_MEMBRE));
			await pg.query(extractRollback(MIGRATION_TETE));
			await pg.query(extractRollback(MIGRATION_2B1));
			await pg.query(extractRollback(MIGRATION_CORRECTIFS));
			await pg.query(extractRollback(MIGRATION));
			const table = await sql<{ t: string | null }>(
				`select to_regclass('public.worksheet_tracks')::text as t`
			);
			expect(table[0].t).toBeNull();
			const fiche = await un<{ id: string }>(
				`insert into public.worksheets (title, type, status, created_by)
				 values ($1, 'worksheet', 'draft', $2) returning id`,
				[`${RUN}-reprise`, profId]
			);
			const affectation = await un<{ id: string }>(
				`insert into public.worksheet_assignments (worksheet_id, created_by, status)
				 values ($1, $2, 'active') returning id`,
				[fiche.id, profId]
			);

			await pg.query(readFileSync(MIGRATION, 'utf-8'));
			await pg.query(readFileSync(MIGRATION_CORRECTIFS, 'utf-8'));
			await pg.query(readFileSync(MIGRATION_2B1, 'utf-8'));
			await pg.query(readFileSync(MIGRATION_TETE, 'utf-8'));
			await pg.query(readFileSync(MIGRATION_ANCIEN_MEMBRE, 'utf-8'));
			await pg.query(readFileSync(MIGRATION_GROUPES, 'utf-8'));
			const principale = await un<{ id: string; name: string | null }>(
				'select id, name from public.worksheet_tracks where worksheet_id = $1 and is_main',
				[fiche.id]
			);
			expect(principale.name).toBeNull();
			const lue = await un<{ worksheet_track_id: string }>(
				'select worksheet_track_id from public.worksheet_assignments where id = $1',
				[affectation.id]
			);
			expect(lue.worksheet_track_id).toBe(principale.id);
			const sansPrincipale = await sql(
				`select 1 from public.worksheets w
				 where not exists (select 1 from public.worksheet_tracks t where t.worksheet_id = w.id and t.is_main)`
			);
			expect(sansPrincipale).toHaveLength(0);
		} finally {
			await pg.query('rollback');
		}
	});
});

// ============================================================================
// 2. LES DÉCLINAISONS D'UNE FICHE
// ============================================================================

describe('déclinaisons : la principale, les noms', () => {
	it('une fiche neuve a sa principale ; une affectation sans déclinaison la désigne', async () => {
		const fiche = await nouvelleFiche();
		const lue = await un<{ worksheet_track_id: string }>(
			'select worksheet_track_id from public.worksheet_assignments where id = $1',
			[fiche.affectation]
		);
		expect(lue.worksheet_track_id).toBe(fiche.principale);
	});

	it('la principale ne se supprime pas, ne perd pas son rôle, ne prend pas de nom (VF008)', async () => {
		const fiche = await nouvelleFiche();
		expect(
			await essayer('delete from public.worksheet_tracks where id = $1', [fiche.principale])
		).toBe('VF008');
		expect(
			await essayer('update public.worksheet_tracks set is_main = false where id = $1', [
				fiche.principale
			])
		).toBe('VF008');
		expect(
			await essayer(`update public.worksheet_tracks set name = 'Standard' where id = $1`, [
				fiche.principale
			])
		).toBe('23514');
		// Une seconde principale : refusée
		expect(
			await essayer(
				'insert into public.worksheet_tracks (worksheet_id, is_main) values ($1, true)',
				[fiche.id]
			)
		).toBe('23505');
	});

	it('nom unique dans la fiche (casse ignorée), jamais vide (B15) ; une autre fiche peut le reprendre', async () => {
		const fiche = await nouvelleFiche();
		const autre = await nouvelleFiche();
		const inserer = 'insert into public.worksheet_tracks (worksheet_id, name) values ($1, $2)';
		expect(await essayer(inserer, [fiche.id, 'autonomes'])).toBe('23505');
		expect(await essayer(inserer, [fiche.id, '  '])).toBe('23514');
		expect(await essayer(inserer, [fiche.id, null])).toBe('23514');
		expect(await essayer(inserer, [autre.id, 'Soutien'])).toBe('accepté');
	});

	it('un autre compte que l’auteur (ici l’élève de la classe, mono-professeur) ne crée, ne supprime, ni n’exclut rien', async () => {
		const fiche = await nouvelleFiche();
		const creation = await eleve
			.from('worksheet_tracks')
			.insert({ worksheet_id: fiche.id, name: 'Intrus' })
			.select('id');
		expect(creation.error?.code).toBe('42501');
		const suppression = await eleve
			.from('worksheet_tracks')
			.delete()
			.eq('id', fiche.autonomes)
			.select('id');
		expect(suppression.data).toEqual([]);
		const exclusion = await eleve
			.from('worksheet_exercise_track_exclusions')
			.insert({
				worksheet_exercise_id: fiche.ligneA,
				track_id: fiche.autonomes,
				worksheet_id: fiche.id
			})
			.select('track_id');
		expect(exclusion.error).not.toBeNull();
		expect(
			await sql('select 1 from public.worksheet_tracks where worksheet_id = $1', [fiche.id])
		).toHaveLength(2);
		expect(
			await sql(
				'select 1 from public.worksheet_exercise_track_exclusions where worksheet_exercise_id = $1',
				[fiche.ligneA]
			)
		).toHaveLength(0);
	});

	it('supprimer la fiche emporte ses déclinaisons, principale comprise', async () => {
		const fiche = await nouvelleFiche();
		await sql('delete from public.worksheets where id = $1', [fiche.id]);
		expect(
			await sql('select 1 from public.worksheet_tracks where worksheet_id = $1', [fiche.id])
		).toHaveLength(0);
	});
});

// ============================================================================
// 3. EXCLUSIONS
// ============================================================================

describe('exclusions : une ligne dans au moins une déclinaison', () => {
	it('exclure une ligne de toutes les déclinaisons est refusé (B12, VF009)', async () => {
		const fiche = await nouvelleFiche();
		await brouillon(fiche.id);
		// B n'est déjà que dans les « Autonomes »
		expect(
			await essayer(
				`insert into public.worksheet_exercise_track_exclusions (worksheet_exercise_id, track_id)
				 values ($1, $2)`,
				[fiche.ligneB, fiche.autonomes]
			)
		).toBe('VF009');
	});

	it('deux écritures en même temps ne laissent pas une ligne sans déclinaison (verrou sur la fiche)', async () => {
		const fiche = await nouvelleFiche();
		await brouillon(fiche.id);
		const t1 = await connectPostgresClient();
		const t2 = await connectPostgresClient();
		const exclure =
			'insert into public.worksheet_exercise_track_exclusions (worksheet_exercise_id, track_id) values ($1, $2)';
		try {
			// Deux onglets : A exclue de la principale et des « Autonomes » à la fois
			await t1.query('begin');
			await t1.query(exclure, [fiche.ligneA, fiche.principale]);
			await t2.query('begin');
			const seconde = t2.query(exclure, [fiche.ligneA, fiche.autonomes]).then(
				() => 'accepté',
				(e: unknown) => (e as { code?: string }).code
			);
			await t1.query('commit');
			expect(await seconde).toBe('VF009');
			await t2.query('rollback');

			// A n'est plus que dans les « Autonomes » ; C exclue des « Autonomes » ramenée : supprimer
			// les « Autonomes » pendant qu'une exclusion de C de la principale s'écrit
			await sql(
				'delete from public.worksheet_exercise_track_exclusions where worksheet_exercise_id = $1',
				[fiche.ligneA]
			);
			await sql(
				'delete from public.worksheet_exercise_track_exclusions where worksheet_exercise_id = $1',
				[fiche.ligneB]
			);
			await sql(
				'delete from public.worksheet_exercise_track_exclusions where worksheet_exercise_id = $1',
				[fiche.ligneC]
			);
			await t1.query('begin');
			await t1.query(exclure, [fiche.ligneC, fiche.principale]);
			await t2.query('begin');
			const suppression = t2
				.query('delete from public.worksheet_tracks where id = $1', [fiche.autonomes])
				.then(
					() => 'accepté',
					(e: unknown) => (e as { code?: string }).code
				);
			await t1.query('commit');
			expect(await suppression).toBe('VF010');
			await t2.query('rollback');
		} finally {
			await t1.end();
			await t2.end();
		}
	});

	it('déclinaison d’une autre fiche refusée (B14)', async () => {
		const fiche = await nouvelleFiche();
		await brouillon(fiche.id);
		const autre = await nouvelleFiche();
		expect(
			await essayer(
				`insert into public.worksheet_exercise_track_exclusions (worksheet_exercise_id, track_id)
				 values ($1, $2)`,
				[fiche.ligneA, autre.autonomes]
			)
		).toBe('23503');
		expect(
			await essayer(
				'update public.worksheet_assignments set worksheet_track_id = $1 where id = $2',
				[autre.autonomes, fiche.affectation]
			)
		).toBe('23503');
	});

	it('supprimer une déclinaison qui laisserait une ligne sans déclinaison est refusé (VF010) ; sinon accepté', async () => {
		const fiche = await nouvelleFiche();
		await brouillon(fiche.id);
		// B n'est que dans les « Autonomes »
		expect(
			await essayer('delete from public.worksheet_tracks where id = $1', [fiche.autonomes])
		).toBe('VF010');
		// B remise dans la principale : la suppression passe, l'exclusion de C part avec
		await sql(
			'delete from public.worksheet_exercise_track_exclusions where worksheet_exercise_id = $1',
			[fiche.ligneB]
		);
		await sql('delete from public.worksheet_tracks where id = $1', [fiche.autonomes]);
		expect(
			await sql(
				'select 1 from public.worksheet_exercise_track_exclusions where worksheet_exercise_id = $1',
				[fiche.ligneC]
			)
		).toHaveLength(0);
	});

	it('une déclinaison utilisée par une affectation ne se supprime pas (B11)', async () => {
		const fiche = await nouvelleFiche();
		await brouillon(fiche.id);
		await sql(
			'delete from public.worksheet_exercise_track_exclusions where worksheet_exercise_id = $1',
			[fiche.ligneB]
		);
		await changerDeclinaison(fiche.affectation, fiche.autonomes);
		expect(
			await essayer('delete from public.worksheet_tracks where id = $1', [fiche.autonomes])
		).toBe('23503');
	});

	it('« Nouvelle version » recopie les exclusions sur les copies des lignes (B7)', async () => {
		const fiche = await nouvelleFiche();
		const { data, error } = await prof
			.rpc('create_worksheet_version', { p_worksheet_id: fiche.id })
			.single();
		expect(error).toBeNull();
		const v2 = (data as { id: string }).id;
		const copiees = await sql<{ line_id: string; track_id: string }>(
			`select we.line_id, x.track_id
			 from public.worksheet_exercise_track_exclusions x
			 join public.worksheet_exercises we on we.id = x.worksheet_exercise_id
			 where we.worksheet_version_id = $1
			 order by we.line_id`,
			[v2]
		);
		expect(copiees).toEqual(
			[
				{ line_id: fiche.ligneB, track_id: fiche.principale },
				{ line_id: fiche.ligneC, track_id: fiche.autonomes }
			].sort((a, b) => (a.line_id < b.line_id ? -1 : 1))
		);
	});
});

// ============================================================================
// 4. L'ÉLÈVE NE LIT QUE SA DÉCLINAISON
// ============================================================================

describe('élève : les lignes de SA déclinaison, rien d’autre', () => {
	it('principale : A et C, pas B ; la section de B seule ne lui est pas rendue (B10, Q17)', async () => {
		const fiche = await nouvelleFiche();
		expect(await lignesLues(eleve, fiche.id)).toEqual([fiche.ligneA, fiche.ligneC].sort());
		expect(await sectionsLues(eleve, fiche.id)).toEqual([fiche.s1]);
	});

	it('« Autonomes » : A et B, pas C ; la section de B lui est rendue', async () => {
		const fiche = await nouvelleFiche();
		await changerDeclinaison(fiche.affectation, fiche.autonomes);
		expect(await lignesLues(eleve, fiche.id)).toEqual([fiche.ligneA, fiche.ligneB].sort());
		expect(await sectionsLues(eleve, fiche.id)).toEqual([fiche.s1, fiche.s2].sort());
	});

	it('une section vide reste lisible, comme avant', async () => {
		const fiche = await nouvelleFiche();
		const vide = await un<{ id: string }>(
			`insert into public.worksheet_sections (worksheet_id, title, position)
			 values ($1, 'Vide', 2) returning id`,
			[fiche.id]
		);
		expect(await sectionsLues(eleve, fiche.id)).toEqual([fiche.s1, vide.id].sort());
	});

	it('l’exercice en plus d’une autre déclinaison n’est pas lisible par l’élève de la principale', async () => {
		// Exercice propre à ce test, en plus (exclu de la principale) dans une fiche affectée sur la
		// principale
		const exoSeul = await nouvelExercice('seul');
		const fiche = await nouvelleFiche();
		await brouillon(fiche.id);
		const ligne = await un<{ id: string }>(
			`insert into public.worksheet_exercises (worksheet_id, section_id, exercise_id, exercise_version_id, position, points)
			 values ($1, $2, $3, $4, 1, 1) returning id`,
			[fiche.id, fiche.s2, exoSeul.id, exoSeul.version]
		);
		await sql(
			`insert into public.worksheet_exercise_track_exclusions (worksheet_exercise_id, track_id)
			 values ($1, $2)`,
			[ligne.id, fiche.principale]
		);
		await sql(`update public.worksheets set status = 'published' where id = $1`, [fiche.id]);
		const lu = async () =>
			(await eleve.rpc('student_has_exercise_access', { p_exercise_id: exoSeul.id })).data;
		expect(await lu()).toBe(false);
		await changerDeclinaison(fiche.affectation, fiche.autonomes);
		expect(await lu()).toBe(true);
	});

	it('l’élève ne lit ni les déclinaisons ni les exclusions (D6) ; le prof les lit', async () => {
		const fiche = await nouvelleFiche();
		const declinaisons = await eleve
			.from('worksheet_tracks')
			.select('id, name')
			.eq('worksheet_id', fiche.id);
		expect(declinaisons.error).toBeNull();
		expect(declinaisons.data).toEqual([]);
		const exclusions = await eleve
			.from('worksheet_exercise_track_exclusions')
			.select('worksheet_exercise_id')
			.eq('worksheet_id', fiche.id);
		expect(exclusions.error).toBeNull();
		expect(exclusions.data).toEqual([]);

		const parLeProf = await prof
			.from('worksheet_tracks')
			.select('name')
			.eq('worksheet_id', fiche.id)
			.order('position');
		expect(parLeProf.data).toEqual([{ name: null }, { name: 'Autonomes' }]);
	});
});

// ============================================================================
// 5. LIEN DE PARTAGE
// ============================================================================

describe('lien de partage : la principale', () => {
	it('le cahier de texte partagé montre A et C, pas B ni sa section', async () => {
		const fiche = await nouvelleFiche();
		await sql(
			`insert into public.class_journal_share_tokens (class_id, token, created_by, is_active)
			 values ($1, $2, $3, true)`,
			[classeId, JOURNAL_TOKEN, profId]
		);
		await sql(
			`insert into public.class_journal_entries (class_id, entry_date, is_published, lesson_content)
			 values ($1, current_date, true, $2)`,
			[classeId, `<p>[[worksheet:${fiche.id}|${RUN}]]</p>`]
		);
		const { data, error } = await visiteur.rpc('get_worksheet_by_share_token', {
			p_token: JOURNAL_TOKEN,
			p_worksheet_id: fiche.id
		});
		expect(error).toBeNull();
		const montre = data as { exercises: { id: string }[]; sections: { id: string }[] };
		expect(montre.exercises.map((e) => e.id).sort()).toEqual([fiche.ligneA, fiche.ligneC].sort());
		expect(montre.sections.map((s) => s.id)).toEqual([fiche.s1]);
	});
});
