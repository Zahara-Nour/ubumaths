/**
 * Grand Prix de Phynances — parcours complet du module serveur (PR 2)
 * ===================================================================
 *
 * `src/lib/server/grand-prix/race.ts` sur la pile de test, avec un vrai modèle
 * publié et la vraie correction : lancer → rejoindre → départ → répondre (juste,
 * faux, double envoi) → arrivée → bilans → abandon. Les annonces sont
 * enregistrées par un faux annonceur (le canal lui-même est prouvé par la PR 1).
 *
 * Ce que le fichier prouve, en plus de `grand-prix-serveur.test.ts` :
 *   - les questions sont tirées par tours (MIN_RACE_QUESTIONS au moins), réponses attendues
 *     JAMAIS envoyées à l'élève avant sa réponse ;
 *   - une classe qui a déjà une course non finie y est renvoyée ;
 *   - le verdict est celui du SERVEUR ; une réponse fausse montre la correction ;
 *   - chaque réponse laisse une trace au lieu `grand_prix` ;
 *   - les annonces ne portent jamais un identifiant d'élève ;
 *   - le tableau du prof ne porte jamais un identifiant d'élève (PR 3) ;
 *   - la réussite de chaque question (justes / fausses, sans nom) est comptée,
 *     tours compris, et montrée au seul prof de la course FINIE (PR 3) ;
 *   - signaler (chantier grand-prix, PR B) : rapport composé par le serveur au
 *     nom du prof, question en cours sautée, compteur annoncé sans identifiant.
 *
 * @vitest-environment node
 */
import { readFileSync } from 'node:fs';
import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import type { SupabaseClient } from '@supabase/supabase-js';
import {
	createServiceRoleClient,
	cleanupAllTestData
} from '../helpers/database/trigger-test-helpers';
import { createAuthenticatedClient } from '../helpers/database/supabase-client';
import { TestData } from '../helpers/database/test-data-factory';
import type { Database } from '#lib/types/database.ts';
import type { QuestionInstance } from '#lib/questions/types.ts';
import {
	abandonRace,
	answerQuestion,
	flagQuestion,
	GrandPrixError,
	joinRace,
	launchRace,
	readRaceBoard,
	readRaceQuestions,
	readRiderState,
	startRace,
	type RaceActors
} from '#lib/server/grand-prix/race.ts';
import type { RaceAnnouncer } from '#lib/server/grand-prix/announce.ts';
import { MIN_RACE_QUESTIONS } from '#lib/grand-prix/rules.ts';
import { toPublicQuestion } from '#lib/questions/public-question.ts';

// ============================================================================
// TYPES
// ============================================================================

type Client = SupabaseClient<Database>;
type Person = { id: string; client: Client; role: 'teacher' | 'student' };
interface Annonce {
	raceId: string;
	event: string;
	payload: unknown;
}

// ============================================================================
// CONSTANTS
// ============================================================================

const service = createServiceRoleClient();
const FILL_ID = '0a11f0e0-0000-4000-8000-00000000f701';
/** Brouillon : ne part jamais chez les élèves (garde `status = 'published'`) */
const DRAFT_ID = '0a11f0e0-0000-4000-8000-00000000f7b0';
/** Clés qui, présentes dans ce que reçoit l'élève avant de répondre, laisseraient tricher */
const FORBIDDEN_KEYS = [
	'expectedAnswer',
	'expectedAnswerLatex',
	'seed',
	'templateId',
	'template_id'
];

// ============================================================================
// HELPERS
// ============================================================================

const annonces: Annonce[] = [];
const announce: RaceAnnouncer = async (raceId, event, payload) => {
	annonces.push({ raceId, event, payload });
};

function actors(who: Person): RaceActors {
	return { userClient: who.client, service, userId: who.id, role: who.role, announce };
}

async function person(role: 'teacher' | 'student'): Promise<Person> {
	const profile = await TestData.profile().withRole(role).create();
	return { id: profile.id, client: await createAuthenticatedClient(profile.email), role };
}

async function storedInstance(raceId: string, position: number): Promise<QuestionInstance> {
	const { data } = await service
		.from('grand_prix_questions')
		.select('instance, position')
		.eq('race_id', raceId)
		.eq('position', position)
		.single();
	return data?.instance as unknown as QuestionInstance;
}

async function rightValues(raceId: string, position: number): Promise<string[]> {
	const instance = await storedInstance(raceId, position);
	return (instance.blanks ?? []).map((b) => b.expectedAnswer);
}

/** Version publique d'une question figée, au rang où le cavalier la reçoit */
function toPublicQuestionOf(instance: QuestionInstance, position: number) {
	const { seed: _seed, ...rest } = instance;
	return toPublicQuestion(rest as QuestionInstance, { position, delaySeconds: 0 });
}

function forbiddenKeysIn(value: unknown): string[] {
	const text = JSON.stringify(value);
	return FORBIDDEN_KEYS.filter((key) => text.includes(`"${key}"`));
}

async function erreur(promesse: Promise<unknown>): Promise<GrandPrixError> {
	try {
		await promesse;
	} catch (e) {
		if (e instanceof GrandPrixError) return e;
		throw e;
	}
	throw new Error('aucune erreur levée');
}

// ============================================================================
// TESTS
// ============================================================================

describe('Grand Prix : parcours du module serveur', { timeout: 180_000 }, () => {
	let prof: Person;
	let a: Person;
	let b: Person;
	let horsClasse: Person;
	let classId: string;
	let seriesId: string;
	let raceId: string;
	let code: string;

	beforeAll(async () => {
		await cleanupAllTestData();
		prof = await person('teacher');
		a = await person('student');
		b = await person('student');
		horsClasse = await person('student');

		classId = (await TestData.class().withName('Classe Grand Prix parcours').create()).id;
		const membres = await service
			.from('class_members')
			.insert([a, b].map((e) => ({ class_id: classId, student_id: e.id, status: 'active' })));
		expect(membres.error, 'décor : membres').toBeNull();

		// Vrai modèle publié (copie figée sous tests/fixtures)
		const fill = JSON.parse(
			readFileSync('tests/fixtures/relecture/entiers/142.json', 'utf-8')
		).template;
		await service.from('question_templates').delete().eq('id', FILL_ID);
		const modele = await service.from('question_templates').insert({
			id: FILL_ID,
			type: 'fill_in_blanks',
			title: 'Moitié ZZ Grand Prix',
			level: 1,
			grades: ['6'],
			status: 'published',
			variations: fill.variations
		});
		expect(modele.error, 'décor : modèle').toBeNull();

		const serie = await service
			.from('series')
			.insert({
				title: 'Grand Prix ZZ',
				grade: '6',
				items: [{ templateId: FILL_ID, quantity: 3, delay: 20 }],
				created_by: prof.id
			})
			.select('id')
			.single();
		expect(serie.error, 'décor : série').toBeNull();
		seriesId = (serie.data as { id: string }).id;
	}, 180_000);

	afterAll(async () => {
		await service.from('grand_prix_races').delete().eq('class_id', classId);
		await service.from('skill_attempts').delete().eq('template_id', FILL_ID);
		await cleanupAllTestData();
		await service.from('question_templates').delete().eq('id', FILL_ID);
	});

	it('lancer : questions tirées par tours, une course par classe', async () => {
		const lance = await launchRace(actors(prof), {
			seriesId,
			classId,
			format: 'teams',
			teamCount: 2,
			length: 'short'
		});
		expect(lance.existing).toBe(false);
		expect(lance.joinCode).toMatch(/^[A-HJ-NP-Z2-9]{4}$/);
		raceId = lance.raceId;
		code = lance.joinCode;

		const { data: race } = await service
			.from('grand_prix_races')
			.select('question_count, strides_per_rider, team_count, status')
			.eq('id', raceId)
			.single();
		expect(race?.question_count).toBeGreaterThanOrEqual(MIN_RACE_QUESTIONS);
		expect(race).toMatchObject({ strides_per_rider: 3, team_count: 2, status: 'lobby' });

		const encore = await launchRace(actors(prof), {
			seriesId,
			classId,
			format: 'solo',
			teamCount: 2,
			length: 'long'
		});
		expect(encore).toEqual({ raceId, joinCode: code, existing: true });
	});

	it('lancer : refus pour un élève et une série inconnue', async () => {
		expect(
			(
				await erreur(
					launchRace(actors(a), {
						seriesId,
						classId,
						format: 'teams',
						teamCount: 2,
						length: 'short'
					})
				)
			).status
		).toBe(403);
		const autreClasse = (await TestData.class().withName('Classe vide').create()).id;
		expect(
			(
				await erreur(
					launchRace(actors(prof), {
						seriesId: '00000000-0000-4000-8000-000000000000',
						classId: autreClasse,
						format: 'teams',
						teamCount: 2,
						length: 'short'
					})
				)
			).status
		).toBe(404);
	});

	it('lancer depuis le panier : sans série liée, nommée « Ma série »', async () => {
		const classePanier = (await TestData.class().withName('Classe Grand Prix panier').create()).id;
		const lance = await launchRace(actors(prof), {
			items: [{ templateId: FILL_ID, quantity: 3, delay: 20 }],
			classId: classePanier,
			format: 'solo',
			teamCount: 2,
			length: 'short'
		});
		expect(lance.existing).toBe(false);
		const { data: race } = await service
			.from('grand_prix_races')
			.select('series_id, title, question_count, team_count')
			.eq('id', lance.raceId)
			.single();
		expect(race).toMatchObject({ series_id: null, title: 'Ma série', team_count: 8 });
		expect(race?.question_count).toBeGreaterThanOrEqual(MIN_RACE_QUESTIONS);
		// Aucune série créée pour le prof
		const { count } = await service
			.from('series')
			.select('*', { count: 'exact', head: true })
			.eq('created_by', prof.id);
		expect(count).toBe(1);
		await service.from('grand_prix_races').delete().eq('id', lance.raceId);
	});

	it('lancer depuis le panier : brouillon ou modèle inconnu écartés → 409, rien de créé', async () => {
		// Un vrai brouillon (même contenu que le modèle publié) : seule la garde
		// `status = 'published'` l'empêche de partir chez les élèves
		await service.from('question_templates').delete().eq('id', DRAFT_ID);
		const { data: publie } = await service
			.from('question_templates')
			.select('variations')
			.eq('id', FILL_ID)
			.single();
		const brouillon = await service.from('question_templates').insert({
			id: DRAFT_ID,
			type: 'fill_in_blanks',
			title: 'Brouillon ZZ Grand Prix',
			level: 1,
			grades: ['6'],
			status: 'draft',
			variations: publie?.variations ?? []
		});
		expect(brouillon.error, 'décor : brouillon').toBeNull();
		try {
			const classeVide = (await TestData.class().withName('Classe Grand Prix brouillon').create())
				.id;
			for (const templateId of [DRAFT_ID, '00000000-0000-4000-8000-0000000000f9']) {
				expect(
					(
						await erreur(
							launchRace(actors(prof), {
								items: [{ templateId, quantity: 3, delay: 20 }],
								classId: classeVide,
								format: 'teams',
								teamCount: 2,
								length: 'short'
							})
						)
					).status,
					templateId
				).toBe(409);
			}
			const { count } = await service
				.from('grand_prix_races')
				.select('*', { count: 'exact', head: true })
				.eq('class_id', classeVide);
			expect(count).toBe(0);
		} finally {
			await service.from('question_templates').delete().eq('id', DRAFT_ID);
		}
	});

	it('rejoindre : membres seulement, annonce sans identifiant', async () => {
		const ja = await joinRace(actors(a), code);
		const jb = await joinRace(actors(b), code);
		expect(ja.raceId).toBe(raceId);
		expect(new Set([ja.teamIndex, jb.teamIndex])).toEqual(new Set([0, 1]));
		expect((await joinRace(actors(a), code)).raceName).toBe(ja.raceName);

		const refus = await erreur(joinRace(actors(horsClasse), code));
		expect(refus.status).toBe(403);
		expect((await erreur(joinRace(actors(a), 'ZZZZ'))).status).toBe(404);

		const arrivees = annonces.filter((x) => x.event === 'rider_joined');
		expect(arrivees).toHaveLength(2);
		expect(JSON.stringify(arrivees)).not.toContain(a.id);
		expect(JSON.stringify(arrivees)).not.toContain(b.id);

		const etat = await readRiderState(actors(a), raceId);
		expect(etat).toMatchObject({ status: 'lobby', question: null, raceName: ja.raceName });
		expect((await erreur(readRiderState(actors(horsClasse), raceId))).status).toBe(404);
	});

	it("tableau : état de la course pour son prof, sans identifiant d'élève", async () => {
		const tableau = await readRaceBoard(actors(prof), raceId);
		expect(tableau).toMatchObject({
			raceId,
			status: 'lobby',
			format: 'teams',
			joinCode: code,
			className: 'Classe Grand Prix parcours',
			strideCount: 3,
			winnerTeam: null
		});
		expect(tableau.riders).toHaveLength(2);
		expect(tableau.teams.map((t) => t.teamIndex)).toEqual([0, 1]);
		expect(JSON.stringify(tableau)).not.toContain(a.id);
		expect(JSON.stringify(tableau)).not.toContain(b.id);
		expect(Object.keys(tableau.riders[0]).sort()).toEqual(['raceName', 'teamIndex']);

		// Mono-professeur : un seul compte prof possible ; un cavalier est refusé
		expect((await erreur(readRaceBoard(actors(a), raceId))).status).toBe(404);
	});

	it('départ : réservé au prof de la course', async () => {
		expect((await erreur(startRace(actors(a), raceId))).status).toBe(404);
		const parti = await startRace(actors(prof), raceId);
		expect(parti.teams).toEqual([
			{ teamIndex: 0, finishLine: 3 },
			{ teamIndex: 1, finishLine: 3 }
		]);
		expect(annonces.at(-1)?.event).toBe('started');
		// Trébuchement court pour la suite du test
		await service.from('grand_prix_races').update({ stumble_seconds: 0 }).eq('id', raceId);
	});

	it('répondre : verdict du serveur, correction si faux, double envoi, trace', async () => {
		const etat = await readRiderState(actors(a), raceId);
		expect(etat.question?.position).toBe(0);
		expect(forbiddenKeysIn(etat.question)).toEqual([]);

		const juste = await answerQuestion(actors(a), raceId, {
			position: 0,
			values: await rightValues(raceId, 0)
		});
		expect(juste).toMatchObject({ outcome: 'recorded', isCorrect: true, missed: null });
		if (juste.outcome !== 'recorded') throw new Error('attendu : recorded');
		expect(juste.next?.position).toBe(1);
		expect(forbiddenKeysIn(juste.next)).toEqual([]);
		expect(annonces.at(-1)).toMatchObject({ event: 'strides', payload: { strides: 1 } });

		const double = await answerQuestion(actors(a), raceId, {
			position: 0,
			values: await rightValues(raceId, 0)
		});
		expect(double.outcome).toBe('duplicate');

		const faux = await answerQuestion(actors(a), raceId, { position: 1, values: ['987654'] });
		if (faux.outcome !== 'recorded') throw new Error('attendu : recorded');
		expect(faux.isCorrect).toBe(false);
		// La correction de la question manquée, et elle seule
		expect(faux.missed?.instance.blanks?.[0].expectedAnswer).toBeTruthy();
		expect(faux.missed?.position).toBe(1);
		expect(forbiddenKeysIn(faux.next)).toEqual([]);

		const loin = await erreur(answerQuestion(actors(a), raceId, { position: 9, values: ['1'] }));
		expect(loin.status).toBe(409);
		expect(loin.details?.nextPosition).toBe(2);

		const { data: traces } = await service
			.from('skill_attempts')
			.select('success, place, source')
			.eq('student_id', a.id)
			.eq('template_id', FILL_ID);
		expect(traces).toHaveLength(2);
		expect(traces?.every((t) => t.place === 'grand_prix' && t.source === 'auto')).toBe(true);
		expect(traces?.map((t) => t.success).sort()).toEqual([false, true]);

		// Les questions et leur réussite : seulement une fois la course finie
		expect((await erreur(readRaceQuestions(actors(prof), raceId))).status).toBe(409);
	});

	it('tours : au-delà des questions tirées, la course reprend au début de la liste', async () => {
		const { data: race } = await service
			.from('grand_prix_races')
			.select('question_count')
			.eq('id', raceId)
			.single();
		const n = race?.question_count ?? 0;
		const avance = await service
			.from('grand_prix_riders')
			.update({ next_position: n })
			.eq('race_id', raceId)
			.eq('student_id', b.id)
			.select('next_position');
		expect(avance.data, 'décor : cavalier avancé').toEqual([{ next_position: n }]);

		const etat = await readRiderState(actors(b), raceId);
		const premiere = toPublicQuestionOf(await storedInstance(raceId, 0), n);
		expect(etat.question).toEqual(premiere);
		const r = await answerQuestion(actors(b), raceId, {
			position: n,
			values: await rightValues(raceId, 0)
		});
		expect(r).toMatchObject({ outcome: 'recorded', isCorrect: true });
	});

	it('signaler : rapport du serveur au nom du prof, question en cours sautée', async () => {
		const { data: cavalier } = await service
			.from('grand_prix_riders')
			.select('next_position')
			.eq('race_id', raceId)
			.eq('student_id', b.id)
			.single();
		const courant = cavalier?.next_position ?? 0;
		const avant = annonces.length;

		// Question passée (rang courant - 1 = question 0) : signalée, rien de sauté
		const passee = await flagQuestion(actors(b), raceId, courant - 1);
		expect(passee).toEqual({ skipped: false, next: null });
		// Question en cours : signalée et sautée, la suivante sans réponse attendue
		const sautee = await flagQuestion(actors(b), raceId, courant);
		expect(sautee.skipped).toBe(true);
		expect(sautee.next?.position).toBe(courant + 1);
		expect(forbiddenKeysIn(sautee.next)).toEqual([]);
		expect((await readRiderState(actors(b), raceId)).question?.position).toBe(courant + 1);

		// Rang non atteint : 400 ; pas cavalier : 404
		expect((await erreur(flagQuestion(actors(b), raceId, courant + 5))).status).toBe(400);
		expect((await erreur(flagQuestion(actors(horsClasse), raceId, 0))).status).toBe(404);

		// Annonces : un compteur, jamais un identifiant ni un rang
		const signalements = annonces.slice(avant).filter((x) => x.event === 'flagged');
		expect(signalements.map((x) => x.payload)).toEqual([{ flagCount: 1 }, { flagCount: 2 }]);
		expect(JSON.stringify(signalements)).not.toContain(b.id);
		expect((await readRaceBoard(actors(prof), raceId)).flagCount).toBe(2);

		// Le rapport de la question 0 : auteur le prof, graine de la ligne tirée
		const { data: ligne } = await service
			.from('grand_prix_questions')
			.select('seed, bug_report_id')
			.eq('race_id', raceId)
			.eq('position', 0)
			.single();
		const { data: rapport } = await service
			.from('bug_reports')
			.select('user_id, category, title, description, session_context')
			.eq('id', ligne?.bug_report_id ?? '')
			.single();
		expect(rapport?.user_id).toBe(prof.id);
		expect(rapport?.category).toBe('content');
		expect(rapport?.title).toMatch(/\(1 élève\)$/);
		expect(rapport?.description).toContain(`Graine : ${ligne?.seed}`);
		expect(rapport?.description).not.toContain(b.id);
		expect(rapport?.session_context).toMatchObject({ seed: ligne?.seed, flagCount: 1 });
		// L'élève ne lit pas le rapport
		const lu = await b.client
			.from('bug_reports')
			.select('id')
			.eq('id', ligne?.bug_report_id ?? '');
		expect(lu.data).toEqual([]);
	});

	it('arrivée : bilan du vainqueur, réponses refusées ensuite, bilan des autres', async () => {
		let position = 2;
		let fin = null;
		for (let i = 0; i < 2; i++) {
			const r = await answerQuestion(actors(a), raceId, {
				position,
				values: await rightValues(raceId, position)
			});
			if (r.outcome !== 'recorded') throw new Error('attendu : recorded');
			position++;
			fin = r;
		}
		expect(fin?.finished).toBe(true);
		expect(fin?.next).toBeNull();
		expect(fin?.summary).toMatchObject({ correctCount: 3, wrongCount: 1, place: 1 });

		const fini = annonces.find((x) => x.event === 'finished');
		expect(fini?.payload).toMatchObject({ stopped: false });

		const tard = await erreur(
			answerQuestion(actors(b), raceId, { position: 0, values: await rightValues(raceId, 0) })
		);
		expect(tard.status).toBe(409);
		const bilanB = await readRiderState(actors(b), raceId);
		expect(bilanB.summary).toMatchObject({ correctCount: 1, place: 2 });
		expect(bilanB.question).toBeNull();
	});

	it('questions : réussite comptée par question, tours compris, prof de la course seul', async () => {
		const questions = await readRaceQuestions(actors(prof), raceId);
		// A : 0 juste, 1 faux, 2 et 3 justes ; B : rang n (tour suivant) = question 0, juste
		expect(questions.map((q) => [q.position, q.correctCount, q.wrongCount])).toEqual([
			[0, 2, 0],
			[1, 0, 1],
			[2, 1, 0],
			[3, 1, 0]
		]);
		expect(questions[1].instance.blanks?.[0].expectedAnswer).toBeTruthy();
		// La graine ne quitte jamais le serveur
		expect(JSON.stringify(questions)).not.toContain('"seed"');
		expect(JSON.stringify(questions)).not.toContain(a.id);

		expect((await erreur(readRaceQuestions(actors(a), raceId))).status).toBe(404);
	});

	it('abandon : prof seul, la course disparaît, les traces restent', async () => {
		expect((await erreur(abandonRace(actors(a), raceId))).status).toBe(404);
		await abandonRace(actors(prof), raceId);
		expect(annonces.at(-1)).toMatchObject({ raceId, event: 'abandoned' });
		const { count } = await service
			.from('grand_prix_races')
			.select('*', { count: 'exact', head: true })
			.eq('id', raceId);
		expect(count).toBe(0);
		const { count: traces } = await service
			.from('skill_attempts')
			.select('*', { count: 'exact', head: true })
			.eq('student_id', a.id)
			.eq('place', 'grand_prix');
		expect(traces).toBe(4); // les 4 de A ; B en a 1 de plus, hors filtre
	});
});
