/**
 * « Aujourd'hui » dans « Mon travail » — lecture en base
 * =====================================================
 *
 * Rassemble, aux droits de l'élève connecté, ce que la règle pure
 * `buildToday` (`#lib/utils/student-today.ts`) attend en plus de « Mon
 * travail » : le calendrier de chacune de ses classes actives et s'il a des
 * cartes à revoir. `readTodayContext` ne dépend pas de la boîte de travail :
 * la page le lance en même temps qu'elle.
 *
 * PR 2 : les « Automatismes du jour » (élèves de 1re) — niveau de la classe,
 * modèles publiés des points ⚡ du niveau, réponses de l'élève aujourd'hui ;
 * règle dans `#lib/utils/daily-automatismes.ts`.
 *
 * Chaque lecture qui échoue retire sa seule ligne de l'encadré (comportement 6) :
 * calendrier illisible → la classe sort de la table (travail urgent demain au
 * plus, ne compte pas pour les vacances) ; révisions ou automatismes
 * illisibles → pas de ligne.
 */

import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import type { StudentWorkInbox } from '#lib/types/student-inbox.ts';
import { createServerLogger } from '#lib/utils/logger.ts';
import { getClassSessionCalendar } from '#lib/server/class-sessions.ts';
import { summarizeChapterDecks } from '#lib/server/srs/chapter-deck.ts';
import { fetchInChunks } from '#lib/server/utils/chunked-in.ts';
import { computeSessionDates, isWithinHoliday, parseIsoDate } from '#lib/utils/class-sessions.ts';
import {
	automatismesGradeOf,
	dailyAutomatismesLine,
	dailySeed,
	pickDailyTemplates,
	type AutomatismeCandidate
} from '#lib/utils/daily-automatismes.ts';
import {
	buildToday,
	parisDate,
	type ClassCalendarToday,
	type TodayView
} from '#lib/utils/student-today.ts';

// ============================================================================
// TYPES
// ============================================================================

type SB = SupabaseClient<Database>;

/** Ce que `buildToday` attend, hors boîte de travail. */
export interface TodayContext {
	today: string;
	calendars: Map<string, ClassCalendarToday>;
	hasCardsToReview: boolean | null;
	automatismesHref: string | null;
}

// ============================================================================
// CONSTANTS
// ============================================================================

const logger = createServerLogger('server/student-today');

const MS_PER_DAY = 86_400_000;

/** Plafond de lignes d'une réponse PostgREST (`max_rows`, `supabase/config.toml`). */
const POSTGREST_MAX_ROWS = 1000;

// ============================================================================
// FUNCTIONS
// ============================================================================

async function readActiveClassIds(supabase: SB, userId: string): Promise<string[]> {
	const { data, error } = await supabase
		.from('class_members')
		.select('class_id')
		.eq('student_id', userId)
		.eq('status', 'active');
	if (error) {
		logger.error('Classes illisibles :', error);
		return [];
	}
	return [...new Set((data ?? []).map((row) => row.class_id))];
}

/** Le calendrier d'une classe vu d'aujourd'hui (jour de Paris) ; `null` : illisible. */
async function readClassCalendar(
	supabase: SB,
	classId: string,
	today: string
): Promise<ClassCalendarToday | null> {
	try {
		const calendar = await getClassSessionCalendar(supabase, classId, today);
		const todayMs = parseIsoDate(today);
		const [nextSession] = computeSessionDates({
			weekdays: calendar.weekdays,
			dates: calendar.lessonDates,
			after: today,
			until: calendar.until,
			holidays: calendar.holidays,
			limit: 1
		});
		return {
			nextSession: nextSession ?? null,
			// L'été (entre deux années de l'école) compte comme des vacances
			onHoliday:
				calendar.betweenSchoolYears ||
				(todayMs !== null && isWithinHoliday(todayMs, calendar.holidays))
		};
	} catch (err) {
		logger.error(`Calendrier de la classe ${classId} illisible :`, err);
		return null;
	}
}

/** Paquets de l'élève (pas ceux de chapitre) avec au moins une carte due. */
async function ownDecksHaveDueCards(supabase: SB, userId: string): Promise<boolean> {
	const { data: decks, error } = await supabase
		.from('srs_decks')
		.select('id')
		.eq('owner_id', userId);
	if (error) throw new Error(error.message);
	const counts = await Promise.all(
		(decks ?? []).map(async (deck) => {
			const { data: stats, error: statsError } = await supabase.rpc('get_deck_stats', {
				p_user_id: userId,
				p_deck_id: deck.id
			});
			if (statsError) throw new Error(statsError.message);
			return stats?.[0]?.due_count ?? 0;
		})
	);
	return counts.some((count) => count > 0);
}

/**
 * Au moins une carte à revoir, comme les compte « Mes révisions » : paquets de
 * chapitre (à revoir + nouvelles) ou paquets de l'élève (`due_count`).
 * `null` : illisible.
 */
async function readHasCardsToReview(
	supabase: SB,
	userId: string,
	now: Date
): Promise<boolean | null> {
	try {
		const [chapterDecks, ownDue] = await Promise.all([
			summarizeChapterDecks(supabase, userId, { now }),
			ownDecksHaveDueCards(supabase, userId)
		]);
		return ownDue || chapterDecks.some((deck) => deck.toReview > 0);
	} catch (err) {
		logger.error('Révisions illisibles :', err);
		return null;
	}
}

/** Niveaux des classes de l'élève (`null` : classe sans niveau). */
async function readClassGrades(supabase: SB, classIds: string[]): Promise<(string | null)[]> {
	if (classIds.length === 0) return [];
	const { data, error } = await supabase.from('classes').select('grade').in('id', classIds);
	if (error) throw new Error(`Niveaux des classes illisibles : ${error.message}`);
	return (data ?? []).map((row) => row.grade);
}

/**
 * Modèles publiés (cartes de cours exclues) des points ⚡ automatisme d'un niveau.
 * Exporté pour le test d'intégration des filtres.
 */
export async function readAutomatismeCandidates(
	supabase: SB,
	grade: string
): Promise<AutomatismeCandidate[]> {
	const { data: points, error } = await supabase
		.from('curriculum_point_automatismes')
		.select('point_id')
		.eq('grade', grade);
	if (error) throw new Error(`Automatismes illisibles : ${error.message}`);
	const pointIds = [...new Set((points ?? []).map((row) => row.point_id))];

	// `!inner` : seuls les liens dont le modèle est publié et lisible restent
	// (c'est voulu ici : un brouillon ne doit pas être tiré). Des options, seul
	// le drapeau de carte de cours (`isCourseCard`) : une carte n'est pas une question.
	// Un lot qui atteint le plafond serait tronqué sans erreur, et la série du jour
	// changerait au fil de la journée : on retire plutôt la ligne.
	const { data: links, error: linksError } = await fetchInChunks(pointIds, async (batch) => {
		const result = await supabase
			.from('question_template_points')
			.select(
				'point_id, template_id, question_templates!inner(status, course_card:options->courseCard)'
			)
			.eq('question_templates.status', 'published')
			.in('point_id', batch);
		if ((result.data?.length ?? 0) >= POSTGREST_MAX_ROWS) {
			throw new Error(`Modèles des automatismes tronqués (${POSTGREST_MAX_ROWS} lignes)`);
		}
		return result;
	});
	if (linksError) throw new Error(`Modèles des automatismes illisibles : ${linksError.message}`);
	return links
		.filter((link) => link.question_templates.course_card !== true)
		.map((link) => ({ pointId: link.point_id, templateId: link.template_id }));
}

/** Modèles auxquels l'élève a répondu aujourd'hui (jour de Paris). */
async function readAnsweredToday(
	supabase: SB,
	userId: string,
	today: string,
	templateIds: string[]
): Promise<Set<string>> {
	if (templateIds.length === 0) return new Set();
	// Depuis la veille en UTC (minuit à Paris tombe la veille à 22 h ou 23 h UTC),
	// puis tri au jour de Paris.
	const since = new Date(Date.parse(`${today}T00:00:00Z`) - MS_PER_DAY).toISOString();
	const { data, error } = await supabase
		.from('skill_attempts')
		.select('template_id, created_at')
		.eq('student_id', userId)
		.gte('created_at', since)
		.in('template_id', templateIds);
	if (error) throw new Error(`Réponses du jour illisibles : ${error.message}`);
	const answered = new Set<string>();
	for (const row of data ?? []) {
		if (row.template_id !== null && parisDate(new Date(row.created_at)) === today) {
			answered.add(row.template_id);
		}
	}
	return answered;
}

/**
 * Lien des « Automatismes du jour » de l'élève, `null` : pas de ligne (hors
 * 1re, aucun modèle, série du jour faite, panne).
 */
async function readAutomatismesHref(
	supabase: SB,
	userId: string,
	classIds: string[],
	today: string
): Promise<string | null> {
	try {
		const grade = automatismesGradeOf(await readClassGrades(supabase, classIds));
		if (grade === null) return null;
		const candidates = await readAutomatismeCandidates(supabase, grade);
		// Réponses du jour lues pour les seuls modèles tirés (5 au plus)
		const picked = pickDailyTemplates(candidates, dailySeed(userId, today));
		const answeredToday = await readAnsweredToday(supabase, userId, today, picked);
		return dailyAutomatismesLine({ studentId: userId, today, candidates, answeredToday });
	} catch (err) {
		logger.error('Automatismes du jour illisibles :', err);
		return null;
	}
}

/** Calendriers, révisions et automatismes de l'élève connecté, vus d'aujourd'hui. */
export async function readTodayContext(
	supabase: SB,
	userId: string,
	now: Date = new Date()
): Promise<TodayContext> {
	const today = parisDate(now);
	const [classIds, hasCardsToReview] = await Promise.all([
		readActiveClassIds(supabase, userId),
		readHasCardsToReview(supabase, userId, now)
	]);
	const [read, automatismesHref] = await Promise.all([
		Promise.all(
			classIds.map(
				async (classId) => [classId, await readClassCalendar(supabase, classId, today)] as const
			)
		),
		readAutomatismesHref(supabase, userId, classIds, today)
	]);
	const calendars = new Map<string, ClassCalendarToday>();
	for (const [classId, calendar] of read) {
		if (calendar !== null) calendars.set(classId, calendar);
	}
	return { today, calendars, hasCardsToReview, automatismesHref };
}

/** L'encadré « Aujourd'hui » à partir d'une boîte de travail déjà lue. */
export function todayFrom(inbox: StudentWorkInbox, context: TodayContext): TodayView {
	return buildToday({ inbox, ...context });
}

/** L'encadré « Aujourd'hui » de l'élève connecté (lectures en série ; tests). */
export async function getStudentToday(
	supabase: SB,
	userId: string,
	inbox: StudentWorkInbox,
	now: Date = new Date()
): Promise<TodayView> {
	return todayFrom(inbox, await readTodayContext(supabase, userId, now));
}
