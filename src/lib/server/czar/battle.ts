/**
 * Bataille contre le Czar — le serveur (PR 3 du chantier `boss`)
 * ==============================================================
 *
 * ADR 0056 (septième forme de série). Phase 0 validée par David le 2026-12-13
 * (docs/wip/boss-progress.md § Phase 0 de la PR 3), calquée sur le Grand Prix
 * (`src/lib/server/grand-prix/race.ts`) :
 * - LANCER (prof) : questions tirées une fois pour toute la bataille, par tours
 *   de la série ; une classe qui a déjà une bataille non finie y est renvoyée ;
 *   une classe qui a un Grand Prix non fini est refusée (409), avec l'adresse
 *   de ce Grand Prix (une seule partie ouverte par classe, Q4 de la PR 2).
 * - REJOINDRE (élève) : par le code, membre actif de la classe, au lobby comme
 *   en cours de bataille (PV inchangés).
 * - DÉPART, ARRÊTER, ABANDONNER (prof de la bataille).
 * - RÉPONDRE (inscrit) : corrigée par le SERVEUR ; juste = −1 PV, faux = 3 s
 *   d'attente et la correction ; trace au lieu `czar` et révision (FSRS).
 * - RELIRE : le tableau du prof et l'état de l'élève terminent d'abord la
 *   bataille au sablier vide (`czar_settle`).
 *
 * CE QUI N'EST JAMAIS MONTRÉ (ADR 0056, question d'accès ; Q1 et Q2 de la PR 3)
 * - Au tableau : ni nom, ni identifiant d'élève — un nombre d'inscrits ; les
 *   coups justes seulement (une erreur n'est jamais annoncée).
 * - À l'élève : ni les coups ni les réponses d'un autre ; aucune barre de vie
 *   dans ses réponses ; son bilan (coups, erreurs) à lui seul.
 * - Au prof : jamais les coups d'un élève ; la réussite par question, sans nom.
 *
 * DROITS. Les tables de la bataille n'acceptent aucune écriture client (PR 2) :
 * tout passe par le client service_role et les fonctions `czar_*` (verrou de
 * la bataille), APRÈS que ce module a vérifié l'identité (utilisateur de
 * `locals`). Les lectures de droits du prof (classe, série, modèles) passent
 * par son client (RLS). Les graines et les réponses attendues ne quittent
 * jamais le serveur, sauf la correction de la question à laquelle l'élève
 * vient de répondre faux.
 */

import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import { toJson } from '#lib/types/database-helpers.ts';
import type { QuestionInstance, QuestionTemplate } from '#lib/questions/types.ts';
import { toPublicQuestion, type PublicQuestion } from '#lib/questions/public-question.ts';
import type { SeriesItem } from '#lib/validation/series.ts';
import {
	cryptoRandomInt,
	drawGameQuestions,
	gradeGameAnswer,
	joinCode,
	loadPublishedTemplates,
	missedGameQuestion,
	readComposition,
	recordGameAnswer,
	storedInstanceWithoutSeed,
	type DrawnGameQuestion,
	type GameErrors,
	type MissedGameQuestion
} from '#lib/server/class-game/questions.ts';
import {
	CZAR_WAIT_SECONDS,
	HITS_BY_LENGTH,
	MAX_CZAR_QUESTIONS,
	MIN_CZAR_QUESTIONS,
	type CzarDurationMinutes,
	type CzarLength,
	type CzarResult,
	type CzarStatus
} from '#lib/czar/rules.ts';
import type { CzarAnnouncer } from '#lib/server/czar/announce.ts';
import { composeFlagReport } from '#lib/server/grand-prix/flag-report.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('server/czar/battle');

// Types
type Db = SupabaseClient<Database>;

export interface CzarActors {
	/** Client de l'utilisateur (RLS) : lectures de droits du prof */
	userClient: Db;
	/** Client service_role : toutes les écritures, les questions */
	service: Db;
	userId: string;
	/** Rôle de l'utilisateur (profil) : seul un prof lance une bataille */
	role: string;
	announce: CzarAnnouncer;
	/** Hasard injectable (tests) : entier dans [0, max] */
	randomInt?: (max: number) => number;
}

/**
 * Lancer : une série enregistrée, ou la composition du panier (« Ma série »,
 * non enregistrée) ; jamais les deux.
 */
export type LaunchBattleInput = LaunchOptions &
	({ seriesId: string; items?: undefined } | { items: SeriesItem[]; seriesId?: undefined });

interface LaunchOptions {
	classId: string;
	length: CzarLength;
	minutes: CzarDurationMinutes;
}

export interface LaunchBattleResult {
	battleId: string;
	joinCode: string;
	/** La classe avait déjà une bataille non finie : c'est elle */
	existing: boolean;
}

export interface JoinBattleResult {
	battleId: string;
	status: CzarStatus;
}

/** Bilan personnel de fin, visible de l'élève seul (jamais du prof : ADR 0056) */
export interface FighterSummary {
	hitCount: number;
	wrongCount: number;
	result: CzarResult;
}

export interface FighterState {
	battleId: string;
	status: CzarStatus;
	title: string;
	/** Fin du sablier (bataille partie) */
	endsAt: string | null;
	/** Question en cours (bataille en cours) */
	question: PublicQuestion | null;
	/** Fin de l'attente après une erreur (bataille en cours) */
	waitingUntil: string | null;
	summary: FighterSummary | null;
}

/** Correction de la question manquée : montrée pendant l'attente */
export type MissedBattleQuestion = MissedGameQuestion;

export interface AnswerBattleInput {
	position: number;
	values?: string[];
}

export type AnswerBattleResult =
	| {
			outcome: 'recorded';
			isCorrect: boolean;
			/** Faux : la correction, montrée pendant l'attente */
			missed: MissedBattleQuestion | null;
			waitingUntil: string | null;
			/** Question suivante ; null si la bataille vient de finir */
			next: PublicQuestion | null;
			finished: boolean;
			summary: FighterSummary | null;
	  }
	/** Double envoi : déjà comptée ; l'état actuel de l'élève */
	| { outcome: 'duplicate'; state: FighterState };

export interface FlagBattleResult {
	/** La question en cours a été sautée (ni coup ni erreur) */
	skipped: boolean;
	/** Question suivante, si la question en cours a été sautée */
	next: PublicQuestion | null;
}

/** Tableau projeté : l'état de la bataille pour son prof, jamais un nom ni un identifiant d'élève */
export interface CzarBoard {
	battleId: string;
	status: CzarStatus;
	joinCode: string;
	title: string;
	className: string;
	hitsPerStudent: number;
	durationSeconds: number;
	/** PV : null au lobby (fixés au départ) */
	hp: number | null;
	maxHp: number | null;
	startedAt: string | null;
	endsAt: string | null;
	finishedAt: string | null;
	result: CzarResult | null;
	/** Élèves inscrits : un nombre (un bouclier chacun), jamais un nom (Q1 de la PR 3) */
	fighterCount: number;
	/** Signalements de questions, sans rang ni nom */
	flagCount: number;
}

/** Une question de la bataille finie, pour le prof : énoncé, correction, réussite (sans nom) */
export interface BattleQuestionReview {
	position: number;
	/** Instance complète (correction comprise), sans graine */
	instance: QuestionInstance;
	correctCount: number;
	wrongCount: number;
}

export class CzarError extends Error {
	constructor(
		public status: number,
		message: string,
		public details?: Record<string, unknown>
	) {
		super(message);
		this.name = 'CzarError';
	}
}

interface BattleRow {
	id: string;
	teacher_id: string;
	status: CzarStatus;
	question_count: number;
	outcome: CzarResult | null;
}

interface FunctionResult {
	outcome: string;
	[key: string]: unknown;
}

// Constantes
const UNAVAILABLE = 'La bataille est indisponible, réessayer dans un instant';
const NOT_FOUND = 'Bataille introuvable';
const NO_QUESTION = "Cette série n'a pas de question à corriger";
const GRAND_PRIX_OPEN = 'Cette classe a un Grand Prix en cours : le finir avant la bataille';
const CODE_ATTEMPTS = 8;
const LOG = '[czar]';
/** Titres : panier (série non enregistrée), série sans titre */
export const CART_BATTLE_TITLE = 'Ma série';
const UNTITLED = 'Bataille contre le Czar';

/** Erreurs du code commun aux jeux de classe : levées en `CzarError` */
const ERRORS: GameErrors = {
	logLabel: LOG,
	fail(status, message) {
		throw new CzarError(status, message);
	},
	unavailable() {
		throw new CzarError(500, UNAVAILABLE);
	}
};

// Functions

function randomOf(actors: CzarActors): (max: number) => number {
	return actors.randomInt ?? cryptoRandomInt;
}

/** Réponse d'une fonction `czar_*` (objet JSON) */
async function callCzarFunction(
	service: Db,
	name: 'czar_settle' | 'czar_join' | 'czar_start' | 'czar_answer' | 'czar_stop' | 'czar_flag',
	args: Record<string, unknown>
): Promise<FunctionResult> {
	const { data, error } = await service.rpc(name as never, args as never);
	const result = data as unknown;
	if (error || !result || typeof result !== 'object' || !('outcome' in result)) {
		logger.error(`${LOG} ${name} en échec :`, error);
		throw new CzarError(500, UNAVAILABLE);
	}
	return result as FunctionResult;
}

/**
 * Termine la bataille au sablier vide (défaite), comme toute fonction `czar_*`,
 * et l'annonce si c'est CETTE relecture qui l'a terminée (phase 0 de la PR 3).
 * Deux relectures simultanées peuvent l'annoncer deux fois : une annonce de fin
 * répétée ne change rien à l'écran.
 */
async function settle(actors: CzarActors, battleId: string): Promise<void> {
	const before = await readBattle(actors.service, battleId);
	const settled = await callCzarFunction(actors.service, 'czar_settle', {
		p_battle_id: battleId
	});
	if (
		before?.status === 'running' &&
		settled.outcome === 'finished' &&
		settled.result === 'defeat' &&
		typeof settled.hp === 'number'
	) {
		await actors.announce(battleId, 'finished', {
			result: 'defeat',
			hp: settled.hp,
			stopped: false
		});
	}
}

async function readBattle(service: Db, battleId: string): Promise<BattleRow | null> {
	const { data, error } = await service
		.from('czar_battles')
		.select('id, teacher_id, status, question_count, outcome')
		.eq('id', battleId)
		.maybeSingle();
	if (error) {
		logger.error(`${LOG} Bataille illisible :`, error);
		throw new CzarError(500, UNAVAILABLE);
	}
	return data as BattleRow | null;
}

/** Bataille du prof (lue en service, propriété vérifiée ici) */
async function teacherBattle(actors: CzarActors, battleId: string): Promise<BattleRow> {
	const battle = await readBattle(actors.service, battleId);
	if (!battle || battle.teacher_id !== actors.userId) throw new CzarError(404, NOT_FOUND);
	return battle;
}

/** Question de rang `position` : les tours bouclent au-delà des questions tirées */
async function readQuestion(
	service: Db,
	battle: Pick<BattleRow, 'id' | 'question_count'>,
	position: number
): Promise<{ templateId: string; instance: QuestionInstance }> {
	const { data, error } = await service
		.from('czar_questions')
		.select('template_id, instance')
		.eq('battle_id', battle.id)
		.eq('position', position % battle.question_count)
		.maybeSingle();
	// La graine ne quitte jamais le serveur (D18)
	const instance = storedInstanceWithoutSeed(data?.instance);
	if (error || !data || !instance) {
		logger.error(`${LOG} Question illisible :`, { battleId: battle.id, position, error });
		throw new CzarError(500, UNAVAILABLE);
	}
	return { templateId: data.template_id, instance };
}

async function publicQuestionAt(
	service: Db,
	battle: Pick<BattleRow, 'id' | 'question_count'>,
	position: number
): Promise<PublicQuestion> {
	const { instance } = await readQuestion(service, battle, position);
	return toPublicQuestion(instance, { position, delaySeconds: 0 });
}

// ============================================================================
// LANCER
// ============================================================================

/**
 * Questions de la bataille : tours successifs de la série (graines neuves à
 * chaque tour), jusqu'à MIN_CZAR_QUESTIONS, au plus MAX_CZAR_QUESTIONS.
 * Chaque tour est mélangé. Mêmes questions pour tous, dans le même ordre.
 */
export function drawBattleQuestions(
	items: readonly SeriesItem[],
	templates: readonly QuestionTemplate[],
	randomInt: (max: number) => number
): DrawnGameQuestion[] {
	return drawGameQuestions(items, templates, randomInt, {
		min: MIN_CZAR_QUESTIONS,
		max: MAX_CZAR_QUESTIONS,
		// Série d'une seule question : autant de tours que de questions
		maxRounds: MIN_CZAR_QUESTIONS,
		logLabel: LOG
	});
}

/** Bataille non finie de la classe, s'il y en a une */
async function openBattleOfClass(
	service: Db,
	classId: string
): Promise<{ id: string; join_code: string; teacher_id: string } | null> {
	const { data, error } = await service
		.from('czar_battles')
		.select('id, join_code, teacher_id')
		.eq('class_id', classId)
		.neq('status', 'finished')
		.maybeSingle();
	if (error) {
		logger.error(`${LOG} Batailles de la classe illisibles :`, error);
		throw new CzarError(500, UNAVAILABLE);
	}
	return data;
}

/** Grand Prix non fini de la classe (une seule partie ouverte par classe, Q4) */
async function openGrandPrixOfClass(service: Db, classId: string): Promise<string | null> {
	const { data, error } = await service
		.from('grand_prix_races')
		.select('id')
		.eq('class_id', classId)
		.neq('status', 'finished')
		.maybeSingle();
	if (error) {
		logger.error(`${LOG} Courses de la classe illisibles :`, error);
		throw new CzarError(500, UNAVAILABLE);
	}
	return data?.id ?? null;
}

function existingResult(
	actors: CzarActors,
	open: { id: string; join_code: string; teacher_id: string }
): LaunchBattleResult {
	if (open.teacher_id !== actors.userId) {
		throw new CzarError(409, 'Cette classe a déjà une bataille en cours');
	}
	return { battleId: open.id, joinCode: open.join_code, existing: true };
}

/** Refus : un Grand Prix est ouvert dans la classe ; son adresse est jointe */
function grandPrixOpen(raceId: string): never {
	throw new CzarError(409, GRAND_PRIX_OPEN, {
		openGame: { kind: 'grand_prix', id: raceId }
	});
}

export async function launchBattle(
	actors: CzarActors,
	input: LaunchBattleInput
): Promise<LaunchBattleResult> {
	const { userClient, service, userId } = actors;
	const randomInt = randomOf(actors);
	if (actors.role !== 'teacher') throw new CzarError(403, 'Réservé au professeur');

	// La classe : lue sous RLS par le prof (mono-professeur : ses classes)
	const { data: klass, error: classError } = await userClient
		.from('classes')
		.select('id')
		.eq('id', input.classId)
		.maybeSingle();
	if (classError) {
		logger.error(`${LOG} Classe illisible :`, classError);
		throw new CzarError(500, UNAVAILABLE);
	}
	if (!klass) throw new CzarError(404, 'Classe introuvable');

	// Une seule partie ouverte par classe, tous jeux confondus (Q4 de la PR 2)
	let open = await openBattleOfClass(service, input.classId);
	if (open) {
		// Sablier vide : la bataille est terminée, elle ne ramène plus personne
		await settle(actors, open.id);
		open = await openBattleOfClass(service, input.classId);
	}
	if (open) return existingResult(actors, open);
	const openRace = await openGrandPrixOfClass(service, input.classId);
	if (openRace) grandPrixOpen(openRace);

	const { seriesId, title, items } = await readComposition(
		userClient,
		input,
		{ cart: CART_BATTLE_TITLE, untitled: UNTITLED },
		ERRORS
	);
	const templates = await loadPublishedTemplates(
		userClient,
		[...new Set(items.map((item) => item.templateId))],
		ERRORS
	);
	const questions = drawBattleQuestions(items, templates, randomInt);
	if (questions.length === 0) throw new CzarError(409, NO_QUESTION);

	let battleId: string | null = null;
	let code = '';
	for (let attempt = 0; attempt < CODE_ATTEMPTS && !battleId; attempt++) {
		code = joinCode(randomInt);
		const { data, error } = await service
			.from('czar_battles')
			.insert({
				teacher_id: userId,
				class_id: input.classId,
				series_id: seriesId,
				title,
				join_code: code,
				hits_per_student: HITS_BY_LENGTH[input.length],
				duration_seconds: input.minutes * 60,
				wait_seconds: CZAR_WAIT_SECONDS,
				question_count: questions.length
			})
			.select('id')
			.single();
		if (data) {
			battleId = data.id;
		} else if (error?.code === '23505') {
			// Lancement simultané pour la même classe : c'est cette bataille-là
			const concurrent = await openBattleOfClass(service, input.classId);
			if (concurrent) return existingResult(actors, concurrent);
			// Sinon le code était pris : on en tire un autre
		} else if (error?.code === '23P01') {
			// Grand Prix lancé entre la vérification et l'insertion (trigger de la PR 2)
			const concurrentRace = await openGrandPrixOfClass(service, input.classId);
			if (concurrentRace) grandPrixOpen(concurrentRace);
			logger.error(`${LOG} Partie ouverte introuvable après 23P01 :`, error);
			throw new CzarError(500, UNAVAILABLE);
		} else if (error?.code === '23514' && error.message.includes('czar_battle_not_teacher')) {
			throw new CzarError(403, 'Réservé au professeur');
		} else {
			logger.error(`${LOG} Bataille non créée :`, error);
			throw new CzarError(500, UNAVAILABLE);
		}
	}
	if (!battleId) {
		logger.error(`${LOG} Aucun code libre après plusieurs tirages`);
		throw new CzarError(500, UNAVAILABLE);
	}

	// TOUTES les questions : `czar_answer` boucle sur `position % question_count`
	const rows = questions.map((question, position) => ({
		battle_id: battleId,
		position,
		template_id: question.templateId,
		seed: question.seed,
		// Clé de regroupement : le modèle (un tour suivant reprend les mêmes)
		category_key: question.templateId,
		instance: toJson(question.instance)
	}));
	const questionsWrite = await service.from('czar_questions').insert(rows).select('position');
	if (questionsWrite.error || questionsWrite.data?.length !== rows.length) {
		logger.error(`${LOG} Bataille incomplète, retirée :`, questionsWrite.error);
		const removed = await service.from('czar_battles').delete().eq('id', battleId).select('id');
		if (removed.error || removed.data?.length !== 1) {
			// Restée ouverte, elle bloquerait la classe jusqu'à l'effacement nocturne
			logger.error(`${LOG} Bataille incomplète NON retirée :`, { battleId, error: removed.error });
		}
		throw new CzarError(500, UNAVAILABLE);
	}

	return { battleId, joinCode: code, existing: false };
}

// ============================================================================
// REJOINDRE
// ============================================================================

const JOIN_REFUSALS: Record<string, [number, string]> = {
	not_found: [404, 'Aucune bataille avec ce code'],
	not_member: [403, 'Cette bataille est réservée à une autre classe'],
	teacher: [403, 'Le professeur ne combat pas : la bataille est pour ses élèves'],
	finished: [409, 'Cette bataille est terminée']
};

export async function joinBattle(actors: CzarActors, code: string): Promise<JoinBattleResult> {
	const { service, userId } = actors;

	// La plus récente bataille de ce code (une bataille finie le libère)
	const { data: found, error } = await service
		.from('czar_battles')
		.select('id')
		.eq('join_code', code)
		.order('created_at', { ascending: false })
		.limit(1)
		.maybeSingle();
	if (error) {
		logger.error(`${LOG} Code illisible :`, error);
		throw new CzarError(500, UNAVAILABLE);
	}
	if (!found) throw new CzarError(404, 'Aucune bataille avec ce code');

	const result = await callCzarFunction(service, 'czar_join', {
		p_battle_id: found.id,
		p_student_id: userId
	});
	if (result.outcome === 'joined' || result.outcome === 'already') {
		if (result.outcome === 'joined') {
			// Un bouclier de plus au tableau : un nombre, jamais un nom (Q1 de la PR 3)
			await actors.announce(found.id, 'fighter_joined', {
				fighterCount: Number(result.fighters)
			});
		}
		return { battleId: found.id, status: result.status as CzarStatus };
	}
	const refusal = JOIN_REFUSALS[result.outcome];
	if (refusal) throw new CzarError(refusal[0], refusal[1]);
	logger.error(`${LOG} Inscription impossible :`, result.outcome);
	throw new CzarError(500, UNAVAILABLE);
}

// ============================================================================
// ÉTAT DE L'ÉLÈVE (page rechargée)
// ============================================================================

export async function readFighterState(
	actors: CzarActors,
	battleId: string
): Promise<FighterState> {
	const { service, userId } = actors;
	// Inscrit d'abord : seul un inscrit (ou le prof) fait terminer la bataille
	if (!(await readFighter(service, battleId, userId))) throw new CzarError(404, NOT_FOUND);
	// Sablier vide : la bataille est terminée avant d'être lue
	await settle(actors, battleId);
	// Un seul appel : la bataille et SA ligne. `!inner` + filtre sur l'élève de la session :
	// pas inscrit (ou bataille inconnue) = aucune ligne = 404.
	const { data, error } = await service
		.from('czar_battles')
		.select(
			'id, teacher_id, status, question_count, outcome, title, ends_at, ' +
				'czar_fighters!inner(next_position, hit_count, wrong_count, waiting_until)'
		)
		.eq('id', battleId)
		.eq('czar_fighters.student_id', userId)
		.maybeSingle();
	if (error) {
		logger.error(`${LOG} Inscrit illisible :`, error);
		throw new CzarError(500, UNAVAILABLE);
	}
	const { czar_fighters: fighters, ...rest } = (data ?? {}) as unknown as Partial<
		BattleRow & { title: string; ends_at: string | null }
	> & {
		czar_fighters?: Array<{
			next_position: number;
			hit_count: number;
			wrong_count: number;
			waiting_until: string | null;
		}>;
	};
	const fighter = fighters?.[0];
	if (!fighter || !data) throw new CzarError(404, NOT_FOUND);
	const battle = rest as BattleRow & { title: string; ends_at: string | null };
	const running = battle.status === 'running';

	return {
		battleId,
		status: battle.status,
		title: battle.title,
		endsAt: battle.ends_at,
		question: running ? await publicQuestionAt(service, battle, fighter.next_position) : null,
		waitingUntil: running ? fighter.waiting_until : null,
		summary:
			battle.status === 'finished' && battle.outcome
				? { hitCount: fighter.hit_count, wrongCount: fighter.wrong_count, result: battle.outcome }
				: null
	};
}

// ============================================================================
// DÉPART, ARRÊT, ABANDON (prof de la bataille)
// ============================================================================

export async function startBattle(
	actors: CzarActors,
	battleId: string
): Promise<{ maxHp: number; endsAt: string }> {
	const result = await callCzarFunction(actors.service, 'czar_start', {
		p_battle_id: battleId,
		p_teacher_id: actors.userId
	});
	if (result.outcome === 'not_found') throw new CzarError(404, NOT_FOUND);
	if (result.outcome === 'not_lobby') throw new CzarError(409, 'La bataille a déjà commencé');
	if (result.outcome === 'too_few') {
		throw new CzarError(409, 'Il faut au moins un élève pour lancer la bataille');
	}
	if (
		result.outcome !== 'started' ||
		typeof result.max_hp !== 'number' ||
		typeof result.ends_at !== 'string'
	) {
		logger.error(`${LOG} Départ impossible :`, result.outcome);
		throw new CzarError(500, UNAVAILABLE);
	}
	const started = { maxHp: result.max_hp, endsAt: result.ends_at };
	await actors.announce(battleId, 'started', started);
	return started;
}

/** Arrêter : comme un sablier vide (défaite : le Czar a encore des PV) */
export async function stopBattle(
	actors: CzarActors,
	battleId: string
): Promise<{ result: CzarResult; hp: number }> {
	const stopped = await callCzarFunction(actors.service, 'czar_stop', {
		p_battle_id: battleId,
		p_teacher_id: actors.userId
	});
	if (stopped.outcome === 'not_found') throw new CzarError(404, NOT_FOUND);
	if (stopped.outcome === 'not_running') {
		throw new CzarError(409, "La bataille n'est pas en cours");
	}
	if (
		stopped.outcome !== 'stopped' ||
		typeof stopped.hp !== 'number' ||
		(stopped.result !== 'victory' && stopped.result !== 'defeat')
	) {
		logger.error(`${LOG} Arrêt impossible :`, stopped.outcome);
		throw new CzarError(500, UNAVAILABLE);
	}
	const end = { result: stopped.result as CzarResult, hp: stopped.hp };
	await actors.announce(battleId, 'finished', { ...end, stopped: true });
	return end;
}

/** Abandon : au lobby comme en bataille ; la bataille est effacée, les traces restent */
export async function abandonBattle(actors: CzarActors, battleId: string): Promise<void> {
	await teacherBattle(actors, battleId);
	const { data, error } = await actors.service
		.from('czar_battles')
		.delete()
		.eq('id', battleId)
		.eq('teacher_id', actors.userId)
		.select('id');
	if (error) {
		logger.error(`${LOG} Bataille non effacée :`, error);
		throw new CzarError(500, UNAVAILABLE);
	}
	if (!data || data.length === 0) throw new CzarError(404, NOT_FOUND);
	// Annoncée APRÈS l'effacement : une bataille restée en base n'est jamais dite abandonnée
	await actors.announce(battleId, 'abandoned', {});
}

// ============================================================================
// TABLEAU ET QUESTIONS (prof de la bataille)
// ============================================================================

export async function readBattleBoard(actors: CzarActors, battleId: string): Promise<CzarBoard> {
	const { service } = actors;
	// Propriété vérifiée AVANT de terminer la bataille : un autre prof n'y touche pas
	await teacherBattle(actors, battleId);
	await settle(actors, battleId);
	const { data, error } = await service
		.from('czar_battles')
		.select(
			'id, teacher_id, status, join_code, title, hits_per_student, duration_seconds, hp, max_hp, ' +
				'outcome, started_at, ends_at, finished_at, classes(name)'
		)
		.eq('id', battleId)
		.maybeSingle();
	if (error) {
		logger.error(`${LOG} Bataille illisible :`, error);
		throw new CzarError(500, UNAVAILABLE);
	}
	const battle = data as unknown as {
		id: string;
		teacher_id: string;
		status: CzarStatus;
		join_code: string;
		title: string;
		hits_per_student: number;
		duration_seconds: number;
		hp: number | null;
		max_hp: number | null;
		outcome: CzarResult | null;
		started_at: string | null;
		ends_at: string | null;
		finished_at: string | null;
		classes: { name: string } | null;
	} | null;
	if (!battle || battle.teacher_id !== actors.userId) throw new CzarError(404, NOT_FOUND);

	// Des nombres seulement : ni nom ni identifiant d'élève au tableau
	const [fighters, flags] = await Promise.all([
		service
			.from('czar_fighters')
			.select('*', { count: 'exact', head: true })
			.eq('battle_id', battleId),
		service.from('czar_flags').select('*', { count: 'exact', head: true }).eq('battle_id', battleId)
	]);
	if (fighters.error) {
		logger.error(`${LOG} Inscrits illisibles :`, fighters.error);
		throw new CzarError(500, UNAVAILABLE);
	}
	// Signalements illisibles : le tableau montre 0, la bataille continue
	if (flags.error) logger.error(`${LOG} Signalements illisibles :`, flags.error);

	return {
		battleId,
		status: battle.status,
		joinCode: battle.join_code,
		title: battle.title,
		className: battle.classes?.name ?? '',
		hitsPerStudent: battle.hits_per_student,
		durationSeconds: battle.duration_seconds,
		hp: battle.hp,
		maxHp: battle.max_hp,
		startedAt: battle.started_at,
		endsAt: battle.ends_at,
		finishedAt: battle.finished_at,
		result: battle.outcome,
		fighterCount: fighters.count ?? 0,
		flagCount: flags.count ?? 0
	};
}

/**
 * Questions de la bataille FINIE auxquelles au moins un élève a répondu, dans
 * l'ordre, avec leur réussite (justes / fausses, sans nom). Prof de la bataille seul.
 */
export async function readBattleQuestions(
	actors: CzarActors,
	battleId: string
): Promise<BattleQuestionReview[]> {
	await teacherBattle(actors, battleId);
	await settle(actors, battleId);
	// Relue : le sablier vide vient peut-être de la terminer
	const battle = await readBattle(actors.service, battleId);
	if (!battle) throw new CzarError(404, NOT_FOUND);
	if (battle.status !== 'finished') {
		throw new CzarError(409, "La bataille n'est pas finie");
	}
	const { data, error } = await actors.service
		.from('czar_questions')
		.select('position, instance, correct_count, wrong_count')
		.eq('battle_id', battleId)
		.order('position');
	if (error) {
		logger.error(`${LOG} Questions illisibles :`, error);
		throw new CzarError(500, UNAVAILABLE);
	}
	return (data ?? [])
		.filter((q) => q.correct_count + q.wrong_count > 0)
		.flatMap((q) => {
			// La graine ne quitte jamais le serveur (D18)
			const instance = storedInstanceWithoutSeed(q.instance);
			if (!instance) return [];
			return [
				{
					position: q.position,
					instance,
					correctCount: q.correct_count,
					wrongCount: q.wrong_count
				}
			];
		});
}

// ============================================================================
// RÉPONDRE
// ============================================================================

const ANSWER_REFUSALS: Record<string, [number, string]> = {
	not_found: [404, NOT_FOUND],
	not_fighter: [404, NOT_FOUND],
	not_started: [409, "La bataille n'a pas encore commencé"],
	finished: [409, 'La bataille est finie'],
	wrong_position: [409, "Cette question n'est pas la tienne"],
	waiting: [409, 'Reprends ton souffle…']
};

function refuseAnswer(result: FunctionResult): never {
	const refusal = ANSWER_REFUSALS[result.outcome];
	if (!refusal) {
		logger.error(`${LOG} Réponse impossible :`, result.outcome);
		throw new CzarError(500, UNAVAILABLE);
	}
	const details: Record<string, unknown> = {};
	if (typeof result.waiting_until === 'string') details.waitingUntil = result.waiting_until;
	if (typeof result.next_position === 'number') details.nextPosition = result.next_position;
	if (result.result === 'victory' || result.result === 'defeat') details.result = result.result;
	throw new CzarError(refusal[0], refusal[1], details);
}

/** Ligne de l'inscrit (rang, bilan) ; null s'il n'est pas inscrit */
async function readFighter(
	service: Db,
	battleId: string,
	userId: string
): Promise<{
	next_position: number;
	hit_count: number;
	wrong_count: number;
	waiting_until: string | null;
} | null> {
	const { data, error } = await service
		.from('czar_fighters')
		.select('next_position, hit_count, wrong_count, waiting_until')
		.eq('battle_id', battleId)
		.eq('student_id', userId)
		.maybeSingle();
	if (error) {
		logger.error(`${LOG} Inscrit illisible :`, error);
		throw new CzarError(500, UNAVAILABLE);
	}
	return data;
}

/**
 * Répondre : la question est lue et corrigée ICI (ADR 0052, ADR 0056), puis
 * `czar_answer` enregistre le verdict sous le verrou de la bataille (sablier,
 * attente, double envoi et victoire y sont décidés).
 */
export async function answerBattleQuestion(
	actors: CzarActors,
	battleId: string,
	input: AnswerBattleInput
): Promise<AnswerBattleResult> {
	const { service, userId } = actors;

	const fighter = await readFighter(service, battleId, userId);
	const battle = fighter ? await readBattle(service, battleId) : null;
	if (!fighter || !battle) throw new CzarError(404, NOT_FOUND);
	if (battle.status === 'lobby') refuseAnswer({ outcome: 'not_started' });
	if (battle.status === 'finished') refuseAnswer({ outcome: 'finished', result: battle.outcome });
	if (input.position < fighter.next_position) {
		return { outcome: 'duplicate', state: await readFighterState(actors, battleId) };
	}
	if (input.position > fighter.next_position) {
		refuseAnswer({ outcome: 'wrong_position', next_position: fighter.next_position });
	}

	// Correction par le SERVEUR : tout verdict du navigateur est ignoré.
	// La graine ne quitte jamais le serveur (D18).
	const { templateId, instance } = await readQuestion(service, battle, input.position);
	const { answer, verdict } = gradeGameAnswer(instance, input.values, ERRORS);

	const result = await callCzarFunction(service, 'czar_answer', {
		p_battle_id: battleId,
		p_student_id: userId,
		p_position: input.position,
		p_correct: verdict.isCorrect
	});
	if (result.outcome === 'duplicate') {
		return { outcome: 'duplicate', state: await readFighterState(actors, battleId) };
	}
	if (result.outcome === 'finished' && battle.status === 'running' && result.result === 'defeat') {
		// Le sablier s'est vidé entre la lecture et l'enregistrement : cette réponse le constate
		await actors.announce(battleId, 'finished', {
			result: 'defeat',
			hp: Number(result.hp),
			stopped: false
		});
	}
	if (result.outcome !== 'recorded') refuseAnswer(result);

	const finished = result.finished === true;
	if (verdict.isCorrect) {
		// Un coup juste : les PV restants ; une erreur n'est jamais annoncée (Q2 de la PR 3)
		await actors.announce(battleId, 'hit', { hp: Number(result.hp) });
	}
	if (finished) {
		await actors.announce(battleId, 'finished', { result: 'victory', hp: 0, stopped: false });
	}

	// Trace au lieu `czar` et révision : verdict du serveur (non bloquant)
	await recordGameAnswer(actors, userId, { templateId, instance, verdict }, 'czar', LOG);

	const missed = missedGameQuestion(input.position, instance, answer, verdict);
	const nextPosition = Number(result.next_position);

	return {
		outcome: 'recorded',
		isCorrect: verdict.isCorrect,
		missed,
		waitingUntil: typeof result.waiting_until === 'string' ? result.waiting_until : null,
		next: finished ? null : await publicQuestionAt(service, battle, nextPosition),
		finished,
		summary: finished
			? {
					hitCount: fighter.hit_count + (verdict.isCorrect ? 1 : 0),
					wrongCount: fighter.wrong_count + (verdict.isCorrect ? 0 : 1),
					result: 'victory'
				}
			: null
	};
}

// ============================================================================
// SIGNALER (inscrit)
// ============================================================================

const FLAG_REFUSALS: Record<string, [number, string]> = {
	not_found: [404, NOT_FOUND],
	not_fighter: [404, NOT_FOUND],
	not_started: [409, "La bataille n'a pas encore commencé"],
	finished: [409, 'La bataille est finie'],
	wrong_position: [400, "Cette question n'est pas encore la tienne"],
	waiting: [409, 'Reprends ton souffle…'],
	already_flagged: [409, 'Tu as déjà signalé cette question : cette fois, réponds-y']
};

function refuseFlag(result: FunctionResult): never {
	const refusal = FLAG_REFUSALS[result.outcome];
	if (!refusal) {
		logger.error(`${LOG} Signalement impossible :`, result.outcome);
		throw new CzarError(500, UNAVAILABLE);
	}
	const details: Record<string, unknown> = {};
	if (typeof result.waiting_until === 'string') details.waitingUntil = result.waiting_until;
	throw new CzarError(refusal[0], refusal[1], details);
}

/**
 * Signaler la question de rang `position` : la question en cours (signalée et
 * sautée, ni coup ni erreur) ou une question passée (signalée seulement). Le
 * rapport est composé ICI ; il a pour auteur le prof de la bataille.
 */
export async function flagBattleQuestion(
	actors: CzarActors,
	battleId: string,
	position: number
): Promise<FlagBattleResult> {
	const { service, userId } = actors;

	const fighter = await readFighter(service, battleId, userId);
	const battle = fighter ? await readBattle(service, battleId) : null;
	if (!fighter || !battle) throw new CzarError(404, NOT_FOUND);
	if (battle.status === 'lobby') refuseFlag({ outcome: 'not_started' });
	if (battle.status === 'finished') refuseFlag({ outcome: 'finished' });
	// Rang non atteint : refusé avant de lire la question
	if (position > fighter.next_position) refuseFlag({ outcome: 'wrong_position' });

	const questionPosition = position % battle.question_count;
	const [{ data: drawn, error: drawnError }, { data: meta, error: metaError }] = await Promise.all([
		service
			.from('czar_questions')
			.select('template_id, seed, instance')
			.eq('battle_id', battleId)
			.eq('position', questionPosition)
			.maybeSingle(),
		service.from('czar_battles').select('title').eq('id', battleId).maybeSingle()
	]);
	// Titre illisible : le rapport part quand même, sous le nom du jeu
	if (metaError) logger.error(`${LOG} Titre illisible :`, metaError);
	const instance = drawn?.instance;
	if (
		drawnError ||
		!drawn ||
		!instance ||
		typeof instance !== 'object' ||
		Array.isArray(instance)
	) {
		logger.error(`${LOG} Question illisible :`, { battleId, position, error: drawnError });
		throw new CzarError(500, UNAVAILABLE);
	}
	const report = composeFlagReport({
		game: 'czar',
		raceId: battleId,
		raceTitle: meta?.title ?? UNTITLED,
		questionPosition,
		templateId: drawn.template_id,
		seed: drawn.seed,
		instance: instance as unknown as QuestionInstance
	});

	const result = await callCzarFunction(service, 'czar_flag', {
		p_battle_id: battleId,
		p_student_id: userId,
		p_position: position,
		p_title: report.title,
		p_description: report.description,
		p_context: report.context
	});
	if (result.outcome !== 'flagged') refuseFlag(result);

	if (result.new === true) {
		await actors.announce(battleId, 'flagged', { flagCount: Number(result.battle_flags) });
	}
	const skipped = result.skipped === true;
	return {
		skipped,
		next: skipped ? await publicQuestionAt(service, battle, Number(result.next_position)) : null
	};
}
