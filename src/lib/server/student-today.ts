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
 * Chaque lecture qui échoue retire sa seule ligne de l'encadré (comportement 6) :
 * calendrier illisible → la classe sort de la table (travail urgent demain au
 * plus, ne compte pas pour les vacances) ; révisions illisibles → pas de ligne.
 */

import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import type { StudentWorkInbox } from '#lib/types/student-inbox.ts';
import { createServerLogger } from '#lib/utils/logger.ts';
import { getClassSessionCalendar } from '#lib/server/class-sessions.ts';
import { summarizeChapterDecks } from '#lib/server/srs/chapter-deck.ts';
import { computeSessionDates, isWithinHoliday, parseIsoDate } from '#lib/utils/class-sessions.ts';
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
}

// ============================================================================
// CONSTANTS
// ============================================================================

const logger = createServerLogger('server/student-today');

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

/** Calendriers et révisions de l'élève connecté, vus d'aujourd'hui. */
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
	const read = await Promise.all(
		classIds.map(
			async (classId) => [classId, await readClassCalendar(supabase, classId, today)] as const
		)
	);
	const calendars = new Map<string, ClassCalendarToday>();
	for (const [classId, calendar] of read) {
		if (calendar !== null) calendars.set(classId, calendar);
	}
	return { today, calendars, hasCardsToReview };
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
