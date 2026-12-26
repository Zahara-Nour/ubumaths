/**
 * Tentatives d'évaluation corrigées par le serveur (chantier 5, ADR 0015)
 * =======================================================================
 *
 * Décisions Q32-Q39 de David (docs/archive/wip/series-formes-progress.md) :
 * - DÉMARRER (Q32, Q33) : le serveur crée la séance, tire pour chaque question
 *   un modèle et une graine, les enregistre (`evaluation_attempt_questions`,
 *   lisible par service_role seul) et renvoie la version PUBLIQUE des
 *   questions. La tentative compte dès ce moment, même abandonnée.
 * - REPRENDRE (Q34) : une tentative en cours est rendue telle quelle (mêmes
 *   questions, même ordre, régénérées depuis les graines), sans en compter une
 *   nouvelle ; les réponses déjà tapées ne sont pas gardées.
 * - ENVOYER (Q35-Q37, Q39) : le serveur régénère, corrige (`validateAnswer`),
 *   applique le barème, écrit réponses et note, puis alimente le SRS avec SON
 *   verdict. Tout verdict venu du navigateur est ignoré. Course : envoi reçu
 *   après temps limite + 30 s → note 0, réponses données gardées
 *   pour les révisions seulement (ADR 0060, `lateReviewsOf`). Q59 : la
 *   correction a un budget de temps total (`grading-budget.ts`) ; au-delà, les
 *   questions restantes valent 0 et la copie est quand même close et notée.
 *
 * DROITS. La base refuse toute écriture utilisateur sur une séance
 * d'évaluation (Q38) : les écritures passent par le client service_role
 * (`service`), APRÈS que ce module a vérifié lui-même l'identité (l'appelant
 * passe l'utilisateur de `locals`) et les droits, lus sous RLS avec le client
 * de l'utilisateur (`userClient`). Les graines ne quittent jamais le serveur.
 */

import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import { toJson } from '#lib/types/database-helpers.ts';
import type { SeriesItem } from '#lib/validation/series.ts';
import type { QuestionInstance, QuestionTemplate } from '#lib/questions/types.ts';
import type { AnswerData } from '#lib/types/question-display.ts';
import type { EvaluationWithSeries } from '#lib/types/evaluation.ts';
import type {
	CorrectedAnswer,
	CorrectedQuestion,
	EvaluationOverviewResponse,
	EvaluationSubmitResponse
} from '#lib/types/evaluation-attempt.ts';
import { DEFAULT_COURSE_TIME_LIMIT_SECONDS } from '#lib/types/evaluation-attempt.ts';
import { getAttemptsRemaining } from '#lib/types/evaluation.ts';
import { generateInstance } from '#lib/questions/generator/instance-generator.ts';
import { drawSeriesQuestions, MAX_QUESTION_SEED } from '#lib/questions/series-items.ts';
import {
	gestureAnswerLeaks,
	toPublicQuestion,
	type PublicQuestion
} from '#lib/questions/public-question.ts';
import {
	gradeOutOf20,
	isKnownForSrs,
	type QuestionVerdict,
	type SubmittedAnswer
} from '#lib/questions/grading.ts';
import {
	GRADING_BUDGET_EXCEEDED_FEEDBACK,
	gradeWithinBudget,
	type GradingBudget
} from '#lib/server/grading-budget.ts';
import { toOriginalChoiceValues } from '#lib/questions/choice-case.ts';
import { detailsWithinBudget, submittedCopyDetails } from '#lib/server/corrected-detail.ts';
import type { ValidationStatus } from '#lib/questions/types.ts';
import type { SeriesReview } from '#lib/server/srs/record-series-reviews.ts';
import { toQuestionTemplate, type QuestionTemplateRow } from '#lib/types/question-template.ts';
import { isDeadlinePassed } from '#lib/utils/dates.ts';
import {
	countAttempts,
	EvaluationError,
	getAssignmentWithEvaluation,
	isAssignmentRecipient
} from '#lib/server/evaluations.ts';
import { recordSeriesReviews } from '#lib/server/srs/record-series-reviews.ts';
import { isAnsweredAsChoice } from '#lib/questions/choice-from-errors.ts';
import {
	evaluationTraceOf,
	type EvaluationEndReason,
	type EvaluationTraceColumns
} from '#lib/server/evaluation-trace.ts';
import { addBuddyXpFromTest } from '#lib/server/buddy-xp-service.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('server/evaluation-attempts');

// Types
type Db = SupabaseClient<Database>;

export interface AttemptActors {
	/** Client de l'utilisateur (RLS) : toutes les LECTURES de droits */
	userClient: Db;
	/** Client service_role : les ÉCRITURES d'une évaluation, les graines */
	service: Db;
	userId: string;
	/** Rôle de l'utilisateur (aperçu du propriétaire ou de l'admin) */
	role: string;
	/** Horloge injectable (tests) */
	now?: () => Date;
	/** Hasard injectable (tests) : entier dans [0, max] */
	randomInt?: (max: number) => number;
	/** Budget de correction injectable (tests) : horloge, durée (Q59) */
	gradingBudget?: GradingBudget;
}

interface EvaluationSummary {
	id: string;
	form: 'interactive' | 'course';
	time_limit: number | null;
	title: string;
}

export type StartResult =
	| {
			kind: 'preview';
			evaluation: EvaluationSummary & { items: SeriesItem[] };
	  }
	| {
			kind: 'attempt';
			evaluation: EvaluationSummary;
			attemptId: string;
			resumed: boolean;
			/** Course : secondes restantes (≥ 0) ; Entraînement : null */
			remainingSeconds: number | null;
			questions: PublicQuestion[];
	  };

/** Page d'attente d'un contrôle assigné (`readEvaluationOverview`) */
export type EvaluationOverview = EvaluationOverviewResponse;

export interface SubmitInput {
	answers: Array<
		SubmittedAnswer & {
			position: number;
			timeSpent?: number;
			endReason?: EvaluationEndReason;
		}
	>;
}

export type { CorrectedQuestion };
export type SubmitResult = EvaluationSubmitResponse;

// Constantes
/** Tolérance réseau après la fin du chrono d'une Course (Q37) */
export const COURSE_GRACE_SECONDS = 30;

const VALIDATION_STATUSES: readonly ValidationStatus[] = [
	'correct',
	'unoptimal_form',
	'bad_form',
	'incorrect',
	'empty'
];

/**
 * Tentative déjà envoyée (409) : porte la copie DÉJÀ notée, reconstruite depuis
 * la base, pour qu'un élève dont la réponse s'est perdue en route voie sa note.
 */
export class AttemptAlreadySubmittedError extends EvaluationError {
	constructor(public readonly result: SubmitResult | null) {
		super(409, 'Cette tentative est déjà terminée');
		this.name = 'AttemptAlreadySubmittedError';
	}
}

/**
 * Q40 (David, 2026-10-01, choix a) : le SRS reçoit « su » pour une réponse
 * juste, ou en forme non optimale (½ point) comme en entraînement libre. Un ½
 * PARTIEL (cases vides, QCM incomplet) reste « À revoir ». La note ne compte
 * `is_correct` qu'à 1 point.
 */
export function srsReviewsOf(
	questions: ReadonlyArray<{ status: ValidationStatus; partial: boolean; instance?: unknown }>,
	templateIds: readonly string[],
	traces?: readonly EvaluationTraceColumns[]
): SeriesReview[] {
	return questions.map((question, index) => ({
		templateId: templateIds[index],
		success: isKnownForSrs(question),
		selfAssessed: false,
		...(traces?.[index] && { trace: traces[index] }),
		// Idée 4 : lu sur la copie figée par le serveur (demi-réussite, trace « en QCM »)
		...(isAnsweredAsChoice(question.instance) && { answeredAsChoice: true })
	}));
}

/**
 * Course envoyée hors délai (ADR 0060) : la note reste 0, mais les réponses
 * données comptent pour les révisions et les acquis. Une révision par réponse
 * réellement donnée et corrigée ; une question vide, une case choix illisible ou
 * une réponse laissée faute de budget (Q59) n'en laisse aucune.
 */
export function lateReviewsOf(
	questions: ReadonlyArray<{
		stored: { position: number; template_id: string; delay_seconds: number | null };
		instance: QuestionInstance;
	}>,
	answers: SubmitInput['answers'],
	timeLimitSeconds: number | null,
	budget?: GradingBudget
): SeriesReview[] {
	const byPosition = new Map(answers.map((answer) => [answer.position, answer]));
	const given = questions.flatMap(({ stored, instance }) => {
		const sent = byPosition.get(stored.position);
		if (!sent?.values) return [];
		const converted = toOriginalChoiceValues(instance, sent.values);
		if ('error' in converted) return [];
		return [{ stored, instance, sent, answer: { ...sent, values: converted.values } }];
	});
	const { verdicts } = gradeWithinBudget(given, budget);
	const graded = given
		.map((item, index) => ({ ...item, verdict: verdicts[index] }))
		.filter(
			({ verdict }) =>
				verdict.status !== 'empty' && verdict.feedback !== GRADING_BUDGET_EXCEEDED_FEEDBACK
		);
	return srsReviewsOf(
		graded.map(({ instance, verdict }) => ({ ...verdict, instance })),
		graded.map(({ stored }) => stored.template_id),
		graded.map(({ stored, sent }) =>
			evaluationTraceOf({
				form: 'course',
				delaySeconds: stored.delay_seconds,
				timeLimitSeconds,
				sent
			})
		)
	);
}

/** Supprime des lignes en service_role, avec contrôle : la RLS n'y est pour rien, une panne si */
async function deleteRows(
	service: Db,
	table: 'test_sessions' | 'test_answers',
	ids: string[],
	context: string
): Promise<boolean> {
	if (ids.length === 0) return true;
	const { data, error } = await service.from(table).delete().in('id', ids).select('id');
	if (error || (data?.length ?? 0) !== ids.length) {
		logger.error(`[evaluation-attempts] ${context} : suppression incomplète dans ${table}`, {
			ids,
			deleted: data?.length ?? 0,
			error
		});
		return false;
	}
	return true;
}

// Functions
function cryptoRandomInt(max: number): number {
	// Entier uniforme dans [0, max], max ≤ 2^31 - 1 (rejet pour éviter le biais)
	const range = max + 1;
	const limit = Math.floor(0x1_0000_0000 / range) * range;
	const buffer = new Uint32Array(1);
	for (;;) {
		crypto.getRandomValues(buffer);
		if (buffer[0] < limit) return buffer[0] % range;
	}
}

/**
 * Ordre des questions d'une tentative (V72). « Mélanger l'ordre des questions »
 * coché → mélange de Fisher-Yates par `randomInt` ; sinon l'ordre de la série.
 * Rend une copie : la liste reçue reste intacte.
 */
export function attemptOrder<T>(
	items: readonly T[],
	shuffle: boolean,
	randomInt: (max: number) => number
): T[] {
	const order = [...items];
	if (!shuffle) return order;
	for (let i = order.length - 1; i > 0; i--) {
		const j = randomInt(i);
		[order[i], order[j]] = [order[j], order[i]];
	}
	return order;
}

function summary(evaluation: EvaluationWithSeries): EvaluationSummary {
	return {
		id: evaluation.id,
		form: evaluation.form,
		time_limit: evaluation.time_limit,
		title: evaluation.series.title
	};
}

function remainingSeconds(
	session: { mode: string; time_limit: number | null; created_at: string | null },
	now: Date
): number | null {
	if (session.mode !== 'course' || !session.time_limit || !session.created_at) return null;
	const elapsed = (now.getTime() - new Date(session.created_at).getTime()) / 1000;
	return Math.max(0, Math.floor(session.time_limit - elapsed));
}

/** Modèles de la série (publiés, lus sous RLS par l'élève) */
async function loadSeriesTemplates(
	userClient: Db,
	items: readonly SeriesItem[]
): Promise<QuestionTemplate[]> {
	const ids = [...new Set(items.map((item) => item.templateId))];
	if (ids.length === 0) return [];

	const { data, error } = await userClient
		.from('question_templates')
		.select('*')
		.eq('status', 'published')
		.in('id', ids);

	if (error) {
		logger.error('[evaluation-attempts] Modèles illisibles :', error);
		throw new EvaluationError(500, 'Impossible de préparer le contrôle, réessayer dans un instant');
	}
	return ((data ?? []) as QuestionTemplateRow[]).map(toQuestionTemplate);
}

interface StoredQuestion {
	position: number;
	template_id: string;
	seed: number;
	delay_seconds: number;
}

/** Instance figée lue en base (objet JSON écrit par le serveur au démarrage) */
function frozenInstanceOf(value: unknown): QuestionInstance | null {
	return value && typeof value === 'object' && !Array.isArray(value)
		? (value as QuestionInstance)
		: null;
}

/** L'instance sans sa graine : la graine ne quitte jamais sa colonne (D18) */
function withoutSeed(instance: QuestionInstance): QuestionInstance {
	const { seed: _seed, ...rest } = instance;
	return rest;
}

/**
 * Questions d'une tentative (service_role). Q42 : l'instance FIGÉE au
 * démarrage fait foi — un modèle modifié ou repassé en brouillon depuis ne
 * change ni la question reprise ni la correction. Repli pour une ligne sans
 * instance (tentative antérieure à Q42) : régénération depuis modèle + graine.
 */
async function regenerateAttempt(
	service: Db,
	attemptId: string
): Promise<Array<{ stored: StoredQuestion; instance: QuestionInstance }>> {
	const { data: rows, error } = await service
		.from('evaluation_attempt_questions')
		.select('position, template_id, seed, delay_seconds, instance')
		.eq('test_session_id', attemptId)
		.order('position', { ascending: true });

	if (error) {
		logger.error('[evaluation-attempts] Questions de la tentative illisibles :', error);
		throw new EvaluationError(500, 'Impossible de relire la tentative, réessayer dans un instant');
	}
	const stored = rows ?? [];
	if (stored.length === 0) {
		throw new EvaluationError(500, 'Cette tentative ne contient aucune question');
	}

	const toRegenerate = stored.filter((row) => !frozenInstanceOf(row.instance));
	const templates = new Map<string, QuestionTemplate>();
	if (toRegenerate.length > 0) {
		const templateIds = [...new Set(toRegenerate.map((row) => row.template_id))];
		const { data: templateRows, error: templatesError } = await service
			.from('question_templates')
			.select('*')
			.in('id', templateIds);

		if (templatesError) {
			logger.error('[evaluation-attempts] Modèles de la tentative illisibles :', templatesError);
			throw new EvaluationError(
				500,
				'Impossible de relire la tentative, réessayer dans un instant'
			);
		}
		for (const row of (templateRows ?? []) as QuestionTemplateRow[]) {
			templates.set(row.id, toQuestionTemplate(row));
		}
	}

	return stored.map(({ instance: frozen, ...row }) => {
		const instance = frozenInstanceOf(frozen);
		if (instance) return { stored: row, instance: withoutSeed(instance) };

		const template = templates.get(row.template_id);
		const result = template ? generateInstance(template, row.seed) : null;
		if (!result || !result.success) {
			logger.error('[evaluation-attempts] Régénération impossible :', {
				attemptId,
				position: row.position,
				templateId: row.template_id
			});
			throw new EvaluationError(500, 'Impossible de relire la tentative, à signaler au professeur');
		}
		return { stored: row, instance: withoutSeed(result.instance) };
	});
}

function toPublicQuestions(
	questions: Array<{ stored: StoredQuestion; instance: QuestionInstance }>
): PublicQuestion[] {
	return questions.map(({ stored, instance }) =>
		toPublicQuestion(instance, { position: stored.position, delaySeconds: stored.delay_seconds })
	);
}

/** Tentative en cours : de quoi la reprendre et calculer son temps restant */
interface OpenAttempt {
	id: string;
	mode: string;
	time_limit: number | null;
	created_at: string | null;
}

/** Tentative en cours de l'élève (la plus ANCIENNE s'il y en a plusieurs) */
async function findOpenAttempt(
	userClient: Db,
	evaluationId: string,
	userId: string
): Promise<OpenAttempt | null> {
	const { data, error } = await userClient
		.from('test_sessions')
		.select('id, mode, time_limit, created_at')
		.eq('evaluation_id', evaluationId)
		.eq('user_id', userId)
		.is('completed_at', null)
		.order('created_at', { ascending: true })
		// Égalité de date (même milliseconde) : un départage stable
		.order('id', { ascending: true })
		.limit(1);

	if (error) {
		logger.error('[evaluation-attempts] Tentatives illisibles :', error);
		throw new EvaluationError(500, 'Impossible de vérifier les tentatives précédentes');
	}
	return data?.[0] ?? null;
}

/**
 * Droits sur une assignation, communs au démarrage et à la page d'attente.
 * Lectures sous RLS seulement (client de l'utilisateur), aucune écriture.
 *
 * - propriétaire ou admin non destinataire → aperçu ;
 * - destinataire, évaluation publiée → sa tentative en cours (Q34 : elle se
 *   reprend, même après la date limite, Q37) ou, sans elle, le droit d'en
 *   commencer une (date limite, tentatives restantes, Q33).
 *
 * @throws EvaluationError 404 (introuvable, non destinataire, brouillon,
 *   membre archivé), 403 (date limite passée, tentatives épuisées), 500
 */
async function resolveAssignmentAccess(
	actors: AttemptActors,
	assignmentId: string
): Promise<
	| { kind: 'preview'; evaluation: EvaluationWithSeries }
	| {
			kind: 'recipient';
			evaluation: EvaluationWithSeries;
			open: OpenAttempt | null;
	  }
> {
	const { userClient, userId } = actors;

	const found = await getAssignmentWithEvaluation(userClient, assignmentId);
	if (!found) throw new EvaluationError(404, 'Contrôle introuvable');
	const { assignment, evaluation } = found;

	const recipient = await isAssignmentRecipient(userClient, assignment, userId);
	if (!recipient) {
		// Aperçu : propriétaire ou admin, questions générées par le navigateur,
		// rien n'est rattaché à l'évaluation (une séance rattachée verrouille la série)
		if (
			actors.role === 'admin' ||
			(actors.role === 'teacher' && evaluation.created_by === userId)
		) {
			return { kind: 'preview', evaluation };
		}
		throw new EvaluationError(404, 'Contrôle introuvable');
	}
	// Archivé (D22) : l'élève le relit (copie, note) mais ne compose plus, même
	// une tentative ouverte avant l'archivage
	if (evaluation.status === 'archived') {
		throw new EvaluationError(403, 'Ce contrôle est archivé');
	}
	if (evaluation.status !== 'published') throw new EvaluationError(404, 'Contrôle introuvable');

	const open = await findOpenAttempt(userClient, evaluation.id, userId);
	if (open) return { kind: 'recipient', evaluation, open };

	if (isDeadlinePassed(evaluation.deadline)) {
		throw new EvaluationError(403, 'La date limite est dépassée');
	}
	// Q33 : toute séance compte, abandonnée comprise
	const attempts = await countAttempts(userClient, evaluation.id, userId);
	const remaining = getAttemptsRemaining(attempts, evaluation.max_attempts);
	if (remaining !== null && remaining <= 0) {
		throw new EvaluationError(403, 'Nombre maximal de tentatives atteint');
	}
	return { kind: 'recipient', evaluation, open: null };
}

/**
 * Page d'attente d'un contrôle assigné (chantier `diaporama-reglages`, PR 2b) :
 * ce que l'élève voit AVANT de démarrer. Lecture SEULE : mêmes droits et mêmes
 * refus que `startEvaluationAttempt`, aucune séance créée, rien d'écrit.
 *
 * - tentative en cours : ses questions (comptées en service_role, la table est
 *   fermée aux élèves ; seules les durées sont lues) et son temps RESTANT ;
 * - sinon (aperçu compris) : un tirage à blanc, comme au démarrage (cartes de
 *   cours exclues, modèles aux questions épuisées, énoncés qui fuient écartés) ;
 *   aucune question → 409 dès la page d'attente.
 *
 * @throws EvaluationError comme `startEvaluationAttempt` (404, 403, 500)
 */
export async function readEvaluationOverview(
	actors: AttemptActors,
	assignmentId: string
): Promise<EvaluationOverview> {
	const now = actors.now ?? (() => new Date());
	const access = await resolveAssignmentAccess(actors, assignmentId);
	const { evaluation } = access;
	const isCourse = evaluation.form === 'course';

	if (access.kind === 'recipient' && access.open) {
		const { open } = access;
		const { data, error } = await actors.service
			.from('evaluation_attempt_questions')
			.select('delay_seconds')
			.eq('test_session_id', open.id);
		if (error) {
			logger.error('[evaluation-attempts] Questions de la tentative illisibles :', error);
			throw new EvaluationError(
				500,
				'Impossible de préparer le contrôle, réessayer dans un instant'
			);
		}
		const delays = (data ?? []).map((row) => row.delay_seconds);
		if (delays.length === 0) {
			// Une tentative ouverte a toujours ses questions (écrites au démarrage)
			logger.error('[evaluation-attempts] Tentative en cours sans questions :', open.id);
		}
		return {
			preview: false,
			evaluation: summary(evaluation),
			questionCount: delays.length,
			durationSeconds: isCourse
				? (remainingSeconds(open, now()) ??
					evaluation.time_limit ??
					DEFAULT_COURSE_TIME_LIMIT_SECONDS)
				: delays.reduce((sum, delay) => sum + delay, 0),
			resumed: true
		};
	}

	// Même tirage qu'au démarrage, à blanc (rien n'est gardé) : une ligne dont le
	// modèle n'a pas assez de questions distinctes en rend moins que demandé
	const items = evaluation.series.items;
	const templates = await loadSeriesTemplates(actors.userClient, items);
	const draws = drawSeriesQuestions(items, templates, {
		excludeCourseCards: true,
		// Case Python : jugée dans le navigateur seulement, jamais par le serveur (outil 49, Q1)
		excludePythonCases: true,
		choiceCases: true,
		nextSeed: () => (actors.randomInt ?? cryptoRandomInt)(MAX_QUESTION_SEED),
		onGenerationFailure: () => {}
	}).filter((draw) => gestureAnswerLeaks(draw.instance).length === 0);
	if (draws.length === 0) {
		throw new EvaluationError(
			409,
			"Ce contrôle n'a aucune question disponible, à signaler au professeur"
		);
	}
	const totalDelay = draws.reduce((sum, draw) => sum + draw.delaySeconds, 0);
	return {
		preview: access.kind === 'preview',
		evaluation: summary(evaluation),
		questionCount: draws.length,
		durationSeconds: isCourse
			? (evaluation.time_limit ?? DEFAULT_COURSE_TIME_LIMIT_SECONDS)
			: totalDelay,
		resumed: false
	};
}

/**
 * Démarrer (ou reprendre) une tentative. `assignmentId` : identifiant de
 * l'ASSIGNATION (liens `/automaths/test?assignment=<id>`).
 *
 * @throws EvaluationError 404 (introuvable, non destinataire, brouillon,
 *   membre archivé), 403 (date limite passée, tentatives épuisées), 409 (aucune
 *   question disponible), 500 (panne)
 */
export async function startEvaluationAttempt(
	actors: AttemptActors,
	assignmentId: string
): Promise<StartResult> {
	const { userClient, service, userId } = actors;
	const now = actors.now ?? (() => new Date());
	const randomInt = actors.randomInt ?? cryptoRandomInt;

	const access = await resolveAssignmentAccess(actors, assignmentId);
	if (access.kind === 'preview') {
		const { evaluation } = access;
		return {
			kind: 'preview',
			evaluation: { ...summary(evaluation), items: evaluation.series.items }
		};
	}
	const { evaluation, open } = access;

	if (open) {
		const questions = await regenerateAttempt(service, open.id);
		return {
			kind: 'attempt',
			evaluation: summary(evaluation),
			attemptId: open.id,
			resumed: true,
			remainingSeconds: remainingSeconds(open, now()),
			questions: toPublicQuestions(questions)
		};
	}

	// Tirage : même règle que `buildSeriesItems` (cartes de cours exclues)
	const items = evaluation.series.items;
	const templates = await loadSeriesTemplates(userClient, items);
	const draws = drawSeriesQuestions(items, templates, {
		excludeCourseCards: true,
		// Case Python : jugée dans le navigateur seulement, jamais par le serveur (outil 49, Q1)
		excludePythonCases: true,
		// Idée 4 : variations « en QCM » ; l'instance figée (Q42) garde la forme QCM
		choiceCases: true,
		nextSeed: () => randomInt(MAX_QUESTION_SEED),
		onGenerationFailure: (templateId, errors) =>
			logger.error('[evaluation-attempts] Génération impossible :', templateId, errors)
	});
	const generated: Array<{ stored: StoredQuestion; instance: QuestionInstance }> = [];
	// Ordre tiré UNE fois, au démarrage : les positions rangées le gardent à la reprise
	const ordered = attemptOrder(draws, evaluation.shuffle_questions, randomInt);
	// Une génération impossible est déjà omise par le tirage (journalisée ci-dessus)
	for (const draw of ordered) {
		// Énoncé masqué qui dirait encore la réponse (masque cassé) : écarté, jamais envoyé
		const leaks = gestureAnswerLeaks(draw.instance);
		if (leaks.length > 0) {
			logger.error(
				'[evaluation-attempts] Énoncé masqué qui dirait la réponse :',
				draw.template.id,
				leaks
			);
			continue;
		}
		generated.push({
			stored: {
				position: generated.length,
				template_id: draw.template.id,
				seed: draw.seed,
				delay_seconds: draw.delaySeconds
			},
			instance: draw.instance
		});
	}
	if (generated.length === 0) {
		throw new EvaluationError(
			409,
			"Ce contrôle n'a aucune question disponible, à signaler au professeur"
		);
	}

	const { data: session, error: sessionError } = await service
		.from('test_sessions')
		.insert({
			user_id: userId,
			evaluation_id: evaluation.id,
			mode: evaluation.form,
			items: toJson(items),
			total_questions: generated.length,
			time_limit: evaluation.form === 'course' ? evaluation.time_limit : null,
			completed_at: null
		})
		.select('id, mode, time_limit, created_at')
		.single();

	if (sessionError || !session) {
		logger.error('[evaluation-attempts] Séance non créée :', sessionError);
		throw new EvaluationError(
			500,
			'Impossible de commencer le contrôle, réessayer dans un instant'
		);
	}

	// Q42 : l'instance complète (réponses attendues comprises) est FIGÉE ici,
	// service_role seul ; elle ne sort jamais vers le navigateur
	const rows = generated.map(({ stored, instance }) => ({
		test_session_id: session.id,
		...stored,
		instance: toJson(withoutSeed(instance))
	}));
	const { data: written, error: questionsError } = await service
		.from('evaluation_attempt_questions')
		.insert(rows)
		.select('position');

	if (questionsError || (written?.length ?? 0) !== rows.length) {
		logger.error('[evaluation-attempts] Questions non enregistrées :', questionsError);
		// Une séance sans questions ne doit pas coûter une tentative
		await deleteRows(service, 'test_sessions', [session.id], 'questions non enregistrées');
		throw new EvaluationError(
			500,
			'Impossible de commencer le contrôle, réessayer dans un instant'
		);
	}

	// Double démarrage simultané (double clic, deux onglets) : la plus ancienne
	// tentative en cours l'emporte, la nôtre s'efface (graines comprises, CASCADE)
	const oldest = await findOpenAttempt(userClient, evaluation.id, userId);
	if (oldest && oldest.id !== session.id) {
		if (!(await deleteRows(service, 'test_sessions', [session.id], 'double démarrage'))) {
			throw new EvaluationError(
				500,
				'Impossible de commencer le contrôle, réessayer dans un instant'
			);
		}
		const questions = await regenerateAttempt(service, oldest.id);
		return {
			kind: 'attempt',
			evaluation: summary(evaluation),
			attemptId: oldest.id,
			resumed: true,
			remainingSeconds: remainingSeconds(oldest, now()),
			questions: toPublicQuestions(questions)
		};
	}

	return {
		kind: 'attempt',
		evaluation: summary(evaluation),
		attemptId: session.id,
		resumed: false,
		remainingSeconds: remainingSeconds(session, now()),
		questions: toPublicQuestions(generated)
	};
}

/** Réponse enregistrée : au format `AnswerData` que lisent les corrections */
/**
 * Réponse enregistrée : au format `AnswerData` que lisent les corrections
 * (case choix : indices d'ORIGINE, comme partout). En plus, de quoi reconstruire la
 * copie à l'identique (409) : message et nature du ½ point.
 */
function storedUserAnswer(
	question: CorrectedQuestion,
	timeSpent: number | undefined,
	submittedAt: string
): (AnswerData & { feedback?: string; partial: boolean }) | null {
	if (!question.answer) return null;
	return {
		value: question.answer.values ?? [],
		isCorrect: question.isCorrect,
		timeSpent: timeSpent ?? 0,
		attempts: 1,
		submittedAt,
		partial: question.partial,
		...(question.feedback && { feedback: question.feedback })
	};
}

/** Clé de la position dans `test_answers.question_instance` (appariement de la copie) */
const POSITION_KEY = 'attemptPosition';

/**
 * Copie servie : chaque question avec le statut de ses cases, recalculé (Q102 a,
 * lot 2 du résultat attendu). Budget de temps (Q59) : à l'envoi, ce que la
 * correction a LAISSÉ (`remainingMs`), pas un nouveau budget de 5 s ; à la
 * relecture d'une copie notée (aucune correction dans la requête), le budget entier.
 */
function withDetails(
	questions: readonly CorrectedQuestion[],
	budget: GradingBudget | undefined,
	remainingMs?: number
): CorrectedQuestion[] {
	const details = detailsWithinBudget(questions, {
		budgetMs: remainingMs ?? budget?.budgetMs,
		clock: budget?.clock
	});
	return questions.map((question, index) => ({ ...question, detail: details[index] }));
}

/** Statuts par case d'une copie déjà notée relue : budget réduit (Q173) */
function withSubmittedCopyDetails(
	questions: readonly CorrectedQuestion[],
	budget: GradingBudget | undefined
): CorrectedQuestion[] {
	const details = submittedCopyDetails(questions, {
		budgetMs: budget?.budgetMs,
		clock: budget?.clock
	});
	return questions.map((question, index) => ({ ...question, detail: details[index] }));
}

/**
 * Le contrôle d'une copie à envoyer est-il toujours publié ? Archivé (D22) :
 * une copie ouverte avant l'archivage ne s'envoie plus, comme elle ne se reprend
 * plus. Lu sous RLS, comme tous les droits : l'élève destinataire lit le
 * contrôle archivé (migration 20261205072436) ; invisible → 404.
 */
async function assertStillPublished(userClient: Db, evaluationId: string): Promise<void> {
	const { data, error } = await userClient
		.from('evaluations')
		.select('status')
		.eq('id', evaluationId)
		.maybeSingle();
	if (error) {
		logger.error('[evaluation-attempts] Statut du contrôle illisible :', error);
		throw new EvaluationError(500, 'Impossible de relire la tentative, réessayer dans un instant');
	}
	if (data?.status === 'archived') throw new EvaluationError(403, 'Ce contrôle est archivé');
	if (data?.status !== 'published') throw new EvaluationError(404, 'Tentative introuvable');
}

/**
 * Envoyer une tentative : corriger, noter, enregistrer.
 *
 * @throws EvaluationError 404 (séance inconnue, d'un autre, pas une évaluation),
 *   403 (contrôle archivé depuis l'ouverture ; rien n'est écrit), 409 (déjà
 *   terminée ; rien n'est écrit), 500 (panne)
 */
export async function submitEvaluationAttempt(
	actors: AttemptActors,
	attemptId: string,
	input: SubmitInput
): Promise<SubmitResult> {
	const { userClient, service, userId } = actors;
	const now = (actors.now ?? (() => new Date()))();
	const nowIso = now.toISOString();

	// Lu sous RLS : la séance d'un autre élève est invisible → 404
	const { data: session, error: sessionError } = await userClient
		.from('test_sessions')
		.select('id, user_id, evaluation_id, mode, time_limit, created_at, completed_at')
		.eq('id', attemptId)
		.maybeSingle();

	if (sessionError) {
		logger.error('[evaluation-attempts] Séance illisible :', sessionError);
		throw new EvaluationError(500, 'Impossible de relire la tentative, réessayer dans un instant');
	}
	if (!session || session.user_id !== userId || !session.evaluation_id) {
		throw new EvaluationError(404, 'Tentative introuvable');
	}
	if (session.completed_at) {
		throw new AttemptAlreadySubmittedError(await readSubmittedCopy(actors, attemptId));
	}
	await assertStillPublished(userClient, session.evaluation_id);

	const questions = await regenerateAttempt(service, attemptId);
	const totalQuestions = questions.length;

	// Q37 : Course reçue trop tard → close à 0, aucune réponse comptée dans la note
	// (elles partent aux révisions une fois la séance close, `lateReviewsOf`)
	const deadlineMs =
		session.mode === 'course' && session.time_limit && session.created_at
			? new Date(session.created_at).getTime() + (session.time_limit + COURSE_GRACE_SECONDS) * 1000
			: null;
	const late = deadlineMs !== null && now.getTime() > deadlineMs;

	const answersByPosition = new Map(input.answers.map((a) => [a.position, a]));
	const toGrade = questions.map(({ stored, instance: full }) => {
		// D18 : la graine ne quitte jamais le serveur, ni dans la réponse ni dans
		// `test_answers.question_instance` (lisible par l'élève et le prof)
		const { seed: _seed, ...instance } = full;
		const received = late ? null : (answersByPosition.get(stored.position) ?? null);
		// Question vide (fin et durée seules, PR 4 bis) : jugée vide, comme sans réponse
		const sent = received?.values ? received : null;
		// Cases choix : positions AFFICHÉES reçues → indices d'origine (corrigés et
		// enregistrés) ; illisibles → refus de l'envoi, rien n'est écrit
		let answer = sent;
		if (sent?.values) {
			const converted = toOriginalChoiceValues(instance, sent.values);
			if ('error' in converted) throw new EvaluationError(400, converted.error);
			answer = { ...sent, values: converted.values };
		}
		return { position: stored.position, instance, answer };
	});
	// Q59 : budget de temps TOTAL ; au-delà, les questions restantes valent 0 et
	// la copie est quand même close et notée
	const { verdicts, skipped, remainingMs } = gradeWithinBudget(toGrade, actors.gradingBudget);
	if (skipped > 0) {
		// Aucune donnée d'élève : seulement des comptes
		logger.warn(
			`[evaluation-attempts] Budget de correction épuisé : ${skipped} question(s) sur ${toGrade.length} non corrigée(s)`
		);
	}
	const corrected: CorrectedQuestion[] = toGrade.map(({ position, instance, answer }, index) => {
		const verdict: QuestionVerdict = verdicts[index];
		return {
			position,
			instance,
			answer: answer ? { ...(answer.values && { values: answer.values }) } : null,
			status: verdict.status,
			points: verdict.points,
			isCorrect: verdict.isCorrect,
			partial: verdict.partial,
			...(verdict.feedback && { feedback: verdict.feedback })
		};
	});

	const pointsEarned = corrected.reduce((sum, q) => sum + q.points, 0);
	const correctCount = corrected.filter((q) => q.isCorrect).length;
	const grade = gradeOutOf20(pointsEarned, totalQuestions);

	// Réponses d'abord (sauf retard), puis la séance, close SI ELLE NE L'ÉTAIT PAS
	let insertedIds: string[] = [];
	if (!late) {
		const rows = corrected.map((q, index) => ({
			test_session_id: attemptId,
			template_id: questions[index].stored.template_id,
			question_instance: toJson({ ...q.instance, [POSITION_KEY]: q.position }),
			user_answer: toJson(
				storedUserAnswer(q, answersByPosition.get(q.position)?.timeSpent, nowIso)
			),
			is_correct: q.isCorrect,
			points: q.points,
			status: q.status,
			time_spent: answersByPosition.get(q.position)?.timeSpent ?? null,
			attempts: 1
		}));
		const { data: written, error: answersError } = await service
			.from('test_answers')
			.insert(rows)
			.select('id');

		insertedIds = (written ?? []).map((row) => row.id);
		if (answersError || insertedIds.length !== rows.length) {
			logger.error('[evaluation-attempts] Réponses non enregistrées :', answersError);
			await deleteRows(service, 'test_answers', insertedIds, 'réponses partielles');
			throw new EvaluationError(500, "La copie n'a pas pu être enregistrée, réessayer");
		}
	}

	// Durée : mesurée par le SERVEUR (démarrage → envoi), jamais déclarée par le navigateur
	const timeSpent = session.created_at
		? Math.max(0, Math.round((now.getTime() - new Date(session.created_at).getTime()) / 1000))
		: null;

	const { data: closed, error: closeError } = await service
		.from('test_sessions')
		.update({
			completed_at: nowIso,
			points_earned: pointsEarned,
			grade,
			// Note sur 10 des écrans existants : la même note, sur 10
			score: grade / 2,
			time_spent: timeSpent
		})
		.eq('id', attemptId)
		.eq('user_id', userId)
		.is('completed_at', null)
		.select('id');

	if (closeError || !closed || closed.length === 0) {
		// Envoi concurrent déjà passé (0 ligne) ou panne : on retire NOS réponses
		await deleteRows(service, 'test_answers', insertedIds, 'envoi concurrent');
		if (closeError) {
			logger.error('[evaluation-attempts] Séance non close :', closeError);
			throw new EvaluationError(500, "La copie n'a pas pu être enregistrée, réessayer");
		}
		throw new AttemptAlreadySubmittedError(await readSubmittedCopy(actors, attemptId));
	}

	if (!late) {
		// Q39 : le verdict du SERVEUR alimente le SRS (corrigé par
		// l'application, jamais une auto-évaluation).
		// PR 4 bis : traces au lieu `evaluation`, écrites au client service (la
		// policy élève refuse ce lieu) ; FSRS et paquet au client de l'élève.
		const form = session.mode === 'course' ? 'course' : 'interactive';
		await recordSeriesReviews(
			userClient,
			userId,
			srsReviewsOf(
				corrected,
				questions.map(({ stored }) => stored.template_id),
				questions.map(({ stored }) =>
					evaluationTraceOf({
						form,
						delaySeconds: stored.delay_seconds,
						timeLimitSeconds: session.time_limit,
						sent: answersByPosition.get(stored.position) ?? null
					})
				)
			),
			{ logLabel: '[evaluation-attempts]', attemptsClient: service }
		);
		try {
			await addBuddyXpFromTest(
				userClient,
				userId,
				corrected.map((q) => ({ isCorrect: q.isCorrect, theme: undefined }))
			);
		} catch (xpError) {
			logger.error('[evaluation-attempts] XP non attribuée :', xpError);
		}
	} else {
		// ADR 0060 : hors délai, ni note ni XP, mais les réponses données comptent pour
		// les révisions. La copie est déjà close : une panne ici se journalise.
		try {
			await recordSeriesReviews(
				userClient,
				userId,
				lateReviewsOf(questions, input.answers, session.time_limit, actors.gradingBudget),
				{ logLabel: '[evaluation-attempts]', attemptsClient: service }
			);
		} catch (lateError) {
			logger.error('[evaluation-attempts] Réponses hors délai non enregistrées :', lateError);
		}
	}

	return {
		attemptId,
		late,
		grade,
		pointsEarned,
		totalQuestions,
		correctCount,
		// Le temps écoulé depuis la correction (écritures, SRS) n'est pas décompté :
		// seul le calcul compte dans le budget (Q59)
		questions: withDetails(corrected, actors.gradingBudget, remainingMs)
	};
}

/** Réponse enregistrée (`test_answers.user_answer`) → réponse envoyée */
function correctedAnswerOf(userAnswer: unknown): CorrectedAnswer | null {
	if (!userAnswer || typeof userAnswer !== 'object' || !('value' in userAnswer)) return null;
	const value = (userAnswer as { value: unknown }).value;
	if (Array.isArray(value)) return { values: value.map(String) };
	return null;
}

/** Champ texte / booléen d'une réponse enregistrée */
function storedField(userAnswer: unknown, key: 'feedback' | 'partial'): unknown {
	return userAnswer && typeof userAnswer === 'object' && key in userAnswer
		? (userAnswer as Record<string, unknown>)[key]
		: undefined;
}

/**
 * Copie DÉJÀ notée, reconstruite depuis la base : note de la séance, verdicts
 * de `test_answers` (lus sous RLS, ce sont ceux de l'élève), questions
 * régénérées depuis les graines pour l'ordre et la correction. `null` si elle
 * ne se reconstruit pas (la page renvoie alors aux résultats).
 */
export async function readSubmittedCopy(
	actors: AttemptActors,
	attemptId: string
): Promise<SubmitResult | null> {
	const { userClient, service, userId } = actors;
	try {
		const { data: session, error: sessionError } = await userClient
			.from('test_sessions')
			.select('id, user_id, grade, points_earned, completed_at')
			.eq('id', attemptId)
			.maybeSingle();
		if (sessionError || !session || session.user_id !== userId || !session.completed_at) {
			return null;
		}

		const { data: rows, error: answersError } = await userClient
			.from('test_answers')
			.select('template_id, question_instance, user_answer, is_correct, points, status')
			.eq('test_session_id', attemptId);
		if (answersError) return null;

		const questions = await regenerateAttempt(service, attemptId);
		// Une ligne par question, appariée sur la position rangée à l'écriture
		const byPosition = new Map(
			(rows ?? []).map((row) => [
				(row.question_instance as Record<string, unknown> | null)?.[POSITION_KEY],
				row
			])
		);
		const corrected: CorrectedQuestion[] = questions.map(({ stored, instance }) => {
			const row = byPosition.get(stored.position) ?? null;
			const status = VALIDATION_STATUSES.find((s) => s === row?.status) ?? 'empty';
			const points = Number(row?.points ?? 0);
			const feedback = storedField(row?.user_answer, 'feedback');
			return {
				position: stored.position,
				instance,
				answer: correctedAnswerOf(row?.user_answer),
				status,
				points: points === 1 ? 1 : points === 0.5 ? 0.5 : 0,
				isCorrect: row?.is_correct === true,
				partial: storedField(row?.user_answer, 'partial') === true,
				...(typeof feedback === 'string' && feedback && { feedback })
			};
		});

		return {
			attemptId,
			// Aucune réponse écrite pour une tentative close : Course reçue trop tard
			late: (rows ?? []).length === 0,
			grade: Number(session.grade ?? 0),
			pointsEarned: Number(session.points_earned ?? 0),
			totalQuestions: questions.length,
			correctCount: corrected.filter((q) => q.isCorrect).length,
			// Relecture seule (renvoi → 409) : budget réduit (Q173)
			questions: withSubmittedCopyDetails(corrected, actors.gradingBudget)
		};
	} catch (e) {
		logger.error('[evaluation-attempts] Copie notée non reconstruite :', e);
		return null;
	}
}
