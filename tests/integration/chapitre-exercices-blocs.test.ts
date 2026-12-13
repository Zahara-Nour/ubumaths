/**
 * Exercices Blocs dans un chapitre de « Mon cours » (base locale)
 * ===============================================================
 *
 * Migration : supabase/migrations/20261213135909_chapitre_exercices_blocs.sql
 * Modules : src/lib/server/chapter-blockly.ts, chapters-publication.ts
 * Décision : docs/adr/0053-mon-travail-le-cahier-de-texte-donne-le-travail-de-la-classe.md
 * Comportements validés : docs/wip/mon-travail-progress.md, PR 5 (points 1 à 6, Q24 à Q27).
 *
 * Question d'accès (Q27) : l'élève actif de la classe lit les lignes publiées d'un chapitre
 * visible, rien d'autre ; le prof ne range que SES exercices. Les clients CONNECTÉS passent
 * par la RLS ; le décor et les vérifications d'écriture passent par `pg` (superutilisateur) :
 * un refus RLS rendrait zéro ligne sans erreur.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll, beforeEach } from 'vitest';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import type { Client } from 'pg';
import { cleanupAllTestData } from '../helpers/database/trigger-test-helpers';
import { DEFAULT_TEST_PASSWORD } from '../helpers/database/supabase-client';
import { getPostgresClient } from '../helpers/database/postgres-client';
import { TestData } from '../helpers/database/test-data-factory';
import {
	linkBlocklyExercise,
	listStudentChapterBlockly,
	listTeacherChapterBlockly,
	unlinkBlocklyExercise
} from '#lib/server/chapter-blockly.ts';
import { setContentPublication } from '#lib/server/chapters-publication.ts';
import { createTemplateFromChapter } from '#lib/server/chapter-templates.ts';
import { countTemplateContent, listTemplateContent } from '#lib/server/template-content.ts';
import { getStudentWorkInbox } from '#lib/server/student-inbox.ts';
import type { Database } from '#lib/types/database.ts';

// ============================================================================
// CONSTANTS
// ============================================================================

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';
const CLIENT_OPTIONS = { auth: { persistSession: false, autoRefreshToken: false } };

const RUN = `itest-chap-blocs-${Date.now().toString(36)}`;
const DEPART = { blocks: { languageVersion: 0, blocks: [] } };
const VERDICT = { reussi: true, etape: 'cas', cas: [{ reussi: true, cache: false }] };

// ============================================================================
// VARIABLES
// ============================================================================

let pg: Client;
let profId: string;
let prof: SupabaseClient<Database>;
let autreProfId: string;
let leaId: string;
let lea: SupabaseClient<Database>;
let hugoId: string;
let hugo: SupabaseClient<Database>;
/** Élève de la classe de Léa, adhésion archivée (plus dans la classe) */
let ancienId: string;
let ancien: SupabaseClient<Database>;
let anon: SupabaseClient<Database>;

/** Classe de Léa ; Hugo est dans l'autre */
let classeId: string;
let autreClasseId: string;
/** Chapitre visible de la classe de Léa */
let chapitreId: string;
/** Chapitre masqué de la classe de Léa */
let chapitreMasqueId: string;

// ============================================================================
// FUNCTIONS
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

async function connecte(email: string): Promise<SupabaseClient<Database>> {
	const client = createClient<Database>(SUPABASE_URL, ANON_KEY, CLIENT_OPTIONS);
	const { error } = await client.auth.signInWithPassword({
		email,
		password: DEFAULT_TEST_PASSWORD
	});
	if (error) throw new Error(`connexion impossible pour ${email} : ${error.message}`);
	return client;
}

async function nouvelExercice(
	options: { auteur?: string; public?: boolean; archive?: boolean } = {}
): Promise<string> {
	return (
		await un<{ id: string }>(
			`insert into public.blockly_exercises (author_id, title, is_public, starter, archived_at)
			 values ($1, $2, $3, $4, case when $5 then now() else null end) returning id`,
			[
				options.auteur ?? profId,
				`Blocs ${RUN}`,
				options.public ?? false,
				DEPART,
				options.archive ?? false
			]
		)
	).id;
}

/** Une ligne rangée par le décor, publiée ou non */
async function ligne(
	exerciceId: string,
	options: { chapitre?: string; publiee?: boolean } = {}
): Promise<string> {
	return (
		await un<{ id: string }>(
			`insert into public.chapter_blockly_exercises (chapter_id, blockly_exercise_id, published_at)
			 values ($1, $2, case when $3 then now() - interval '1 minute' else null end) returning id`,
			[options.chapitre ?? chapitreId, exerciceId, options.publiee ?? false]
		)
	).id;
}

async function affectationsDe(
	exerciceId: string
): Promise<{ class_id: string | null; due_date: string | null; max_attempts: number | null }[]> {
	return sql(
		'select class_id, due_date, max_attempts from public.blockly_exercise_assignments where exercise_id = $1',
		[exerciceId]
	);
}

async function publier(rowId: string, published = true) {
	return setContentPublication(
		{ contentType: 'blockly', itemId: rowId, published, teacherId: profId },
		prof as never
	);
}

async function lignesVuesPar(client: SupabaseClient<Database>): Promise<string[]> {
	const { data, error } = await client.from('chapter_blockly_exercises').select('id');
	// Anon n'a aucun droit sur la table : 42501, un refus aussi
	if (error) {
		expect(error.code).toBe('42501');
		return [];
	}
	return (data ?? []).map((r) => r.id);
}

// ============================================================================
// DÉCOR
// ============================================================================

beforeAll(async () => {
	await cleanupAllTestData();
	pg = await getPostgresClient();

	const p = await TestData.profile().withRole('teacher').create();
	// Mono-professeur : l'autre auteur est l'admin
	const ap = await TestData.profile().withRole('admin').create();
	const l = await TestData.profile().withRole('student').create();
	const h = await TestData.profile().withRole('student').create();
	const a = await TestData.profile().withRole('student').create();
	profId = p.id;
	autreProfId = ap.id;
	leaId = l.id;
	hugoId = h.id;
	ancienId = a.id;

	classeId = ((await TestData.class().create()) as { id: string }).id;
	autreClasseId = ((await TestData.class().create()) as { id: string }).id;
	await sql(
		`insert into public.class_members (class_id, student_id, joined_at)
		 values ($1, $2, now() - interval '30 days'), ($3, $4, now() - interval '30 days')`,
		[classeId, leaId, autreClasseId, hugoId]
	);
	await sql(
		`insert into public.class_members (class_id, student_id, joined_at, status)
		 values ($1, $2, now() - interval '30 days', 'archived')`,
		[classeId, ancienId]
	);

	chapitreId = (
		await un<{ id: string }>(
			`insert into public.class_chapters (class_id, title, is_visible) values ($1, $2, true) returning id`,
			[classeId, `Chapitre ${RUN}`]
		)
	).id;
	chapitreMasqueId = (
		await un<{ id: string }>(
			`insert into public.class_chapters (class_id, title, is_visible) values ($1, $2, false) returning id`,
			[classeId, `Masqué ${RUN}`]
		)
	).id;

	prof = await connecte(p.email);
	lea = await connecte(l.email);
	hugo = await connecte(h.email);
	ancien = await connecte(a.email);
	anon = createClient<Database>(SUPABASE_URL, ANON_KEY, CLIENT_OPTIONS);
});

afterAll(async () => {
	await sql('delete from public.chapter_blockly_exercises where source_id is not null');
	await sql('delete from public.chapter_templates where created_by = $1', [profId]);
	await sql('delete from public.class_chapters where class_id = any($1::uuid[])', [
		[classeId, autreClasseId]
	]);
	await sql('delete from public.blockly_exercise_attempts where student_id = any($1::uuid[])', [
		[leaId, hugoId, ancienId]
	]);
	await sql('delete from public.blockly_exercise_assignments where assigned_by = $1', [profId]);
	await sql('delete from public.blockly_exercises where author_id = any($1::uuid[])', [
		[profId, autreProfId]
	]);
	await cleanupAllTestData();
	await pg.end();
});

beforeEach(async () => {
	// Les liens d'abord (ils tiennent les lignes du modèle, RESTRICT), puis les modèles ;
	// table propre à ce fichier, restes d'un passage interrompu compris
	await sql('delete from public.chapter_blockly_exercises where source_id is not null');
	await sql(`delete from public.class_chapters where title = $1`, [`Lié ${RUN}`]);
	await sql('delete from public.chapter_templates where created_by = $1', [profId]);
	await sql(
		'delete from public.chapter_blockly_exercises where chapter_id = any($1::uuid[]) or template_id is not null',
		[[chapitreId, chapitreMasqueId]]
	);
	await sql('delete from public.blockly_exercise_assignments where assigned_by = $1', [profId]);
});

// ============================================================================
// TESTS — Ranger (point 1, point 5)
// ============================================================================

describe('Ranger un exercice Blocs dans un chapitre', () => {
	it('range SON exercice, préparé (non publié)', async () => {
		const ex = await nouvelExercice();
		const { data, error } = await linkBlocklyExercise(chapitreId, ex, profId, prof as never);
		expect(error).toBeNull();
		const row = await un<{ published_at: string | null; blockly_exercise_id: string }>(
			'select published_at, blockly_exercise_id from public.chapter_blockly_exercises where id = $1',
			[data!.id]
		);
		expect(row.published_at).toBeNull();
		expect(row.blockly_exercise_id).toBe(ex);
		// Ranger n'ouvre rien
		expect(await affectationsDe(ex)).toHaveLength(0);
	});

	it('refuse l’exercice d’un autre prof, même par écriture directe (RLS)', async () => {
		const ex = await nouvelExercice({ auteur: autreProfId, public: true });
		const { error } = await linkBlocklyExercise(chapitreId, ex, profId, prof as never);
		expect(error?.kind).toBe('not_found');

		const direct = await prof
			.from('chapter_blockly_exercises')
			.insert({ chapter_id: chapitreId, blockly_exercise_id: ex });
		expect(direct.error?.code).toBe('42501');
		expect(
			await sql('select 1 from public.chapter_blockly_exercises where blockly_exercise_id = $1', [
				ex
			])
		).toHaveLength(0);
	});

	it('refuse le même exercice deux fois dans un chapitre', async () => {
		const ex = await nouvelExercice();
		await linkBlocklyExercise(chapitreId, ex, profId, prof as never);
		const { error } = await linkBlocklyExercise(chapitreId, ex, profId, prof as never);
		expect(error?.kind).toBe('duplicate');
	});

	it('refuse un exercice archivé', async () => {
		const ex = await nouvelExercice({ archive: true });
		const { error } = await linkBlocklyExercise(chapitreId, ex, profId, prof as never);
		expect(error?.kind).toBe('archived');
	});

	it('retirer du chapitre garde l’exercice et son affectation', async () => {
		const ex = await nouvelExercice();
		const row = await ligne(ex);
		await publier(row);
		const { error } = await unlinkBlocklyExercise(chapitreId, row, prof as never);
		expect(error).toBeNull();
		expect(await affectationsDe(ex)).toHaveLength(1);
		expect(await sql('select 1 from public.blockly_exercises where id = $1', [ex])).toHaveLength(1);
	});

	it('exercice supprimé → la ligne disparaît', async () => {
		const ex = await nouvelExercice();
		const row = await ligne(ex);
		await sql('delete from public.blockly_exercises where id = $1', [ex]);
		expect(
			await sql('select 1 from public.chapter_blockly_exercises where id = $1', [row])
		).toHaveLength(0);
	});

	it('le prof relit ses lignes avec titre et état archivé', async () => {
		const ex = await nouvelExercice();
		await ligne(ex);
		await sql('update public.blockly_exercises set archived_at = now() where id = $1', [ex]);
		const { data, error } = await listTeacherChapterBlockly(chapitreId, prof as never);
		expect(error).toBeNull();
		expect(data).toHaveLength(1);
		expect(data[0]).toMatchObject({ blocklyExerciseId: ex, title: `Blocs ${RUN}`, archived: true });
	});
});

// ============================================================================
// TESTS — Publier = ouvrir (points 2, 4, 5, 6 ; Q24)
// ============================================================================

describe('Publier = ouvrir à la classe', () => {
	it('publier crée l’affectation à la classe, sans date ni nombre d’essais', async () => {
		const ex = await nouvelExercice();
		const row = await ligne(ex);
		const { data, error } = await publier(row);
		expect(error).toBeNull();
		expect(data?.publishedAt).not.toBeNull();
		expect(await affectationsDe(ex)).toEqual([
			{ class_id: classeId, due_date: null, max_attempts: null }
		]);
	});

	it('même un exercice public (Q19)', async () => {
		const ex = await nouvelExercice({ public: true });
		const row = await ligne(ex);
		await publier(row);
		expect(await affectationsDe(ex)).toHaveLength(1);
	});

	it('déjà ouvert à la classe → aucune seconde affectation', async () => {
		const ex = await nouvelExercice();
		const row = await ligne(ex);
		await publier(row);
		await publier(row, false);
		await publier(row);
		expect(await affectationsDe(ex)).toHaveLength(1);
	});

	it('rien dans « Mon travail » de l’élève', async () => {
		const ex = await nouvelExercice();
		await publier(await ligne(ex));
		const inbox = await getStudentWorkInbox(lea as never, leaId);
		const toutes = [
			...inbox.late,
			...inbox.thisWeek,
			...inbox.later,
			...inbox.noDeadline,
			...inbox.doneRecently
		];
		expect(toutes.filter((c) => c.source === 'blockly')).toHaveLength(0);
	});

	it('dépublier ne ferme pas l’exercice (Q24)', async () => {
		const ex = await nouvelExercice();
		const row = await ligne(ex);
		await publier(row);
		const { error } = await publier(row, false);
		expect(error).toBeNull();
		expect(await affectationsDe(ex)).toHaveLength(1);
	});

	it('exercice archivé DÉJÀ ouvert → ne se republie pas (revue R1)', async () => {
		const ex = await nouvelExercice();
		const row = await ligne(ex);
		expect((await publier(row)).error).toBeNull();
		expect((await publier(row, false)).error).toBeNull();
		await sql('update public.blockly_exercises set archived_at = now() where id = $1', [ex]);
		const { error } = await publier(row);
		expect(error?.message).toMatch(/archivé/);
		const r = await un<{ published_at: string | null }>(
			'select published_at from public.chapter_blockly_exercises where id = $1',
			[row]
		);
		expect(r.published_at).toBeNull();
	});

	it('ligne masquée → refusée AVANT d’ouvrir : aucune affectation (audit N1)', async () => {
		const ex = await nouvelExercice();
		const row = (
			await un<{ id: string }>(
				`insert into public.chapter_blockly_exercises (chapter_id, blockly_exercise_id, hidden)
				 values ($1, $2, true) returning id`,
				[chapitreId, ex]
			)
		).id;
		const { error } = await publier(row);
		expect(error?.message).toMatch(/masqué/);
		expect(await affectationsDe(ex)).toHaveLength(0);
	});

	it('exercice archivé non ouvert → rien n’est publié', async () => {
		const ex = await nouvelExercice();
		const row = await ligne(ex);
		await sql('update public.blockly_exercises set archived_at = now() where id = $1', [ex]);
		const { error } = await publier(row);
		expect(error?.message).toMatch(/archivé/);
		expect(await affectationsDe(ex)).toHaveLength(0);
		const r = await un<{ published_at: string | null }>(
			'select published_at from public.chapter_blockly_exercises where id = $1',
			[row]
		);
		expect(r.published_at).toBeNull();
	});
});

// ============================================================================
// TESTS — Ce que lit l'élève (point 3, Q27)
// ============================================================================

describe('L’élève dans le chapitre (Q27)', () => {
	it('lit la ligne publiée d’un chapitre visible, avec « Réussi »', async () => {
		const ex = await nouvelExercice();
		await publier(await ligne(ex));

		let { data } = await listStudentChapterBlockly(lea as never, chapitreId, leaId);
		expect(data).toHaveLength(1);
		expect(data[0]).toMatchObject({
			exerciseId: ex,
			title: `Blocs ${RUN}`,
			solved: false,
			href: `/blocs/exercices/${ex}`
		});

		const aff = await un<{ id: string }>(
			'select id from public.blockly_exercise_assignments where exercise_id = $1',
			[ex]
		);
		await sql(
			`insert into public.blockly_exercise_attempts
			   (assignment_id, attempt_number, exercise_id, exercise_updated_at, is_correct, is_late, program, student_id, verdict)
			 values ($1, 1, $2, now(), true, false, $3, $4, $5)`,
			[aff.id, ex, DEPART, leaId, VERDICT]
		);
		({ data } = await listStudentChapterBlockly(lea as never, chapitreId, leaId));
		expect(data[0].solved).toBe(true);
	});

	it('ne lit ni la ligne préparée, ni celle d’un chapitre masqué', async () => {
		const ex1 = await nouvelExercice();
		const ex2 = await nouvelExercice();
		const preparee = await ligne(ex1);
		const masquee = await ligne(ex2, { chapitre: chapitreMasqueId, publiee: true });
		const vues = await lignesVuesPar(lea);
		expect(vues).not.toContain(preparee);
		expect(vues).not.toContain(masquee);
	});

	it('un élève d’une autre classe et un visiteur sans compte ne lisent rien', async () => {
		const ex = await nouvelExercice();
		const row = await ligne(ex, { publiee: true });
		expect(await lignesVuesPar(hugo)).not.toContain(row);
		expect(await lignesVuesPar(anon)).not.toContain(row);
	});

	it('un élève à l’adhésion non active ne lit rien (audit)', async () => {
		const ex = await nouvelExercice();
		const row = await ligne(ex, { publiee: true });
		expect(await lignesVuesPar(lea)).toContain(row);
		expect(await lignesVuesPar(ancien)).not.toContain(row);
	});

	it('une ligne programmée (published_at futur) reste invisible (audit)', async () => {
		const ex = await nouvelExercice();
		const row = (
			await un<{ id: string }>(
				`insert into public.chapter_blockly_exercises (chapter_id, blockly_exercise_id, published_at)
				 values ($1, $2, now() + interval '1 day') returning id`,
				[chapitreId, ex]
			)
		).id;
		expect(await lignesVuesPar(lea)).not.toContain(row);
	});

	it('l’élève ne supprime rien, même une ligne qu’il lit (audit)', async () => {
		const ex = await nouvelExercice();
		const row = await ligne(ex, { publiee: true });
		const del = await lea.from('chapter_blockly_exercises').delete().eq('id', row).select('id');
		expect(del.data ?? []).toHaveLength(0);
		await un('select id from public.chapter_blockly_exercises where id = $1', [row]);
	});

	it('l’élève n’écrit rien', async () => {
		const ex = await nouvelExercice();
		const ins = await lea
			.from('chapter_blockly_exercises')
			.insert({ chapter_id: chapitreId, blockly_exercise_id: ex });
		expect(ins.error).not.toBeNull();
		const row = await ligne(ex);
		const upd = await lea
			.from('chapter_blockly_exercises')
			.update({ published_at: new Date().toISOString() })
			.eq('id', row)
			.select('id');
		expect(upd.data ?? []).toHaveLength(0);
	});

	it('exercice dont l’affectation est retirée → absent de la liste', async () => {
		const ex = await nouvelExercice();
		await publier(await ligne(ex));
		await sql('delete from public.blockly_exercise_assignments where exercise_id = $1', [ex]);
		const { data } = await listStudentChapterBlockly(lea as never, chapitreId, leaId);
		expect(data).toHaveLength(0);
	});
});

// ============================================================================
// TESTS — Modèles de chapitre (Q25) et sections masquées
// ============================================================================

describe('Modèles de chapitre (Q25)', () => {
	async function modeleLie(): Promise<{ modeleId: string; chapitreLieId: string }> {
		const modeleId = (
			await un<{ id: string }>(
				`insert into public.chapter_templates (created_by, title) values ($1, $2) returning id`,
				[profId, `Modèle ${RUN}`]
			)
		).id;
		const chapitreLieId = (
			await un<{ id: string }>(
				`insert into public.class_chapters (class_id, title, is_visible) values ($1, $2, true) returning id`,
				[classeId, `Lié ${RUN}`]
			)
		).id;
		await sql('select public.link_chapter_to_template($1, $2)', [chapitreLieId, modeleId]);
		return { modeleId, chapitreLieId };
	}

	it('ranger dans le modèle diffuse un lien au chapitre lié, préparé', async () => {
		const { modeleId, chapitreLieId } = await modeleLie();
		const ex = await nouvelExercice();
		const { error } = await linkBlocklyExercise(
			{ kind: 'template', id: modeleId },
			ex,
			profId,
			prof as never
		);
		expect(error).toBeNull();
		const lien = await un<{ blockly_exercise_id: string; published_at: string | null }>(
			`select blockly_exercise_id, published_at from public.chapter_blockly_exercises
			 where chapter_id = $1 and source_id is not null`,
			[chapitreLieId]
		);
		expect(lien.blockly_exercise_id).toBe(ex);
		expect(lien.published_at).toBeNull();
	});

	it('lier un chapitre à un modèle reprend ses exercices Blocs', async () => {
		const modeleId = (
			await un<{ id: string }>(
				`insert into public.chapter_templates (created_by, title) values ($1, $2) returning id`,
				[profId, `Modèle ${RUN}`]
			)
		).id;
		const ex = await nouvelExercice();
		await sql(
			'insert into public.chapter_blockly_exercises (template_id, blockly_exercise_id) values ($1, $2)',
			[modeleId, ex]
		);
		const chapitreLieId = (
			await un<{ id: string }>(
				`insert into public.class_chapters (class_id, title) values ($1, $2) returning id`,
				[classeId, `Lié ${RUN}`]
			)
		).id;
		await sql('select public.link_chapter_to_template($1, $2)', [chapitreLieId, modeleId]);
		const liens = await sql(
			'select 1 from public.chapter_blockly_exercises where chapter_id = $1 and blockly_exercise_id = $2',
			[chapitreLieId, ex]
		);
		expect(liens).toHaveLength(1);
	});

	it('le prof ne range pas l’exercice d’un autre dans son modèle (RLS)', async () => {
		const { modeleId } = await modeleLie();
		const ex = await nouvelExercice({ auteur: autreProfId, public: true });
		const direct = await prof
			.from('chapter_blockly_exercises')
			.insert({ template_id: modeleId, blockly_exercise_id: ex });
		expect(direct.error?.code).toBe('42501');
	});

	it('une ligne du modèle ne se publie pas', async () => {
		const { modeleId } = await modeleLie();
		const ex = await nouvelExercice();
		await expect(
			sql(
				`insert into public.chapter_blockly_exercises (template_id, blockly_exercise_id, published_at)
				 values ($1, $2, now())`,
				[modeleId, ex]
			)
		).rejects.toThrow(/modele_jamais_publie/);
	});

	it('« Faire un modèle » copie l’exercice Blocs ; le chapitre adopte sa ligne, publication gardée', async () => {
		const chapitreSource = (
			await un<{ id: string }>(
				`insert into public.class_chapters (class_id, title, is_visible) values ($1, $2, true) returning id`,
				[classeId, `Lié ${RUN}`]
			)
		).id;
		const ex = await nouvelExercice();
		const row = await ligne(ex, { chapitre: chapitreSource, publiee: true });

		const { data: modele, error } = await createTemplateFromChapter(
			{ chapterId: chapitreSource, title: `Modèle ${RUN}`, grades: [] },
			profId,
			prof as never
		);
		expect(error).toBeNull();

		const copie = await un<{ id: string; blockly_exercise_id: string }>(
			'select id, blockly_exercise_id from public.chapter_blockly_exercises where template_id = $1',
			[modele!.id]
		);
		expect(copie.blockly_exercise_id).toBe(ex);
		const adoptee = await un<{ source_id: string | null; published_at: string | null }>(
			'select source_id, published_at from public.chapter_blockly_exercises where id = $1',
			[row]
		);
		expect(adoptee.source_id).toBe(copie.id);
		expect(adoptee.published_at).not.toBeNull();
	});

	it('« Faire un modèle » n’emporte pas un exercice archivé (revue R6)', async () => {
		const chapitreSource = (
			await un<{ id: string }>(
				`insert into public.class_chapters (class_id, title, is_visible) values ($1, $2, true) returning id`,
				[classeId, `Lié ${RUN}`]
			)
		).id;
		const garde = await nouvelExercice();
		const archive = await nouvelExercice();
		await ligne(garde, { chapitre: chapitreSource });
		await ligne(archive, { chapitre: chapitreSource, publiee: true });
		await sql('update public.blockly_exercises set archived_at = now() where id = $1', [archive]);

		const { data: modele, error } = await createTemplateFromChapter(
			{ chapterId: chapitreSource, title: `Modèle ${RUN}`, grades: [] },
			profId,
			prof as never
		);
		expect(error).toBeNull();
		const copies = await sql<{ blockly_exercise_id: string }>(
			'select blockly_exercise_id from public.chapter_blockly_exercises where template_id = $1',
			[modele!.id]
		);
		expect(copies.map((c) => c.blockly_exercise_id)).toEqual([garde]);
	});

	it('le contenu du modèle et ses compteurs comptent les exercices Blocs (revue R2, R3)', async () => {
		const { modeleId } = await modeleLie();
		const ex = await nouvelExercice();
		const { error } = await linkBlocklyExercise(
			{ kind: 'template', id: modeleId },
			ex,
			profId,
			prof as never
		);
		expect(error).toBeNull();

		const contenu = await listTemplateContent(modeleId, prof as never);
		expect(contenu.error).toBeNull();
		expect(contenu.data?.blockly.map((b) => b.blocklyExerciseId)).toEqual([ex]);

		const comptes = await countTemplateContent([modeleId], prof as never);
		expect(comptes.data?.get(modeleId)?.blocklyCount).toBe(1);
	});

	it('masquer une section masque et dépublie l’exercice Blocs qu’elle range', async () => {
		const section = await un<{ id: string }>(
			`insert into public.chapter_sections (chapter_id, title) values ($1, 'S') returning id`,
			[chapitreId]
		);
		const ex = await nouvelExercice();
		const row = await un<{ id: string }>(
			`insert into public.chapter_blockly_exercises (chapter_id, blockly_exercise_id, section_id, published_at)
			 values ($1, $2, $3, now()) returning id`,
			[chapitreId, ex, section.id]
		);
		await sql('update public.chapter_sections set hidden = true where id = $1', [section.id]);
		const r = await un<{ hidden: boolean; published_at: string | null }>(
			'select hidden, published_at from public.chapter_blockly_exercises where id = $1',
			[row.id]
		);
		expect(r).toEqual({ hidden: true, published_at: null });
	});
});
