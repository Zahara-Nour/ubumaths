/**
 * « Aujourd'hui » dans « Mon travail » — lecture en base
 * =====================================================
 *
 * Rassemble, aux droits de l'élève connecté, ce que la règle pure
 * `buildToday` (`#lib/utils/student-today.ts`) attend : le calendrier de
 * chacune de ses classes actives et s'il a des cartes à revoir.
 *
 * Chaque lecture qui échoue retire sa seule ligne de l'encadré (comportement 6) :
 * calendrier illisible → la classe compte comme sans emploi du temps ;
 * révisions illisibles → pas de ligne de révisions.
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

// ============================================================================
// CONSTANTS
// ============================================================================

const logger = createServerLogger('server/student-today');

/** Un calendrier qu'on n'a pas pu lire : traité comme une classe sans emploi du temps. */
const UNKNOWN_CALENDAR: ClassCalendarToday = {
	hasSchedule: false,
	nextSession: null,
	onHoliday: false
};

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

/** Le calendrier d'une classe vu d'aujourd'hui (jour de Paris). */
async function readClassCalendar(
	supabase: SB,
	classId: string,
	today: string
): Promise<ClassCalendarToday> {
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
			hasSchedule: calendar.hasSchedule,
			nextSession: nextSession ?? null,
			onHoliday: todayMs !== null && isWithinHoliday(todayMs, calendar.holidays)
		};
	} catch (err) {
		logger.error(`Calendrier de la classe ${classId} illisible :`, err);
		return UNKNOWN_CALENDAR;
	}
}

/**
 * Au moins une carte à revoir, comme les compte « Mes révisions » : paquets de
 * chapitre (à revoir + nouvelles) et paquets de l'élève (`due_count`).
 * `null` : illisible.
 */
async function readHasCardsToReview(
	supabase: SB,
	userId: string,
	now: Date
): Promise<boolean | null> {
	try {
		const chapterDecks = await summarizeChapterDecks(supabase, userId, { now });
		if (chapterDecks.some((deck) => deck.toReview > 0)) return true;

		const { data: decks, error } = await supabase
			.from('srs_decks')
			.select('id')
			.eq('owner_id', userId);
		if (error) throw new Error(error.message);
		for (const deck of decks ?? []) {
			const { data: stats, error: statsError } = await supabase.rpc('get_deck_stats', {
				p_user_id: userId,
				p_deck_id: deck.id
			});
			if (statsError) throw new Error(statsError.message);
			if ((stats?.[0]?.due_count ?? 0) > 0) return true;
		}
		return false;
	} catch (err) {
		logger.error('Révisions illisibles :', err);
		return null;
	}
}

/** L'encadré « Aujourd'hui » de l'élève connecté. */
export async function getStudentToday(
	supabase: SB,
	userId: string,
	inbox: StudentWorkInbox,
	now: Date = new Date()
): Promise<TodayView> {
	const today = parisDate(now);
	const [classIds, hasCardsToReview] = await Promise.all([
		readActiveClassIds(supabase, userId),
		readHasCardsToReview(supabase, userId, now)
	]);
	const calendars = new Map(
		await Promise.all(
			classIds.map(
				async (classId) => [classId, await readClassCalendar(supabase, classId, today)] as const
			)
		)
	);
	return buildToday({ inbox, today, calendars, hasCardsToReview });
}
