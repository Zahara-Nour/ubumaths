/**
 * Grand Prix de Phynances — le serveur (PR 2 du chantier `course-chevaux`)
 * =======================================================================
 *
 * ADR 0051 (et son complément : course individuelle), ADR 0052. Phase 0
 * validée par David le 2026-12-10 (docs/wip/course-chevaux-progress.md).
 *
 * - LANCER (prof) : questions tirées une fois pour toute la course (cartes de
 *   cours retirées), par tours successifs de la série (mêmes modèles, autres
 *   nombres) ; une classe qui a déjà une course non finie y est renvoyée.
 * - REJOINDRE (élève) : par le code, membre actif de la classe seulement.
 * - DÉPART, ARRÊTER, ABANDONNER (prof de la course).
 * - RÉPONDRE (cavalier) : corrigée par le SERVEUR (`gradeQuestion`) ; juste =
 *   une foulée, faux = trébuchement et bonne réponse montrée ; trace au lieu
 *   `grand_prix` et révision (FSRS), ni gidouille ni XP.
 *
 * DROITS. Les tables d'une course n'acceptent aucune écriture client (PR 1) :
 * tout passe par le client service_role et les fonctions `grand_prix_*`
 * (verrou de la course : foulées sans perte, un seul vainqueur), APRÈS que ce
 * module a vérifié l'identité (utilisateur de `locals`). Les lectures de
 * droits du prof (classe, série, modèles) passent par son client (RLS).
 * Les graines et les réponses attendues ne quittent jamais le serveur, sauf la
 * correction de la question à laquelle l'élève vient de répondre faux.
 */

import type { SupabaseClient } from '@supabase/supabase-js';
import { z } from 'zod';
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
	MAX_RACE_QUESTIONS,
	MAX_SOLO_RIDERS,
	MIN_RACE_QUESTIONS,
	RACE_NAMES,
	STRIDES_BY_LENGTH,
	STUMBLE_SECONDS,
	rankStandings,
	type RaceFormat,
	type RaceLength,
	type RaceStanding,
	type RaceStatus
} from '#lib/grand-prix/rules.ts';
import type { RaceAnnouncer } from '#lib/server/grand-prix/announce.ts';
import { composeFlagReport } from '#lib/server/grand-prix/flag-report.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('server/grand-prix/race');

// Types
type Db = SupabaseClient<Database>;

export interface RaceActors {
	/** Client de l'utilisateur (RLS) : lectures de droits du prof */
	userClient: Db;
	/** Client service_role : toutes les écritures, les questions */
	service: Db;
	userId: string;
	/** Rôle de l'utilisateur (profil) : seul un prof lance une course */
	role: string;
	announce: RaceAnnouncer;
	/** Hasard injectable (tests) : entier dans [0, max] */
	randomInt?: (max: number) => number;
}

/**
 * Lancer : une série enregistrée, ou la composition du panier (« Ma série »,
 * non enregistrée, validée par `savedSeriesItemsSchema`) ; jamais les deux.
 */
export type LaunchInput = LaunchOptions &
	({ seriesId: string; items?: undefined } | { items: SeriesItem[]; seriesId?: undefined });

interface LaunchOptions {
	classId: string;
	format: RaceFormat;
	/** Écuries seulement (2 à 6) ; ignoré en individuelle */
	teamCount: number;
	length: RaceLength;
}

export interface LaunchResult {
	raceId: string;
	joinCode: string;
	/** La classe avait déjà une course non finie : c'est elle (décision C) */
	existing: boolean;
}

export interface JoinResult {
	raceId: string;
	teamIndex: number;
	raceName: string;
	format: RaceFormat;
}

/** Bilan personnel de fin, visible de l'élève seul (et du prof) */
export interface RiderSummary {
	correctCount: number;
	wrongCount: number;
	/** Place de son écurie (ou la sienne en individuelle), à partir de 1 */
	place: number;
	winnerTeam: number | null;
}

export interface RiderState {
	raceId: string;
	status: RaceStatus;
	format: RaceFormat;
	teamIndex: number;
	raceName: string;
	/** Question en cours (course partie) */
	question: PublicQuestion | null;
	stumbledUntil: string | null;
	summary: RiderSummary | null;
}

/** Correction de la question manquée : montrée pendant le trébuchement */
export type MissedQuestion = MissedGameQuestion;

export interface AnswerInput {
	position: number;
	values?: string[];
}

export type AnswerResult =
	| {
			outcome: 'recorded';
			isCorrect: boolean;
			/** Faux : la correction, montrée pendant le trébuchement */
			missed: MissedQuestion | null;
			stumbledUntil: string | null;
			/** Question suivante ; null si la course vient de finir */
			next: PublicQuestion | null;
			finished: boolean;
			summary: RiderSummary | null;
	  }
	/** Double envoi : déjà comptée ; l'état actuel du cavalier */
	| { outcome: 'duplicate'; state: RiderState };

export type FlagResult = {
	/** La question en cours a été sautée (ni juste ni fausse) */
	skipped: boolean;
	/** Question suivante, si la question en cours a été sautée */
	next: PublicQuestion | null;
};

/** Tableau projeté : l'état de la course pour son prof, jamais un identifiant d'élève */
export interface RaceBoard {
	raceId: string;
	status: RaceStatus;
	format: RaceFormat;
	joinCode: string;
	title: string;
	className: string;
	strideCount: number;
	winnerTeam: number | null;
	startedAt: string | null;
	teams: RaceStanding[];
	/** Cavaliers : écurie et nom de course seulement */
	riders: Array<{ teamIndex: number; raceName: string }>;
	/** Signalements de questions, sans rang ni nom */
	flagCount: number;
}

/** Une question de la course finie, pour le prof : énoncé, correction, réussite (sans nom) */
export interface RaceQuestionReview {
	position: number;
	/** Instance complète (correction comprise), sans graine */
	instance: QuestionInstance;
	correctCount: number;
	wrongCount: number;
}

export class GrandPrixError extends Error {
	constructor(
		public status: number,
		message: string,
		public details?: Record<string, unknown>
	) {
		super(message);
		this.name = 'GrandPrixError';
	}
}

interface RaceRow {
	id: string;
	teacher_id: string;
	status: RaceStatus;
	format: RaceFormat;
	question_count: number;
	winner_team: number | null;
}

interface FunctionResult {
	outcome: string;
	[key: string]: unknown;
}

// Constantes
const UNAVAILABLE = 'Le Grand Prix est indisponible, réessayer dans un instant';
const NO_QUESTION = "Cette série n'a pas de question à corriger";
const CODE_ATTEMPTS = 8;
const LOG = '[grand-prix]';

/** Erreurs du code commun aux jeux de classe : levées en `GrandPrixError` */
const ERRORS: GameErrors = {
	logLabel: LOG,
	fail(status, message) {
		throw new GrandPrixError(status, message);
	},
	unavailable() {
		throw new GrandPrixError(500, UNAVAILABLE);
	}
};

// Functions

function randomOf(actors: RaceActors): (max: number) => number {
	return actors.randomInt ?? cryptoRandomInt;
}

/** Noms de course mélangés, puis des variantes numérotées (classe très nombreuse) */
export function shuffledRaceNames(randomInt: (max: number) => number): string[] {
	const names: string[] = [...RACE_NAMES];
	for (let i = names.length - 1; i > 0; i--) {
		const j = randomInt(i);
		[names[i], names[j]] = [names[j], names[i]];
	}
	return [...names, ...names.map((name) => `${name} II`)];
}

/** Réponse d'une fonction `grand_prix_*` (objet JSON) */
async function callRaceFunction(
	service: Db,
	name:
		| 'grand_prix_join'
		| 'grand_prix_start'
		| 'grand_prix_answer'
		| 'grand_prix_answer_context'
		| 'grand_prix_stop'
		| 'grand_prix_flag',
	args: Record<string, unknown>
): Promise<FunctionResult> {
	const { data, error } = await service.rpc(name as never, args as never);
	const result = data as unknown;
	if (error || !result || typeof result !== 'object' || !('outcome' in result)) {
		logger.error(`[grand-prix] ${name} en échec :`, error);
		throw new GrandPrixError(500, UNAVAILABLE);
	}
	return result as FunctionResult;
}

async function readRace(service: Db, raceId: string): Promise<RaceRow | null> {
	const { data, error } = await service
		.from('grand_prix_races')
		.select('id, teacher_id, status, format, question_count, winner_team')
		.eq('id', raceId)
		.maybeSingle();
	if (error) {
		logger.error('[grand-prix] Course illisible :', error);
		throw new GrandPrixError(500, UNAVAILABLE);
	}
	return data as RaceRow | null;
}

async function readStandings(service: Db, raceId: string): Promise<RaceStanding[]> {
	const { data, error } = await service
		.from('grand_prix_teams')
		.select('team_index, strides, finish_line')
		.eq('race_id', raceId);
	if (error) {
		logger.error('[grand-prix] Écuries illisibles :', error);
		throw new GrandPrixError(500, UNAVAILABLE);
	}
	return (data ?? []).map((t) => ({
		teamIndex: t.team_index,
		strides: t.strides,
		finishLine: t.finish_line
	}));
}

/** Question de rang `position` : les tours bouclent au-delà des questions tirées */
async function readQuestion(
	service: Db,
	race: RaceRow,
	position: number
): Promise<{ templateId: string; instance: QuestionInstance }> {
	const { data, error } = await service
		.from('grand_prix_questions')
		.select('template_id, instance')
		.eq('race_id', race.id)
		.eq('position', position % race.question_count)
		.maybeSingle();
	// La graine ne quitte jamais le serveur (D18)
	const instance = storedInstanceWithoutSeed(data?.instance);
	if (error || !data || !instance) {
		logger.error('[grand-prix] Question illisible :', { raceId: race.id, position, error });
		throw new GrandPrixError(500, UNAVAILABLE);
	}
	return { templateId: data.template_id, instance };
}

async function publicQuestionAt(
	service: Db,
	race: RaceRow,
	position: number
): Promise<PublicQuestion> {
	const { instance } = await readQuestion(service, race, position);
	return toPublicQuestion(instance, { position, delaySeconds: 0 });
}

/** Bilan d'un cavalier d'après le classement des écuries (déjà lu) */
function summaryFrom(
	standings: RaceStanding[],
	race: Pick<RaceRow, 'winner_team'>,
	rider: { team_index: number; correct_count: number; wrong_count: number }
): RiderSummary {
	const ranked = rankStandings(standings);
	// Le vainqueur passe en tête, même à égalité de part de piste (arrivée)
	const order =
		race.winner_team === null
			? ranked
			: [
					...ranked.filter((s) => s.teamIndex === race.winner_team),
					...ranked.filter((s) => s.teamIndex !== race.winner_team)
				];
	const index = order.findIndex((s) => s.teamIndex === rider.team_index);
	return {
		correctCount: rider.correct_count,
		wrongCount: rider.wrong_count,
		place: index < 0 ? order.length + 1 : index + 1,
		winnerTeam: race.winner_team
	};
}

async function riderSummary(
	service: Db,
	race: RaceRow,
	rider: { team_index: number; correct_count: number; wrong_count: number }
): Promise<RiderSummary> {
	return summaryFrom(await readStandings(service, race.id), race, rider);
}

/** Course du prof (lue en service, propriété vérifiée ici) */
async function teacherRace(actors: RaceActors, raceId: string): Promise<RaceRow> {
	const race = await readRace(actors.service, raceId);
	if (!race || race.teacher_id !== actors.userId) {
		throw new GrandPrixError(404, 'Course introuvable');
	}
	return race;
}

// ============================================================================
// LANCER
// ============================================================================

/**
 * Questions de la course : tours successifs de la série (graines neuves à
 * chaque tour), jusqu'à MIN_RACE_QUESTIONS, au plus MAX_RACE_QUESTIONS.
 * Chaque tour est mélangé. Mêmes questions pour tous, dans le même ordre.
 */
export function drawRaceQuestions(
	items: readonly SeriesItem[],
	templates: readonly QuestionTemplate[],
	randomInt: (max: number) => number
): DrawnGameQuestion[] {
	return drawGameQuestions(items, templates, randomInt, {
		min: MIN_RACE_QUESTIONS,
		max: MAX_RACE_QUESTIONS,
		// Série d'une seule question : autant de tours que de questions
		maxRounds: MIN_RACE_QUESTIONS,
		logLabel: LOG
	});
}

/** Course non finie de la classe, s'il y en a une */
async function openRaceOfClass(
	service: Db,
	classId: string
): Promise<{ id: string; join_code: string; teacher_id: string } | null> {
	const { data, error } = await service
		.from('grand_prix_races')
		.select('id, join_code, teacher_id')
		.eq('class_id', classId)
		.neq('status', 'finished')
		.maybeSingle();
	if (error) {
		logger.error('[grand-prix] Courses de la classe illisibles :', error);
		throw new GrandPrixError(500, UNAVAILABLE);
	}
	return data;
}

function existingResult(
	actors: RaceActors,
	open: { id: string; join_code: string; teacher_id: string }
): LaunchResult {
	if (open.teacher_id !== actors.userId) {
		throw new GrandPrixError(409, 'Cette classe a déjà une course en cours');
	}
	return { raceId: open.id, joinCode: open.join_code, existing: true };
}

/**
 * Bataille contre le Czar non finie de la classe (ADR 0056, Q4) ; une bataille au
 * sablier vide compte encore ici, mais le trigger la termine avant l'insertion :
 * seule une bataille vraiment ouverte refuse le lancement (voir `launchRace`).
 */
async function openBattleOfClass(service: Db, classId: string): Promise<string | null> {
	const { data, error } = await service
		.from('czar_battles')
		.select('id, ends_at, status')
		.eq('class_id', classId)
		.neq('status', 'finished')
		.maybeSingle();
	if (error) {
		logger.error('[grand-prix] Batailles de la classe illisibles :', error);
		throw new GrandPrixError(500, UNAVAILABLE);
	}
	// Sablier vide depuis plus de 2 s : le trigger la terminera, elle ne bloque pas
	if (data?.status === 'running' && data.ends_at && Date.parse(data.ends_at) + 2_000 < Date.now()) {
		return null;
	}
	return data?.id ?? null;
}

/** Refus : une bataille contre le Czar est ouverte dans la classe ; son adresse est jointe */
function battleOpen(battleId: string): never {
	throw new GrandPrixError(
		409,
		'Cette classe a une bataille contre le Czar en cours : la finir avant le Grand Prix',
		{ openGame: { kind: 'czar', id: battleId } }
	);
}

/** Titre d'une course lancée du panier (série non enregistrée) */
export const CART_RACE_TITLE = 'Ma série';

export async function launchRace(actors: RaceActors, input: LaunchInput): Promise<LaunchResult> {
	const { userClient, service, userId } = actors;
	const randomInt = randomOf(actors);
	if (actors.role !== 'teacher') throw new GrandPrixError(403, 'Réservé au professeur');

	// La classe : lue sous RLS par le prof (mono-professeur : ses classes)
	const { data: klass, error: classError } = await userClient
		.from('classes')
		.select('id')
		.eq('id', input.classId)
		.maybeSingle();
	if (classError) {
		logger.error('[grand-prix] Classe illisible :', classError);
		throw new GrandPrixError(500, UNAVAILABLE);
	}
	if (!klass) throw new GrandPrixError(404, 'Classe introuvable');

	// Décision C : une seule course non finie par classe ; et aucune bataille contre le
	// Czar ouverte (une seule partie par classe, tous jeux confondus : ADR 0056, Q4)
	const open = await openRaceOfClass(service, input.classId);
	if (open) return existingResult(actors, open);
	const openBattle = await openBattleOfClass(service, input.classId);
	if (openBattle) battleOpen(openBattle);

	const { seriesId, title, items } = await readComposition(
		userClient,
		input,
		{ cart: CART_RACE_TITLE, untitled: 'Grand Prix' },
		ERRORS
	);
	const templates = await loadPublishedTemplates(
		userClient,
		[...new Set(items.map((item) => item.templateId))],
		ERRORS
	);
	const questions = drawRaceQuestions(items, templates, randomInt);
	if (questions.length === 0) throw new GrandPrixError(409, NO_QUESTION);

	const teamCount = input.format === 'solo' ? MAX_SOLO_RIDERS : input.teamCount;
	let raceId: string | null = null;
	let code = '';
	for (let attempt = 0; attempt < CODE_ATTEMPTS && !raceId; attempt++) {
		code = joinCode(randomInt);
		const { data, error } = await service
			.from('grand_prix_races')
			.insert({
				teacher_id: userId,
				class_id: input.classId,
				series_id: seriesId,
				title,
				join_code: code,
				format: input.format,
				team_count: teamCount,
				strides_per_rider: STRIDES_BY_LENGTH[input.format][input.length],
				stumble_seconds: STUMBLE_SECONDS,
				question_count: questions.length
			})
			.select('id')
			.single();
		if (data) {
			raceId = data.id;
		} else if (error?.code === '23505') {
			// Lancement simultané pour la même classe : c'est cette course-là
			const concurrent = await openRaceOfClass(service, input.classId);
			if (concurrent) return existingResult(actors, concurrent);
			// Sinon le code était pris : on en tire un autre
		} else if (error?.code === '23P01') {
			// Bataille lancée entre la vérification et l'insertion (trigger de l'ADR 0056)
			const concurrentBattle = await openBattleOfClass(service, input.classId);
			if (concurrentBattle) battleOpen(concurrentBattle);
			logger.error('[grand-prix] Partie ouverte introuvable après 23P01 :', error);
			throw new GrandPrixError(500, UNAVAILABLE);
		} else {
			logger.error('[grand-prix] Course non créée :', error);
			throw new GrandPrixError(500, UNAVAILABLE);
		}
	}
	if (!raceId) {
		logger.error('[grand-prix] Aucun code libre après plusieurs tirages');
		throw new GrandPrixError(500, UNAVAILABLE);
	}

	const teams = Array.from({ length: teamCount }, (_, index) => ({
		race_id: raceId,
		teacher_id: userId,
		team_index: index
	}));
	const rows = questions.map((question, position) => ({
		race_id: raceId,
		position,
		template_id: question.templateId,
		seed: question.seed,
		// Clé de regroupement : le modèle (un tour suivant reprend les mêmes)
		category_key: question.templateId,
		instance: toJson(question.instance)
	}));
	const [teamsWrite, questionsWrite] = await Promise.all([
		service.from('grand_prix_teams').insert(teams).select('team_index'),
		service.from('grand_prix_questions').insert(rows).select('position')
	]);
	if (
		teamsWrite.error ||
		questionsWrite.error ||
		teamsWrite.data?.length !== teams.length ||
		questionsWrite.data?.length !== rows.length
	) {
		logger.error('[grand-prix] Course incomplète, retirée :', {
			teams: teamsWrite.error,
			questions: questionsWrite.error
		});
		await service.from('grand_prix_races').delete().eq('id', raceId).select('id');
		throw new GrandPrixError(500, UNAVAILABLE);
	}

	return { raceId, joinCode: code, existing: false };
}

// ============================================================================
// REJOINDRE
// ============================================================================

const JOIN_REFUSALS: Record<string, [number, string]> = {
	not_found: [404, 'Aucune course avec ce code'],
	not_member: [403, 'Cette course est réservée à une autre classe'],
	teacher: [403, 'Le professeur ne monte pas en selle : la course est pour ses élèves'],
	started: [409, 'La course est partie, tu courras la prochaine'],
	finished: [409, 'Cette course est terminée'],
	full: [409, `La course est complète (${MAX_SOLO_RIDERS} cavaliers)`],
	no_name: [409, 'La course est complète']
};

export async function joinRace(actors: RaceActors, code: string): Promise<JoinResult> {
	const { service, userId } = actors;

	// La plus récente course de ce code (une course finie le libère)
	const { data: found, error } = await service
		.from('grand_prix_races')
		.select('id, status, format')
		.eq('join_code', code)
		.order('created_at', { ascending: false })
		.limit(1)
		.maybeSingle();
	if (error) {
		logger.error('[grand-prix] Code illisible :', error);
		throw new GrandPrixError(500, UNAVAILABLE);
	}
	if (!found) throw new GrandPrixError(404, 'Aucune course avec ce code');

	const result = await callRaceFunction(service, 'grand_prix_join', {
		p_race_id: found.id,
		p_student_id: userId,
		p_names: shuffledRaceNames(randomOf(actors))
	});
	if (result.outcome === 'joined' || result.outcome === 'already') {
		const teamIndex = Number(result.team_index);
		const raceName = String(result.race_name);
		if (result.outcome === 'joined') {
			const { count } = await service
				.from('grand_prix_riders')
				.select('*', { count: 'exact', head: true })
				.eq('race_id', found.id);
			await actors.announce(found.id, 'rider_joined', {
				teamIndex,
				raceName,
				riderCount: count ?? 0
			});
		}
		return { raceId: found.id, teamIndex, raceName, format: found.format as RaceFormat };
	}
	const refusal = JOIN_REFUSALS[result.outcome];
	if (refusal) throw new GrandPrixError(refusal[0], refusal[1]);
	logger.error('[grand-prix] Inscription impossible :', result.outcome);
	throw new GrandPrixError(500, UNAVAILABLE);
}

// ============================================================================
// ÉTAT DU CAVALIER (page rechargée)
// ============================================================================

export async function readRiderState(actors: RaceActors, raceId: string): Promise<RiderState> {
	const { service, userId } = actors;
	// Un seul appel : la course et SON cavalier. `!inner` + filtre sur l'élève de la session :
	// pas cavalier (ou course inconnue) = aucune ligne = 404, comme avant.
	const { data, error } = await service
		.from('grand_prix_races')
		.select(
			'id, teacher_id, status, format, question_count, winner_team, ' +
				'grand_prix_riders!inner(team_index, race_name, next_position, correct_count, wrong_count, stumbled_until)'
		)
		.eq('id', raceId)
		.eq('grand_prix_riders.student_id', userId)
		.maybeSingle();
	if (error) {
		logger.error('[grand-prix] Cavalier illisible :', error);
		throw new GrandPrixError(500, UNAVAILABLE);
	}
	const { grand_prix_riders: riders, ...race } = (data ?? {}) as unknown as Partial<RaceRow> & {
		grand_prix_riders?: Array<{
			team_index: number;
			race_name: string;
			next_position: number;
			correct_count: number;
			wrong_count: number;
			stumbled_until: string | null;
		}>;
	};
	const rider = riders?.[0];
	if (!rider || !data) throw new GrandPrixError(404, 'Course introuvable');
	const raceRow = race as RaceRow;

	return {
		raceId,
		status: raceRow.status,
		format: raceRow.format,
		teamIndex: rider.team_index,
		raceName: rider.race_name,
		question:
			raceRow.status === 'running'
				? await publicQuestionAt(service, raceRow, rider.next_position)
				: null,
		stumbledUntil: raceRow.status === 'running' ? rider.stumbled_until : null,
		summary: raceRow.status === 'finished' ? await riderSummary(service, raceRow, rider) : null
	};
}

// ============================================================================
// DÉPART, ARRÊT, ABANDON (prof de la course)
// ============================================================================

export async function startRace(
	actors: RaceActors,
	raceId: string
): Promise<{ teams: Array<{ teamIndex: number; finishLine: number }> }> {
	const result = await callRaceFunction(actors.service, 'grand_prix_start', {
		p_race_id: raceId,
		p_teacher_id: actors.userId
	});
	if (result.outcome === 'not_found') throw new GrandPrixError(404, 'Course introuvable');
	if (result.outcome === 'not_lobby') throw new GrandPrixError(409, 'La course est déjà partie');
	if (result.outcome === 'too_few') {
		throw new GrandPrixError(409, 'Il faut au moins 2 cavaliers pour donner le départ');
	}
	if (result.outcome !== 'started' || !Array.isArray(result.teams)) {
		logger.error('[grand-prix] Départ impossible :', result.outcome);
		throw new GrandPrixError(500, UNAVAILABLE);
	}
	const teams = (result.teams as Array<{ team_index: number; finish_line: number }>).map((t) => ({
		teamIndex: t.team_index,
		finishLine: t.finish_line
	}));
	await actors.announce(raceId, 'started', { teams });
	return { teams };
}

export async function stopRace(
	actors: RaceActors,
	raceId: string
): Promise<{ winnerTeam: number | null; standings: RaceStanding[] }> {
	const result = await callRaceFunction(actors.service, 'grand_prix_stop', {
		p_race_id: raceId,
		p_teacher_id: actors.userId
	});
	if (result.outcome === 'not_found') throw new GrandPrixError(404, 'Course introuvable');
	if (result.outcome === 'not_running') {
		throw new GrandPrixError(409, "La course n'est pas en cours");
	}
	if (result.outcome !== 'stopped') {
		logger.error('[grand-prix] Arrêt impossible :', result.outcome);
		throw new GrandPrixError(500, UNAVAILABLE);
	}
	const winnerTeam = typeof result.winner_team === 'number' ? result.winner_team : null;
	const standings = rankStandings(await readStandings(actors.service, raceId));
	await actors.announce(raceId, 'finished', { winnerTeam, stopped: true, standings });
	return { winnerTeam, standings };
}

/** Abandon : au lobby comme en course ; la course est effacée, les traces restent */
export async function abandonRace(actors: RaceActors, raceId: string): Promise<void> {
	await teacherRace(actors, raceId);
	const { data, error } = await actors.service
		.from('grand_prix_races')
		.delete()
		.eq('id', raceId)
		.eq('teacher_id', actors.userId)
		.select('id');
	if (error) {
		logger.error('[grand-prix] Course non effacée :', error);
		throw new GrandPrixError(500, UNAVAILABLE);
	}
	if (!data || data.length === 0) throw new GrandPrixError(404, 'Course introuvable');
	// Annoncée APRÈS l'effacement : une course restée en base n'est jamais dite abandonnée
	await actors.announce(raceId, 'abandoned', {});
}

// ============================================================================
// TABLEAU ET QUESTIONS (prof de la course)
// ============================================================================

export async function readRaceBoard(actors: RaceActors, raceId: string): Promise<RaceBoard> {
	const { service } = actors;
	// Un seul appel pour la course, sa classe, ses cavaliers et ses écuries (lecture en
	// service, propriété vérifiée ici). Jamais `student_id` : le tableau est projeté devant la classe.
	const { data, error } = await service
		.from('grand_prix_races')
		.select(
			'id, teacher_id, status, format, join_code, title, strides_per_rider, winner_team, started_at, ' +
				'classes(name), grand_prix_riders(team_index, race_name, joined_at), ' +
				'grand_prix_teams(team_index, strides, finish_line)'
		)
		.eq('id', raceId)
		.order('joined_at', { referencedTable: 'grand_prix_riders' })
		.maybeSingle();
	if (error) {
		logger.error('[grand-prix] Course illisible :', error);
		throw new GrandPrixError(500, UNAVAILABLE);
	}
	const race = data as unknown as {
		id: string;
		teacher_id: string;
		status: string;
		format: string;
		join_code: string;
		title: string;
		strides_per_rider: number;
		winner_team: number | null;
		started_at: string | null;
		classes: { name: string } | null;
		grand_prix_riders: Array<{ team_index: number; race_name: string; joined_at: string }>;
		grand_prix_teams: Array<{ team_index: number; strides: number; finish_line: number | null }>;
	} | null;
	if (!race || race.teacher_id !== actors.userId) {
		throw new GrandPrixError(404, 'Course introuvable');
	}
	const { count, error: flagsError } = await service
		.from('grand_prix_flags')
		.select('*', { count: 'exact', head: true })
		.eq('race_id', raceId);
	if (flagsError) logger.error('[grand-prix] Signalements illisibles :', flagsError);
	return {
		raceId,
		status: race.status as RaceStatus,
		format: race.format as RaceFormat,
		joinCode: race.join_code,
		title: race.title,
		className: race.classes?.name ?? '',
		strideCount: race.strides_per_rider,
		winnerTeam: race.winner_team,
		startedAt: race.started_at,
		teams: race.grand_prix_teams
			.map((t) => ({ teamIndex: t.team_index, strides: t.strides, finishLine: t.finish_line }))
			.sort((x, y) => x.teamIndex - y.teamIndex),
		riders: race.grand_prix_riders.map((r) => ({ teamIndex: r.team_index, raceName: r.race_name })),
		flagCount: count ?? 0
	};
}

/**
 * Questions de la course FINIE auxquelles au moins un cavalier a répondu, dans
 * l'ordre, avec leur réussite (justes / fausses, sans nom). Prof de la course seul.
 */
export async function readRaceQuestions(
	actors: RaceActors,
	raceId: string
): Promise<RaceQuestionReview[]> {
	const race = await teacherRace(actors, raceId);
	if (race.status !== 'finished') {
		throw new GrandPrixError(409, "La course n'est pas finie");
	}
	const { data, error } = await actors.service
		.from('grand_prix_questions')
		.select('position, instance, correct_count, wrong_count')
		.eq('race_id', raceId)
		.order('position');
	if (error) {
		logger.error('[grand-prix] Questions illisibles :', error);
		throw new GrandPrixError(500, UNAVAILABLE);
	}
	return (data ?? [])
		.filter((q) => q.correct_count + q.wrong_count > 0)
		.flatMap((q) => {
			const instance = q.instance;
			if (!instance || typeof instance !== 'object' || Array.isArray(instance)) return [];
			// La graine ne quitte jamais le serveur (D18)
			const { seed: _seed, ...rest } = instance as unknown as QuestionInstance;
			return [
				{
					position: q.position,
					instance: rest as QuestionInstance,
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
	not_found: [404, 'Course introuvable'],
	not_rider: [404, 'Course introuvable'],
	not_started: [409, "La course n'est pas encore partie"],
	finished: [409, 'Course terminée'],
	wrong_position: [409, "Cette question n'est pas la tienne"],
	stumbling: [409, 'Ton cheval se relève…']
};

function refuseAnswer(result: FunctionResult): never {
	const refusal = ANSWER_REFUSALS[result.outcome];
	if (!refusal) {
		logger.error('[grand-prix] Réponse impossible :', result.outcome);
		throw new GrandPrixError(500, UNAVAILABLE);
	}
	const details: Record<string, unknown> = {};
	if (result.stumbled_until) details.stumbledUntil = result.stumbled_until;
	if (typeof result.next_position === 'number') details.nextPosition = result.next_position;
	throw new GrandPrixError(refusal[0], refusal[1], details);
}

/**
 * Contexte d'une réponse, rendu par `grand_prix_answer_context` : seulement ce
 * dont la réponse se sert (un statut inconnu ne devient pas une 500).
 */
const answerContextSchema = z.object({
	next_position: z.number().int().min(0),
	race: z.object({ status: z.string() }),
	question: z.object({ template_id: z.string(), instance: z.unknown() }).nullable()
});

/** Classement des écuries joint à la réponse qui franchit la ligne */
const finishStandingsSchema = z
	.array(
		z.object({
			team_index: z.number().int(),
			strides: z.number().int(),
			finish_line: z.number().int().nullable()
		})
	)
	.max(MAX_SOLO_RIDERS);

/**
 * Répondre : DEUX appels à la base autour de la correction (qui est faite ici,
 * ADR 0052). Le premier lit le rang du cavalier, la course et la question à
 * corriger ; le second enregistre le verdict et rend la suite (question
 * suivante, ou classement et compteurs à l'arrivée).
 */
export async function answerQuestion(
	actors: RaceActors,
	raceId: string,
	input: AnswerInput
): Promise<AnswerResult> {
	const { service, userId } = actors;

	const read = await callRaceFunction(service, 'grand_prix_answer_context', {
		p_race_id: raceId,
		p_student_id: userId,
		p_position: input.position
	});
	if (read.outcome === 'not_found') throw new GrandPrixError(404, 'Course introuvable');
	const context = answerContextSchema.safeParse(read);
	if (read.outcome !== 'ok' || !context.success) {
		logger.error('[grand-prix] Contexte de réponse illisible :', read.outcome);
		throw new GrandPrixError(500, UNAVAILABLE);
	}
	const { race, next_position: riderPosition, question } = context.data;
	if (race.status === 'lobby') refuseAnswer({ outcome: 'not_started' });
	if (race.status === 'finished') refuseAnswer({ outcome: 'finished' });
	if (input.position < riderPosition) {
		return { outcome: 'duplicate', state: await readRiderState(actors, raceId) };
	}
	if (input.position > riderPosition) {
		refuseAnswer({ outcome: 'wrong_position', next_position: riderPosition });
	}

	// Correction par le SERVEUR (ADR 0052) : tout verdict du navigateur est ignoré.
	// La graine ne quitte jamais le serveur (D18).
	const instance = storedInstanceWithoutSeed(question?.instance);
	if (!question || !instance) {
		logger.error('[grand-prix] Question illisible :', { raceId, position: input.position });
		throw new GrandPrixError(500, UNAVAILABLE);
	}
	const templateId = question.template_id;
	const { answer, verdict } = gradeGameAnswer(instance, input.values, ERRORS);

	const result = await callRaceFunction(service, 'grand_prix_answer', {
		p_race_id: raceId,
		p_student_id: userId,
		p_position: input.position,
		p_correct: verdict.isCorrect
	});
	if (result.outcome === 'duplicate') {
		return { outcome: 'duplicate', state: await readRiderState(actors, raceId) };
	}
	if (result.outcome !== 'recorded') refuseAnswer(result);

	const finished = result.finished === true;
	const teamIndex = Number(result.team_index);
	if (verdict.isCorrect) {
		await actors.announce(raceId, 'strides', { teamIndex, strides: Number(result.strides) });
	}
	const standings = finished ? finishStandings(result) : [];
	if (finished) {
		await actors.announce(raceId, 'finished', {
			winnerTeam: teamIndex,
			stopped: false,
			standings: rankStandings(standings)
		});
	}

	// Trace au lieu `grand_prix` et révision : verdict du serveur (non bloquant)
	await recordGameAnswer(actors, userId, { templateId, instance, verdict }, 'grand_prix', LOG);

	const missed = missedGameQuestion(input.position, instance, answer, verdict);

	return {
		outcome: 'recorded',
		isCorrect: verdict.isCorrect,
		missed,
		stumbledUntil: typeof result.stumbled_until === 'string' ? result.stumbled_until : null,
		next: finished ? null : nextQuestion(raceId, result),
		finished,
		summary: finished
			? summaryFrom(
					standings,
					{ winner_team: teamIndex },
					{
						team_index: teamIndex,
						correct_count: Number(result.correct_count),
						wrong_count: Number(result.wrong_count)
					}
				)
			: null
	};
}

/** Classement joint par `grand_prix_answer` à la réponse qui franchit la ligne */
function finishStandings(result: FunctionResult): RaceStanding[] {
	const parsed = finishStandingsSchema.safeParse(result.standings);
	if (!parsed.success) {
		logger.error('[grand-prix] Classement de fin illisible');
		throw new GrandPrixError(500, UNAVAILABLE);
	}
	return parsed.data.map((t) => ({
		teamIndex: t.team_index,
		strides: t.strides,
		finishLine: t.finish_line
	}));
}

/** Question suivante jointe par `grand_prix_answer`, sans sa graine (D18) */
function nextQuestion(raceId: string, result: FunctionResult): PublicQuestion {
	const position = Number(result.next_position);
	const instance = storedInstanceWithoutSeed(result.next_instance);
	if (!instance) {
		logger.error('[grand-prix] Question illisible :', { raceId, position });
		throw new GrandPrixError(500, UNAVAILABLE);
	}
	return toPublicQuestion(instance, { position, delaySeconds: 0 });
}

// ============================================================================
// SIGNALER (cavalier)
// ============================================================================

const FLAG_REFUSALS: Record<string, [number, string]> = {
	not_found: [404, 'Course introuvable'],
	not_rider: [404, 'Course introuvable'],
	not_started: [409, "La course n'est pas encore partie"],
	finished: [409, 'Course terminée'],
	wrong_position: [400, "Cette question n'est pas encore la tienne"],
	stumbling: [409, 'Ton cheval se relève…'],
	already_flagged: [409, 'Tu as déjà signalé cette question : cette fois, réponds-y']
};

/**
 * Signaler la question de rang `position` : la question en cours (signalée et
 * sautée) ou une question passée (signalée seulement). Le rapport est composé
 * ICI, à partir de la question tirée ; il a pour auteur le prof de la course.
 */
export async function flagQuestion(
	actors: RaceActors,
	raceId: string,
	position: number
): Promise<FlagResult> {
	const { service, userId } = actors;

	const { data: rider, error } = await service
		.from('grand_prix_riders')
		.select('next_position')
		.eq('race_id', raceId)
		.eq('student_id', userId)
		.maybeSingle();
	if (error) {
		logger.error('[grand-prix] Cavalier illisible :', error);
		throw new GrandPrixError(500, UNAVAILABLE);
	}
	const race = rider ? await readRace(service, raceId) : null;
	if (!rider || !race) throw new GrandPrixError(404, 'Course introuvable');
	if (race.status === 'lobby') refuseFlag({ outcome: 'not_started' });
	if (race.status === 'finished') refuseFlag({ outcome: 'finished' });
	// Rang non atteint : refusé avant de lire la question
	if (position > rider.next_position) refuseFlag({ outcome: 'wrong_position' });

	const questionPosition = position % race.question_count;
	const [{ data: drawn, error: drawnError }, { data: meta }] = await Promise.all([
		service
			.from('grand_prix_questions')
			.select('template_id, seed, instance')
			.eq('race_id', raceId)
			.eq('position', questionPosition)
			.maybeSingle(),
		service.from('grand_prix_races').select('title').eq('id', raceId).maybeSingle()
	]);
	const instance = drawn?.instance;
	if (
		drawnError ||
		!drawn ||
		!instance ||
		typeof instance !== 'object' ||
		Array.isArray(instance)
	) {
		logger.error('[grand-prix] Question illisible :', { raceId, position, error: drawnError });
		throw new GrandPrixError(500, UNAVAILABLE);
	}
	const report = composeFlagReport({
		raceId,
		raceTitle: meta?.title ?? 'Grand Prix',
		questionPosition,
		templateId: drawn.template_id,
		seed: drawn.seed,
		instance: instance as unknown as QuestionInstance
	});

	const result = await callRaceFunction(service, 'grand_prix_flag', {
		p_race_id: raceId,
		p_student_id: userId,
		p_position: position,
		p_title: report.title,
		p_description: report.description,
		p_context: report.context
	});
	if (result.outcome !== 'flagged') refuseFlag(result);

	if (result.new === true) {
		await actors.announce(raceId, 'flagged', { flagCount: Number(result.race_flags) });
	}
	const skipped = result.skipped === true;
	return {
		skipped,
		next: skipped ? await publicQuestionAt(service, race, Number(result.next_position)) : null
	};
}

function refuseFlag(result: FunctionResult): never {
	const refusal = FLAG_REFUSALS[result.outcome];
	if (!refusal) {
		logger.error('[grand-prix] Signalement impossible :', result.outcome);
		throw new GrandPrixError(500, UNAVAILABLE);
	}
	const details: Record<string, unknown> = {};
	if (result.stumbled_until) details.stumbledUntil = result.stumbled_until;
	throw new GrandPrixError(refusal[0], refusal[1], details);
}
