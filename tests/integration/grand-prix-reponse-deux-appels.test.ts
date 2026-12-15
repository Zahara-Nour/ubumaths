/**
 * Grand Prix — une réponse d'élève en deux appels à la base (chantier `grand-prix-requetes`)
 * ========================================================================================
 *
 * Migration `grand_prix_reponse_deux_appels`. Phase 0 validée par David le
 * 2026-12-13 (docs/wip/grand-prix-requetes-progress.md) : même affichage, mêmes
 * refus, personne ne lit rien de plus qu'avant.
 *
 * Ce que le fichier prouve :
 *   1. `grand_prix_answer_context` refuse tout client (prof, élève, anon) : 42501.
 *   2. Elle rend, pour LE cavalier seulement : son rang, la course, et la question
 *      à corriger (course partie, rang du cavalier) ; rien sinon.
 *   3. `grand_prix_answer` rend en plus la question suivante ; à l'arrivée, le
 *      classement et les compteurs du cavalier (plus de relecture).
 *
 * Le parcours complet (mêmes refus, même affichage) : grand-prix-parcours.test.ts.
 *
 * @vitest-environment node
 */
import { readFileSync } from 'node:fs';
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

const MODELE_ID = '0a11f0e0-0000-4000-8000-00000000f7c1';
const NOMS = [
	'Comète Pifométrique',
	'Gidouille Volante',
	'Éclair de Sandomir',
	'Trotteur Polonais'
];
/** Questions tirées par course */
const QUESTIONS = 3;

// ============================================================================
// HELPERS
// ============================================================================

async function rpc(fonction: string, args: Record<string, unknown>): Promise<Resultat> {
	const { data, error } = await service.rpc(fonction as never, args as never);
	expect(error, `${fonction} : ${error?.message}`).toBeNull();
	return data as unknown as Resultat;
}

const contexte = (race: string, eleve: string, position: number) =>
	rpc('grand_prix_answer_context', { p_race_id: race, p_student_id: eleve, p_position: position });
const repondre = (race: string, eleve: string, position: number, juste: boolean) =>
	rpc('grand_prix_answer', {
		p_race_id: race,
		p_student_id: eleve,
		p_position: position,
		p_correct: juste
	});

/** Instance factice : la base la rend telle quelle, graine comprise (le serveur la retire) */
const instance = (position: number) => ({ marqueur: `question-${position}`, seed: 100 + position });

// ============================================================================
// TESTS
// ============================================================================

describe('Grand Prix : une réponse en deux appels', { timeout: 120_000 }, () => {
	let profId: string;
	let prof: Client;
	let eleve: Client;
	let anon: Client;
	let eleves: string[] = [];
	let codeSuivant = 0;
	const courses: string[] = [];

	/** Course partie (individuelle), ses questions, ses deux premiers cavaliers */
	async function course(options: { longueur: number; partie?: boolean }): Promise<string> {
		const classe = (await TestData.class().withName('Classe Grand Prix deux appels').create()).id;
		const membres = await service
			.from('class_members')
			.insert(
				eleves.slice(0, 2).map((e) => ({ class_id: classe, student_id: e, status: 'active' }))
			);
		expect(membres.error, 'décor : membres').toBeNull();

		const { data, error } = await service
			.from('grand_prix_races')
			.insert({
				teacher_id: profId,
				class_id: classe,
				title: 'Automatismes',
				join_code: `ZY${'ABCDEFGH'[codeSuivant++]}2`,
				format: 'solo',
				team_count: 8,
				strides_per_rider: options.longueur,
				stumble_seconds: 0,
				question_count: QUESTIONS
			})
			.select('id')
			.single();
		expect(error, `décor : course ${error?.message}`).toBeNull();
		const id = (data as { id: string }).id;
		courses.push(id);

		const ecuries = await service
			.from('grand_prix_teams')
			.insert(
				Array.from({ length: 8 }, (_, i) => ({ race_id: id, teacher_id: profId, team_index: i }))
			);
		expect(ecuries.error, 'décor : écuries').toBeNull();
		const questions = await service.from('grand_prix_questions').insert(
			Array.from({ length: QUESTIONS }, (_, position) => ({
				race_id: id,
				position,
				template_id: MODELE_ID,
				seed: 100 + position,
				category_key: 'decor',
				instance: instance(position)
			}))
		);
		expect(questions.error, `décor : questions ${questions.error?.message}`).toBeNull();

		for (const e of eleves.slice(0, 2)) {
			const r = await rpc('grand_prix_join', { p_race_id: id, p_student_id: e, p_names: NOMS });
			expect(r.outcome, 'décor : rejoindre').toBe('joined');
		}
		if (options.partie !== false) {
			const r = await rpc('grand_prix_start', { p_race_id: id, p_teacher_id: profId });
			expect(r.outcome, 'décor : départ').toBe('started');
		}
		return id;
	}

	beforeAll(async () => {
		await cleanupAllTestData();
		const p = await TestData.profile().withRole('teacher').create();
		profId = p.id;
		const profils = [];
		for (let i = 0; i < 3; i++) profils.push(await TestData.profile().withRole('student').create());
		eleves = profils.map((e) => e.id);
		prof = await createAuthenticatedClient(p.email);
		eleve = await createAuthenticatedClient(profils[0].email);
		anon = createClient<Database>(URL_LOCALE, CLE_ANON, {
			auth: { persistSession: false, autoRefreshToken: false }
		});

		// Vrai modèle (copie figée sous tests/fixtures) : la base refuse un modèle sans variation
		const fill = JSON.parse(
			readFileSync('tests/fixtures/relecture/entiers/142.json', 'utf-8')
		).template;
		await service.from('question_templates').delete().eq('id', MODELE_ID);
		const modele = await service.from('question_templates').insert({
			id: MODELE_ID,
			type: 'fill_in_blanks',
			title: 'Modèle ZZ Grand Prix deux appels',
			level: 1,
			grades: ['6'],
			status: 'draft',
			variations: fill.variations
		});
		expect(modele.error, `décor : modèle ${modele.error?.message}`).toBeNull();
	}, 120_000);

	afterAll(async () => {
		if (courses.length > 0) await service.from('grand_prix_races').delete().in('id', courses);
		await cleanupAllTestData();
		await service.from('question_templates').delete().eq('id', MODELE_ID);
	});

	// ===========================================================================
	// 1. Réservée au serveur
	// ===========================================================================

	it('aucun client ne peut lire le contexte d’une réponse (42501)', async () => {
		const id = await course({ longueur: 5 });
		for (const [nom, cl] of [
			['prof', prof],
			['élève', eleve],
			['anon', anon]
		] as const) {
			const { data, error } = await cl.rpc(
				'grand_prix_answer_context' as never,
				{ p_race_id: id, p_student_id: eleves[0], p_position: 0 } as never
			);
			expect(error?.code, `${nom}`).toBe('42501');
			expect(data, `${nom}`).toBeNull();
		}
	});

	// ===========================================================================
	// 2. Contexte d'une réponse
	// ===========================================================================

	it('contexte : rang du cavalier, course, question à corriger', async () => {
		const id = await course({ longueur: 5 });
		const c = await contexte(id, eleves[0], 0);
		expect(c).toEqual({
			outcome: 'ok',
			next_position: 0,
			race: {
				id,
				teacher_id: profId,
				status: 'running',
				format: 'solo',
				question_count: QUESTIONS,
				winner_team: null
			},
			question: { template_id: MODELE_ID, instance: instance(0) }
		});
	});

	it('contexte : ni cavalier ni course inconnue → not_found, sans rien de la course', async () => {
		const id = await course({ longueur: 5 });
		expect(await contexte(id, eleves[2], 0)).toEqual({ outcome: 'not_found' });
		expect(await contexte(id, profId, 0)).toEqual({ outcome: 'not_found' });
		expect(await contexte('00000000-0000-0000-0000-000000000000', eleves[0], 0)).toEqual({
			outcome: 'not_found'
		});
	});

	it('contexte : aucune question hors du rang du cavalier, ni avant le départ, ni après la fin', async () => {
		const lobby = await course({ longueur: 5, partie: false });
		const avant = await contexte(lobby, eleves[0], 0);
		expect(avant).toMatchObject({ outcome: 'ok', race: { status: 'lobby' }, question: null });

		const id = await course({ longueur: 1 });
		const loin = await contexte(id, eleves[0], 1);
		expect(loin).toMatchObject({ outcome: 'ok', next_position: 0, question: null });

		expect((await repondre(id, eleves[0], 0, true)).finished).toBe(true);
		const apres = await contexte(id, eleves[1], 0);
		expect(apres).toMatchObject({ outcome: 'ok', race: { status: 'finished' }, question: null });
		expect((apres.race as { winner_team: number | null }).winner_team).not.toBeNull();
	});

	it('contexte : au-delà des questions tirées, la liste reprend au début', async () => {
		const id = await course({ longueur: 50 });
		for (let p = 0; p < QUESTIONS; p++) {
			expect((await repondre(id, eleves[0], p, true)).outcome).toBe('recorded');
		}
		const c = await contexte(id, eleves[0], QUESTIONS);
		expect(c).toMatchObject({
			outcome: 'ok',
			next_position: QUESTIONS,
			question: { template_id: MODELE_ID, instance: instance(0) }
		});
	});

	// ===========================================================================
	// 3. La réponse rend la suite
	// ===========================================================================

	it('réponse : rend la question suivante, tours compris, sans classement', async () => {
		const id = await course({ longueur: 50 });
		const juste = await repondre(id, eleves[0], 0, true);
		expect(juste).toMatchObject({ outcome: 'recorded', next_position: 1, finished: false });
		expect(juste.next_instance).toEqual(instance(1));
		expect(juste.standings ?? null).toBeNull();

		const faux = await repondre(id, eleves[0], 1, false);
		expect(faux.next_instance).toEqual(instance(2));
		const tour = await repondre(id, eleves[0], 2, true);
		expect(tour.next_instance).toEqual(instance(0));

		// Refus et double envoi : rien de la suite
		const double = await repondre(id, eleves[0], 0, true);
		expect(double.outcome).toBe('duplicate');
		expect('next_instance' in double).toBe(false);
	});

	it('arrivée : classement et compteurs du cavalier, plus de question', async () => {
		const id = await course({ longueur: 2 });
		expect((await repondre(id, eleves[1], 0, true)).finished).toBe(false);
		await repondre(id, eleves[0], 0, false);
		await repondre(id, eleves[0], 1, true);
		const fin = await repondre(id, eleves[0], 2, true);
		expect(fin).toMatchObject({
			outcome: 'recorded',
			finished: true,
			correct_count: 2,
			wrong_count: 1
		});
		expect(fin.next_instance ?? null).toBeNull();

		const { data: ecuries } = await service
			.from('grand_prix_teams')
			.select('team_index, strides, finish_line')
			.eq('race_id', id)
			.order('team_index');
		expect(ecuries).toHaveLength(2);
		const rendues = [...(fin.standings as Array<{ team_index: number }>)].sort(
			(x, y) => x.team_index - y.team_index
		);
		expect(rendues).toEqual(ecuries);
		expect(rendues.find((s) => s.team_index === fin.team_index)).toMatchObject({ strides: 2 });
	});
});
