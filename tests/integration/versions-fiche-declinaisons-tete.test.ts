/**
 * Déclinaisons d'une fiche : pas de « + » en tête — (Supabase local requis)
 * ==========================================================================
 *
 * ADR 0050, chantier versions-fiches, PR 2b-2. Migration `20261204155155_declinaisons_fiche_tete`.
 *
 * Ce que le test prouve (Q26, Q29, validées par David le 2026-12-04) :
 * 1. Reprise : le rollback écrit en commentaire laisse une fiche commencer par un exercice absent
 *    de la principale ; la migration rejouée depuis son fichier le refuse (VF013).
 * 2. L'auteur, par PostgREST, ne fait pas commencer une fiche par un exercice absent de la
 *    principale, quel que soit le geste : le retirer de la principale, le monter en tête (écriture
 *    directe ou `reorder_worksheet_exercises`), supprimer le premier exercice, monter une section,
 *    supprimer la première section. Rien n'est écrit.
 * 3. Les mêmes gestes passent quand la fiche commence encore par un exercice de la principale ;
 *    retirer le premier exercice d'une AUTRE déclinaison passe.
 * 4. Le service et les migrations (sans rôle connecté) ne sont pas gardés, et ne laissent aucun
 *    événement en attente (une migration modifie la table après y avoir écrit) ; les cascades
 *    (fiche supprimée) passent.
 *
 * Décor par `pg` (superutilisateur), fiches au BROUILLON (VF011 et VF012 n'y jouent pas) ;
 * écritures de l'auteur par un client CONNECTÉ.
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

/**
 * Une fiche au brouillon, sans section : lignes A, B, C (positions 1, 2, 3 : la 0 reste libre) ; une déclinaison
 * « Autonomes » à côté de la principale.
 */
interface Fiche {
	id: string;
	principale: string;
	autonomes: string;
	a: string;
	b: string;
	c: string;
}

/** Une fiche au brouillon à deux sections : S1 (ligne X), puis S2 (ligne Y) */
interface FicheASections extends Fiche {
	s1: string;
	s2: string;
	x: string;
	y: string;
}

// ============================================================================
// CONSTANTES
// ============================================================================

const MIGRATION = 'supabase/migrations/20261204155155_declinaisons_fiche_tete.sql';

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';
const CLIENT_OPTIONS = { auth: { persistSession: false, autoRefreshToken: false } };

const RUN = `itest-tete-${Date.now().toString(36)}`;

// ============================================================================
// VARIABLES
// ============================================================================

let pg: Client;
let profId: string;
let prof: SupabaseClient;
let exo: { id: string; v1: string };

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

async function ligne(fiche: string, position: number, section: string | null): Promise<string> {
	return (
		await un<{ id: string }>(
			`insert into public.worksheet_exercises (worksheet_id, exercise_id, exercise_version_id, position, points, section_id)
			 values ($1, $2, $3, $4, 1, $5) returning id`,
			[fiche, exo.id, exo.v1, position, section]
		)
	).id;
}

async function ficheVide(): Promise<{ id: string; principale: string; autonomes: string }> {
	const fiche = await un<{ id: string }>(
		`insert into public.worksheets (title, type, status, created_by)
		 values ($1, 'worksheet', 'draft', $2) returning id`,
		[RUN, profId]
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
	return { id: fiche.id, principale: principale.id, autonomes: autonomes.id };
}

async function nouvelleFiche(): Promise<Fiche> {
	const base = await ficheVide();
	return {
		...base,
		a: await ligne(base.id, 1, null),
		b: await ligne(base.id, 2, null),
		c: await ligne(base.id, 3, null)
	};
}

async function nouvelleFicheASections(): Promise<FicheASections> {
	const base = await ficheVide();
	const section = async (position: number): Promise<string> =>
		(
			await un<{ id: string }>(
				`insert into public.worksheet_sections (worksheet_id, title, position)
				 values ($1, $2, $3) returning id`,
				[base.id, `Partie ${position + 1}`, position]
			)
		).id;
	const s1 = await section(0);
	const s2 = await section(1);
	const x = await ligne(base.id, 0, s1);
	const y = await ligne(base.id, 1, s2);
	// Y réservée aux Autonomes : la fiche commence par X, de la principale
	await exclureEnDecor(y, base.principale);
	return { ...base, a: x, b: y, c: x, s1, s2, x, y };
}

/** Exclusion posée par le décor (superutilisateur, pas gardé) */
async function exclureEnDecor(ligneId: string, track: string): Promise<void> {
	await sql(
		`insert into public.worksheet_exercise_track_exclusions (worksheet_exercise_id, track_id)
		 values ($1, $2)`,
		[ligneId, track]
	);
}

/** Code d'erreur d'une écriture de l'auteur, ou le nombre de lignes rendues */
async function issue(
	ecriture: PromiseLike<{ data: unknown; error: { code?: string; message: string } | null }>
): Promise<string> {
	const { data, error } = await ecriture;
	if (error) return error.code ?? error.message;
	return Array.isArray(data) ? `${data.length} ligne(s)` : 'ok';
}

function exclure(ligneId: string, track: string) {
	return prof
		.from('worksheet_exercise_track_exclusions')
		.insert({ worksheet_exercise_id: ligneId, track_id: track })
		.select('worksheet_exercise_id');
}

/** Les lignes d'une fiche dans l'ordre de la numérotation, et les déclinaisons dont elles sont exclues */
async function etat(fiche: string): Promise<string[]> {
	return (
		await sql<{ id: string; position: number; exclue: string | null }>(
			`select we.id, we.position,
			        (select string_agg(t.name, ',' order by t.name)
			           from public.worksheet_exercise_track_exclusions x
			           join public.worksheet_tracks t on t.id = x.track_id
			          where x.worksheet_exercise_id = we.id) as exclue
			   from public.worksheet_exercises we
			   left join public.worksheet_sections s on s.id = we.section_id
			  where we.worksheet_id = $1
			  order by s.position nulls last, we.position`,
			[fiche]
		)
	).map((l) => `${l.id}:${l.position}:${l.exclue ?? '-'}`);
}

/** Exclue de la principale : le nom d'une principale est nul, `string_agg` l'ignore → compter */
async function estHorsPrincipale(ligneId: string, principale: string): Promise<boolean> {
	const rows = await sql(
		`select 1 from public.worksheet_exercise_track_exclusions
		 where worksheet_exercise_id = $1 and track_id = $2`,
		[ligneId, principale]
	);
	return rows.length === 1;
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
	const v = await un<{ id: string }>(
		`insert into public.exercise_versions (exercise_id, number, created_by)
		 values ($1, 1, $2) returning id`,
		[e.id, profId]
	);
	exo = { id: e.id, v1: v.id };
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
	it('sans la migration, une fiche commence par un exercice hors principale ; rejouée, refusé (VF013)', async () => {
		const fiche = await nouvelleFiche();
		const exclusion = `insert into public.worksheet_exercise_track_exclusions (worksheet_exercise_id, track_id)
			values ($1, $2)`;
		// Les déclencheurs sont différés : `set constraints all immediate` les joue sans commit
		const issueSql = async (): Promise<string> => {
			try {
				await pg.query(exclusion, [fiche.a, fiche.principale]);
				await pg.query('set constraints all immediate');
				return 'ok';
			} catch (e) {
				return (e as { code?: string }).code ?? 'erreur';
			}
		};
		await pg.query('begin');
		try {
			await pg.query(extractRollback(MIGRATION));
			// La garde vise un compte connecté : l'auteur, comme par PostgREST
			await pg.query(`select set_config('request.jwt.claims', $1, true)`, [
				JSON.stringify({ sub: profId, role: 'authenticated' })
			]);
			await pg.query('savepoint avant');
			expect(await issueSql()).toBe('ok');
			await pg.query('rollback to savepoint avant');
			await pg.query('set constraints all deferred');

			await pg.query(readFileSync(MIGRATION, 'utf-8'));
			expect(await issueSql()).toBe('VF013');
		} finally {
			await pg.query('rollback');
		}
	});
});

// ============================================================================
// 2. L'AUTEUR, PAR POSTGREST : CHAQUE GESTE QUI METTRAIT UN « + » EN TÊTE
// ============================================================================

describe('l’auteur ne fait pas commencer une fiche par un exercice hors principale', () => {
	it('retirer le premier exercice de la principale : refusé, rien n’est écrit', async () => {
		const fiche = await nouvelleFiche();
		const avant = await etat(fiche.id);
		expect(await issue(exclure(fiche.a, fiche.principale))).toBe('VF013');
		expect(await etat(fiche.id)).toEqual(avant);
	});

	it('monter en tête un exercice hors principale, par écriture directe : refusé', async () => {
		const fiche = await nouvelleFiche();
		await exclureEnDecor(fiche.b, fiche.principale);
		const avant = await etat(fiche.id);
		expect(
			await issue(
				prof.from('worksheet_exercises').update({ position: 0 }).eq('id', fiche.b).select('id')
			)
		).toBe('VF013');
		expect(await etat(fiche.id)).toEqual(avant);
	});

	it('monter en tête un exercice hors principale, par `reorder_worksheet_exercises` : refusé', async () => {
		const fiche = await nouvelleFiche();
		await exclureEnDecor(fiche.b, fiche.principale);
		const avant = await etat(fiche.id);
		const ordre = (ids: string[]) =>
			prof.rpc('reorder_worksheet_exercises', {
				p_worksheet_id: fiche.id,
				p_exercises: ids.map((id, i) => ({ id, new_position: i, new_section_id: null }))
			});
		expect(await issue(ordre([fiche.b, fiche.a, fiche.c]))).toBe('VF013');
		expect(await etat(fiche.id)).toEqual(avant);
		// Le même geste qui garde un exercice de la principale en tête passe
		expect(await issue(ordre([fiche.a, fiche.c, fiche.b]))).toBe('ok');
	});

	it('supprimer le premier exercice quand le suivant est hors principale : refusé', async () => {
		const fiche = await nouvelleFiche();
		await exclureEnDecor(fiche.b, fiche.principale);
		expect(
			await issue(prof.from('worksheet_exercises').delete().eq('id', fiche.a).select('id'))
		).toBe('VF013');
		expect(await etat(fiche.id)).toHaveLength(3);
		// Le dernier se supprime
		expect(
			await issue(prof.from('worksheet_exercises').delete().eq('id', fiche.c).select('id'))
		).toBe('1 ligne(s)');
	});

	it('monter en tête une section qui commence hors principale : refusé', async () => {
		const fiche = await nouvelleFicheASections();
		const avant = await etat(fiche.id);
		expect(
			await issue(
				prof.rpc('reorder_worksheet_sections', {
					p_worksheet_id: fiche.id,
					p_sections: [
						{ id: fiche.s2, new_position: 0 },
						{ id: fiche.s1, new_position: 1 }
					]
				})
			)
		).toBe('VF013');
		expect(await etat(fiche.id)).toEqual(avant);
	});

	it('supprimer la première section (son exercice passe en fin de fiche) : refusé', async () => {
		const fiche = await nouvelleFicheASections();
		expect(
			await issue(prof.from('worksheet_sections').delete().eq('id', fiche.s1).select('id'))
		).toBe('VF013');
		expect(
			await sql('select 1 from public.worksheet_sections where id = $1', [fiche.s1])
		).toHaveLength(1);
	});
});

// ============================================================================
// 3. CE QUI RESTE PERMIS
// ============================================================================

describe('ce qui garde un exercice de la principale en tête passe', () => {
	it('retirer de la principale un exercice qui n’est pas le premier', async () => {
		const fiche = await nouvelleFiche();
		expect(await issue(exclure(fiche.b, fiche.principale))).toBe('1 ligne(s)');
		expect(await estHorsPrincipale(fiche.b, fiche.principale)).toBe(true);
	});

	it('retirer le premier exercice d’une autre déclinaison', async () => {
		const fiche = await nouvelleFiche();
		expect(await issue(exclure(fiche.a, fiche.autonomes))).toBe('1 ligne(s)');
	});

	it('ajouter un exercice en tête (il est dans toutes les déclinaisons)', async () => {
		const fiche = await nouvelleFiche();
		await exclureEnDecor(fiche.b, fiche.principale);
		expect(
			await issue(
				prof
					.from('worksheet_exercises')
					.insert({
						worksheet_id: fiche.id,
						exercise_id: exo.id,
						exercise_version_id: exo.v1,
						position: 0,
						points: 1
					})
					.select('id')
			)
		).toBe('1 ligne(s)');
	});
});

// ============================================================================
// 4. SERVICE, MIGRATIONS, CASCADES
// ============================================================================

describe('le service, les migrations et les cascades ne sont pas gardés', () => {
	it('sans rôle connecté, une fiche peut commencer par un exercice hors principale', async () => {
		const fiche = await nouvelleFiche();
		await exclureEnDecor(fiche.a, fiche.principale);
		expect(await estHorsPrincipale(fiche.a, fiche.principale)).toBe(true);
	});

	it('une migration écrit une ligne puis modifie la table dans la même transaction', async () => {
		// Un déclencheur différé en attente bloquerait `alter table` (« pending trigger events ») :
		// sans rôle connecté, aucun événement n'est mis en attente
		const fiche = await nouvelleFiche();
		await pg.query('begin');
		try {
			await pg.query('update public.worksheet_exercises set position = 9 where id = $1', [fiche.c]);
			await pg.query('delete from public.worksheet_sections where worksheet_id = $1', [fiche.id]);
			await pg.query(
				'alter table public.worksheet_exercises add column itest_tete_colonne integer'
			);
			await pg.query('alter table public.worksheet_sections add column itest_tete_colonne integer');
		} finally {
			await pg.query('rollback');
		}
	});

	it('l’auteur supprime un exercice cité en tête d’une fiche dont la 2e ligne est hors principale', async () => {
		// Cascade : la ligne part de toutes les fiches qui citent l'exercice, sans refus (audit)
		const fiche = await nouvelleFiche();
		const autre = await un<{ id: string }>(
			`insert into public.exercises (title, category, created_by, is_public)
			 values ($1, 'automatisme', $2, false) returning id`,
			[`${RUN}-tete`, profId]
		);
		const version = await un<{ id: string }>(
			`insert into public.exercise_versions (exercise_id, number, created_by)
			 values ($1, 1, $2) returning id`,
			[autre.id, profId]
		);
		await sql(
			'update public.worksheet_exercises set exercise_id = $2, exercise_version_id = $3 where id = $1',
			[fiche.a, autre.id, version.id]
		);
		await exclureEnDecor(fiche.b, fiche.principale);
		expect(await issue(prof.from('exercises').delete().eq('id', autre.id).select('id'))).toBe(
			'1 ligne(s)'
		);
		expect(await etat(fiche.id)).toHaveLength(2);
	});

	it('l’auteur supprime une fiche dont une ligne est hors principale', async () => {
		const fiche = await nouvelleFiche();
		await exclureEnDecor(fiche.b, fiche.principale);
		expect(await issue(prof.from('worksheets').delete().eq('id', fiche.id).select('id'))).toBe(
			'1 ligne(s)'
		);
	});

	it('l’auteur supprime une déclinaison inutilisée (ses exclusions partent avec elle)', async () => {
		const fiche = await nouvelleFiche();
		await exclureEnDecor(fiche.b, fiche.principale);
		await exclureEnDecor(fiche.a, fiche.autonomes);
		expect(
			await issue(prof.from('worksheet_tracks').delete().eq('id', fiche.autonomes).select('id'))
		).toBe('VF010');
		// B n'est que chez les Autonomes : la supprimer laisserait B sans déclinaison (VF010) ;
		// une fiche où chaque ligne garde une déclinaison se vide de sa déclinaison
		const autre = await nouvelleFiche();
		await exclureEnDecor(autre.a, autre.autonomes);
		expect(
			await issue(prof.from('worksheet_tracks').delete().eq('id', autre.autonomes).select('id'))
		).toBe('1 ligne(s)');
	});
});
