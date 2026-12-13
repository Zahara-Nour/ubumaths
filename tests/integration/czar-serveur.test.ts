/**
 * Bataille contre le Czar — les fonctions du serveur (PR 2 du chantier `boss`)
 * ==========================================================================
 *
 * Migration `20261213113628_czar_base.sql`. ADR 0056 ; phase 0 validée par
 * David le 2026-12-13 (docs/wip/boss-progress.md § Phase 0 de la PR 2), avec
 * Q1 (rejoindre en cours), Q2 (un élève suffit), Q3 (2 s de tolérance après le
 * sablier), Q4 (une seule partie ouverte par classe, tous jeux confondus).
 *
 * Ce que le fichier prouve :
 *   1. Les fonctions refusent tout client (prof, élève, anon) : 42501.
 *   2. Rejoindre : membre ACTIF seulement, ni le prof ; aussi en cours de
 *      bataille (PV inchangés) ; jamais après la fin ; place rendue.
 *   3. Départ : prof de la bataille, 1 élève suffit, PV = longueur × inscrits,
 *      heure de fin = départ + durée ; un second départ est refusé.
 *   4. Répondre : juste −1 PV, faux 0 PV et 3 s d'attente, double envoi
 *      compté une fois, rang vérifié, coups simultanés sans perte, victoire à
 *      0 PV et plus rien après ; réussite par question sans nom.
 *   5. Sablier : 2 s de tolérance ; au-delà, défaite à la première demande
 *      (réponse ou relecture `czar_settle`).
 *   6. Arrêter : défaite s'il reste des PV ; rien à arrêter au lobby ni après.
 *   7. Signaler : question en cours sautée (ni coup ni erreur), un rapport par
 *      question au nom du prof, rien pendant l'attente.
 *   8. Une seule partie ouverte par classe, Grand Prix et bataille confondus.
 *   9. Lieu de trace `czar` : le serveur l'écrit, l'élève non.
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

/** Signes d'un code (ni I, O, 0, 1) */
const SIGNES = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';

const QUESTIONS = 3;

const RAPPORT = {
	p_title: 'Bataille contre le Czar : question signalée — Somme',
	p_description: 'Question signalée en pleine bataille.\nModèle : Somme\nGraine : 42',
	p_context: { source: 'czar', templateId: 'x', seed: 42 }
};

// ============================================================================
// HELPERS
// ============================================================================

/** n-ième code, préfixe « CZ » propre à ce fichier */
function code(n: number): string {
	return `CZ${SIGNES[Math.floor(n / SIGNES.length) % SIGNES.length]}${SIGNES[n % SIGNES.length]}`;
}

async function rpc(fonction: string, args: Record<string, unknown>): Promise<Resultat> {
	const { data, error } = await service.rpc(fonction as never, args as never);
	expect(error, `${fonction} : ${error?.message}`).toBeNull();
	return data as unknown as Resultat;
}

const rejoindre = (bataille: string, eleve: string) =>
	rpc('czar_join', { p_battle_id: bataille, p_student_id: eleve });
const depart = (bataille: string, prof: string) =>
	rpc('czar_start', { p_battle_id: bataille, p_teacher_id: prof });
const repondre = (bataille: string, eleve: string, position: number, juste: boolean) =>
	rpc('czar_answer', {
		p_battle_id: bataille,
		p_student_id: eleve,
		p_position: position,
		p_correct: juste
	});
const arreter = (bataille: string, prof: string) =>
	rpc('czar_stop', { p_battle_id: bataille, p_teacher_id: prof });
const relire = (bataille: string) => rpc('czar_settle', { p_battle_id: bataille });
const signaler = (bataille: string, eleve: string, position: number) =>
	rpc('czar_flag', {
		p_battle_id: bataille,
		p_student_id: eleve,
		p_position: position,
		...RAPPORT
	});

// ============================================================================
// TESTS
// ============================================================================

describe('Bataille contre le Czar : fonctions du serveur', { timeout: 120_000 }, () => {
	let profId: string;
	let autreProfId: string;
	let prof: Client;
	let eleve: Client;
	let anon: Client;
	let eleves: string[] = [];
	let archiveId: string;
	let modeleId: string;
	let codeSuivant = 0;
	const batailles: string[] = [];
	const courses: string[] = [];
	const rapports: string[] = [];

	/** Classe neuve de `n` élèves actifs (les premiers de `eleves`) et un archivé */
	async function classeDe(n: number): Promise<string> {
		const id = (await TestData.class().withName('Classe Czar serveur').create()).id;
		const membres = await service
			.from('class_members')
			.insert([
				...eleves.slice(0, n).map((e) => ({ class_id: id, student_id: e, status: 'active' })),
				{ class_id: id, student_id: archiveId, status: 'archived' }
			]);
		expect(membres.error, 'décor : membres').toBeNull();
		return id;
	}

	/** Bataille au lobby, questions tirées comme le fera le serveur */
	async function bataille(options: {
		classe: string;
		longueur?: number;
		attente?: number;
		duree?: number;
	}): Promise<string> {
		const { data, error } = await service
			.from('czar_battles')
			.insert({
				teacher_id: profId,
				class_id: options.classe,
				title: 'Automatismes',
				join_code: code(codeSuivant++),
				hits_per_student: options.longueur ?? 2,
				duration_seconds: options.duree ?? 480,
				wait_seconds: options.attente ?? 0,
				question_count: QUESTIONS
			})
			.select('id')
			.single();
		expect(error, `décor : bataille ${error?.message}`).toBeNull();
		const id = (data as { id: string }).id;
		batailles.push(id);
		const questions = await service.from('czar_questions').insert(
			Array.from({ length: QUESTIONS }, (_, position) => ({
				battle_id: id,
				position,
				template_id: modeleId,
				seed: 40 + position,
				category_key: modeleId
			}))
		);
		expect(questions.error, 'décor : questions').toBeNull();
		return id;
	}

	/** Bataille partie avec les `n` premiers élèves */
	async function bataillePartie(
		n: number,
		options: { longueur?: number; attente?: number } = {}
	): Promise<string> {
		const id = await bataille({ classe: await classeDe(n), ...options });
		for (const e of eleves.slice(0, n)) expect((await rejoindre(id, e)).outcome).toBe('joined');
		expect((await depart(id, profId)).outcome).toBe('started');
		return id;
	}

	async function etat(id: string) {
		const { data } = await service
			.from('czar_battles')
			.select('status, hp, max_hp, outcome, started_at, ends_at, finished_at')
			.eq('id', id)
			.single();
		return data;
	}

	async function combattant(id: string, e: string) {
		const { data } = await service
			.from('czar_fighters')
			.select('next_position, hit_count, wrong_count, waiting_until')
			.eq('battle_id', id)
			.eq('student_id', e)
			.single();
		return data;
	}

	/** Recule l'heure de fin : le sablier est vide depuis `secondes` */
	async function sablierVideDepuis(id: string, secondes: number): Promise<void> {
		const debut = new Date(Date.now() - 600_000).toISOString();
		const fin = new Date(Date.now() - secondes * 1000).toISOString();
		const { error } = await service
			.from('czar_battles')
			.update({ started_at: debut, ends_at: fin })
			.eq('id', id);
		expect(error, `décor : sablier ${error?.message}`).toBeNull();
	}

	beforeAll(async () => {
		await cleanupAllTestData();
		const p = await TestData.profile().withRole('teacher').create();
		profId = p.id;
		const profils = [];
		for (let i = 0; i < 8; i++) profils.push(await TestData.profile().withRole('student').create());
		eleves = profils.map((e) => e.id);
		archiveId = (await TestData.profile().withRole('student').create()).id;
		// Mono-professeur : pas d'autre prof ; un élève en tient lieu
		autreProfId = archiveId;
		prof = await createAuthenticatedClient(p.email);
		eleve = await createAuthenticatedClient(profils[0].email);
		anon = createClient<Database>(URL_LOCALE, CLE_ANON, {
			auth: { persistSession: false, autoRefreshToken: false }
		});
		const { data: modele, error } = await service
			.from('question_templates')
			.insert({
				type: 'fill_in_blanks',
				title: 'Czar serveur ZZ',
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
		if (batailles.length > 0) await service.from('czar_battles').delete().in('id', batailles);
		if (courses.length > 0) await service.from('grand_prix_races').delete().in('id', courses);
		if (rapports.length > 0) await service.from('bug_reports').delete().in('id', rapports);
		if (modeleId) await service.from('question_templates').delete().eq('id', modeleId);
		await cleanupAllTestData();
	});

	// ===========================================================================
	// 1. Réservées au serveur
	// ===========================================================================

	it('aucun client ne peut appeler les fonctions (42501)', async () => {
		const id = '00000000-0000-0000-0000-000000000000';
		const appels: Array<[string, Record<string, unknown>]> = [
			['czar_join', { p_battle_id: id, p_student_id: id }],
			['czar_start', { p_battle_id: id, p_teacher_id: id }],
			['czar_answer', { p_battle_id: id, p_student_id: id, p_position: 0, p_correct: true }],
			['czar_stop', { p_battle_id: id, p_teacher_id: id }],
			['czar_settle', { p_battle_id: id }],
			['czar_lock_settled', { p_battle_id: id }],
			['czar_flag', { p_battle_id: id, p_student_id: id, p_position: 0, ...RAPPORT }]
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

	it('rejoindre : membre actif inscrit, place rendue au rechargement', async () => {
		const id = await bataille({ classe: await classeDe(3) });
		expect(await rejoindre(id, eleves[0])).toMatchObject({ outcome: 'joined', fighters: 1 });
		expect(await rejoindre(id, eleves[1])).toMatchObject({ outcome: 'joined', fighters: 2 });
		expect((await rejoindre(id, eleves[0])).outcome).toBe('already');
		const { count } = await service
			.from('czar_fighters')
			.select('*', { count: 'exact', head: true })
			.eq('battle_id', id);
		expect(count).toBe(2);
	});

	it('rejoindre : refus hors classe, membre archivé, prof, bataille inconnue', async () => {
		const id = await bataille({ classe: await classeDe(2) });
		expect((await rejoindre(id, eleves[5])).outcome).toBe('not_member');
		expect((await rejoindre(id, archiveId)).outcome).toBe('not_member');
		expect((await rejoindre(id, profId)).outcome).toBe('teacher');
		expect((await rejoindre('00000000-0000-0000-0000-000000000000', eleves[0])).outcome).toBe(
			'not_found'
		);
	});

	it('Q1 : rejoindre en cours de bataille, PV inchangés ; jamais après la fin', async () => {
		// Classe de 4, deux élèves au départ
		const id = await bataille({ classe: await classeDe(4), longueur: 3 });
		for (const e of eleves.slice(0, 2)) await rejoindre(id, e);
		await depart(id, profId);
		expect((await etat(id))?.hp).toBe(6);
		const r = await rejoindre(id, eleves[2]);
		expect(r.outcome).toBe('joined');
		expect(await etat(id)).toMatchObject({ hp: 6, max_hp: 6 });
		// Le retardataire porte des coups comme les autres
		expect((await repondre(id, eleves[2], 0, true)).hp).toBe(5);

		await arreter(id, profId);
		expect((await rejoindre(id, eleves[3])).outcome).toBe('finished');
		// Un inscrit qui recharge retrouve sa place, même après la fin
		expect((await rejoindre(id, eleves[0])).outcome).toBe('already');
	});

	// ===========================================================================
	// 3. Départ
	// ===========================================================================

	it('départ : PV = longueur × inscrits, heure de fin = départ + durée', async () => {
		const id = await bataille({ classe: await classeDe(4), longueur: 5, duree: 480 });
		for (const e of eleves.slice(0, 3)) await rejoindre(id, e);
		expect((await depart(id, autreProfId)).outcome).toBe('not_found');
		const r = await depart(id, profId);
		expect(r).toMatchObject({ outcome: 'started', max_hp: 15 });
		const e = await etat(id);
		expect(e).toMatchObject({ status: 'running', hp: 15, max_hp: 15 });
		const duree =
			new Date(e?.ends_at as string).getTime() - new Date(e?.started_at as string).getTime();
		expect(duree).toBe(480_000);
		// Second départ : refusé, rien ne change
		expect((await depart(id, profId)).outcome).toBe('not_lobby');
		expect((await etat(id))?.hp).toBe(15);
	});

	it('Q2 : un seul élève suffit ; personne, refus', async () => {
		const vide = await bataille({ classe: await classeDe(1) });
		expect((await depart(vide, profId)).outcome).toBe('too_few');
		expect((await etat(vide))?.status).toBe('lobby');
		await rejoindre(vide, eleves[0]);
		expect(await depart(vide, profId)).toMatchObject({ outcome: 'started', max_hp: 2 });
	});

	// ===========================================================================
	// 4. Répondre
	// ===========================================================================

	it('juste : −1 PV ; double envoi compté une fois ; mauvais rang refusé', async () => {
		const id = await bataillePartie(2, { longueur: 5 });
		const r = await repondre(id, eleves[0], 0, true);
		expect(r).toMatchObject({ outcome: 'recorded', hp: 9, max_hp: 10, next_position: 1 });
		expect((await repondre(id, eleves[0], 0, true)).outcome).toBe('duplicate');
		expect((await repondre(id, eleves[0], 5, true)).outcome).toBe('wrong_position');
		expect((await etat(id))?.hp).toBe(9);
		expect(await combattant(id, eleves[0])).toMatchObject({ hit_count: 1, wrong_count: 0 });
	});

	it('faux : aucun PV rendu, attente, réponse refusée pendant, acceptée après', async () => {
		const id = await bataillePartie(1, { longueur: 5, attente: 1 });
		await repondre(id, eleves[0], 0, true);
		const faux = await repondre(id, eleves[0], 1, false);
		expect(faux).toMatchObject({ outcome: 'recorded', hp: 4 });
		expect(faux.waiting_until).toBeTruthy();
		expect((await repondre(id, eleves[0], 2, true)).outcome).toBe('waiting');
		await new Promise((r) => setTimeout(r, 1_200));
		expect((await repondre(id, eleves[0], 2, true)).hp).toBe(3);
		expect(await combattant(id, eleves[0])).toMatchObject({ hit_count: 2, wrong_count: 1 });
	});

	it('rang ou verdict absent : refus, rien compté', async () => {
		const id = await bataillePartie(1, { longueur: 5 });
		const sansRang = await rpc('czar_answer', {
			p_battle_id: id,
			p_student_id: eleves[0],
			p_position: null,
			p_correct: true
		});
		expect(sansRang.outcome).toBe('invalid');
		const sansVerdict = await rpc('czar_answer', {
			p_battle_id: id,
			p_student_id: eleves[0],
			p_position: 0,
			p_correct: null
		});
		expect(sansVerdict.outcome).toBe('invalid');
		const signalSansRang = await rpc('czar_flag', {
			p_battle_id: id,
			p_student_id: eleves[0],
			p_position: null,
			...RAPPORT
		});
		expect(signalSansRang.outcome).toBe('invalid');
		expect((await etat(id))?.hp).toBe(5);
		expect(await combattant(id, eleves[0])).toMatchObject({
			next_position: 0,
			hit_count: 0,
			wrong_count: 0
		});
	});

	it('réponse avant le départ, ou d’un non-inscrit : refus', async () => {
		const id = await bataille({ classe: await classeDe(2) });
		await rejoindre(id, eleves[0]);
		expect((await repondre(id, eleves[0], 0, true)).outcome).toBe('not_started');
		expect((await repondre(id, eleves[1], 0, true)).outcome).toBe('not_fighter');
	});

	it('coups simultanés : aucun PV perdu', async () => {
		const id = await bataillePartie(8, { longueur: 10 });
		const resultats = await Promise.all(
			eleves.slice(0, 8).flatMap((e) => [0, 1, 2].map((p) => repondre(id, e, p, true)))
		);
		// Aucun appel en erreur (rpc l'aurait signalé) ; seulement des issues prévues
		for (const r of resultats) expect(['recorded', 'wrong_position']).toContain(r.outcome);
		const { data } = await service.from('czar_fighters').select('hit_count').eq('battle_id', id);
		const coups = (data ?? []).reduce((s, c) => s + c.hit_count, 0);
		expect(coups).toBeGreaterThanOrEqual(8);
		expect((await etat(id))?.hp).toBe(80 - coups);
	});

	it('victoire : le coup qui fait tomber le Czar à 0 finit la bataille ; plus rien après', async () => {
		const id = await bataillePartie(2, { longueur: 1 });
		await repondre(id, eleves[0], 0, true);
		const dernier = await repondre(id, eleves[1], 0, true);
		expect(dernier).toMatchObject({
			outcome: 'recorded',
			hp: 0,
			finished: true,
			result: 'victory'
		});
		expect(await etat(id)).toMatchObject({ status: 'finished', hp: 0, outcome: 'victory' });
		const apres = await repondre(id, eleves[0], 1, true);
		expect(apres).toMatchObject({ outcome: 'finished', result: 'victory' });
		expect(await combattant(id, eleves[0])).toMatchObject({ hit_count: 1 });
	});

	it('réussite par question, sans nom ; les tours bouclent sur les questions tirées', async () => {
		const id = await bataillePartie(2, { longueur: 20 });
		await repondre(id, eleves[0], 0, true);
		await repondre(id, eleves[1], 0, false);
		// Rang 3 = question 0 au tour suivant
		await repondre(id, eleves[0], 1, true);
		await repondre(id, eleves[0], 2, true);
		await repondre(id, eleves[0], 3, false);
		const { data } = await service
			.from('czar_questions')
			.select('position, correct_count, wrong_count')
			.eq('battle_id', id)
			.order('position');
		expect(data).toEqual([
			{ position: 0, correct_count: 1, wrong_count: 2 },
			{ position: 1, correct_count: 1, wrong_count: 0 },
			{ position: 2, correct_count: 1, wrong_count: 0 }
		]);
	});

	// ===========================================================================
	// 5. Sablier
	// ===========================================================================

	it('Q3 : réponse arrivée 1 s après la fin du sablier : le coup compte', async () => {
		const id = await bataillePartie(1, { longueur: 5 });
		await sablierVideDepuis(id, 0.5);
		expect(await repondre(id, eleves[0], 0, true)).toMatchObject({ outcome: 'recorded', hp: 4 });
		expect((await etat(id))?.status).toBe('running');
	});

	it('sablier vide depuis plus de 2 s : défaite à la première réponse, rien compté', async () => {
		const id = await bataillePartie(1, { longueur: 5 });
		await sablierVideDepuis(id, 3);
		const r = await repondre(id, eleves[0], 0, true);
		expect(r).toMatchObject({ outcome: 'finished', result: 'defeat' });
		const e = await etat(id);
		expect(e).toMatchObject({ status: 'finished', hp: 5, outcome: 'defeat' });
		// L'heure de fin est celle du sablier, pas celle de la demande
		expect(new Date(e?.finished_at as string).getTime()).toBe(
			new Date(e?.ends_at as string).getTime()
		);
		expect(await combattant(id, eleves[0])).toMatchObject({ hit_count: 0, next_position: 0 });
	});

	it('relecture (`czar_settle`) : termine une bataille au sablier vide, sans réponse', async () => {
		const id = await bataillePartie(1, { longueur: 5 });
		expect(await relire(id)).toMatchObject({ outcome: 'running', hp: 5, max_hp: 5 });
		await sablierVideDepuis(id, 3);
		expect(await relire(id)).toMatchObject({ outcome: 'finished', result: 'defeat', hp: 5 });
		expect((await etat(id))?.status).toBe('finished');
		expect((await relire('00000000-0000-0000-0000-000000000000')).outcome).toBe('not_found');
	});

	// ===========================================================================
	// 6. Arrêter
	// ===========================================================================

	it('arrêter : défaite s’il reste des PV ; au lobby ou déjà finie, rien ne change', async () => {
		const lobby = await bataille({ classe: await classeDe(1) });
		expect((await arreter(lobby, profId)).outcome).toBe('not_running');

		const id = await bataillePartie(2, { longueur: 5 });
		await repondre(id, eleves[0], 0, true);
		expect((await arreter(id, autreProfId)).outcome).toBe('not_found');
		expect(await arreter(id, profId)).toMatchObject({
			outcome: 'stopped',
			hp: 9,
			result: 'defeat'
		});
		expect(await etat(id)).toMatchObject({ status: 'finished', hp: 9, outcome: 'defeat' });
		expect((await arreter(id, profId)).outcome).toBe('not_running');
	});

	it('arrêt pendant les 2 s de tolérance : fin datée du sablier', async () => {
		const id = await bataillePartie(1, { longueur: 5 });
		await sablierVideDepuis(id, 0.5);
		expect((await arreter(id, profId)).outcome).toBe('stopped');
		const e = await etat(id);
		expect(new Date(e?.finished_at as string).getTime()).toBe(
			new Date(e?.ends_at as string).getTime()
		);
	});

	it('victoire pendant les 2 s de tolérance : fin datée du sablier', async () => {
		const id = await bataillePartie(1, { longueur: 1 });
		await sablierVideDepuis(id, 0.5);
		expect(await repondre(id, eleves[0], 0, true)).toMatchObject({ result: 'victory', hp: 0 });
		const e = await etat(id);
		expect(new Date(e?.finished_at as string).getTime()).toBe(
			new Date(e?.ends_at as string).getTime()
		);
	});

	// ===========================================================================
	// 7. Signaler
	// ===========================================================================

	it('signaler la question en cours : sautée, ni coup ni erreur, rapport au nom du prof', async () => {
		const id = await bataillePartie(2, { longueur: 5 });
		const r = await signaler(id, eleves[0], 0);
		expect(r).toMatchObject({
			outcome: 'flagged',
			new: true,
			skipped: true,
			next_position: 1,
			question_flags: 1,
			battle_flags: 1
		});
		expect(await combattant(id, eleves[0])).toMatchObject({
			next_position: 1,
			hit_count: 0,
			wrong_count: 0
		});
		expect((await etat(id))?.hp).toBe(10);

		await signaler(id, eleves[1], 0);
		const { data: q } = await service
			.from('czar_questions')
			.select('bug_report_id')
			.eq('battle_id', id)
			.eq('position', 0)
			.single();
		const rapportId = q?.bug_report_id as string;
		expect(rapportId).toBeTruthy();
		rapports.push(rapportId);
		const { data: rapport } = await service
			.from('bug_reports')
			.select('user_id, category, title')
			.eq('id', rapportId)
			.single();
		expect(rapport).toEqual({
			user_id: profId,
			category: 'content',
			title: `${RAPPORT.p_title} (2 élèves)`
		});
	});

	it('signaler : question passée signalée sans saut ; rang non atteint refusé ; pas pendant l’attente', async () => {
		const id = await bataillePartie(1, { longueur: 5, attente: 30 });
		await repondre(id, eleves[0], 0, false);
		expect((await signaler(id, eleves[0], 2)).outcome).toBe('wrong_position');
		expect((await signaler(id, eleves[0], 1)).outcome).toBe('waiting');
		expect(await signaler(id, eleves[0], 0)).toMatchObject({ outcome: 'flagged', skipped: false });
		expect((await combattant(id, eleves[0]))?.next_position).toBe(1);
	});

	// ===========================================================================
	// 8. Une seule partie ouverte par classe, tous jeux confondus (Q4)
	// ===========================================================================

	it('Q4 : une seule partie ouverte par classe, Grand Prix et bataille confondus', async () => {
		const classe = await classeDe(1);
		const id = await bataille({ classe });
		// Seconde bataille non finie dans la même classe : refusée
		const seconde = await service.from('czar_battles').insert({
			teacher_id: profId,
			class_id: classe,
			title: 'Doublon',
			join_code: code(codeSuivant++),
			hits_per_student: 5,
			duration_seconds: 480,
			question_count: 3
		});
		expect(seconde.error?.code).toBe('23505');

		const course = {
			teacher_id: profId,
			class_id: classe,
			title: 'Grand Prix',
			join_code: code(codeSuivant++),
			team_count: 2,
			strides_per_rider: 5,
			question_count: 3
		};
		const gp = await service.from('grand_prix_races').insert(course).select('id');
		expect(gp.error?.code).toBe('23P01');

		// La bataille finie libère la classe pour un Grand Prix…
		await rejoindre(id, eleves[0]);
		await depart(id, profId);
		await arreter(id, profId);
		const gpOk = await service.from('grand_prix_races').insert(course).select('id').single();
		expect(gpOk.error).toBeNull();
		const gpId = (gpOk.data as { id: string }).id;
		courses.push(gpId);

		// … et un Grand Prix ouvert bloque une bataille
		const bloquee = await service.from('czar_battles').insert({
			teacher_id: profId,
			class_id: classe,
			title: 'Bloquée',
			join_code: code(codeSuivant++),
			hits_per_student: 5,
			duration_seconds: 480,
			question_count: 3
		});
		expect(bloquee.error?.code).toBe('23P01');
	});

	it('Q4 : une bataille au sablier vide que personne n’a relue ne bloque pas la classe', async () => {
		const classe = await classeDe(1);
		const id = await bataille({ classe });
		await rejoindre(id, eleves[0]);
		await depart(id, profId);
		await sablierVideDepuis(id, 3);
		// Personne n'a relu : la bataille est encore « en cours » en base
		expect((await etat(id))?.status).toBe('running');
		const gp = await service
			.from('grand_prix_races')
			.insert({
				teacher_id: profId,
				class_id: classe,
				title: 'Grand Prix',
				join_code: code(codeSuivant++),
				team_count: 2,
				strides_per_rider: 5,
				question_count: 3
			})
			.select('id')
			.single();
		expect(gp.error).toBeNull();
		courses.push((gp.data as { id: string }).id);
		expect(await etat(id)).toMatchObject({ status: 'finished', outcome: 'defeat' });
		// Puis le Grand Prix fini, une nouvelle bataille passe aussi après une victoire
		await service
			.from('grand_prix_races')
			.update({
				status: 'finished',
				started_at: new Date().toISOString(),
				finished_at: new Date().toISOString()
			})
			.eq('id', (gp.data as { id: string }).id);
		const autre = await bataille({ classe });
		await rejoindre(autre, eleves[0]);
		await depart(autre, profId);
		await sablierVideDepuis(autre, 3);
		const encore = await bataille({ classe });
		expect((await etat(autre))?.status).toBe('finished');
		expect(encore).toBeTruthy();
	});

	it('Q4 : une bataille finie en victoire libère la classe', async () => {
		const classe = await classeDe(1);
		const id = await bataille({ classe, longueur: 1 });
		await rejoindre(id, eleves[0]);
		await depart(id, profId);
		expect((await repondre(id, eleves[0], 0, true)).result).toBe('victory');
		expect(await bataille({ classe })).toBeTruthy();
	});

	it('seul un prof lance une bataille (23514)', async () => {
		const { error } = await service.from('czar_battles').insert({
			teacher_id: eleves[0],
			class_id: await classeDe(1),
			title: 'Pas un prof',
			join_code: code(codeSuivant++),
			hits_per_student: 5,
			duration_seconds: 480,
			question_count: 3
		});
		expect(error?.code).toBe('23514');
	});

	// ===========================================================================
	// 9. Lieu de trace `czar`
	// ===========================================================================

	it('trace `czar` : le serveur l’écrit, l’élève non', async () => {
		const trace = {
			student_id: eleves[0],
			template_id: modeleId,
			success: true,
			source: 'auto',
			place: 'czar'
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
	});
});
