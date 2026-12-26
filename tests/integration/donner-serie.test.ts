/**
 * Donner une série à des élèves choisis (base de test)
 * ====================================================
 *
 * Comportements validés par David le 2026-12-25 (journal `donner-serie`) :
 *   - le prof donne SA série à des élèves de ses classes ; déjà donnée → écartée, pas doublée ;
 *   - l'élève la trouve dans « Mon travail » ; « fait » = un passage terminé, même avec des
 *     erreurs ; premier résultat et meilleur gardés ;
 *   - chacun ne lit que ce qui est à lui ; l'admin, un autre élève, un visiteur : rien ;
 *   - un passage est écrit par le serveur seul ;
 *   - une série donnée ne se supprime pas ; retirer efface les passages, pas les réponses.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll, vi } from 'vitest';
import { createClient, type SupabaseClient, type User } from '@supabase/supabase-js';
import type { Client } from 'pg';
import { cleanupAllTestData } from '../helpers/database/trigger-test-helpers';
import { DEFAULT_TEST_PASSWORD } from '../helpers/database/supabase-client';
import { getPostgresClient } from '../helpers/database/postgres-client';
import { TestData } from '../helpers/database/test-data-factory';
import { getStudentWorkInbox } from '#lib/server/student-inbox.ts';
import { deleteSeries } from '#lib/server/series.ts';
import type { Database } from '#lib/types/database.ts';
import type { StudentWorkInbox, WorkItem } from '#lib/types/student-inbox.ts';
import { GET as lireDons, POST as donner } from '../../src/routes/api/series/[id]/dons/+server';
import { DELETE as retirer } from '../../src/routes/api/series/[id]/dons/[donId]/+server';
import { POST as terminer } from '../../src/routes/api/series/dons/[donId]/passages/+server';

// ============================================================================
// CONSTANTES
// ============================================================================

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';

// ============================================================================
// HELPERS
// ============================================================================

interface Resultat {
	correct: number;
	total: number;
}

/** Les corps de réponse des trois routes, champs réunis */
interface Corps {
	given?: number;
	alreadyGiven?: number;
	classes: { students: { id: string }[] }[];
	assignments: {
		studentId: string;
		runs: number;
		first: Resultat | null;
		best: Resultat | null;
		missedTitles: string[];
	}[];
}

interface Personne {
	id: string | null;
	client: SupabaseClient<Database>;
}

let pg: Client;

function clientAnonyme(): SupabaseClient<Database> {
	return createClient<Database>(SUPABASE_URL, ANON_KEY, {
		auth: { persistSession: false, autoRefreshToken: false }
	});
}

async function personne(role: 'teacher' | 'student' | 'admin'): Promise<Personne> {
	const profil = await TestData.profile().withRole(role).create();
	// Le prof hors mode test ne voit que les vrais élèves
	await pg.query('update profiles set is_test = false where id = $1', [profil.id]);
	const client = clientAnonyme();
	const { error } = await client.auth.signInWithPassword({
		email: profil.email,
		password: DEFAULT_TEST_PASSWORD
	});
	if (error) throw new Error(`connexion impossible : ${error.message}`);
	return { id: profil.id, client };
}

async function appeler(
	route: (event: never) => Promise<Response> | Response,
	qui: Personne,
	params: Record<string, string>,
	corps?: unknown
): Promise<{ status: number; corps: Corps }> {
	const user = qui.id ? ({ id: qui.id } as User) : null;
	const url = new URL('http://localhost/api/series');
	const request = new Request(url, {
		method: corps === undefined ? 'GET' : 'POST',
		...(corps !== undefined && { body: JSON.stringify(corps) })
	});
	try {
		const reponse = await route({
			locals: {
				supabase: qui.client,
				safeGetSession: vi.fn().mockResolvedValue({ session: user ? {} : null, user }),
				user,
				requestId: crypto.randomUUID()
			},
			params,
			request,
			url,
			getClientAddress: () => '198.51.100.7'
		} as never);
		const texte = reponse.status === 204 ? '' : await reponse.text();
		return { status: reponse.status, corps: (texte ? JSON.parse(texte) : null) as Corps };
	} catch (lance) {
		const http = lance as { status?: number; body?: unknown };
		if (typeof http.status === 'number') return { status: http.status, corps: http.body as Corps };
		throw lance;
	}
}

function tous(inbox: StudentWorkInbox): WorkItem[] {
	return Object.values(inbox)
		.flat()
		.filter((item: WorkItem) => item.source === 'series');
}

function jour(decalage: number): string {
	return new Date(Date.now() + decalage * 86_400_000).toISOString().slice(0, 10);
}

// ============================================================================
// TESTS
// ============================================================================

describe('donner une série à des élèves choisis', () => {
	let prof: Personne;
	let admin: Personne;
	let lea: Personne;
	let tom: Personne;
	let horsClasse: Personne;
	let modeleId: string;
	let serieId: string;
	let serieAdminId: string;

	async function nouvelleSerie(titre: string, auteur: string): Promise<string> {
		const { rows } = await pg.query(
			`insert into series (title, grade, items, created_by) values ($1, '6', $2::jsonb, $3) returning id`,
			[titre, JSON.stringify([{ templateId: modeleId, quantity: 10, delay: 30 }]), auteur]
		);
		return rows[0].id;
	}

	async function donnerA(serie: string, qui: Personne, reste: Record<string, unknown> = {}) {
		const r = await appeler(
			donner,
			prof,
			{ id: serie },
			{ studentIds: [qui.id], dueDate: null, note: null, ...reste }
		);
		expect(r.status).toBe(201);
		const { rows } = await pg.query(
			'select id from series_assignments where series_id = $1 and student_id = $2',
			[serie, qui.id]
		);
		expect(rows).toHaveLength(1);
		return rows[0].id as string;
	}

	beforeAll(async () => {
		await cleanupAllTestData();
		pg = await getPostgresClient();
		prof = await personne('teacher');
		admin = await personne('admin');
		lea = await personne('student');
		tom = await personne('student');
		horsClasse = await personne('student');
		const classe = await TestData.class().withName('zz-don-serie').create();
		for (const eleve of [lea, tom]) {
			await pg.query(
				`insert into class_members (class_id, student_id, status) values ($1, $2, 'active')`,
				[classe.id, eleve.id]
			);
		}
		const { rows } = await pg.query(
			`insert into question_templates (type, title, level, grades, status, variations, created_by)
			 values ('numerical_exact', 'zz-don-modele', 1, '{6}', 'published', '[{}]'::jsonb, $1) returning id`,
			[prof.id]
		);
		modeleId = rows[0].id;
		serieId = await nouvelleSerie('zz-don Dérivation', prof.id!);
		serieAdminId = await nouvelleSerie('zz-don autre auteur', admin.id!);
	});

	afterAll(async () => {
		await pg.query(
			`delete from series_assignments where series_id in (select id from series where title like 'zz-don%')`
		);
		await pg.query(`delete from notifications where message like '%zz-don%'`);
		await pg.query(`delete from series where title like 'zz-don%'`);
		await pg.query(`delete from question_templates where title = 'zz-don-modele'`);
		await pg.query(`delete from classes where name = 'zz-don-serie'`);
		await cleanupAllTestData();
	});

	it('donne à plusieurs élèves d’un coup ; un élève qui l’a déjà n’est pas doublé', async () => {
		await donnerA(serieId, lea, { dueDate: jour(3), note: 'Sans calculatrice' });
		const r = await appeler(
			donner,
			prof,
			{ id: serieId },
			{ studentIds: [lea.id, tom.id], dueDate: null, note: null }
		);
		expect(r).toEqual({ status: 201, corps: { given: 1, alreadyGiven: 1 } });

		const { corps } = await appeler(lireDons, prof, { id: serieId });
		expect(corps.assignments).toHaveLength(2);
		const ids = corps.classes.flatMap((c) => c.students.map((s) => s.id));
		expect(ids).toEqual(expect.arrayContaining([lea.id, tom.id]));
		expect(ids).not.toContain(horsClasse.id);
	});

	it.each([
		['aucun élève', { studentIds: [] }, 400],
		['échéance passée', { dueDate: '2020-01-01' }, 400],
		['date impossible', { dueDate: '2027-02-31' }, 400],
		['consigne trop longue', { note: 'x'.repeat(501) }, 400]
	])('refuse : %s', async (_nom, reste, status) => {
		const r = await appeler(
			donner,
			prof,
			{ id: serieId },
			{ studentIds: [lea.id], dueDate: null, note: null, ...reste }
		);
		expect(r.status).toBe(status);
	});

	it('refuse un élève hors de ses classes, la série d’un autre, et un élève qui donne', async () => {
		const corps = { studentIds: [horsClasse.id], dueDate: null, note: null };
		expect((await appeler(donner, prof, { id: serieId }, corps)).status).toBe(400);
		const aLea = { ...corps, studentIds: [lea.id] };
		expect((await appeler(donner, prof, { id: serieAdminId }, aLea)).status).toBe(404);
		expect((await appeler(donner, lea, { id: serieId }, aLea)).status).toBe(403);
		expect((await appeler(lireDons, lea, { id: serieId })).status).toBe(403);
	});

	it('« Mon travail » : titre, consigne, échéance, à faire ; l’autre élève voit le sien', async () => {
		const [item, ...reste] = tous(await getStudentWorkInbox(lea.client, lea.id!));
		expect(reste).toEqual([]);
		expect(item).toMatchObject({
			title: 'zz-don Dérivation',
			note: 'Sans calculatrice',
			status: 'todo',
			dueAt: `${jour(3)}T23:59:59.999Z`,
			href: `/dashboard/student/series/${item.assignmentId}`
		});
		const deTom = tous(await getStudentWorkInbox(tom.client, tom.id!));
		expect(deTom).toHaveLength(1);
		expect(deTom[0].assignmentId).not.toBe(item.assignmentId);
	});

	it('un passage terminé, même avec des erreurs, fait la série ; premier et meilleur gardés', async () => {
		const serie = await nouvelleSerie('zz-don passages', prof.id!);
		const don = await donnerA(serie, lea);
		const passage = (correct: number) => ({
			runId: crypto.randomUUID(),
			total: 10,
			correct,
			missedTemplateIds: correct < 10 ? [modeleId] : []
		});
		const premier = passage(6);
		expect((await appeler(terminer, lea, { donId: don }, premier)).status).toBe(201);
		// Renvoi après une coupure : pas compté deux fois
		expect((await appeler(terminer, lea, { donId: don }, premier)).status).toBe(201);
		expect((await appeler(terminer, lea, { donId: don }, passage(9))).status).toBe(201);
		expect((await appeler(terminer, lea, { donId: don }, passage(7))).status).toBe(201);

		const item = tous(await getStudentWorkInbox(lea.client, lea.id!)).find(
			(i) => i.assignmentId === don
		);
		expect(item).toMatchObject({ status: 'done', seriesResult: { correct: 9, total: 10 } });

		const { corps } = await appeler(lireDons, prof, { id: serie });
		expect(corps.assignments[0]).toMatchObject({
			studentId: lea.id,
			runs: 3,
			first: { correct: 6, total: 10 },
			best: { correct: 9, total: 10 },
			missedTitles: ['zz-don-modele']
		});
	});

	it('un passage impossible, ou sur la série d’un autre, est refusé', async () => {
		const { rows } = await pg.query(
			'select id from series_assignments where series_id = $1 and student_id = $2',
			[serieId, lea.id]
		);
		const donId = rows[0].id;
		const corps = { runId: crypto.randomUUID(), total: 10, correct: 10, missedTemplateIds: [] };
		expect((await appeler(terminer, tom, { donId }, corps)).status).toBe(404);
		expect((await appeler(terminer, prof, { donId }, corps)).status).toBe(403);
		expect((await appeler(terminer, lea, { donId }, { ...corps, correct: 11 })).status).toBe(400);
	});

	it('RLS : chacun lit le sien ; ni l’admin, ni un visiteur, ni un autre élève', async () => {
		const lignes = async (qui: Personne, table: 'series_assignments' | 'series_assignment_runs') =>
			(await qui.client.from(table).select('student_id')).data ?? [];
		for (const table of ['series_assignments', 'series_assignment_runs'] as const) {
			const deLea = await lignes(lea, table);
			expect(deLea.length).toBeGreaterThan(0);
			expect(deLea.every((l) => l.student_id === lea.id)).toBe(true);
			expect((await lignes(prof, table)).length).toBeGreaterThanOrEqual(deLea.length);
			expect(await lignes(admin, table)).toEqual([]);
			expect(await lignes(horsClasse, table)).toEqual([]);
			expect(await lignes({ id: null, client: clientAnonyme() }, table)).toEqual([]);
		}
		const titres = await lea.client.rpc('get_my_series_assignments');
		expect(titres.error).toBeNull();
		expect(titres.data!.length).toBeGreaterThan(0);
		expect((await horsClasse.client.rpc('get_my_series_assignments')).data).toEqual([]);
		expect((await clientAnonyme().rpc('get_my_series_assignments')).error).not.toBeNull();
		// La série elle-même reste fermée à l'élève
		expect((await lea.client.from('series').select('id').eq('id', serieId)).data).toEqual([]);
	});

	it('une notification par élève : personne ne lit qui d’autre a la série', async () => {
		const serie = await nouvelleSerie('zz-don notification', prof.id!);
		const corps = { studentIds: [lea.id, tom.id], dueDate: null, note: null };
		expect((await appeler(donner, prof, { id: serie }, corps)).status).toBe(201);
		const { data, error } = await lea.client
			.from('notifications')
			.select('target_user_ids')
			.like('message', '%zz-don notification%');
		expect(error).toBeNull();
		expect(data).toEqual([{ target_user_ids: [lea.id] }]);
	});

	it('RLS : le prof ne donne que SA série, à son nom, à un élève d’une classe ; l’admin rien', async () => {
		const serie = await nouvelleSerie('zz-don policy', prof.id!);
		const ligne = { series_id: serie, student_id: lea.id!, assigned_by: prof.id! };
		const refus = [
			[prof, { ...ligne, student_id: horsClasse.id! }],
			[prof, { ...ligne, student_id: admin.id! }],
			[prof, { ...ligne, series_id: serieAdminId }],
			[prof, { ...ligne, assigned_by: admin.id! }],
			[admin, { ...ligne, assigned_by: admin.id! }],
			[admin, { ...ligne, series_id: serieAdminId, assigned_by: admin.id! }]
		] as const;
		for (const [qui, valeur] of refus) {
			const { error } = await qui.client.from('series_assignments').insert(valeur);
			expect(error?.code).toBe('42501');
		}
		// La même ligne, permise : les refus ne viennent pas d'autre chose
		expect((await prof.client.from('series_assignments').insert(ligne)).error).toBeNull();
	});

	it('RLS : l’élève n’écrit ni don ni passage, n’efface rien', async () => {
		const { rows } = await pg.query(
			'select id from series_assignments where series_id = $1 and student_id = $2',
			[serieId, lea.id]
		);
		const passage = await lea.client.from('series_assignment_runs').insert({
			assignment_id: rows[0].id,
			student_id: lea.id!,
			total_questions: 10,
			correct_answers: 10
		});
		expect(passage.error?.code).toBe('42501');
		const runs = () => lea.client.from('series_assignment_runs');
		expect(
			(await runs().update({ correct_answers: 10 }).eq('student_id', lea.id!)).error?.code
		).toBe('42501');
		expect((await runs().delete().eq('student_id', lea.id!)).error?.code).toBe('42501');
		const don = await lea.client
			.from('series_assignments')
			.insert({ series_id: serieId, student_id: lea.id!, assigned_by: lea.id! });
		expect(don.error?.code).toBe('42501');
		const efface = await lea.client
			.from('series_assignments')
			.delete()
			.eq('id', rows[0].id)
			.select('id');
		expect(efface.data ?? []).toEqual([]);
	});

	it('une série donnée ne se supprime pas ; retirée, l’avancement repart de zéro', async () => {
		const serie = await nouvelleSerie('zz-don retrait', prof.id!);
		const don = await donnerA(serie, tom);
		const corps = { runId: crypto.randomUUID(), total: 10, correct: 4, missedTemplateIds: [] };
		await appeler(terminer, tom, { donId: don }, corps);
		await expect(deleteSeries(prof.client, serie)).rejects.toThrow(/donnée à un élève/);

		expect((await appeler(retirer, lea, { id: serie, donId: don })).status).toBe(403);
		expect((await appeler(retirer, prof, { id: serie, donId: don })).status).toBe(204);
		expect((await appeler(retirer, prof, { id: serie, donId: don })).status).toBe(404);

		await donnerA(serie, tom);
		const { corps: relu } = await appeler(lireDons, prof, { id: serie });
		expect(relu.assignments[0]).toMatchObject({ runs: 0, first: null, best: null });
	});
});
