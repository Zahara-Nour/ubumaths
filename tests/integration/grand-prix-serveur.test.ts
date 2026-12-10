/**
 * Grand Prix de Phynances — le serveur (PR 2 du chantier `course-chevaux`)
 * ========================================================================
 *
 * Migration `20261210055258_grand_prix_serveur.sql`. Phase 0 validée par David
 * le 2026-12-10 (docs/wip/course-chevaux-progress.md). Question d'accès :
 * personne ne gagne de lecture ; les fonctions sont réservées au serveur.
 *
 * Ce que le fichier prouve :
 *   1. Les quatre fonctions refusent tout client (prof, élève, anon) : 42501.
 *   2. Rejoindre : membre ACTIF seulement, écurie la moins remplie, nom de
 *      course libre, place rendue à qui recharge ; ni le prof, ni après le
 *      départ, ni au-delà de 8 en individuelle.
 *   3. Départ : prof de la course, 2 cavaliers au moins, écuries vides
 *      retirées, lignes figées (écuries : longueur × cavaliers ; individuelle :
 *      longueur).
 *   4. Réponse : foulée, trébuchement, double envoi compté une fois, rang
 *      vérifié, foulées simultanées sans perte, UN seul vainqueur, rien après
 *      l'arrivée.
 *   5. Arrêter : plus grande part de piste parcourue.
 *   6. Une seule course non finie par classe.
 *   7. Lieu de trace `grand_prix` : le serveur l'écrit, l'élève non.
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

const NOMS = [
	'Comète Pifométrique',
	'Gidouille Volante',
	'Éclair de Sandomir',
	'Trotteur Polonais',
	'Phynance Folle',
	'Galop d’Achras',
	'Tempête de Zéros',
	'Sabot d’Or',
	'Crinière Logique',
	'Fer à Quatre',
	'Pégase Décimal',
	'Flèche de Pologne'
];

/** Signes d'un code de course (ni I, O, 0, 1) */
const SIGNES = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';

/** n-ième code de course, tous différents */
function code(n: number): string {
	return [3, 2, 1, 0]
		.map((k) => SIGNES[Math.floor(n / SIGNES.length ** k) % SIGNES.length])
		.join('');
}

// ============================================================================
// HELPERS
// ============================================================================

async function rpc(fonction: string, args: Record<string, unknown>): Promise<Resultat> {
	const { data, error } = await service.rpc(fonction as never, args as never);
	expect(error, `${fonction} : ${error?.message}`).toBeNull();
	return data as unknown as Resultat;
}

const rejoindre = (race: string, eleve: string, noms: string[] = NOMS) =>
	rpc('grand_prix_join', { p_race_id: race, p_student_id: eleve, p_names: noms });
const depart = (race: string, prof: string) =>
	rpc('grand_prix_start', { p_race_id: race, p_teacher_id: prof });
const repondre = (race: string, eleve: string, position: number, juste: boolean) =>
	rpc('grand_prix_answer', {
		p_race_id: race,
		p_student_id: eleve,
		p_position: position,
		p_correct: juste
	});
const arreter = (race: string, prof: string) =>
	rpc('grand_prix_stop', { p_race_id: race, p_teacher_id: prof });

// ============================================================================
// TESTS
// ============================================================================

describe('Grand Prix : fonctions du serveur', { timeout: 120_000 }, () => {
	let profId: string;
	let prof: Client;
	let eleve: Client;
	let anon: Client;
	let eleves: string[] = [];
	let archiveId: string;
	let codeSuivant = 0;
	const courses: string[] = [];

	/** Classe neuve de `n` élèves actifs (les premiers de `eleves`) */
	async function classeDe(n: number): Promise<string> {
		const id = (await TestData.class().withName('Classe Grand Prix serveur').create()).id;
		const membres = await service
			.from('class_members')
			.insert([
				...eleves.slice(0, n).map((e) => ({ class_id: id, student_id: e, status: 'active' })),
				{ class_id: id, student_id: archiveId, status: 'archived' }
			]);
		expect(membres.error, 'décor : membres').toBeNull();
		return id;
	}

	/** Course au lobby, écuries créées comme le fera le serveur */
	async function course(options: {
		classe: string;
		format?: 'teams' | 'solo';
		ecuries?: number;
		longueur?: number;
		trebuchement?: number;
	}): Promise<string> {
		const format = options.format ?? 'teams';
		const ecuries = options.ecuries ?? (format === 'solo' ? 8 : 2);
		const { data, error } = await service
			.from('grand_prix_races')
			.insert({
				teacher_id: profId,
				class_id: options.classe,
				title: 'Automatismes',
				join_code: code(codeSuivant++),
				format,
				team_count: ecuries,
				strides_per_rider: options.longueur ?? 2,
				stumble_seconds: options.trebuchement ?? 0,
				question_count: 10
			})
			.select('id')
			.single();
		expect(error, `décor : course ${error?.message}`).toBeNull();
		const id = (data as { id: string }).id;
		courses.push(id);
		const lignes = Array.from({ length: ecuries }, (_, i) => ({
			race_id: id,
			teacher_id: profId,
			team_index: i
		}));
		const ins = await service.from('grand_prix_teams').insert(lignes);
		expect(ins.error, 'décor : écuries').toBeNull();
		return id;
	}

	async function finir(id: string): Promise<void> {
		const now = new Date().toISOString();
		await service
			.from('grand_prix_races')
			.update({ status: 'finished', started_at: now, finished_at: now })
			.eq('id', id)
			.neq('status', 'finished');
	}

	async function ecurie(race: string, index: number) {
		const { data } = await service
			.from('grand_prix_teams')
			.select('strides, finish_line')
			.eq('race_id', race)
			.eq('team_index', index)
			.maybeSingle();
		return data;
	}

	beforeAll(async () => {
		await cleanupAllTestData();
		const p = await TestData.profile().withRole('teacher').create();
		profId = p.id;
		const profils = [];
		for (let i = 0; i < 10; i++)
			profils.push(await TestData.profile().withRole('student').create());
		eleves = profils.map((e) => e.id);
		archiveId = (await TestData.profile().withRole('student').create()).id;
		prof = await createAuthenticatedClient(p.email);
		eleve = await createAuthenticatedClient(profils[0].email);
		anon = createClient<Database>(URL_LOCALE, CLE_ANON, {
			auth: { persistSession: false, autoRefreshToken: false }
		});
	}, 120_000);

	afterAll(async () => {
		if (courses.length > 0) await service.from('grand_prix_races').delete().in('id', courses);
		await cleanupAllTestData();
	});

	// ===========================================================================
	// 1. Réservées au serveur
	// ===========================================================================

	it('aucun client ne peut appeler les fonctions (42501)', async () => {
		const id = '00000000-0000-0000-0000-000000000000';
		const appels: Array<[string, Record<string, unknown>]> = [
			['grand_prix_join', { p_race_id: id, p_student_id: id, p_names: ['X'] }],
			['grand_prix_start', { p_race_id: id, p_teacher_id: id }],
			['grand_prix_answer', { p_race_id: id, p_student_id: id, p_position: 0, p_correct: true }],
			['grand_prix_stop', { p_race_id: id, p_teacher_id: id }]
		];
		for (const [nom, cl] of [
			['prof', prof],
			['élève', eleve],
			['anon', anon]
		] as const) {
			for (const [fonction, args] of appels) {
				const { error } = await cl.rpc(fonction as never, args as never);
				expect(error?.code, `${nom} → ${fonction}`).toBe('42501');
			}
		}
	});

	// ===========================================================================
	// 2. Rejoindre
	// ===========================================================================

	it('écuries : chacun dans la moins remplie, un nom libre, sa place rendue au rechargement', async () => {
		const id = await course({ classe: await classeDe(5), ecuries: 2 });
		const places: number[] = [];
		for (const e of eleves.slice(0, 5)) {
			const r = await rejoindre(id, e);
			expect(r.outcome).toBe('joined');
			places.push(r.team_index as number);
		}
		expect(places.filter((p) => p === 0).length).toBeGreaterThanOrEqual(2);
		expect(places.filter((p) => p === 1).length).toBeGreaterThanOrEqual(2);

		const { data: cavaliers } = await service
			.from('grand_prix_riders')
			.select('race_name')
			.eq('race_id', id);
		expect(new Set(cavaliers?.map((c) => c.race_name)).size).toBe(5);

		const encore = await rejoindre(id, eleves[0]);
		expect(encore.outcome).toBe('already');
		expect(encore.team_index).toBe(places[0]);
		const { count } = await service
			.from('grand_prix_riders')
			.select('*', { count: 'exact', head: true })
			.eq('race_id', id);
		expect(count).toBe(5);
	});

	it('refus : hors classe, membre archivé, prof, plus de nom libre', async () => {
		const id = await course({ classe: await classeDe(3) });
		expect((await rejoindre(id, eleves[5])).outcome).toBe('not_member');
		expect((await rejoindre(id, archiveId)).outcome).toBe('not_member');
		expect((await rejoindre(id, profId)).outcome).toBe('teacher');
		expect((await rejoindre(id, eleves[0], ['Unique'])).outcome).toBe('joined');
		expect((await rejoindre(id, eleves[1], ['Unique'])).outcome).toBe('no_name');
		expect((await rejoindre('00000000-0000-0000-0000-000000000000', eleves[0])).outcome).toBe(
			'not_found'
		);
	});

	it('individuelle : un couloir chacun, 8 au plus', async () => {
		const id = await course({ classe: await classeDe(10), format: 'solo' });
		const couloirs: number[] = [];
		for (const e of eleves.slice(0, 8)) {
			const r = await rejoindre(id, e);
			expect(r.outcome).toBe('joined');
			couloirs.push(r.team_index as number);
		}
		expect(new Set(couloirs).size).toBe(8);
		expect((await rejoindre(id, eleves[8])).outcome).toBe('full');
	});

	// ===========================================================================
	// 3. Départ
	// ===========================================================================

	it('départ : prof seul, 2 cavaliers au moins, écuries vides retirées, lignes figées', async () => {
		const id = await course({ classe: await classeDe(5), ecuries: 4, longueur: 3 });
		expect((await rejoindre(id, eleves[0])).outcome).toBe('joined');
		expect((await depart(id, profId)).outcome).toBe('too_few');
		for (const e of eleves.slice(1, 3)) expect((await rejoindre(id, e)).outcome).toBe('joined');

		expect((await depart(id, eleves[0])).outcome).toBe('not_found');
		const r = await depart(id, profId);
		expect(r.outcome).toBe('started');

		const { data: ecuries } = await service
			.from('grand_prix_teams')
			.select('team_index, finish_line')
			.eq('race_id', id);
		// 3 cavaliers pour 4 écuries : une écurie vide retirée, une ligne à 3 par cavalier
		expect(ecuries).toHaveLength(3);
		expect(ecuries?.every((e) => e.finish_line === 3)).toBe(true);

		const { data: race } = await service
			.from('grand_prix_races')
			.select('status, started_at')
			.eq('id', id)
			.single();
		expect(race?.status).toBe('running');
		expect(race?.started_at).not.toBeNull();

		expect((await depart(id, profId)).outcome).toBe('not_lobby');
		expect((await rejoindre(id, eleves[3])).outcome).toBe('started');
		// Un cavalier inscrit qui recharge garde sa place, même en course
		expect((await rejoindre(id, eleves[0])).outcome).toBe('already');
	});

	it('écuries inégales : ligne = longueur × cavaliers de l’écurie', async () => {
		const id = await course({ classe: await classeDe(5), ecuries: 2, longueur: 4 });
		for (const e of eleves.slice(0, 5)) await rejoindre(id, e);
		await depart(id, profId);
		const lignes = [(await ecurie(id, 0))?.finish_line, (await ecurie(id, 1))?.finish_line];
		expect(lignes.sort((x, y) => (x ?? 0) - (y ?? 0))).toEqual([8, 12]);
	});

	it('individuelle : ligne = longueur, couloirs vides retirés', async () => {
		const id = await course({ classe: await classeDe(3), format: 'solo', longueur: 10 });
		for (const e of eleves.slice(0, 3)) await rejoindre(id, e);
		await depart(id, profId);
		const { data } = await service.from('grand_prix_teams').select('finish_line').eq('race_id', id);
		expect(data?.map((t) => t.finish_line)).toEqual([10, 10, 10]);
	});

	// ===========================================================================
	// 4. Réponse
	// ===========================================================================

	it('juste : une foulée ; double envoi compté une fois ; mauvais rang refusé', async () => {
		const id = await course({ classe: await classeDe(2), longueur: 5 });
		const a = await rejoindre(id, eleves[0]);
		await rejoindre(id, eleves[1]);
		expect((await repondre(id, eleves[0], 0, true)).outcome).toBe('not_started');
		await depart(id, profId);

		const r = await repondre(id, eleves[0], 0, true);
		expect(r).toMatchObject({ outcome: 'recorded', strides: 1, next_position: 1, finished: false });
		expect(typeof r.response_ms).toBe('number');

		expect((await repondre(id, eleves[0], 0, true)).outcome).toBe('duplicate');
		expect((await repondre(id, eleves[0], 5, true)).outcome).toBe('wrong_position');
		expect((await ecurie(id, a.team_index as number))?.strides).toBe(1);

		const { data: cavalier } = await service
			.from('grand_prix_riders')
			.select('next_position, correct_count, wrong_count')
			.eq('race_id', id)
			.eq('student_id', eleves[0])
			.single();
		expect(cavalier).toEqual({ next_position: 1, correct_count: 1, wrong_count: 0 });
		expect((await repondre(id, eleves[5], 0, true)).outcome).toBe('not_rider');
	});

	it('faux : trébuchement, réponse refusée pendant, acceptée après', async () => {
		const id = await course({ classe: await classeDe(2), trebuchement: 1 });
		await rejoindre(id, eleves[0]);
		await rejoindre(id, eleves[1]);
		await depart(id, profId);

		const r = await repondre(id, eleves[0], 0, false);
		expect(r.outcome).toBe('recorded');
		expect(r.stumbled_until).not.toBeNull();
		expect(r.strides).toBe(0);
		expect((await repondre(id, eleves[0], 1, true)).outcome).toBe('stumbling');
		await new Promise((res) => setTimeout(res, 1_100));
		expect((await repondre(id, eleves[0], 1, true)).outcome).toBe('recorded');
	});

	it('réponses simultanées : aucune foulée perdue', async () => {
		const equipes = await course({ classe: await classeDe(8), ecuries: 2, longueur: 50 });
		for (const e of eleves.slice(0, 8)) await rejoindre(equipes, e);
		await depart(equipes, profId);
		// 8 cavaliers × 3 réponses, toutes lancées en même temps, dans deux écuries
		await Promise.all(
			eleves
				.slice(0, 8)
				.flatMap((e) => [0, 1, 2].map((p) => repondre(equipes, e, p, true).catch(() => null)))
		);
		const total =
			((await ecurie(equipes, 0))?.strides ?? 0) + ((await ecurie(equipes, 1))?.strides ?? 0);
		// Chaque cavalier ne répond qu'à SA question en cours : au moins 8 foulées,
		// et exactement le nombre de réponses acceptées
		const { data: cavaliers } = await service
			.from('grand_prix_riders')
			.select('correct_count')
			.eq('race_id', equipes);
		const acceptees = (cavaliers ?? []).reduce((s, c) => s + c.correct_count, 0);
		expect(acceptees).toBeGreaterThanOrEqual(8);
		expect(total).toBe(acceptees);
	});

	it('arrivée : un seul vainqueur, plus rien après la ligne', async () => {
		const id = await course({ classe: await classeDe(6), format: 'solo', longueur: 1 });
		for (const e of eleves.slice(0, 6)) await rejoindre(id, e);
		await depart(id, profId);

		const resultats = await Promise.all(eleves.slice(0, 6).map((e) => repondre(id, e, 0, true)));
		const gagnants = resultats.filter((r) => r.outcome === 'recorded' && r.finished === true);
		expect(gagnants).toHaveLength(1);
		const autres = resultats.filter((r) => r !== gagnants[0]);
		expect(autres.every((r) => r.outcome === 'finished')).toBe(true);

		const { data: race } = await service
			.from('grand_prix_races')
			.select('status, winner_team, finished_at')
			.eq('id', id)
			.single();
		expect(race?.status).toBe('finished');
		expect(race?.winner_team).toBe(gagnants[0].team_index);
		expect(race?.finished_at).not.toBeNull();
	});

	// ===========================================================================
	// 5. Arrêter
	// ===========================================================================

	it('arrêter : gagne la plus grande part de piste, pas le plus de foulées', async () => {
		const id = await course({ classe: await classeDe(5), ecuries: 2, longueur: 5 });
		const places = new Map<string, number>();
		for (const e of eleves.slice(0, 5)) {
			places.set(e, (await rejoindre(id, e)).team_index as number);
		}
		expect((await arreter(id, profId)).outcome).toBe('not_running');
		await depart(id, profId);

		// Grande écurie (3 cavaliers, ligne 15) : 4 foulées = 27 % ;
		// petite (2 cavaliers, ligne 10) : 3 foulées = 30 % → la petite gagne
		const parEcurie = [0, 1].map((i) => eleves.slice(0, 5).filter((e) => places.get(e) === i));
		const grande = parEcurie[0].length === 3 ? 0 : 1;
		const petite = 1 - grande;
		const donner = async (membres: string[], n: number) => {
			const rangs = new Map<string, number>();
			for (let k = 0; k < n; k++) {
				const e = membres[k % membres.length];
				const p = rangs.get(e) ?? 0;
				expect((await repondre(id, e, p, true)).outcome).toBe('recorded');
				rangs.set(e, p + 1);
			}
		};
		await donner(parEcurie[grande], 4);
		await donner(parEcurie[petite], 3);

		expect((await arreter(id, eleves[0])).outcome).toBe('not_found');
		const r = await arreter(id, profId);
		expect(r).toEqual({ outcome: 'stopped', winner_team: petite });
		expect((await repondre(id, eleves[0], 9, true)).outcome).toBe('finished');
	});

	it('arrêter sans aucune foulée : pas de vainqueur', async () => {
		const id = await course({ classe: await classeDe(2) });
		for (const e of eleves.slice(0, 2)) await rejoindre(id, e);
		await depart(id, profId);
		expect(await arreter(id, profId)).toEqual({ outcome: 'stopped', winner_team: null });
	});

	// ===========================================================================
	// 6. Une course non finie par classe
	// ===========================================================================

	it('une seule course non finie par classe ; une course finie la libère', async () => {
		const classe = await classeDe(2);
		const premiere = await course({ classe });
		const seconde = await service.from('grand_prix_races').insert({
			teacher_id: profId,
			class_id: classe,
			title: 'Seconde',
			join_code: 'Z9ZZ',
			team_count: 2,
			strides_per_rider: 2,
			question_count: 5
		});
		expect(seconde.error?.code).toBe('23505');
		await finir(premiere);
		await course({ classe });
	});

	// ===========================================================================
	// 7. Lieu de trace `grand_prix`
	// ===========================================================================

	it('trace `grand_prix` : le serveur l’écrit, l’élève non', async () => {
		const { data: modele } = await service
			.from('question_templates')
			.insert({
				type: 'fill_in_blanks',
				title: 'Grand Prix trace',
				level: 1,
				grades: ['6'],
				status: 'draft',
				variations: [
					{ statement: 'Combien font $$2+2$$ ? ____', blanks: [{ expectedAnswer: '4' }] }
				]
			})
			.select('id')
			.single();
		const modeleId = (modele as { id: string }).id;
		const trace = {
			student_id: eleves[0],
			template_id: modeleId,
			success: true,
			source: 'auto',
			place: 'grand_prix'
		};
		const parEleve = await eleve.from('skill_attempts').insert(trace);
		expect(parEleve.error?.code).toBe('42501');
		const parServeur = await service.from('skill_attempts').insert(trace).select('id');
		expect(parServeur.error).toBeNull();
		await service
			.from('skill_attempts')
			.delete()
			.in(
				'id',
				(parServeur.data ?? []).map((t) => t.id)
			);
		await service.from('question_templates').delete().eq('id', modeleId);
	});
});
