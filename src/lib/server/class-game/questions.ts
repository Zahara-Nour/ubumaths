/**
 * Jeux de classe (Grand Prix, Bataille contre le Czar) — questions côté serveur
 * ============================================================================
 *
 * Ce que partagent les jeux lancés par le prof en classe (ADR 0052, ADR 0056) :
 * - LANCER : composition (série enregistrée relue sous RLS par le prof, ou
 *   panier déjà borné par Zod), modèles publiés relus sous RLS, questions
 *   tirées une fois pour toute la partie, par tours successifs de la série,
 *   chaque tour mélangé ;
 * - RÉPONDRE : correction par le SERVEUR (`gradeQuestion`), tout verdict du
 *   navigateur est ignoré ; trace au lieu du jeu et révision (FSRS) ;
 * - code d'accès tiré au hasard (crypto).
 *
 * Chaque jeu garde ses tables, ses fonctions SQL et ses messages : les erreurs
 * passent par `GameErrors`, pour que chaque jeu lève sa propre classe
 * d'erreur (`GrandPrixError`…) et que ses routes la reconnaissent.
 * Les graines et les réponses attendues ne quittent jamais le serveur, sauf la
 * correction de la question à laquelle l'élève vient de répondre faux.
 */

import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import {
	buildKindName,
	type BuildKind,
	type QuestionInstance,
	type QuestionTemplate,
	type ValidationStatus
} from '#lib/questions/types.ts';
import { drawSeriesQuestions, MAX_QUESTION_SEED } from '#lib/questions/series-items.ts';
import { gestureAnswerLeaks } from '#lib/questions/public-question.ts';
import { gradeQuestion, isKnownForSrs } from '#lib/questions/grading.ts';
import { toOriginalChoiceValues } from '#lib/questions/choice-case.ts';
import { isAnsweredAsChoice } from '#lib/questions/choice-from-errors.ts';
import { toQuestionTemplate, type QuestionTemplateRow } from '#lib/types/question-template.ts';
import type { CorrectedDetail } from '#lib/types/evaluation-attempt.ts';
import { detailOfCorrected } from '#lib/server/corrected-detail.ts';
import { parseStoredSeries } from '#lib/server/series-lines.ts';
import type { SeriesItem } from '#lib/validation/series.ts';
import type { ServerTraceColumns } from '#lib/server/evaluation-trace.ts';
import { recordSeriesReviews } from '#lib/server/srs/record-series-reviews.ts';
import { CHALLENGE_KINDS, JOIN_CODE_ALPHABET, JOIN_CODE_LENGTH } from '#lib/class-game/rules.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('server/class-game/questions');

// Types
type Db = SupabaseClient<Database>;

/** Erreurs d'un jeu : chaque jeu lève sa propre classe d'erreur */
export interface GameErrors {
	/** Préfixe des journaux (`[grand-prix]`…) */
	logLabel: string;
	/** Refus attendu (statut HTTP + message pour l'écran) */
	fail(status: number, message: string): never;
	/** Panne (base illisible…) : 500 avec le message « indisponible » du jeu */
	unavailable(): never;
}

/** Une question tirée pour la partie (la graine reste en base, côté serveur) */
export interface DrawnGameQuestion {
	templateId: string;
	seed: number;
	instance: QuestionInstance;
}

/** Un défi écarté du tirage : un bloc de défi, ou une épure (figure à budget de gestes) */
type ChallengeKind = BuildKind | 'epure';

/** Questions de la partie, et ce qui a été écarté (pour dire au prof pourquoi rien ne part) */
export interface GameDraw {
	questions: DrawnGameQuestion[];
	/** Blocs de défi des questions écartées */
	skippedChallenges: ChallengeKind[];
	/**
	 * Une question écartée pour une autre raison : carte de cours, case Python, modèle absent,
	 * génération en échec, geste qui livrerait la réponse
	 */
	skippedOthers: boolean;
}

// Constantes
const NO_QUESTION = "Cette série n'a pas de question à corriger";

/** Ce que l'élève voit après une erreur : la correction de SA question */
export interface MissedGameQuestion {
	position: number;
	instance: QuestionInstance;
	answer: { values: string[] } | null;
	status: ValidationStatus;
	detail: CorrectedDetail;
}

/** Composition de la partie : une série enregistrée OU le panier, jamais les deux */
export type GameComposition = { seriesId: string; items?: undefined } | { items: SeriesItem[] };

// Functions

/** Entier uniforme dans [0, max], max ≤ 2^31 - 1 (rejet pour éviter le biais) */
export function cryptoRandomInt(max: number): number {
	const range = max + 1;
	const limit = Math.floor(0x1_0000_0000 / range) * range;
	const buffer = new Uint32Array(1);
	for (;;) {
		crypto.getRandomValues(buffer);
		if (buffer[0] < limit) return buffer[0] % range;
	}
}

/** Code affiché au tableau (unicité vérifiée par la base, index unique) */
export function joinCode(randomInt: (max: number) => number): string {
	let code = '';
	for (let i = 0; i < JOIN_CODE_LENGTH; i++) {
		code += JOIN_CODE_ALPHABET[randomInt(JOIN_CODE_ALPHABET.length - 1)];
	}
	return code;
}

/**
 * Composition de la partie : la série enregistrée, relue sous RLS par le prof,
 * ou le panier tel qu'envoyé (déjà borné par Zod). Les modèles sont relus
 * ensuite sous RLS dans les deux cas (`loadPublishedTemplates`).
 */
export async function readComposition(
	userClient: Db,
	input: GameComposition,
	titles: { cart: string; untitled: string },
	errors: GameErrors
): Promise<{ seriesId: string | null; title: string; items: SeriesItem[] }> {
	if (input.items) return { seriesId: null, title: titles.cart, items: input.items };
	const { data: series, error } = await userClient
		.from('series')
		.select('id, title, items')
		.eq('id', input.seriesId)
		.maybeSingle();
	if (error) {
		logger.error(`${errors.logLabel} Série illisible :`, error);
		errors.unavailable();
	}
	if (!series) errors.fail(404, 'Série introuvable');
	return {
		seriesId: series.id,
		title: series.title.slice(0, 200) || titles.untitled,
		items: parseStoredSeries(series.id, series.items) ?? []
	};
}

/** Modèles publiés de la série, lus sous RLS par le prof */
export async function loadPublishedTemplates(
	userClient: Db,
	templateIds: string[],
	errors: GameErrors
): Promise<QuestionTemplate[]> {
	if (templateIds.length === 0) return [];
	const { data, error } = await userClient
		.from('question_templates')
		.select('*')
		.eq('status', 'published')
		.in('id', templateIds);
	if (error) {
		logger.error(`${errors.logLabel} Modèles illisibles :`, error);
		errors.unavailable();
	}
	return ((data ?? []) as QuestionTemplateRow[]).map(toQuestionTemplate);
}

/** Copie mélangée (Fisher-Yates) */
function shuffled<T>(values: readonly T[], randomInt: (max: number) => number): T[] {
	const result = [...values];
	for (let i = result.length - 1; i > 0; i--) {
		const j = randomInt(i);
		[result[i], result[j]] = [result[j], result[i]];
	}
	return result;
}

/**
 * Défis dont la question a une case, sans doublon : blocs de `CHALLENGE_KINDS`, et épures
 * (une figure à compléter à budget ; sans budget, elle reste dans les jeux)
 */
export function challengeKindsOf(instance: QuestionInstance): ChallengeKind[] {
	const kinds = new Set<ChallengeKind>();
	for (const blank of instance.blanks ?? []) {
		if (blank.construire && CHALLENGE_KINDS.has(blank.construire)) kinds.add(blank.construire);
		if (blank.construction?.epure) kinds.add('epure');
	}
	return [...kinds];
}

/**
 * Refus du lancement quand rien ne part : « que des défis » seulement si rien d'autre n'a été
 * écarté (un défi et une carte de cours : message ordinaire)
 */
export function noQuestionMessage(draw: Omit<GameDraw, 'questions'>): string {
	if (draw.skippedChallenges.length === 0 || draw.skippedOthers) return NO_QUESTION;
	const names = draw.skippedChallenges
		.map((kind) => (kind === 'epure' ? 'épure' : buildKindName(kind)))
		.join(', ');
	return `Cette série n'a que des défis (${names}), trop longs pour un jeu de classe : choisis une autre série`;
}

/**
 * Questions de la partie : tours successifs de la série (graines neuves à
 * chaque tour), jusqu'à `min`, au plus `max`. Chaque tour est mélangé : il
 * contient toutes les questions de la série, dans un ordre tiré au hasard, pour
 * qu'une partie relancée ne reprenne pas le même enchaînement. Mêmes questions
 * pour tous, dans le même ordre. Cartes de cours, cases Python (jugées dans le navigateur
 * seulement), gestes qui livreraient la réponse et défis (`CHALLENGE_KINDS`) sont écartés. Au plus
 * `maxRounds` tours (série d'une seule question : `maxRounds` questions).
 */
export function drawGameQuestions(
	items: readonly SeriesItem[],
	templates: readonly QuestionTemplate[],
	randomInt: (max: number) => number,
	bounds: { min: number; max: number; maxRounds: number; logLabel: string }
): GameDraw {
	const questions: DrawnGameQuestion[] = [];
	const skipped = new Set<ChallengeKind>();
	let skippedOthers = false;
	// Questions d'un tour complet : un tour plus court a perdu des lignes en amont (carte de
	// cours, case Python, modèle absent, génération en échec)
	const roundSize = items.reduce((total, item) => total + item.quantity, 0);
	for (let round = 0; round < bounds.maxRounds && questions.length < bounds.min; round++) {
		const draws = drawSeriesQuestions(items, templates, {
			excludeCourseCards: true,
			excludePythonCases: true,
			choiceCases: true,
			nextSeed: () => randomInt(MAX_QUESTION_SEED),
			onGenerationFailure: (templateId, failures) =>
				logger.error(`${bounds.logLabel} Génération impossible :`, templateId, failures)
		});
		// Premier tour seulement : ensuite, un modèle à court de questions neuves raccourcit sa ligne
		if (round === 0 && draws.length < roundSize) skippedOthers = true;
		const usable = draws.filter((draw) => {
			const challenges = challengeKindsOf(draw.instance);
			for (const kind of challenges) skipped.add(kind);
			if (challenges.length > 0) return false;
			if (gestureAnswerLeaks(draw.instance).length === 0) return true;
			skippedOthers = true;
			return false;
		});
		if (usable.length === 0) break;
		// Tour mélangé : chaque ligne y figure, mais pas dans l'ordre de la série
		for (const draw of shuffled(usable, randomInt)) {
			if (questions.length >= bounds.max) break;
			questions.push({ templateId: draw.template.id, seed: draw.seed, instance: draw.instance });
		}
	}
	return { questions, skippedChallenges: [...skipped], skippedOthers };
}

/**
 * Instance gardée en base (colonne jsonb), sans sa graine (D18) ; `null` si la
 * valeur n'a pas la forme d'une instance.
 */
export function storedInstanceWithoutSeed(stored: unknown): QuestionInstance | null {
	if (!stored || typeof stored !== 'object' || Array.isArray(stored)) return null;
	const { seed: _seed, ...rest } = stored as QuestionInstance;
	return rest as QuestionInstance;
}

/**
 * Correction par le SERVEUR : les valeurs reçues (cases de QCM remises dans
 * l'ordre d'origine) contre l'instance tirée.
 */
export function gradeGameAnswer(
	instance: QuestionInstance,
	values: string[] | undefined,
	errors: GameErrors
): { answer: { values: string[] } | null; verdict: ReturnType<typeof gradeQuestion> } {
	let original = values;
	if (original) {
		const converted = toOriginalChoiceValues(instance, original);
		if ('error' in converted) errors.fail(400, converted.error);
		original = converted.values;
	}
	const answer = original ? { values: original } : null;
	return { answer, verdict: gradeQuestion(instance, answer ?? {}) };
}

/**
 * Trace au lieu du jeu et révision, d'après le verdict du serveur (non
 * bloquant). Ni durée ni fin : aucune durée allouée (CHECK de `skill_attempts`).
 */
export async function recordGameAnswer(
	clients: { userClient: Db; service: Db },
	userId: string,
	question: {
		templateId: string;
		instance: QuestionInstance;
		verdict: ReturnType<typeof gradeQuestion>;
	},
	place: ServerTraceColumns['place'],
	logLabel: string
): Promise<void> {
	await recordSeriesReviews(
		clients.userClient,
		userId,
		[
			{
				templateId: question.templateId,
				success: isKnownForSrs(question.verdict),
				selfAssessed: false,
				trace: { place },
				...(isAnsweredAsChoice(question.instance) && { answeredAsChoice: true })
			}
		],
		{ logLabel, attemptsClient: clients.service }
	);
}

/** Correction montrée après une erreur ; `null` si la réponse est juste */
export function missedGameQuestion(
	position: number,
	instance: QuestionInstance,
	answer: { values: string[] } | null,
	verdict: ReturnType<typeof gradeQuestion>
): MissedGameQuestion | null {
	if (verdict.isCorrect) return null;
	return {
		position,
		instance,
		answer,
		status: verdict.status,
		detail: detailOfCorrected({ instance, answer, status: verdict.status })
	};
}
