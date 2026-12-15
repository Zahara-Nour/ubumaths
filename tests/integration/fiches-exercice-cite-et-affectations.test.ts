/**
 * Fiches : exercice cité par une version prête, réglages de l'ancien membre, affectation d'une
 * fiche d'autrui — (Supabase local requis)
 * ===========================================================================================
 *
 * Lot d'écarts `fiches-2`, PR 2 (L144, L145, L146). Migration `20261205104313_fiches_ecarts_l144_l145_l146`.
 * Phase 0 tranchée par David le 2026-12-05 (« je te suis ») :
 *
 * - L144 : un exercice cité par une version prête d'une fiche publiée ne se supprime pas (VF014) ;
 *   la route nomme la fiche. Fiche au brouillon, version en préparation, service (suppression de
 *   compte) : la suppression passe, comme avant.
 * - L145 : l'ancien membre lit les réglages « correction visible » des affectations qu'il relit
 *   (même prédicat que sa lecture de l'affectation), rien d'autre.
 * - L146 : seuls l'auteur de la fiche et l'admin créent une affectation sur une fiche. Mono-
 *   professeur (un seul compte prof, imposé par la base) : le cas réel est le prof qui affecte une
 *   fiche de l'admin.
 *
 * Ce que le test prouve :
 * 1. Reprise : le rollback écrit en commentaire rend les trois comportements d'avant ; la
 *    migration rejouée depuis son fichier les ferme.
 * 2. L144 par PostgREST et par `deleteExercise` ; détail réduit aux fiches de l'auteur ; une
 *    publication en cours fait attendre la suppression (verrou) ; service non gardé.
 * 3. L145 : Léa (partie) lit le réglage ; un inconnu non ; une affectation d'après son départ non.
 * 4. L146 : le prof ne crée pas d'affectation sur une fiche de l'admin ; l'auteur et l'admin oui.
 *
 * Décor par `pg` (superutilisateur) ; écritures et lectures par des clients CONNECTÉS.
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
import { deleteExercise, ExerciseInWorksheetError } from '../../src/lib/server/exercises';
import type { Database } from '../../src/lib/types/database';

// ============================================================================
// TYPES
// ============================================================================

interface Compte {
	id: string;
	email: string;
}

/** Une fiche publiée de l'auteur, v1 prête, une ligne, affectée à la classe */
interface Fiche {
	id: string;
	v1: string;
	ligne: string;
	affectation: string;
}

// ============================================================================
// CONSTANTES
// ============================================================================

const MIGRATION = 'supabase/migrations/20261205104313_fiches_ecarts_l144_l145_l146.sql';

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';
const CLIENT_OPTIONS = { auth: { persistSession: false, autoRefreshToken: false } };

const RUN = `itest-fiches-ecarts-${Date.now().toString(36)}`;

// ============================================================================
// VARIABLES
// ============================================================================

let pg: Client;
let comptes: { auteur: Compte; admin: Compte; lea: Compte; inconnu: Compte };
let auteur: SupabaseClient;
let admin: SupabaseClient;
let lea: SupabaseClient;
let inconnu: SupabaseClient;
let classeId: string;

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

/** Un exercice de l'auteur et sa version 1 */
async function nouvelExercice(suffixe: string): Promise<{ id: string; version: string }> {
	const e = await un<{ id: string }>(
		`insert into public.exercises (title, category, created_by, is_public)
		 values ($1, 'automatisme', $2, false) returning id`,
		[`${RUN}-${suffixe}`, comptes.auteur.id]
	);
	const v = await un<{ id: string }>(
		`insert into public.exercise_versions (exercise_id, number, created_by)
		 values ($1, 1, $2) returning id`,
		[e.id, comptes.auteur.id]
	);
	return { id: e.id, version: v.id };
}

/** Fiche publiée de l'auteur citant `exo`, affectée à la classe il y a deux jours */
async function nouvelleFiche(
	titre: string,
	exo: { id: string; version: string },
	distribuee = "now() - interval '2 days'"
): Promise<Fiche> {
	const fiche = await un<{ id: string }>(
		`insert into public.worksheets (title, type, status, created_by)
		 values ($1, 'worksheet', 'draft', $2) returning id`,
		[titre, comptes.auteur.id]
	);
	const v1 = await un<{ id: string }>(
		'select id from public.worksheet_versions where worksheet_id = $1',
		[fiche.id]
	);
	const ligne = await un<{ id: string }>(
		`insert into public.worksheet_exercises (worksheet_id, exercise_id, exercise_version_id, position, points)
		 values ($1, $2, $3, 0, 2) returning id`,
		[fiche.id, exo.id, exo.version]
	);
	await sql(`update public.worksheets set status = 'published' where id = $1`, [fiche.id]);
	const affectation = await un<{ id: string }>(
		`insert into public.worksheet_assignments (worksheet_id, created_by, status, available_from)
		 values ($1, $2, 'active', ${distribuee}) returning id`,
		[fiche.id, comptes.auteur.id]
	);
	await sql(
		'insert into public.worksheet_assignment_classes (assignment_id, class_id) values ($1, $2)',
		[affectation.id, classeId]
	);
	return { id: fiche.id, v1: v1.id, ligne: ligne.id, affectation: affectation.id };
}

/** Une fiche publiée de l'admin (v1 prête), citant `exo` s'il est donné */
async function ficheDeLAdmin(
	titre: string,
	exo?: { id: string; version: string }
): Promise<string> {
	const fiche = await un<{ id: string }>(
		`insert into public.worksheets (title, type, status, created_by)
		 values ($1, 'worksheet', 'draft', $2) returning id`,
		[titre, comptes.admin.id]
	);
	if (exo) {
		await sql(
			`insert into public.worksheet_exercises (worksheet_id, exercise_id, exercise_version_id, position, points)
			 values ($1, $2, $3, 0, 1)`,
			[fiche.id, exo.id, exo.version]
		);
	}
	await sql(`update public.worksheets set status = 'published' where id = $1`, [fiche.id]);
	return fiche.id;
}

/** Le prof masque la correction de la ligne pour cette affectation */
async function masquerCorrection(fiche: Fiche): Promise<void> {
	await sql(
		`insert into public.worksheet_assignment_exercise_settings (assignment_id, worksheet_exercise_id, show_correction)
		 values ($1, $2, false)`,
		[fiche.affectation, fiche.ligne]
	);
}

async function reglagesLus(client: SupabaseClient, affectation: string): Promise<boolean[]> {
	const { data, error } = await client
		.from('worksheet_assignment_exercise_settings')
		.select('show_correction')
		.eq('assignment_id', affectation);
	expect(error).toBeNull();
	return (data ?? []).map((r) => r.show_correction as boolean);
}

function affecter(client: SupabaseClient, ficheId: string, createur: string) {
	return client
		.from('worksheet_assignments')
		.insert({ worksheet_id: ficheId, created_by: createur, status: 'draft' })
		.select('id');
}

async function exerciceExiste(id: string): Promise<boolean> {
	return (await sql('select 1 from public.exercises where id = $1', [id])).length === 1;
}

// ============================================================================
// DÉCOR
// ============================================================================

beforeAll(async () => {
	await cleanupAllTestData();
	pg = await getPostgresClient();

	const [pAuteur, pAdmin, sLea, sInconnu] = await Promise.all([
		TestData.profile().withRole('teacher').create(),
		TestData.profile().withRole('admin').create(),
		TestData.profile().withRole('student').create(),
		TestData.profile().withRole('student').create()
	]);
	comptes = { auteur: pAuteur, admin: pAdmin, lea: sLea, inconnu: sInconnu };

	classeId = ((await TestData.class().create()) as { id: string }).id;
	// L'ancien membre relit dans l'année de la classe : une année en cours
	const ecole = await un<{ id: string }>(
		`insert into public.schools (name, city, country) values ($1, 'Ville ZZ', 'France') returning id`,
		[`École ${RUN}`]
	);
	const annee = await un<{ id: string }>(
		`insert into public.school_years (school_id, name, start_date, end_date, is_active)
		 values ($1, $2, current_date - 30, current_date + 300, true) returning id`,
		[ecole.id, `Année ${RUN}`]
	);
	await sql('update public.classes set school_year_id = $1 where id = $2', [annee.id, classeId]);
	// Léa est entrée il y a dix jours et partie hier
	await sql(
		`insert into public.class_members (class_id, student_id, status, joined_at)
		 values ($1, $2, 'active', now() - interval '10 days')`,
		[classeId, sLea.id]
	);
	await sql(
		`update public.class_members set status = 'archived' where class_id = $1 and student_id = $2`,
		[classeId, sLea.id]
	);
	await sql(
		`update public.class_members set left_at = now() - interval '1 day' where class_id = $1 and student_id = $2`,
		[classeId, sLea.id]
	);

	[auteur, admin, lea, inconnu] = await Promise.all([
		connecte(pAuteur.email),
		connecte(pAdmin.email),
		connecte(sLea.email),
		connecte(sInconnu.email)
	]);
});

afterAll(async () => {
	const ids = [comptes.auteur.id, comptes.admin.id];
	await sql('delete from public.worksheet_assignments where created_by = any($1)', [ids]);
	await sql('delete from public.worksheets where created_by = any($1)', [ids]);
	await sql('delete from public.exercises where created_by = any($1)', [ids]);
	await sql('update public.classes set school_year_id = null where id = $1', [classeId]);
	await sql('delete from public.school_years where name = $1', [`Année ${RUN}`]);
	await sql('delete from public.schools where name = $1', [`École ${RUN}`]);
	await cleanupAllTestData();
});

// ============================================================================
// 1. REPRISE
// ============================================================================

describe('reprise : rollback documenté, puis migration rejouée depuis son fichier', () => {
	it('sans la migration, les trois écarts ; rejouée, fermés', async () => {
		const exo = await nouvelExercice('reprise');
		const fiche = await nouvelleFiche(`${RUN} reprise`, exo);
		await masquerCorrection(fiche);
		const ficheAdmin = await ficheDeLAdmin(`${RUN} reprise admin`);

		/** Joue `query` sous le compte `sub` (comme PostgREST), rend le nombre de lignes ou le code */
		const sous = async (sub: string, query: string, params: unknown[]): Promise<string> => {
			await pg.query('savepoint essai');
			try {
				await pg.query(`select set_config('request.jwt.claims', $1, true)`, [
					JSON.stringify({ sub, role: 'authenticated' })
				]);
				await pg.query('set local role authenticated');
				const r = await pg.query(query, params);
				return `${r.rowCount}`;
			} catch (e: unknown) {
				return (e as { code?: string }).code ?? 'erreur';
			} finally {
				await pg.query('rollback to savepoint essai');
			}
		};
		const reglages =
			'select 1 from public.worksheet_assignment_exercise_settings where assignment_id = $1';
		// Version et déclinaison données, garde de version (VF006) coupée le temps de la transaction : la garde
		// refuse déjà, par accident (le prof ne lit pas la version de la fiche de l'admin) et passe
		// avant la policy ; on éprouve la policy seule
		const versionAdmin = (
			await un<{ id: string }>('select id from public.worksheet_versions where worksheet_id = $1', [
				ficheAdmin
			])
		).id;
		const principaleAdmin = (
			await un<{ id: string }>(
				'select id from public.worksheet_tracks where worksheet_id = $1 and is_main',
				[ficheAdmin]
			)
		).id;
		const affectation = `insert into public.worksheet_assignments (worksheet_id, worksheet_version_id, worksheet_track_id, created_by, status)
			values ($1, $2, $3, $4, 'draft')`;
		const suppression = 'delete from public.exercises where id = $1';

		await pg.query('begin');
		try {
			await pg.query(
				'alter table public.worksheet_assignments disable trigger worksheet_assignments_guard_version'
			);
			await pg.query(extractRollback(MIGRATION));
			expect(await sous(comptes.lea.id, reglages, [fiche.affectation])).toBe('0');
			expect(
				await sous(comptes.auteur.id, affectation, [
					ficheAdmin,
					versionAdmin,
					principaleAdmin,
					comptes.auteur.id
				])
			).toBe('1');
			expect(await sous(comptes.auteur.id, suppression, [exo.id])).toBe('1');

			await pg.query(readFileSync(MIGRATION, 'utf-8'));
			expect(await sous(comptes.lea.id, reglages, [fiche.affectation])).toBe('1');
			expect(
				await sous(comptes.auteur.id, affectation, [
					ficheAdmin,
					versionAdmin,
					principaleAdmin,
					comptes.auteur.id
				])
			).toBe('42501');
			expect(await sous(comptes.auteur.id, suppression, [exo.id])).toBe('VF014');
		} finally {
			await pg.query('rollback');
		}
	});
});

// ============================================================================
// 2. L144 : EXERCICE CITÉ PAR UNE VERSION PRÊTE
// ============================================================================

describe('L144 : un exercice cité par une version prête ne se supprime pas', () => {
	it('par PostgREST : refus VF014, l’exercice et la ligne de la fiche restent', async () => {
		const exo = await nouvelExercice('cite');
		const fiche = await nouvelleFiche(`${RUN} cite`, exo);
		const { error } = await auteur.from('exercises').delete().eq('id', exo.id).select('id');
		expect(error?.code).toBe('VF014');
		expect(await exerciceExiste(exo.id)).toBe(true);
		expect(
			await sql('select 1 from public.worksheet_exercises where id = $1', [fiche.ligne])
		).toHaveLength(1);
	});

	it('par deleteExercise : le refus nomme la fiche', async () => {
		const exo = await nouvelExercice('nomme');
		await nouvelleFiche(`${RUN} Fiche « équations »`, exo);
		const result = await deleteExercise(
			auteur as unknown as SupabaseClient<Database>,
			exo.id,
			comptes.auteur.id
		);
		expect(result.error).toBeInstanceOf(ExerciseInWorksheetError);
		expect((result.error as ExerciseInWorksheetError).worksheetTitles).toEqual([
			`${RUN} Fiche « équations »`
		]);
		expect(await exerciceExiste(exo.id)).toBe(true);
	});

	it('fiche repassée au brouillon : l’exercice se supprime, sa ligne avec', async () => {
		const exo = await nouvelExercice('brouillon');
		const fiche = await nouvelleFiche(`${RUN} brouillon`, exo);
		await sql(`update public.worksheets set status = 'draft' where id = $1`, [fiche.id]);
		const { data, error } = await auteur.from('exercises').delete().eq('id', exo.id).select('id');
		expect(error).toBeNull();
		expect(data).toHaveLength(1);
		expect(
			await sql('select 1 from public.worksheet_exercises where id = $1', [fiche.ligne])
		).toEqual([]);
	});

	it('exercice cité seulement par une version en préparation : il se supprime', async () => {
		const autreExo = await nouvelExercice('fiche-hote');
		const fiche = await nouvelleFiche(`${RUN} preparation`, autreExo);
		const { data, error: versionError } = await auteur
			.rpc('create_worksheet_version', { p_worksheet_id: fiche.id })
			.single();
		expect(versionError).toBeNull();
		const v2 = (data as { id: string }).id;
		const exo = await nouvelExercice('preparation');
		await sql(
			`insert into public.worksheet_exercises (worksheet_id, worksheet_version_id, exercise_id, exercise_version_id, position, points)
			 values ($1, $2, $3, $4, 5, 1)`,
			[fiche.id, v2, exo.id, exo.version]
		);
		const { error } = await auteur.from('exercises').delete().eq('id', exo.id).select('id');
		expect(error).toBeNull();
		expect(await exerciceExiste(exo.id)).toBe(false);
	});

	it('fiche d’un autre compte : refus, le détail ne nomme que les fiches de l’auteur', async () => {
		const exo = await nouvelExercice('autre-compte');
		const ficheAdmin = await ficheDeLAdmin(`${RUN} autre-compte admin`, exo);
		const seule = await auteur.from('exercises').delete().eq('id', exo.id).select('id');
		expect(seule.error?.code).toBe('VF014');
		expect(seule.error?.details).toBe('');
		const result = await deleteExercise(
			auteur as unknown as SupabaseClient<Database>,
			exo.id,
			comptes.auteur.id
		);
		expect((result.error as ExerciseInWorksheetError).worksheetTitles).toEqual([]);

		const fiche = await nouvelleFiche(`${RUN} autre-compte auteur`, exo);
		const deux = await auteur.from('exercises').delete().eq('id', exo.id).select('id');
		expect(deux.error?.code).toBe('VF014');
		expect(deux.error?.details).toBe(fiche.id);
		expect(deux.error?.details).not.toContain(ficheAdmin);
		expect(await exerciceExiste(exo.id)).toBe(true);
	});

	it('publication en cours : la suppression attend, puis voit la fiche publiée', async () => {
		const exo = await nouvelExercice('course');
		const fiche = await nouvelleFiche(`${RUN} course`, exo);
		await sql(`update public.worksheets set status = 'draft' where id = $1`, [fiche.id]);
		const publication = await connectPostgresClient();
		const suppression = await connectPostgresClient();
		try {
			// La publication tient la fiche, pas encore validée
			await publication.query('begin');
			await publication.query(`update public.worksheets set status = 'published' where id = $1`, [
				fiche.id
			]);
			await suppression.query('begin');
			await suppression.query(`select set_config('request.jwt.claims', $1, true)`, [
				JSON.stringify({ sub: comptes.auteur.id, role: 'authenticated' })
			]);
			await suppression.query('set local role authenticated');
			let fini = false;
			const resultat = suppression
				.query('delete from public.exercises where id = $1', [exo.id])
				.then(
					(r) => `${r.rowCount}`,
					(e: unknown) => (e as { code?: string }).code ?? 'erreur'
				)
				.finally(() => {
					fini = true;
				});
			await new Promise((r) => setTimeout(r, 300));
			// Sans le verrou, la suppression lisait la fiche au brouillon et passait
			expect(fini).toBe(false);
			await publication.query('commit');
			expect(await resultat).toBe('VF014');
		} finally {
			await suppression.query('rollback').catch(() => undefined);
			await publication.query('rollback').catch(() => undefined);
			await suppression.end();
			await publication.end();
		}
		expect(await exerciceExiste(exo.id)).toBe(true);
	});

	it('le service (suppression de compte, scripts) n’est pas gardé', async () => {
		const exo = await nouvelExercice('service');
		await nouvelleFiche(`${RUN} service`, exo);
		await sql('delete from public.exercises where id = $1', [exo.id]);
		expect(await exerciceExiste(exo.id)).toBe(false);
	});

	it('le rôle service_role (claims de PostgREST) n’est pas gardé', async () => {
		const exo = await nouvelExercice('service-role');
		await nouvelleFiche(`${RUN} service-role`, exo);
		await pg.query('begin');
		try {
			await pg.query(`select set_config('request.jwt.claims', $1, true)`, [
				JSON.stringify({ role: 'service_role' })
			]);
			await pg.query('set local role service_role');
			const r = await pg.query('delete from public.exercises where id = $1', [exo.id]);
			expect(r.rowCount).toBe(1);
			await pg.query('commit');
		} catch (e) {
			await pg.query('rollback');
			throw e;
		}
		expect(await exerciceExiste(exo.id)).toBe(false);
	});
});

// ============================================================================
// 3. L145 : RÉGLAGES DE L'ANCIEN MEMBRE
// ============================================================================

describe('L145 : l’ancien membre lit les réglages des affectations qu’il relit', () => {
	it('Léa, partie, lit la correction masquée de l’affectation distribuée avant son départ', async () => {
		const exo = await nouvelExercice('reglage');
		const fiche = await nouvelleFiche(`${RUN} reglage`, exo);
		await masquerCorrection(fiche);
		expect(await reglagesLus(lea, fiche.affectation)).toEqual([false]);
		expect(await reglagesLus(auteur, fiche.affectation)).toEqual([false]);
	});

	it('un inconnu ne lit rien ; Léa ne lit pas une affectation distribuée après son départ', async () => {
		const exo = await nouvelExercice('apres-depart');
		const avant = await nouvelleFiche(`${RUN} avant`, exo);
		const apres = await nouvelleFiche(`${RUN} apres`, exo, 'now()');
		await masquerCorrection(avant);
		await masquerCorrection(apres);
		expect(await reglagesLus(inconnu, avant.affectation)).toEqual([]);
		expect(await reglagesLus(lea, apres.affectation)).toEqual([]);
	});
});

// ============================================================================
// 4. L146 : AFFECTATION D'UNE FICHE D'AUTRUI
// ============================================================================

describe('L146 : seuls l’auteur de la fiche et l’admin l’affectent', () => {
	it('le prof ne crée pas d’affectation sur une fiche de l’admin', async () => {
		const ficheAdmin = await ficheDeLAdmin(`${RUN} admin`);
		const { data, error } = await affecter(auteur, ficheAdmin, comptes.auteur.id);
		// La garde de version (VF006) passe avant la policy et refuse la première : la policy seule
		// est éprouvée dans la reprise
		expect(error).not.toBeNull();
		expect(data).toBeNull();
		expect(
			await sql('select 1 from public.worksheet_assignments where worksheet_id = $1', [ficheAdmin])
		).toEqual([]);
	});

	it('l’auteur et l’admin créent une affectation sur la fiche', async () => {
		const exo = await nouvelExercice('auteur-admin');
		const fiche = await nouvelleFiche(`${RUN} auteur-admin`, exo);
		const parAuteur = await affecter(auteur, fiche.id, comptes.auteur.id);
		expect(parAuteur.error).toBeNull();
		expect(parAuteur.data).toHaveLength(1);
		const parAdmin = await affecter(admin, fiche.id, comptes.admin.id);
		expect(parAdmin.error).toBeNull();
		expect(parAdmin.data).toHaveLength(1);
	});
});
