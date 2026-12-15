/**
 * Bataille contre le Czar — parcours complet du module serveur (PR 3 du chantier `boss`)
 * ======================================================================================
 *
 * `src/lib/server/czar/battle.ts` sur la pile de test, avec un vrai modèle publié
 * et la vraie correction : lancer → rejoindre → départ → répondre (juste, faux,
 * attente, double envoi) → signaler → victoire → bilans → questions difficiles ;
 * puis arrêt (défaite), sablier vide, abandon. Les annonces sont enregistrées par
 * un faux annonceur (le canal lui-même est prouvé par `czar-base.test.ts`).
 *
 * Phase 0 validée par David le 2026-12-13 (docs/wip/boss-progress.md § Phase 0
 * de la PR 3). Ce que le fichier prouve :
 *   - les questions sont tirées par tours (MIN_CZAR_QUESTIONS au moins), TOUTES
 *     écrites ; réponses attendues JAMAIS envoyées à l'élève avant sa réponse ;
 *   - une classe qui a déjà une bataille non finie y est renvoyée ; une seule
 *     partie ouverte par classe, Grand Prix compris, dans les deux sens (409 avec
 *     l'adresse de l'autre partie, jamais une 500) ;
 *   - rejoindre en cours de bataille est permis, PV inchangés ;
 *   - le verdict est celui du SERVEUR ; une réponse fausse montre la correction ;
 *   - le tableau et les annonces ne portent jamais un nom ni un identifiant
 *     d'élève (Q1) ; une erreur n'est jamais annoncée (Q2) ; la réponse de
 *     l'élève ne porte pas les PV (aucune barre de vie) ;
 *   - chaque réponse laisse une trace au lieu `czar` ;
 *   - le sablier vide termine la bataille à la relecture (élève comme prof).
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
	abandonBattle,
	answerBattleQuestion,
	CzarError,
	flagBattleQuestion,
	joinBattle,
	launchBattle,
	readBattleBoard,
	readBattleQuestions,
	readFighterState,
	startBattle,
	stopBattle,
	type CzarActors
} from '#lib/server/czar/battle.ts';
import type { CzarAnnouncer } from '#lib/server/czar/announce.ts';
import { MIN_CZAR_QUESTIONS } from '#lib/czar/rules.ts';
import { GrandPrixError, launchRace, type RaceActors } from '#lib/server/grand-prix/race.ts';

// ============================================================================
// TYPES
// ============================================================================

type Client = SupabaseClient<Database>;
type Person = { id: string; client: Client; role: 'teacher' | 'student' };
interface Annonce {
	battleId: string;
	event: string;
	payload: unknown;
}

// ============================================================================
// CONSTANTS
// ============================================================================

const service = createServiceRoleClient();
const FILL_ID = '0a11f0e0-0000-4000-8000-00000000c201';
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
const announce: CzarAnnouncer = async (battleId, event, payload) => {
	annonces.push({ battleId, event, payload });
};

function actors(who: Person): CzarActors {
	return { userClient: who.client, service, userId: who.id, role: who.role, announce };
}

function raceActors(who: Person): RaceActors {
	return {
		userClient: who.client,
		service,
		userId: who.id,
		role: who.role,
		announce: async () => {}
	};
}

async function person(role: 'teacher' | 'student'): Promise<Person> {
	const profile = await TestData.profile().withRole(role).create();
	return { id: profile.id, client: await createAuthenticatedClient(profile.email), role };
}

async function rightValues(battleId: string, position: number): Promise<string[]> {
	const { data: battle } = await service
		.from('czar_battles')
		.select('question_count')
		.eq('id', battleId)
		.single();
	const { data } = await service
		.from('czar_questions')
		.select('instance')
		.eq('battle_id', battleId)
		.eq('position', position % (battle?.question_count ?? 1))
		.single();
	const instance = data?.instance as unknown as QuestionInstance;
	return (instance.blanks ?? []).map((b) => b.expectedAnswer);
}

function forbiddenKeysIn(value: unknown): string[] {
	const text = JSON.stringify(value);
	return FORBIDDEN_KEYS.filter((key) => text.includes(`"${key}"`));
}

async function erreur(promesse: Promise<unknown>): Promise<CzarError> {
	try {
		await promesse;
	} catch (e) {
		if (e instanceof CzarError) return e;
		throw e;
	}
	throw new Error('aucune erreur levée');
}

/** Sablier vidé il y a 10 s (au-delà des 2 s de tolérance), bataille encore « en cours » en base */
async function viderSablier(battleId: string): Promise<void> {
	await service
		.from('czar_battles')
		.update({
			started_at: new Date(Date.now() - 5 * 60_000 - 10_000).toISOString(),
			ends_at: new Date(Date.now() - 10_000).toISOString()
		})
		.eq('id', battleId);
	const { data } = await service.from('czar_battles').select('status').eq('id', battleId).single();
	expect(data?.status, 'décor : sablier vide, pas encore relu').toBe('running');
}

/** Fin d'attente effacée : la question suivante se joue tout de suite */
async function finAttente(battleId: string, student: Person): Promise<void> {
	await service
		.from('czar_fighters')
		.update({ waiting_until: null })
		.eq('battle_id', battleId)
		.eq('student_id', student.id);
}

// ============================================================================
// TESTS
// ============================================================================

describe('Bataille contre le Czar : parcours du module serveur', { timeout: 180_000 }, () => {
	let prof: Person;
	let a: Person;
	let b: Person;
	let horsClasse: Person;
	/** De la classe, mais jamais inscrit à la bataille */
	let absent: Person;
	let classId: string;
	let seriesId: string;
	let battleId: string;
	let code: string;

	beforeAll(async () => {
		await cleanupAllTestData();
		prof = await person('teacher');
		a = await person('student');
		b = await person('student');
		horsClasse = await person('student');
		absent = await person('student');

		classId = (await TestData.class().withName('Classe Czar parcours').create()).id;
		const membres = await service
			.from('class_members')
			.insert(
				[a, b, absent].map((e) => ({ class_id: classId, student_id: e.id, status: 'active' }))
			);
		expect(membres.error, 'décor : membres').toBeNull();

		// Vrai modèle publié (copie figée sous tests/fixtures)
		const fill = JSON.parse(
			readFileSync('tests/fixtures/relecture/entiers/142.json', 'utf-8')
		).template;
		await service.from('question_templates').delete().eq('id', FILL_ID);
		const modele = await service.from('question_templates').insert({
			id: FILL_ID,
			type: 'fill_in_blanks',
			title: 'Moitié ZZ Czar',
			level: 1,
			grades: ['6'],
			status: 'published',
			variations: fill.variations
		});
		expect(modele.error, 'décor : modèle').toBeNull();

		const serie = await service
			.from('series')
			.insert({
				title: 'Czar ZZ',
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
		await service.from('czar_battles').delete().eq('teacher_id', prof.id);
		await service.from('grand_prix_races').delete().eq('teacher_id', prof.id);
		await service.from('skill_attempts').delete().eq('template_id', FILL_ID);
		await service.from('bug_reports').delete().eq('user_id', prof.id);
		await cleanupAllTestData();
		await service.from('question_templates').delete().eq('id', FILL_ID);
	});

	it('lancer : questions tirées par tours, toutes écrites ; une bataille par classe', async () => {
		const lance = await launchBattle(actors(prof), {
			seriesId,
			classId,
			length: 'normal',
			minutes: 8
		});
		expect(lance.existing).toBe(false);
		expect(lance.joinCode).toMatch(/^[A-HJ-NP-Z2-9]{4}$/);
		battleId = lance.battleId;
		code = lance.joinCode;

		const { data: battle } = await service
			.from('czar_battles')
			.select('question_count, hits_per_student, duration_seconds, wait_seconds, status, title')
			.eq('id', battleId)
			.single();
		expect(battle?.question_count).toBeGreaterThanOrEqual(MIN_CZAR_QUESTIONS);
		expect(battle).toMatchObject({
			hits_per_student: 5,
			duration_seconds: 480,
			wait_seconds: 3,
			status: 'lobby',
			title: 'Czar ZZ'
		});
		// TOUTES les questions : `czar_answer` boucle sur `position % question_count`
		const { count } = await service
			.from('czar_questions')
			.select('*', { count: 'exact', head: true })
			.eq('battle_id', battleId);
		expect(count).toBe(battle?.question_count);

		const encore = await launchBattle(actors(prof), {
			seriesId,
			classId,
			length: 'long',
			minutes: 12
		});
		expect(encore).toEqual({ battleId, joinCode: code, existing: true });
	});

	it('lancer : refus pour un élève, une série inconnue, une série sans question', async () => {
		expect(
			(await erreur(launchBattle(actors(a), { seriesId, classId, length: 'short', minutes: 5 })))
				.status
		).toBe(403);
		const autreClasse = (await TestData.class().withName('Classe Czar vide').create()).id;
		expect(
			(
				await erreur(
					launchBattle(actors(prof), {
						seriesId: '00000000-0000-4000-8000-000000000000',
						classId: autreClasse,
						length: 'short',
						minutes: 5
					})
				)
			).status
		).toBe(404);
		expect(
			(
				await erreur(
					launchBattle(actors(prof), {
						items: [{ templateId: '00000000-0000-4000-8000-0000000000f9', quantity: 3, delay: 20 }],
						classId: autreClasse,
						length: 'short',
						minutes: 5
					})
				)
			).status
		).toBe(409);
	});

	it('une seule partie par classe : bataille ouverte → Grand Prix refusé (409, adresse jointe)', async () => {
		let refus: unknown = null;
		try {
			await launchRace(raceActors(prof), {
				seriesId,
				classId,
				format: 'teams',
				teamCount: 2,
				length: 'short'
			});
		} catch (e) {
			refus = e;
		}
		expect(refus).toBeInstanceOf(GrandPrixError);
		expect((refus as GrandPrixError).status).toBe(409);
		expect((refus as GrandPrixError).details).toEqual({ openGame: { kind: 'czar', id: battleId } });
	});

	it('une seule partie par classe : Grand Prix ouvert → bataille refusée (409, adresse jointe)', async () => {
		const classeCourse = (await TestData.class().withName('Classe Czar course').create()).id;
		const course = await launchRace(raceActors(prof), {
			seriesId,
			classId: classeCourse,
			format: 'teams',
			teamCount: 2,
			length: 'short'
		});
		const refus = await erreur(
			launchBattle(actors(prof), { seriesId, classId: classeCourse, length: 'short', minutes: 5 })
		);
		expect(refus.status).toBe(409);
		expect(refus.details).toEqual({ openGame: { kind: 'grand_prix', id: course.raceId } });
		const { count } = await service
			.from('czar_battles')
			.select('*', { count: 'exact', head: true })
			.eq('class_id', classeCourse);
		expect(count).toBe(0);
	});

	it('rejoindre : membres seulement, annonce = un nombre', async () => {
		const ja = await joinBattle(actors(a), code);
		expect(ja).toEqual({ battleId, status: 'lobby' });
		// Onglet rouvert : même place, aucune annonce de plus
		expect(await joinBattle(actors(a), code)).toEqual({ battleId, status: 'lobby' });

		expect((await erreur(joinBattle(actors(horsClasse), code))).status).toBe(403);
		expect((await erreur(joinBattle(actors(prof), code))).status).toBe(403);
		expect((await erreur(joinBattle(actors(a), 'ZZZZ'))).status).toBe(404);

		const arrivees = annonces.filter((x) => x.event === 'fighter_joined');
		expect(arrivees).toEqual([{ battleId, event: 'fighter_joined', payload: { fighterCount: 1 } }]);

		const etat = await readFighterState(actors(a), battleId);
		expect(etat).toMatchObject({ status: 'lobby', question: null, summary: null });
		expect((await erreur(readFighterState(actors(horsClasse), battleId))).status).toBe(404);
	});

	it("tableau : des nombres pour son prof, jamais un nom ni un identifiant d'élève", async () => {
		const tableau = await readBattleBoard(actors(prof), battleId);
		expect(tableau).toMatchObject({
			battleId,
			status: 'lobby',
			joinCode: code,
			className: 'Classe Czar parcours',
			hitsPerStudent: 5,
			durationSeconds: 480,
			hp: null,
			maxHp: null,
			result: null,
			fighterCount: 1,
			flagCount: 0
		});
		expect(JSON.stringify(tableau)).not.toContain(a.id);
		expect((await erreur(readBattleBoard(actors(a), battleId))).status).toBe(404);
	});

	it('départ : réservé au prof ; PV = inscrits × longueur ; rejoindre en cours, PV inchangés', async () => {
		expect((await erreur(startBattle(actors(a), battleId))).status).toBe(404);
		const parti = await startBattle(actors(prof), battleId);
		expect(parti.maxHp).toBe(5);
		expect(Date.parse(parti.endsAt)).toBeGreaterThan(Date.now() + 7 * 60_000);
		expect(annonces.at(-1)).toMatchObject({ event: 'started', payload: parti });
		expect((await erreur(startBattle(actors(prof), battleId))).status).toBe(409);

		// Q1 de la PR 2 : b arrive en retard, il entre ; le Czar garde 5 PV
		expect(await joinBattle(actors(b), code)).toEqual({ battleId, status: 'running' });
		expect(annonces.at(-1)).toMatchObject({
			event: 'fighter_joined',
			payload: { fighterCount: 2 }
		});
		const tableau = await readBattleBoard(actors(prof), battleId);
		expect(tableau).toMatchObject({ status: 'running', hp: 5, maxHp: 5, fighterCount: 2 });
	});

	it('répondre : verdict du serveur, −1 PV annoncé ; erreur jamais annoncée ; attente ; double envoi', async () => {
		const etat = await readFighterState(actors(a), battleId);
		expect(etat.question?.position).toBe(0);
		expect(forbiddenKeysIn(etat.question)).toEqual([]);

		const juste = await answerBattleQuestion(actors(a), battleId, {
			position: 0,
			values: await rightValues(battleId, 0)
		});
		expect(juste).toMatchObject({ outcome: 'recorded', isCorrect: true, missed: null });
		if (juste.outcome !== 'recorded') throw new Error('attendu : recorded');
		expect(juste.next?.position).toBe(1);
		expect(forbiddenKeysIn(juste.next)).toEqual([]);
		// Aucune barre de vie sur le téléphone : les PV ne sont pas dans la réponse
		expect(JSON.stringify(juste)).not.toMatch(/"(hp|maxHp|max_hp)"/);
		expect(annonces.at(-1)).toEqual({ battleId, event: 'hit', payload: { hp: 4 } });

		const double = await answerBattleQuestion(actors(a), battleId, {
			position: 0,
			values: await rightValues(battleId, 0)
		});
		expect(double.outcome).toBe('duplicate');

		const avant = annonces.length;
		const faux = await answerBattleQuestion(actors(a), battleId, {
			position: 1,
			values: ['987654']
		});
		if (faux.outcome !== 'recorded') throw new Error('attendu : recorded');
		expect(faux.isCorrect).toBe(false);
		expect(faux.missed?.position).toBe(1);
		expect(faux.missed?.instance.blanks?.[0].expectedAnswer).toBeTruthy();
		expect(faux.waitingUntil).not.toBeNull();
		expect(forbiddenKeysIn(faux.next)).toEqual([]);
		// Q2 de la PR 3 : une erreur n'est jamais annoncée
		expect(annonces.length).toBe(avant);

		// Pendant l'attente : refusé, fin de l'attente jointe
		const attente = await erreur(
			answerBattleQuestion(actors(a), battleId, {
				position: 2,
				values: await rightValues(battleId, 2)
			})
		);
		expect(attente.status).toBe(409);
		expect(attente.details?.waitingUntil).toBe(faux.waitingUntil);

		const loin = await erreur(
			answerBattleQuestion(actors(a), battleId, { position: 9, values: ['1'] })
		);
		expect(loin.status).toBe(409);
		expect(loin.details?.nextPosition).toBe(2);

		// Trace au lieu `czar` pour chaque réponse comptée
		const { data: traces } = await service
			.from('skill_attempts')
			.select('success, place, source')
			.eq('student_id', a.id)
			.eq('template_id', FILL_ID);
		expect(traces?.map((t) => [t.place, t.source]).sort()).toEqual([
			['czar', 'auto'],
			['czar', 'auto']
		]);
		expect(traces?.map((t) => t.success).sort()).toEqual([false, true]);
	});

	it("signaler : question sautée, rapport au nom du prof, annonce d'un nombre", async () => {
		const etat = await readFighterState(actors(b), battleId);
		const position = etat.question?.position ?? -1;
		expect(position).toBe(0);
		const signale = await flagBattleQuestion(actors(b), battleId, position);
		expect(signale.skipped).toBe(true);
		expect(signale.next?.position).toBe(1);
		expect(forbiddenKeysIn(signale.next)).toEqual([]);
		expect(annonces.at(-1)).toEqual({ battleId, event: 'flagged', payload: { flagCount: 1 } });

		const { data: rapports } = await service
			.from('bug_reports')
			.select('user_id, title, session_context')
			.eq('user_id', prof.id);
		expect(rapports).toHaveLength(1);
		expect(rapports?.[0].title).toContain('Bataille contre le Czar');
		expect(rapports?.[0].session_context).toMatchObject({ source: 'czar', battleId });
		expect(JSON.stringify(rapports)).not.toContain(b.id);

		// Ni coup ni erreur pour b
		const tableau = await readBattleBoard(actors(prof), battleId);
		expect(tableau).toMatchObject({ hp: 4, flagCount: 1 });
	});

	it("pas inscrit (de la classe ou d'ailleurs) : ni réponse, ni signalement, ni état", async () => {
		for (const intrus of [absent, horsClasse]) {
			const values = await rightValues(battleId, 0);
			expect(
				(await erreur(answerBattleQuestion(actors(intrus), battleId, { position: 0, values })))
					.status
			).toBe(404);
			expect((await erreur(flagBattleQuestion(actors(intrus), battleId, 0))).status).toBe(404);
			expect((await erreur(readFighterState(actors(intrus), battleId))).status).toBe(404);
		}
		// Rien n'a bougé
		expect(await readBattleBoard(actors(prof), battleId)).toMatchObject({ hp: 4, flagCount: 1 });
	});

	it('victoire : le coup qui met le Czar à 0 finit la bataille ; bilans à chacun', async () => {
		// Le Czar à 1 PV : le prochain coup juste le fait tomber
		await service.from('czar_battles').update({ hp: 1 }).eq('id', battleId);
		await finAttente(battleId, a);

		const coup = await answerBattleQuestion(actors(a), battleId, {
			position: 2,
			values: await rightValues(battleId, 2)
		});
		expect(coup).toMatchObject({
			outcome: 'recorded',
			isCorrect: true,
			finished: true,
			next: null,
			summary: { hitCount: 2, wrongCount: 1, result: 'victory' }
		});
		expect(annonces.slice(-2)).toEqual([
			{ battleId, event: 'hit', payload: { hp: 0 } },
			{ battleId, event: 'finished', payload: { result: 'victory', hp: 0, stopped: false } }
		]);

		// Une réponse après la fin : rien n'est compté
		const apres = await erreur(
			answerBattleQuestion(actors(b), battleId, {
				position: 1,
				values: await rightValues(battleId, 1)
			})
		);
		expect(apres.status).toBe(409);
		expect(apres.details?.result).toBe('victory');

		// Chacun son bilan, jamais celui d'un autre
		expect((await readFighterState(actors(a), battleId)).summary).toEqual({
			hitCount: 2,
			wrongCount: 1,
			result: 'victory'
		});
		expect((await readFighterState(actors(b), battleId)).summary).toEqual({
			hitCount: 0,
			wrongCount: 0,
			result: 'victory'
		});
		expect((await erreur(stopBattle(actors(prof), battleId))).status).toBe(409);
	});

	it('questions difficiles : prof seul, bataille finie, réussite sans nom', async () => {
		const questions = await readBattleQuestions(actors(prof), battleId);
		expect(questions.map((q) => [q.position, q.correctCount, q.wrongCount])).toEqual([
			[0, 1, 0],
			[1, 0, 1],
			[2, 1, 0]
		]);
		expect(JSON.stringify(questions)).not.toContain('"seed"');
		expect(JSON.stringify(questions)).not.toContain(a.id);
		expect((await erreur(readBattleQuestions(actors(a), battleId))).status).toBe(404);
	});

	it('arrêter : défaite, PV restants annoncés', async () => {
		const deuxieme = await launchBattle(actors(prof), {
			seriesId,
			classId,
			length: 'short',
			minutes: 5
		});
		expect(deuxieme.existing).toBe(false);
		await joinBattle(actors(a), deuxieme.joinCode);
		expect((await erreur(stopBattle(actors(prof), deuxieme.battleId))).status).toBe(409);
		await startBattle(actors(prof), deuxieme.battleId);
		// Pas encore fini : pas de questions difficiles
		expect((await erreur(readBattleQuestions(actors(prof), deuxieme.battleId))).status).toBe(409);

		expect(await stopBattle(actors(prof), deuxieme.battleId)).toEqual({ result: 'defeat', hp: 3 });
		expect(annonces.at(-1)).toEqual({
			battleId: deuxieme.battleId,
			event: 'finished',
			payload: { result: 'defeat', hp: 3, stopped: true }
		});
		expect((await readFighterState(actors(a), deuxieme.battleId)).summary).toEqual({
			hitCount: 0,
			wrongCount: 0,
			result: 'defeat'
		});
	});

	it('sablier vide : la relecture termine la bataille (défaite) et l’annonce une fois', async () => {
		const troisieme = await launchBattle(actors(prof), {
			seriesId,
			classId,
			length: 'short',
			minutes: 5
		});
		await joinBattle(actors(a), troisieme.joinCode);
		await startBattle(actors(prof), troisieme.battleId);
		await viderSablier(troisieme.battleId);

		const etat = await readFighterState(actors(a), troisieme.battleId);
		expect(etat).toMatchObject({
			status: 'finished',
			question: null,
			summary: { hitCount: 0, wrongCount: 0, result: 'defeat' }
		});
		const fins = () =>
			annonces.filter((x) => x.battleId === troisieme.battleId && x.event === 'finished');
		expect(fins()).toEqual([
			{
				battleId: troisieme.battleId,
				event: 'finished',
				payload: { result: 'defeat', hp: 3, stopped: false }
			}
		]);
		// Relue ensuite par le tableau : déjà finie, pas d'autre annonce
		const tableau = await readBattleBoard(actors(prof), troisieme.battleId);
		expect(tableau).toMatchObject({ status: 'finished', result: 'defeat', hp: 3 });
		expect(tableau.finishedAt).toBe(tableau.endsAt);
		expect(fins()).toHaveLength(1);
	});

	it('sablier vide : une réponse qui arrive après le constate (409, défaite annoncée)', async () => {
		const cinquieme = await launchBattle(actors(prof), {
			seriesId,
			classId,
			length: 'short',
			minutes: 5
		});
		await joinBattle(actors(a), cinquieme.joinCode);
		await startBattle(actors(prof), cinquieme.battleId);
		await viderSablier(cinquieme.battleId);

		// Aucune relecture avant : c'est `czar_answer` qui termine la bataille
		const refus = await erreur(
			answerBattleQuestion(actors(a), cinquieme.battleId, {
				position: 0,
				values: await rightValues(cinquieme.battleId, 0)
			})
		);
		expect(refus.status).toBe(409);
		expect(refus.details?.result).toBe('defeat');
		expect(annonces.at(-1)).toEqual({
			battleId: cinquieme.battleId,
			event: 'finished',
			payload: { result: 'defeat', hp: 3, stopped: false }
		});
		const { count } = await service
			.from('skill_attempts')
			.select('*', { count: 'exact', head: true })
			.eq('student_id', a.id)
			.eq('place', 'czar');
		// Rien de compté : toujours les 3 traces de la première bataille
		expect(count).toBe(3);
	});

	it('double envoi simultané : un coup, une trace, une annonce ; abandon : traces gardées', async () => {
		const quatrieme = await launchBattle(actors(prof), {
			seriesId,
			classId,
			length: 'short',
			minutes: 5
		});
		await joinBattle(actors(a), quatrieme.joinCode);
		await startBattle(actors(prof), quatrieme.battleId);
		const values = await rightValues(quatrieme.battleId, 0);
		const avant = annonces.length;

		const deux = await Promise.all([
			answerBattleQuestion(actors(a), quatrieme.battleId, { position: 0, values }),
			answerBattleQuestion(actors(a), quatrieme.battleId, { position: 0, values })
		]);
		expect(deux.map((r) => r.outcome).sort()).toEqual(['duplicate', 'recorded']);
		const coups = annonces.slice(avant).filter((x) => x.event === 'hit');
		expect(coups).toEqual([{ battleId: quatrieme.battleId, event: 'hit', payload: { hp: 2 } }]);
		expect(await readBattleBoard(actors(prof), quatrieme.battleId)).toMatchObject({ hp: 2 });
		const traces = async () =>
			(
				await service
					.from('skill_attempts')
					.select('*', { count: 'exact', head: true })
					.eq('student_id', a.id)
					.eq('place', 'czar')
			).count;
		expect(await traces()).toBe(4);

		expect((await erreur(abandonBattle(actors(a), quatrieme.battleId))).status).toBe(404);
		await abandonBattle(actors(prof), quatrieme.battleId);
		expect(annonces.at(-1)).toEqual({
			battleId: quatrieme.battleId,
			event: 'abandoned',
			payload: {}
		});
		expect((await erreur(readBattleBoard(actors(prof), quatrieme.battleId))).status).toBe(404);
		// La réponse donnée dans la bataille abandonnée reste dans le suivi
		expect(await traces()).toBe(4);
	});
});
