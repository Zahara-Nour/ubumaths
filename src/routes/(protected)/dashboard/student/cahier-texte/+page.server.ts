/**
 * Student Class Journal (Cahier de Texte) Page Server
 * ====================================================
 *
 * Displays published journal entries and upcoming homework for the student.
 * Students can only see entries that are:
 * - Published (is_published = true)
 * - From their active class memberships
 */

import type { PageServerLoad } from './$types';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { getUpcomingHomework } from '#lib/server/journal.ts';
import { contentForReader, homeworkForReader } from '#lib/resources/references.ts';
import { assessmentMaskFor } from '#lib/server/journal-assessments.ts';
import type { UpcomingHomework, JournalDayView } from '#lib/types/journal.ts';
import { z } from 'zod';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('(protected)/dashboard/student/cahier-texte/+page.server');

// Validation schemas for URL query parameters
const weekSchema = z.string().regex(/^\d{4}-\d{2}-\d{2}$/, 'Format de date invalide');
const classIdSchema = z.string().uuid('ID de classe invalide');

// Days ahead for upcoming homework
const UPCOMING_HOMEWORK_DAYS = 14;

/**
 * Helper to get Monday of the current week (or specified date)
 */
function getWeekStart(date: Date = new Date()): string {
	const d = new Date(date);
	d.setHours(0, 0, 0, 0);
	const day = d.getDay();
	// Adjust for Sunday (0) to get previous Monday
	const diff = day === 0 ? -6 : 1 - day;
	d.setDate(d.getDate() + diff);
	return d.toISOString().split('T')[0];
}

/**
 * Helper to get the end of the week (Sunday)
 */
function getWeekEnd(weekStart: string): string {
	const d = new Date(weekStart);
	d.setDate(d.getDate() + 6);
	return d.toISOString().split('T')[0];
}

/**
 * La prochaine échéance d'une séance, pour la pastille du calendrier.
 *
 * Une séance porte plusieurs travaux : la pastille en affiche UNE, et c'est la
 * plus proche qui informe — celle qui dit à l'élève ce qui l'attend en premier.
 * Les travaux sans échéance (classe sans emploi du temps) n'en fournissent
 * aucune.
 */
function nextDueDate(entry: {
	journal_entry_homework: { due_date: string | null }[];
}): string | null {
	const dates = entry.journal_entry_homework
		.map((h) => h.due_date)
		.filter((d): d is string => d !== null);

	return dates.length > 0 ? dates.sort()[0] : null;
}

export const load: PageServerLoad = async ({ locals, url }) => {
	// Only students can view this page
	const { user } = await requireRole(locals, 'student');

	// Get student's active class memberships
	const { data: memberships, error: membershipError } = await locals.supabase
		.from('class_members')
		.select(
			`
			class_id,
			classes!inner(
				id,
				name,
				grade
			)
		`
		)
		.eq('student_id', user.id)
		.eq('status', 'active');

	if (membershipError) {
		logger.error('[Student Cahier de Texte] Error fetching memberships:', membershipError);
	}

	// Transform class data
	const classes = (memberships || []).map((item) => {
		const classData = item.classes as unknown as { id: string; name: string; grade: string | null };
		return {
			id: classData.id,
			name: classData.name,
			grade: classData.grade
		};
	});

	const classIds = classes.map((c) => c.id);

	// Get week navigation params with validation
	const weekStartParam = url.searchParams.get('week');
	let weekStart: string;
	if (weekStartParam) {
		const weekValidation = weekSchema.safeParse(weekStartParam);
		weekStart = weekValidation.success ? weekStartParam : getWeekStart();
	} else {
		weekStart = getWeekStart();
	}
	const weekEnd = getWeekEnd(weekStart);
	const today = new Date().toISOString().split('T')[0];

	// Selected class filter (optional) with validation
	const selectedClassIdParam = url.searchParams.get('class');
	let selectedClassId: string | null = null;
	if (selectedClassIdParam) {
		const classValidation = classIdSchema.safeParse(selectedClassIdParam);
		if (classValidation.success && classIds.includes(selectedClassIdParam)) {
			selectedClassId = selectedClassIdParam;
		}
	}
	const filteredClassIds = selectedClassId ? [selectedClassId] : classIds;

	// Fetch published journal entries for the week (only past/today dates)
	let weekEntries: Array<{
		id: string;
		entry_date: string;
		lesson_content: string | null;
		journal_entry_homework: {
			id: string;
			content: string;
			due_date: string | null;
			display_order: number;
		}[];
		class_id: string;
		classes: { name: string; grade: string | null };
	}> = [];

	if (filteredClassIds.length > 0) {
		const { data: entries, error: entriesError } = await locals.supabase
			.from('class_journal_entries')
			.select(
				`
				id,
				entry_date,
				lesson_content,
				journal_entry_homework(id, content, due_date, display_order),
				class_id,
				classes!inner(name, grade)
			`
			)
			.in('class_id', filteredClassIds)
			.eq('is_published', true)
			.gte('entry_date', weekStart)
			.lte('entry_date', weekEnd)
			.lte('entry_date', today) // Only show past or today's entries
			.order('entry_date', { ascending: false });

		if (entriesError) {
			logger.error('[Student Cahier de Texte] Error fetching entries:', entriesError);
		} else {
			// Pastilles de points et sujets d'évaluation encore cachés retirés
			// AVANT l'envoi ; une séance faite seulement de pastilles est vide.
			const rows = entries || [];
			const hide = await assessmentMaskFor(locals.supabase, [
				...rows.map((e) => e.lesson_content),
				...rows.flatMap((e) => e.journal_entry_homework.map((h) => h.content))
			]);
			weekEntries = rows.map((e) => ({
				...e,
				lesson_content: contentForReader(e.lesson_content, hide),
				journal_entry_homework: homeworkForReader(e.journal_entry_homework, hide),
				classes: e.classes as unknown as { name: string; grade: string | null }
			}));
		}
	}

	// Build week view with days
	const days: JournalDayView[] = [];
	for (let i = 0; i < 7; i++) {
		const d = new Date(weekStart);
		d.setDate(d.getDate() + i);
		const dateStr = d.toISOString().split('T')[0];
		const isToday = dateStr === today;
		const isPast = dateStr < today;
		const dayOfWeek = ['dim', 'lun', 'mar', 'mer', 'jeu', 'ven', 'sam'][d.getDay()];

		// Find entries for this day
		const dayEntries = weekEntries
			.filter((e) => e.entry_date === dateStr)
			.map((e) => ({
				id: e.id,
				hasLesson: !!e.lesson_content,
				hasHomework: e.journal_entry_homework.length > 0,
				homeworkDueDate: nextDueDate(e),
				isPublished: true, // All visible entries are published
				className: e.classes.name,
				classId: e.class_id
			}));

		days.push({
			date: d,
			dayOfWeek,
			isToday,
			entries: isToday || isPast ? dayEntries : [] // Only show entries for past/today
		});
	}

	// Get upcoming homework for the student
	let upcomingHomework: UpcomingHomework[] = [];
	if (classIds.length > 0) {
		const { data: homeworkData, error: homeworkError } = await getUpcomingHomework(
			locals.supabase,
			user.id,
			UPCOMING_HOMEWORK_DAYS
		);

		if (homeworkError) {
			logger.error('[Student Cahier de Texte] Error fetching homework:', homeworkError);
			// Continue with empty array - homework is supplementary info
		}
		upcomingHomework = homeworkData || [];
	}

	return {
		classes,
		selectedClassId,
		weekStart,
		days,
		weekEntries: weekEntries.map((e) => ({
			id: e.id,
			entryDate: e.entry_date,
			lessonContent: e.lesson_content,
			homework: [...e.journal_entry_homework]
				.sort((a, b) => a.display_order - b.display_order)
				.map((h) => ({ id: h.id, content: h.content, dueDate: h.due_date })),
			className: e.classes.name,
			classGrade: e.classes.grade,
			classId: e.class_id
		})),
		upcomingHomework
	};
};
