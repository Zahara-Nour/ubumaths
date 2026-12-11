/**
 * Déclinaisons d'une fiche : les gestes de l'éditeur — (Supabase local requis)
 * ============================================================================
 *
 * ADR 0050, chantier versions-fiches, PR 2b-2. Module `#lib/server/worksheets/worksheet-tracks.ts`
 * joué par l'auteur CONNECTÉ : les refus de la base (VF008 à VF013, clé étrangère, nom unique)
 * deviennent des refus lisibles.
 *
 * Ce que le test prouve (B2, B3, B11, B12, B15, Q19, Q25, Q26) :
 * 1. Ajouter une déclinaison : elle contient tout ; un nom déjà pris (casse ignorée) est refusé.
 * 2. Renommer : une déclinaison nommée, oui ; la principale, non (introuvable).
 * 3. Supprimer : refusé si une affectation la désigne (le refus la nomme) ou si un exercice n'est
 *    que dans elle ; sinon ses exercices réservés partent avec elle.
 * 4. Réserver un exercice : les cases cochées sont les déclinaisons qui le contiennent ; « + » en
 *    tête refusé ; version prête d'une fiche publiée refusée ; déclinaison d'une autre fiche
 *    refusée, sans rien écrire.
 * 6. La route qui supprime une section dont le 2e exercice est hors de la principale : acceptée
 *    (les exercices sortent du dernier au premier, aucun état intermédiaire n'a de « + » en tête).
 * 5. La vue de l'éditeur : principale d'abord, affectations nommées, exclusions et numéros de la
 *    version.
 *
 * Décor par `pg` (superutilisateur) ; gestes de l'auteur par un client CONNECTÉ.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll, vi } from 'vitest';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import type { Client } from 'pg';
import { cleanupAllTestData } from '../helpers/database/trigger-test-helpers';
import { DEFAULT_TEST_PASSWORD } from '../helpers/database/supabase-client';
import { getPostgresClient } from '../helpers/database/postgres-client';
import { TestData } from '../helpers/database/test-data-factory';
import {
	createWorksheetTrack,
	deleteWorksheetTrack,
	listWorksheetTracks,
	renameWorksheetTrack,
	setLineTracks
} from '#lib/server/worksheets/worksheet-tracks.ts';

// La route lit l'appelant par `requireRoles` : l'auteur du décor, connecté par son vrai client
const auteur = vi.hoisted(() => ({ id: '' }));
vi.mock('#lib/server/middleware/auth.ts', () => ({
	requireRoles: async () => ({
		user: { id: auteur.id },
		profile: { id: auteur.id, role: 'teacher', school_id: null }
	})
}));

// ============================================================================
// TYPES
// ============================================================================

type Sb = App.Locals['supabase'];

/** Une fiche au brouillon : lignes A, B, C ; principale et « Autonomes » */
interface Fiche {
	id: string;
	version: string;
	principale: string;
	autonomes: string;
	a: string;
	b: string;
	c: string;
}

// ============================================================================
// CONSTANTES
// ============================================================================

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';
const CLIENT_OPTIONS = { auth: { persistSession: false, autoRefreshToken: false } };

const RUN = `itest-decl-editeur-${Date.now().toString(36)}`;

// ============================================================================
// VARIABLES
// ============================================================================

let pg: Client;
let profId: string;
let prof: Sb;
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

async function nouvelleFiche(): Promise<Fiche> {
	const fiche = await un<{ id: string }>(
		`insert into public.worksheets (title, type, status, created_by)
		 values ($1, 'worksheet', 'draft', $2) returning id`,
		[RUN, profId]
	);
	const version = await un<{ id: string }>(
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
	const ligne = async (position: number): Promise<string> =>
		(
			await un<{ id: string }>(
				`insert into public.worksheet_exercises (worksheet_id, exercise_id, exercise_version_id, position, points)
				 values ($1, $2, $3, $4, 1) returning id`,
				[fiche.id, exo.id, exo.v1, position]
			)
		).id;
	return {
		id: fiche.id,
		version: version.id,
		principale: principale.id,
		autonomes: autonomes.id,
		a: await ligne(0),
		b: await ligne(1),
		c: await ligne(2)
	};
}

/** Les déclinaisons d'où une ligne est exclue */
async function exclueDe(ligne: string): Promise<string[]> {
	return (
		await sql<{ track_id: string }>(
			`select track_id from public.worksheet_exercise_track_exclusions
			 where worksheet_exercise_id = $1 order by track_id`,
			[ligne]
		)
	).map((r) => r.track_id);
}

async function classeAffectee(fiche: Fiche, track: string, nom: string): Promise<string> {
	const classe = await un<{ id: string }>(
		`insert into public.classes (name, join_code) values ($1, $2) returning id`,
		[nom, `T${Math.random().toString(36).slice(2, 8).toUpperCase()}`]
	);
	const affectation = await un<{ id: string }>(
		`insert into public.worksheet_assignments (worksheet_id, created_by, status, worksheet_track_id)
		 values ($1, $2, 'active', $3) returning id`,
		[fiche.id, profId, track]
	);
	await sql(
		`insert into public.worksheet_assignment_classes (assignment_id, class_id) values ($1, $2)`,
		[affectation.id, classe.id]
	);
	return affectation.id;
}

// ============================================================================
// DÉCOR
// ============================================================================

beforeAll(async () => {
	await cleanupAllTestData();
	pg = await getPostgresClient();

	const p = await TestData.profile().withRole('teacher').create();
	profId = p.id;
	auteur.id = p.id;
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
	prof = (await connecte(p.email)) as unknown as Sb;
});

afterAll(async () => {
	await sql('delete from public.worksheet_assignments where created_by = $1', [profId]);
	await sql('delete from public.worksheets where created_by = $1', [profId]);
	await sql('delete from public.classes where name like $1', [`${RUN}%`]);
	await sql('delete from public.exercises where created_by = $1', [profId]);
	await cleanupAllTestData();
});

// ============================================================================
// 1. AJOUTER
// ============================================================================

describe('ajouter une déclinaison', () => {
	it('nommée, elle contient tous les exercices', async () => {
		const fiche = await nouvelleFiche();
		const result = await createWorksheetTrack(prof, fiche.id, 'Soutien');
		expect(result.ok).toBe(true);
		if (!result.ok) return;
		expect(result.track).toMatchObject({ name: 'Soutien', is_main: false, assignments: [] });
		expect(await exclueDe(fiche.a)).toEqual([]);
	});

	it('un nom déjà pris, casse ignorée : refusé', async () => {
		const fiche = await nouvelleFiche();
		expect(await createWorksheetTrack(prof, fiche.id, 'autonomes')).toEqual({
			ok: false,
			reason: 'duplicate_name'
		});
	});
});

// ============================================================================
// 2. RENOMMER
// ============================================================================

describe('renommer une déclinaison', () => {
	it('une déclinaison nommée : oui ; la principale : introuvable', async () => {
		const fiche = await nouvelleFiche();
		expect(await renameWorksheetTrack(prof, fiche.id, fiche.autonomes, 'Experts')).toEqual({
			ok: true
		});
		const nom = await un<{ name: string }>(
			'select name from public.worksheet_tracks where id = $1',
			[fiche.autonomes]
		);
		expect(nom.name).toBe('Experts');
		expect(await renameWorksheetTrack(prof, fiche.id, fiche.principale, 'Tous')).toEqual({
			ok: false,
			reason: 'not_found'
		});
	});
});

// ============================================================================
// 3. SUPPRIMER
// ============================================================================

describe('supprimer une déclinaison', () => {
	it('désignée par une affectation : refusé, le refus la nomme', async () => {
		const fiche = await nouvelleFiche();
		await classeAffectee(fiche, fiche.autonomes, `${RUN} 2de 3`);
		expect(await deleteWorksheetTrack(prof, fiche.id, fiche.autonomes)).toEqual({
			ok: false,
			reason: 'in_use',
			assignments: [`${RUN} 2de 3`]
		});
	});

	it('employée par un groupe d’une distribution (ADR 0054) : refusé, le refus nomme le groupe', async () => {
		const fiche = await nouvelleFiche();
		const affectation = await classeAffectee(fiche, fiche.principale, `${RUN} 2de 4`);
		await sql(
			`insert into public.worksheet_assignment_groups
			 (assignment_id, name, worksheet_track_id, guidance_level, position)
			 values ($1, 'Soutien', $2, 'guided', 0)`,
			[affectation, fiche.autonomes]
		);
		const enUsage = [`${RUN} 2de 4 (groupe Soutien)`];
		expect(await deleteWorksheetTrack(prof, fiche.id, fiche.autonomes)).toEqual({
			ok: false,
			reason: 'in_use',
			assignments: enUsage
		});
		// La carte « Déclinaisons » la dit distribuée, plus « Pas encore distribuée »
		const vue = await listWorksheetTracks(prof, fiche.id, fiche.version);
		expect(vue.tracks.find((t) => t.id === fiche.autonomes)?.assignments).toEqual(enUsage);
	});

	it('un exercice n’est que dans elle : refusé', async () => {
		const fiche = await nouvelleFiche();
		expect(await setLineTracks(prof, fiche.id, fiche.b, [fiche.autonomes])).toEqual({ ok: true });
		expect(await deleteWorksheetTrack(prof, fiche.id, fiche.autonomes)).toEqual({
			ok: false,
			reason: 'line_without_track'
		});
	});

	it('sinon, ses exercices réservés partent avec elle', async () => {
		const fiche = await nouvelleFiche();
		expect(await setLineTracks(prof, fiche.id, fiche.c, [fiche.principale])).toEqual({ ok: true });
		expect(await deleteWorksheetTrack(prof, fiche.id, fiche.autonomes)).toEqual({ ok: true });
		expect(await exclueDe(fiche.c)).toEqual([]);
	});

	it('la principale : refusé', async () => {
		const fiche = await nouvelleFiche();
		expect(await deleteWorksheetTrack(prof, fiche.id, fiche.principale)).toEqual({
			ok: false,
			reason: 'main_track'
		});
	});
});

// ============================================================================
// 4. RÉSERVER UN EXERCICE
// ============================================================================

describe('les déclinaisons d’un exercice', () => {
	it('les cases cochées contiennent l’exercice, les autres l’excluent ; tout recocher les rend', async () => {
		const fiche = await nouvelleFiche();
		expect(await setLineTracks(prof, fiche.id, fiche.b, [fiche.autonomes])).toEqual({ ok: true });
		expect(await exclueDe(fiche.b)).toEqual([fiche.principale]);
		expect(
			await setLineTracks(prof, fiche.id, fiche.b, [fiche.principale, fiche.autonomes])
		).toEqual({ ok: true });
		expect(await exclueDe(fiche.b)).toEqual([]);
	});

	it('le premier exercice hors de la principale (« + » en tête) : refusé, rien n’est écrit', async () => {
		const fiche = await nouvelleFiche();
		expect(await setLineTracks(prof, fiche.id, fiche.a, [fiche.autonomes])).toEqual({
			ok: false,
			reason: 'head_not_main'
		});
		expect(await exclueDe(fiche.a)).toEqual([]);
	});

	it('une version prête d’une fiche publiée : refusé (Q19)', async () => {
		const fiche = await nouvelleFiche();
		await sql(`update public.worksheets set status = 'published' where id = $1`, [fiche.id]);
		expect(await setLineTracks(prof, fiche.id, fiche.b, [fiche.autonomes])).toEqual({
			ok: false,
			reason: 'version_fixed'
		});
		expect(await exclueDe(fiche.b)).toEqual([]);
	});

	it('une déclinaison d’une autre fiche : refusé, rien n’est écrit', async () => {
		const fiche = await nouvelleFiche();
		const autre = await nouvelleFiche();
		expect(await setLineTracks(prof, fiche.id, fiche.b, [autre.autonomes])).toEqual({
			ok: false,
			reason: 'not_found'
		});
		expect(await exclueDe(fiche.b)).toEqual([]);
	});
});

// ============================================================================
// 5. LA VUE DE L'ÉDITEUR
// ============================================================================

describe('la vue de l’éditeur', () => {
	it('principale d’abord, affectations nommées, exclusions et numéros de la version', async () => {
		const fiche = await nouvelleFiche();
		await classeAffectee(fiche, fiche.principale, `${RUN} 2de 4`);
		await setLineTracks(prof, fiche.id, fiche.c, [fiche.autonomes]);
		const view = await listWorksheetTracks(prof, fiche.id, fiche.version);
		expect(view.tracks).toEqual([
			{ id: fiche.principale, name: null, is_main: true, assignments: [`${RUN} 2de 4`] },
			{ id: fiche.autonomes, name: 'Autonomes', is_main: false, assignments: [] }
		]);
		expect(view.exclusions).toEqual({ [fiche.c]: [fiche.principale] });
		// Les numéros de chaque déclinaison, calculés par la base (Q27)
		expect(view.labels).toEqual({
			[fiche.principale]: { [fiche.a]: '1', [fiche.b]: '2' },
			[fiche.autonomes]: { [fiche.a]: '1', [fiche.b]: '2', [fiche.c]: '2+' }
		});
	});
});

// ============================================================================
// 6. LA ROUTE : SUPPRIMER UNE SECTION
// ============================================================================

describe('route : supprimer une section', () => {
	it('section [E1 principale, E2 hors principale] : acceptée, E1 puis E2 hors section', async () => {
		const fiche = await nouvelleFiche();
		const section = await un<{ id: string }>(
			`insert into public.worksheet_sections (worksheet_id, title, position)
			 values ($1, 'Partie 1', 0) returning id`,
			[fiche.id]
		);
		// A et B dans la section (B hors principale), C reste hors section
		await sql('update public.worksheet_exercises set section_id = $1 where id = any($2::uuid[])', [
			section.id,
			[fiche.a, fiche.b]
		]);
		expect(await setLineTracks(prof, fiche.id, fiche.b, [fiche.autonomes])).toEqual({ ok: true });

		const { DELETE } =
			await import('../../src/routes/api/worksheets/[id]/sections/[sectionId]/+server');
		const response = await DELETE({
			params: { id: fiche.id, sectionId: section.id },
			locals: { supabase: prof },
			url: new URL('http://localhost/')
		} as never);
		expect(response.status).toBe(200);

		const ordre = await sql<{ id: string; section_id: string | null }>(
			`select id, section_id from public.worksheet_exercises
			 where worksheet_id = $1 order by position`,
			[fiche.id]
		);
		expect(ordre).toEqual([
			{ id: fiche.c, section_id: null },
			{ id: fiche.a, section_id: null },
			{ id: fiche.b, section_id: null }
		]);
	});
});
