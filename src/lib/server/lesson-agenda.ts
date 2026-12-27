/**
 * Prochains cours de l'élève connecté, pour son tableau de bord
 * ============================================================
 *
 * Lus aux droits de l'élève (RLS : classes actives, cours sautés exclus). Le parent lit la même
 * chose par le carnet de liaison (`carnet_payload`).
 *
 * @module server/lesson-agenda
 */

import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import { loadUpcomingHolidays } from '#lib/server/class-holidays.ts';
import { loadUpcomingLessons } from '#lib/server/class-lessons.ts';
import { createServerLogger } from '#lib/utils/logger.ts';
import type { ClassHoliday } from '#lib/utils/class-holidays.ts';
import type { LessonAgenda } from '#lib/utils/lesson-agenda.ts';

// ============================================================================
// TYPES
// ============================================================================

export interface StudentAgenda {
	class_id: string;
	name: string;
	/** `null` : cours ou vacances illisibles ; la carte le dit, au lieu d'une liste vide. */
	agenda: LessonAgenda | null;
}

// ============================================================================
// CONSTANTS
// ============================================================================

const logger = createServerLogger('server/lesson-agenda');

// ============================================================================
// FUNCTIONS
// ============================================================================

/**
 * Un agenda par classe de cours particuliers de l'élève ; aucune : liste vide.
 * Classes illisibles : exception (on ne sait pas s'il prend des cours particuliers).
 */
export async function loadStudentAgendas(
	supabase: SupabaseClient<Database>,
	studentId: string,
	now: Date = new Date()
): Promise<StudentAgenda[]> {
	const { data, error } = await supabase
		.from('class_members')
		.select('class:classes(id, name, is_active, time_zone, school:schools(is_private_lessons))')
		.eq('student_id', studentId)
		.eq('status', 'active');
	if (error) throw new Error(`Classes illisibles : ${error.message}`);

	const classes = data
		.flatMap((row) => (row.class ? [row.class] : []))
		.filter((classe) => classe.is_active && classe.school?.is_private_lessons)
		.sort((a, b) => a.name.localeCompare(b.name, 'fr'));
	if (classes.length === 0) return [];

	const ids = classes.map((classe) => classe.id);
	let read: [Awaited<ReturnType<typeof loadUpcomingLessons>>, ClassHoliday[]];
	try {
		read = await Promise.all([
			loadUpcomingLessons(supabase, ids, now),
			loadUpcomingHolidays(supabase, ids, now)
		]);
	} catch (err) {
		logger.error('Prochains cours illisibles :', err);
		return classes.map(({ id, name }) => ({ class_id: id, name, agenda: null }));
	}
	const [lessons, holidays] = read;

	return classes.map((classe) => ({
		class_id: classe.id,
		name: classe.name,
		agenda: {
			time_zone: classe.time_zone,
			// Champ par champ : ni série, ni date d'origine ne descendent jusqu'à la page.
			lessons: lessons[classe.id]
				.filter((lesson) => lesson.status !== 'skipped')
				.map((lesson) => ({
					date: lesson.lesson_date,
					start: lesson.start_time.slice(0, 5),
					end: lesson.end_time.slice(0, 5),
					status: lesson.status === 'cancelled' ? ('cancelled' as const) : ('planned' as const),
					moved: lesson.original_date !== null
				})),
			holidays: holidays
				.filter((holiday) => holiday.class_id === classe.id)
				.map(({ name, start_date, end_date }) => ({ name, start_date, end_date }))
		}
	}));
}
