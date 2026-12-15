/**
 * Grand Prix : signaler une question (chantier grand-prix, PR B)
 * ==============================================================
 *
 * Migration `20261212081440_grand_prix_signalements.sql`. Phase 0 validée par
 * David (docs/wip/grand-prix-progress.md § B, question d'accès du 2026-12-12).
 *
 * Ce que le fichier prouve :
 *   1. `grand_prix_flag` refuse tout client (prof, élève, anon) : 42501 ; la
 *      table des signalements est fermée aux clients (42501).
 *   2. Question en cours : signalée ET sautée (ni juste ni fausse, ni foulée) ;
 *      question passée : signalée sans rien sauter ; rang non atteint refusé ;
 *      pendant un trébuchement, la question en cours ne se saute pas.
 *   3. Un seul rapport par question tirée (le tour suivant compte sur la même) ;
 *      auteur : le prof de la course ; le nombre d'élèves dans le titre et le
 *      contexte ; un élève compte une fois.
 *   4. L'élève ne lit pas le rapport ; le prof de la course le lit.
 *   5. Le rapport survit à l'effacement de la course ; les signalements non.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import {
	createServiceRoleClient,
	cleanupAllTestData
} from '../helpers/database/trigger-test-helpers';
import { createAuthenticatedClient } from '../helpers/database/supabase-client';
import { TestData } from '../helpers/database/test-data-factory';
import type { Database } from '#lib/types/database.ts';

// ============================================================================
// TYPES
// ============================================================================

type Client = SupabaseClient<Database>;
type Resultat = Record<string, unknown> & { outcome: string };

// ============================================================================
// CONSTANTS
// ============================================================================

const service = createServiceRoleClient();

const URL_LOCALE = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const CLE_ANON =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';

const NOMS = ['Comète Pifométrique', 'Gidouille Volante', 'Éclair de Sandomir', 'Sabot d’Or'];

/** Signes d'un code de course (ni I, O, 0, 1) */
const SIGNES = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';

/** Questions tirées de chaque course du décor */
const QUESTIONS = 3;

const RAPPORT = {
	p_title: 'Grand Prix : question signalée — Somme',
	p_description: 'Question signalée en pleine course.\nModèle : Somme\nGraine : 42',
	p_context: { source: 'grand_prix', templateId: 'x', seed: 42 }
};

// ============================================================================
// HELPERS
// ============================================================================

/** n-ième code de course, préfixe « SG » propre à ce fichier */
function codeDeCourse(n: number): string {
	return `SG${SIGNES[Math.floor(n / SIGNES.length) % SIGNES.length]}${SIGNES[n % SIGNES.length]}`;
}

async function rpc(fonction: string, args: Record<string, unknown>): Promise<Resultat> {
	const { data, error } = await service.rpc(fonction as never, args as never);
	expect(error, `${fonction} : ${error?.message}`).toBeNull();
	return data as unknown as Resultat;
}

const signaler = (race: string, eleve: string, position: number) =>
	rpc('grand_prix_flag', {
		p_race_id: race,
		p_student_id: eleve,
		p_position: position,
		...RAPPORT
	});
const repondre = (race: string, eleve: string, position: number, juste: boolean) =>
	rpc('grand_prix_answer', {
		p_race_id: race,
		p_student_id: eleve,
		p_position: position,
		p_correct: juste
	});

// ============================================================================
// TESTS
// ============================================================================

describe('Grand Prix : signaler une question', { timeout: 120_000 }, () => {
	let profId: string;
	let prof: Client;
	let eleveClient: Client;
	let anon: Client;
	let eleves: string[] = [];
	let modeleId: string;
	let codeSuivant = 0;
	const courses: string[] = [];
	const rapports: string[] = [];

	/** Course partie, 3 questions tirées, `n` cavaliers en individuelle */
	async function coursePartie(n: number, trebuchement = 0): Promise<string> {
		const classe = (await TestData.class().withName('Classe Grand Prix signalements').create()).id;
		const membres = await service
			.from('class_members')
			.insert(
				eleves.slice(0, n).map((e) => ({ class_id: classe, student_id: e, status: 'active' }))
			);
		expect(membres.error, 'décor : membres').toBeNull();

		const { data, error } = await service
			.from('grand_prix_races')
			.insert({
				teacher_id: profId,
				class_id: classe,
				title: 'Automatismes',
				join_code: codeDeCourse(codeSuivant++),
				format: 'solo',
				team_count: 8,
				strides_per_rider: 5,
				stumble_seconds: trebuchement,
				question_count: QUESTIONS
			})
			.select('id')
			.single();
		expect(error, `décor : course ${error?.message}`).toBeNull();
		const id = (data as { id: string }).id;
		courses.push(id);
		await service
			.from('grand_prix_teams')
			.insert(
				Array.from({ length: 8 }, (_, i) => ({ race_id: id, teacher_id: profId, team_index: i }))
			);
		const questions = await service.from('grand_prix_questions').insert(
			Array.from({ length: QUESTIONS }, (_, position) => ({
				race_id: id,
				position,
				template_id: modeleId,
				seed: 40 + position,
				category_key: modeleId
			}))
		);
		expect(questions.error, 'décor : questions').toBeNull();
		for (const e of eleves.slice(0, n)) {
			const r = await rpc('grand_prix_join', { p_race_id: id, p_student_id: e, p_names: NOMS });
			expect(r.outcome).toBe('joined');
		}
		expect((await rpc('grand_prix_start', { p_race_id: id, p_teacher_id: profId })).outcome).toBe(
			'started'
		);
		return id;
	}

	async function cavalier(race: string, eleve: string) {
		const { data } = await service
			.from('grand_prix_riders')
			.select('next_position, correct_count, wrong_count, stumbled_until')
			.eq('race_id', race)
			.eq('student_id', eleve)
			.single();
		return data;
	}

	async function rapportDe(race: string, position: number) {
		const { data: q } = await service
			.from('grand_prix_questions')
			.select('bug_report_id')
			.eq('race_id', race)
			.eq('position', position)
			.single();
		const id = q?.bug_report_id ?? null;
		if (!id) return null;
		rapports.push(id);
		const { data } = await service.from('bug_reports').select('*').eq('id', id).single();
		return data;
	}

	beforeAll(async () => {
		await cleanupAllTestData();
		const p = await TestData.profile().withRole('teacher').create();
		profId = p.id;
		const profils = [];
		for (let i = 0; i < 4; i++) profils.push(await TestData.profile().withRole('student').create());
		eleves = profils.map((e) => e.id);
		prof = await createAuthenticatedClient(p.email);
		eleveClient = await createAuthenticatedClient(profils[0].email);
		anon = createClient<Database>(URL_LOCALE, CLE_ANON, {
			auth: { persistSession: false, autoRefreshToken: false }
		});
		const { data: modele, error } = await service
			.from('question_templates')
			.insert({
				type: 'fill_in_blanks',
				title: 'Grand Prix signalements ZZ',
				level: 1,
				grades: ['6'],
				status: 'draft',
				variations: [
					{ statement: 'Combien font $$2+2$$ ? ____', blanks: [{ expectedAnswer: '4' }] }
				]
			})
			.select('id')
			.single();
		expect(error, 'décor : modèle').toBeNull();
		modeleId = (modele as { id: string }).id;
	}, 120_000);

	afterAll(async () => {
		if (courses.length > 0) await service.from('grand_prix_races').delete().in('id', courses);
		if (rapports.length > 0) await service.from('bug_reports').delete().in('id', rapports);
		await service.from('question_templates').delete().eq('id', modeleId);
		await cleanupAllTestData();
	});

	// ===========================================================================
	// 1. Réservé au serveur
	// ===========================================================================

	it('aucun client ne signale ni ne lit les signalements (42501)', async () => {
		const id = '00000000-0000-0000-0000-000000000000';
		for (const [nom, cl] of [
			['prof', prof],
			['élève', eleveClient],
			['anon', anon]
		] as const) {
			const { error } = await cl.rpc(
				'grand_prix_flag' as never,
				{ p_race_id: id, p_student_id: id, p_position: 0, ...RAPPORT } as never
			);
			expect(error?.code, `${nom} → grand_prix_flag`).toBe('42501');
			const lecture = await cl
				.from('grand_prix_flags' as never)
				.select('*')
				.limit(1);
			expect(lecture.error?.code, `${nom} → grand_prix_flags`).toBe('42501');
		}
	});

	// ===========================================================================
	// 2. Sauter, signaler une question passée, refus
	// ===========================================================================

	it('question en cours : signalée et sautée, ni juste ni fausse', async () => {
		const id = await coursePartie(2);
		const r = await signaler(id, eleves[0], 0);
		expect(r).toMatchObject({
			outcome: 'flagged',
			new: true,
			skipped: true,
			next_position: 1,
			question_flags: 1,
			race_flags: 1
		});
		expect(await cavalier(id, eleves[0])).toMatchObject({
			next_position: 1,
			correct_count: 0,
			wrong_count: 0,
			stumbled_until: null
		});
		const { data: ecuries } = await service
			.from('grand_prix_teams')
			.select('strides')
			.eq('race_id', id);
		expect(ecuries?.every((e) => e.strides === 0)).toBe(true);
		// La question sautée ne se répond plus : double envoi
		expect((await repondre(id, eleves[0], 0, true)).outcome).toBe('duplicate');
	});

	it('question passée : signalée sans rien sauter ; rang non atteint refusé', async () => {
		const id = await coursePartie(2);
		await repondre(id, eleves[0], 0, false);
		const r = await signaler(id, eleves[0], 0);
		expect(r).toMatchObject({ outcome: 'flagged', skipped: false, next_position: 1 });
		expect((await cavalier(id, eleves[0]))?.next_position).toBe(1);

		expect((await signaler(id, eleves[0], 2)).outcome).toBe('wrong_position');
		expect((await signaler(id, eleves[0], -1)).outcome).toBe('wrong_position');
		expect((await signaler(id, eleves[3], 0)).outcome).toBe('not_rider');
	});

	it('pendant un trébuchement : la question passée se signale, la suivante ne se saute pas', async () => {
		const id = await coursePartie(2, 30);
		await repondre(id, eleves[0], 0, false);
		expect((await signaler(id, eleves[0], 1)).outcome).toBe('stumbling');
		expect((await cavalier(id, eleves[0]))?.next_position).toBe(1);
		expect((await signaler(id, eleves[0], 0)).outcome).toBe('flagged');
	});

	it('course au lobby ou finie : refus', async () => {
		const id = await coursePartie(2);
		await service
			.from('grand_prix_races')
			.update({ status: 'finished', finished_at: new Date().toISOString() })
			.eq('id', id);
		expect((await signaler(id, eleves[0], 0)).outcome).toBe('finished');
		expect((await signaler('00000000-0000-0000-0000-000000000000', eleves[0], 0)).outcome).toBe(
			'not_found'
		);
	});

	// ===========================================================================
	// 3. Un rapport par question, auteur = prof
	// ===========================================================================

	it('un seul rapport par question tirée, au nom du prof, avec le nombre d’élèves', async () => {
		const id = await coursePartie(3);
		await signaler(id, eleves[0], 0);
		const premier = await rapportDe(id, 0);
		expect(premier).toMatchObject({
			user_id: profId,
			category: 'content',
			status: 'pending',
			title: `${RAPPORT.p_title} (1 élève)`,
			description: RAPPORT.p_description
		});
		expect(premier?.session_context).toMatchObject({ ...RAPPORT.p_context, flagCount: 1 });

		// Deuxième élève, même question
		const r = await signaler(id, eleves[1], 0);
		expect(r).toMatchObject({ new: true, question_flags: 2, race_flags: 2 });
		// Le premier, sur la question passée : compté une fois
		const encore = await signaler(id, eleves[0], 0);
		expect(encore).toMatchObject({
			outcome: 'flagged',
			new: false,
			skipped: false,
			question_flags: 2
		});

		const second = await rapportDe(id, 0);
		expect(second?.id).toBe(premier?.id);
		expect(second?.title).toBe(`${RAPPORT.p_title} (2 élèves)`);
		expect(second?.session_context).toMatchObject({ flagCount: 2 });
		// Les questions non signalées n'ont pas de rapport
		const { data: lignes } = await service
			.from('grand_prix_questions')
			.select('position, bug_report_id')
			.eq('race_id', id)
			.order('position');
		expect(lignes?.map((l) => l.bug_report_id !== null)).toEqual([true, false, false]);
	});

	// ===========================================================================
	// 4. Qui lit le rapport
	// ===========================================================================

	it('l’élève ne lit pas le rapport ; le prof de la course le lit', async () => {
		const id = await coursePartie(2);
		await signaler(id, eleves[0], 0);
		const rapport = await rapportDe(id, 0);
		const parEleve = await eleveClient.from('bug_reports').select('id').eq('id', rapport!.id);
		expect(parEleve.data).toEqual([]);
		const parProf = await prof.from('bug_reports').select('id').eq('id', rapport!.id);
		expect(parProf.data).toHaveLength(1);
	});

	// ===========================================================================
	// 5. Effacement de la course
	// ===========================================================================

	it('la course effacée : les signalements partent, le rapport reste', async () => {
		const id = await coursePartie(2);
		await signaler(id, eleves[0], 0);
		const rapport = await rapportDe(id, 0);
		await service.from('grand_prix_races').delete().eq('id', id);
		const signalements = await service
			.from('grand_prix_flags' as never)
			.select('*')
			.eq('race_id', id);
		expect(signalements.data).toEqual([]);
		const reste = await service.from('bug_reports').select('id').eq('id', rapport!.id);
		expect(reste.data).toHaveLength(1);
	});

	it('rapport déjà pris en charge : un nouveau signalement ne le réécrit pas', async () => {
		const id = await coursePartie(2);
		await signaler(id, eleves[0], 0);
		const rapport = await rapportDe(id, 0);
		await service.from('bug_reports').update({ status: 'resolved' }).eq('id', rapport!.id);
		expect((await signaler(id, eleves[1], 0)).question_flags).toBe(2);
		const apres = await rapportDe(id, 0);
		expect(apres?.title).toBe(`${RAPPORT.p_title} (1 élève)`);
		expect(apres?.status).toBe('resolved');
	});

	it('tour bouclé : une question déjà signalée par l’élève ne se saute plus (décision du 2026-12-12)', async () => {
		const id = await coursePartie(2);
		await signaler(id, eleves[0], 0);
		await repondre(id, eleves[0], 1, true);
		await repondre(id, eleves[0], 2, true);
		// Rang 3 = question 0 au tour suivant : refus, rien d'écrit
		const r = await signaler(id, eleves[0], 3);
		expect(r).toMatchObject({ outcome: 'already_flagged', next_position: 3 });
		expect(await cavalier(id, eleves[0])).toMatchObject({ next_position: 3, wrong_count: 0 });
		// Il y répond normalement
		expect((await repondre(id, eleves[0], 3, false)).outcome).toBe('recorded');
		// Un autre élève, lui, la saute encore (premier signalement de sa part)
		await repondre(id, eleves[1], 0, true);
		await repondre(id, eleves[1], 1, true);
		await repondre(id, eleves[1], 2, true);
		expect(await signaler(id, eleves[1], 3)).toMatchObject({
			outcome: 'flagged',
			new: true,
			skipped: true,
			question_flags: 2
		});
	});

	it('rapport supprimé par l’admin : le signalement suivant en écrit un neuf', async () => {
		const id = await coursePartie(2);
		await signaler(id, eleves[0], 0);
		const premier = await rapportDe(id, 0);
		await service.from('bug_reports').delete().eq('id', premier!.id);
		await signaler(id, eleves[1], 0);
		const neuf = await rapportDe(id, 0);
		expect(neuf?.id).not.toBe(premier?.id);
		expect(neuf?.title).toBe(`${RAPPORT.p_title} (2 élèves)`);
	});
});
