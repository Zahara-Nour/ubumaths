/**
 * Teacher Classes Page - Server-Side Logic
 * ==========================================
 *
 * Handles data loading and form actions for the teacher class schedule system.
 *
 * FEATURES:
 * - Load teacher's classes with student counts
 * - Load schedule entries for each class
 * - Create, update, and delete schedule entries
 * - Private-lessons classes: dated lessons (`class_lessons`) instead of the weekly grid
 * - Security: teacher/admin role + RLS scope modifications (mono-teacher: no per-class owner)
 *
 * ROUTES:
 * - Load: GET /dashboard/teacher/classes
 * - Actions: POST /dashboard/teacher/classes?/createScheduleEntry
 *           POST /dashboard/teacher/classes?/updateScheduleEntry
 *           POST /dashboard/teacher/classes?/deleteScheduleEntry
 */

import { error, fail } from '@sveltejs/kit';
import type { PageServerLoad, Actions } from './$types';
import type { SchoolTimetable } from '#lib/utils/timetable.ts';
import type { ClassLesson } from '#lib/utils/class-lessons.ts';
import type { ClassHolidaySettings } from '#lib/utils/class-holidays.ts';
import { getTeacherClassesWithCounts, getUnassignedStudents } from '#lib/server/students.ts';
import { getTeacherTestMode } from '#lib/server/test-mode.ts';

/**
 * Student with email status for welcome email feature
 */
export interface StudentWithEmailStatus {
	id: string;
	firstname: string;
	lastname: string | null;
	email: string | null;
	avatar_url: string | null;
	welcomeEmailSentAt: string | null;
}
import {
	validateFormData,
	createScheduleEntrySchema,
	updateScheduleEntrySchema,
	deleteScheduleEntrySchema
} from '#lib/server/validation/index.ts';
import { requireRole, requireRoles } from '#lib/server/middleware/auth.ts';
import { z } from 'zod';
import { formDataTransforms } from '#lib/server/validation/common.ts';
import { createServerLogger } from '#lib/utils/logger.ts';
import {
	createGroupSchema,
	renameGroupSchema,
	deleteGroupSchema,
	setGroupMembersSchema,
	loadClassGroups,
	createClassGroup,
	renameClassGroup,
	deleteClassGroup,
	setClassGroupMembers,
	type ClassGroup,
	type GroupWriteResult
} from '#lib/server/class-groups.ts';

import {
	addLessons,
	addLessonsSchema,
	setClassTimeZone,
	setTimeZoneSchema,
	cancelLesson,
	cancelLessonSchema,
	lessonIdSchema,
	loadUpcomingLessons,
	moveLesson,
	moveLessonSchema,
	settleCancelledLesson,
	type LessonWriteResult
} from '#lib/server/class-lessons.ts';
import {
	deleteHoliday,
	holidayIdSchema,
	keepSeriesDuringHolidays,
	keepSeriesSchema,
	loadClassHolidays,
	saveHoliday,
	saveHolidaySchema,
	setHolidayMode,
	setHolidayModeSchema
} from '#lib/server/class-holidays.ts';
import {
	readCalendarLink,
	replaceCalendarLink,
	type CalendarLinkStatus
} from '#lib/server/lesson-calendar.ts';
import {
	addBusyCalendar,
	addBusyCalendarSchema,
	busyCalendarIdSchema,
	loadBusyCalendars,
	removeBusyCalendar,
	type BusyCalendar
} from '#lib/server/busy-calendars.ts';

const logger = createServerLogger('(protected)/dashboard/teacher/classes/+page.server');

/**
 * Schema for associating a Google Classroom course with a class
 */
const associateCourseSchema = z.object({
	classId: formDataTransforms.uuid,
	courseId: formDataTransforms.optionalString.pipe(
		z
			.string()
			.nullable()
			.refine((val) => val === null || z.string().uuid().safeParse(val).success, {
				message: 'UUID invalide'
			})
	)
});

/**
 * Load function - Fetches teacher's classes with student counts and schedules
 *
 * PROCESS:
 * 1. Verify user is authenticated and has teacher role
 * 2. Fetch all active classes owned by this teacher
 * 3. For each class, fetch:
 *    - Student count from class_members table
 *    - Schedule entries from class_schedules table
 * 4. Return enriched class data with counts and schedules
 *
 * RETURNS:
 * {
 *   classes: ClassWithData[] - Array of classes with student_count and schedules
 * }
 */
export const load: PageServerLoad = async ({ locals }) => {
	// Get user and profile from locals (loaded in hooks.server.ts)
	const { user, profile, supabase } = locals;

	if (!user || !profile) {
		throw error(401, 'Connexion requise');
	}

	// Verify user is a teacher (not student or admin accessing this route)
	if (profile.role !== 'teacher') {
		throw error(403, 'Page réservée aux professeurs');
	}

	// Use unified helper to fetch classes with counts and schedules
	// Automatically handles test mode filtering
	const classesWithData = await getTeacherClassesWithCounts(user.id, supabase);

	// Get teacher's test mode preference
	const isTestMode = await getTeacherTestMode(user.id, supabase);

	// Fetch students for all classes in batch (avoids N+1 queries)
	const classStudentsMap: Record<string, StudentWithEmailStatus[]> = {};
	const allClassIds = classesWithData.map((c) => c.id);

	if (allClassIds.length > 0) {
		// Batch fetch ALL active students for ALL classes in one query
		const { data: allMembers, error: membersError } = await supabase
			.from('class_members')
			.select(
				`
				class_id,
				student_id,
				profiles!class_members_student_id_fkey (
					id,
					firstname,
					lastname,
					email,
					avatar_url,
					is_test
				)
			`
			)
			.in('class_id', allClassIds)
			.eq('status', 'active');

		if (membersError) {
			logger.error('[Teacher Classes] Error fetching students:', membersError);
		}

		// Get all unique student IDs across all classes
		const allStudentIds = [
			...new Set(
				(allMembers || [])
					.map((m) => {
						const profile = Array.isArray(m.profiles) ? m.profiles[0] : m.profiles;
						return profile?.id;
					})
					.filter((id): id is string => !!id)
			)
		];

		// Batch fetch ALL welcome emails in one query
		const welcomeEmailMap = new Map<string, string>();
		if (allStudentIds.length > 0) {
			const { data: allWelcomeEmails, error: allWelcomeEmailsError } = await supabase
				.from('welcome_emails_sent')
				.select('student_id, sent_at')
				.in('student_id', allStudentIds);

			// Enrichissement d'affichage : son absence ne ferme pas l'écran, mais elle
			// laisse une trace.
			if (allWelcomeEmailsError) {
				logger.error('Enrichissement illisible :', allWelcomeEmailsError);
			}

			for (const email of allWelcomeEmails || []) {
				welcomeEmailMap.set(email.student_id, email.sent_at);
			}
		}

		// Group members by class and transform
		for (const classItem of classesWithData) {
			const classMembers = (allMembers || []).filter((m) => m.class_id === classItem.id);

			const students: StudentWithEmailStatus[] = classMembers
				.map((member) => {
					const profile = Array.isArray(member.profiles) ? member.profiles[0] : member.profiles;
					if (!profile) return null;

					// Filter by test mode
					if (profile.is_test !== isTestMode) return null;

					return {
						id: profile.id,
						firstname: profile.firstname || '',
						lastname: profile.lastname || null,
						email: profile.email || null,
						avatar_url: profile.avatar_url || null,
						welcomeEmailSentAt: welcomeEmailMap.get(profile.id) || null
					};
				})
				.filter((s): s is StudentWithEmailStatus => s !== null)
				.sort((a, b) => {
					// Sort by lastname then firstname
					const lastNameCompare = (a.lastname || '').localeCompare(b.lastname || '', 'fr');
					if (lastNameCompare !== 0) return lastNameCompare;
					return a.firstname.localeCompare(b.firstname, 'fr');
				});

			classStudentsMap[classItem.id] = students;
		}
	}

	// Fetch teacher's Google Classroom courses
	const { data: googleCourses, error: googleCoursesError } = await supabase
		.from('google_classroom_courses')
		.select('id, name, section, course_state')
		.eq('teacher_id', user.id)
		.eq('course_state', 'ACTIVE')
		.order('name');

	// Enrichissement d'affichage : son absence ne ferme pas l'écran, mais elle
	// laisse une trace.
	if (googleCoursesError) {
		logger.error('Enrichissement illisible :', googleCoursesError);
	}

	// Fetch which courses are already associated with classes (for filtering).
	// Mono-teacher: the sole teacher owns every class; RLS scopes the read.
	const { data: associatedCourseIds, error: associatedCourseIdsError } = await supabase
		.from('classes')
		.select('google_classroom_course_id')
		.not('google_classroom_course_id', 'is', null);

	// Enrichissement d'affichage : son absence ne ferme pas l'écran, mais elle
	// laisse une trace.
	if (associatedCourseIdsError) {
		logger.error('Enrichissement illisible :', associatedCourseIdsError);
	}

	// Single-teacher (Option B): students not enrolled in any active class.
	const unassignedStudents = await getUnassignedStudents(user.id, supabase);

	// registration_open flag per class (not returned by the classes RPC), whether its school is
	// the private-lessons one: no sign-up by code there (D8, parcours-inscription), and the
	// timetable of ITS school — the teacher's own school drew the lycée grid on every class.
	const { data: regRows, error: regRowsError } = await supabase
		.from('classes')
		.select('id, registration_open, time_zone, school:schools(is_private_lessons, timetable)');

	if (regRowsError) {
		logger.error('Lecture impossible :', regRowsError);
		throw error(500, 'Impossible de charger les données');
	}
	const registrationById = new Map((regRows ?? []).map((r) => [r.id, r]));

	// Groupes de chaque classe (ADR 0054). Enrichissement : illisibles, la carte « Groupes » est
	// masquée (null) plutôt que montrée vide, et le reste de la page s'affiche.
	let classGroupsMap: Record<string, ClassGroup[]> | null = null;
	try {
		classGroupsMap = await loadClassGroups(supabase, allClassIds);
	} catch (groupsError) {
		logger.error('Lecture des groupes impossible :', groupsError);
	}

	// Prochains cours des cours particuliers. Illisibles : null, la carte le dit, au lieu de
	// montrer une liste vide.
	const privateClassIds = allClassIds.filter(
		(id) => registrationById.get(id)?.school?.is_private_lessons
	);
	let classLessonsMap: Record<string, ClassLesson[]> | null = null;
	try {
		classLessonsMap = await loadUpcomingLessons(supabase, privateClassIds);
	} catch (lessonsError) {
		logger.error('Lecture des cours impossible :', lessonsError);
	}

	// Leurs vacances : même règle, une panne n'est pas « aucune ».
	let classHolidaysMap: Record<string, ClassHolidaySettings> | null = null;
	try {
		classHolidaysMap = await loadClassHolidays(supabase, privateClassIds);
	} catch (holidaysError) {
		logger.error('Lecture des vacances impossible :', holidaysError);
	}

	// Lien d'agenda du professeur : `undefined` si illisible, la carte le dit.
	let calendarLink: CalendarLinkStatus | null | undefined = null;
	if (privateClassIds.length > 0) {
		try {
			calendarLink = await readCalendarLink(supabase, user.id);
		} catch (linkError) {
			logger.error('Lecture du lien d’agenda impossible :', linkError);
			calendarLink = undefined;
		}
	}

	// Ses agendas personnels, sans leur lien : `null` si illisibles.
	let busyCalendars: BusyCalendar[] | null = [];
	if (privateClassIds.length > 0) {
		try {
			busyCalendars = await loadBusyCalendars(supabase, user.id);
		} catch (calendarsError) {
			logger.error('Lecture des agendas impossible :', calendarsError);
			busyCalendars = null;
		}
	}

	return {
		calendarLink,
		busyCalendars,
		classes: classesWithData.map((c) => ({
			...c,
			timetable: (registrationById.get(c.id)?.school?.timetable ??
				null) as unknown as SchoolTimetable | null,
			registration_open: registrationById.get(c.id)?.registration_open ?? false,
			time_zone: registrationById.get(c.id)?.time_zone ?? 'Europe/Paris',
			is_private_lessons: registrationById.get(c.id)?.school?.is_private_lessons ?? false
		})),
		unassignedStudents,
		classLessonsMap,
		classHolidaysMap,
		classStudentsMap,
		classGroupsMap,
		googleCourses: googleCourses || [],
		associatedCourseIds: (associatedCourseIds || [])
			.map((c) => c.google_classroom_course_id)
			.filter((id): id is string => id !== null)
	};
};

/**
 * Schema for « Nouveau code » (new join code of a class).
 */
const newJoinCodeSchema = z.object({
	classId: formDataTransforms.uuid
});

/**
 * Schema for toggling a class's self-registration (registration_open).
 */
const toggleRegistrationSchema = z.object({
	classId: formDataTransforms.uuid,
	open: z.enum(['true', 'false']).transform((v) => v === 'true')
});

/** Verdict d'une écriture de cours, au format des actions de la page. */
function lessonVerdict(result: LessonWriteResult) {
	if (!result.ok) return fail(result.status, { message: result.message });
	return { success: true, count: result.count, skipped: result.skipped ?? 0 };
}

/**
 * Form Actions
 * =============
 *
 * Handles CRUD operations for schedule entries with security validation
 */
export const actions: Actions = {
	/** Cours particuliers : ajouter un cours, ou un par semaine. */
	addLessons: async ({ request, locals }) => {
		await requireRoles(locals, ['teacher', 'admin']);
		const validation = validateFormData(addLessonsSchema, await request.formData());
		if (!validation.success) return fail(400, { errors: validation.errors });
		return lessonVerdict(await addLessons(locals.supabase, validation.data));
	},

	moveLesson: async ({ request, locals }) => {
		await requireRoles(locals, ['teacher', 'admin']);
		const validation = validateFormData(moveLessonSchema, await request.formData());
		if (!validation.success) return fail(400, { errors: validation.errors });
		return lessonVerdict(await moveLesson(locals.supabase, validation.data));
	},

	cancelLesson: async ({ request, locals }) => {
		await requireRoles(locals, ['teacher', 'admin']);
		const validation = validateFormData(cancelLessonSchema, await request.formData());
		if (!validation.success) return fail(400, { errors: validation.errors });
		return lessonVerdict(await cancelLesson(locals.supabase, validation.data));
	},

	restoreLesson: async ({ request, locals }) => {
		await requireRoles(locals, ['teacher', 'admin']);
		const validation = validateFormData(lessonIdSchema, await request.formData());
		if (!validation.success) return fail(400, { errors: validation.errors });
		return lessonVerdict(
			await settleCancelledLesson(locals.supabase, validation.data.lessonId, 'restore')
		);
	},

	deleteLesson: async ({ request, locals }) => {
		await requireRoles(locals, ['teacher', 'admin']);
		const validation = validateFormData(lessonIdSchema, await request.formData());
		if (!validation.success) return fail(400, { errors: validation.errors });
		return lessonVerdict(
			await settleCancelledLesson(locals.supabase, validation.data.lessonId, 'delete')
		);
	},

	/** Cours particuliers : lien d'abonnement de l'agenda ; l'ancien cesse de marcher. */
	/** Agenda personnel (lien public d'iCloud) dont on lira les heures prises. */
	addBusyCalendar: async ({ request, locals }) => {
		await requireRoles(locals, ['teacher', 'admin']);
		const validation = validateFormData(addBusyCalendarSchema, await request.formData());
		if (!validation.success) return fail(400, { errors: validation.errors });
		const result = await addBusyCalendar(locals.supabase, validation.data);
		return result.ok ? { success: true } : fail(result.status, { message: result.message });
	},
	removeBusyCalendar: async ({ request, locals }) => {
		await requireRoles(locals, ['teacher', 'admin']);
		const validation = validateFormData(busyCalendarIdSchema, await request.formData());
		if (!validation.success) return fail(400, { errors: validation.errors });
		const result = await removeBusyCalendar(locals.supabase, validation.data.calendarId);
		return result.ok ? { success: true } : fail(result.status, { message: result.message });
	},
	replaceCalendarLink: async ({ locals, url, setHeaders }) => {
		await requireRoles(locals, ['teacher', 'admin']);
		const token = await replaceCalendarLink(locals.supabase);
		if (token === null) return fail(500, { message: 'Impossible de créer le lien.' });
		setHeaders({ 'Cache-Control': 'private, no-store' });
		return { success: true, address: `${url.origin}/agenda/${token}` };
	},

	/** Cours particuliers : fuseau de l'élève, pour l'heure qu'il lit. */
	setTimeZone: async ({ request, locals }) => {
		await requireRoles(locals, ['teacher', 'admin']);
		const validation = validateFormData(setTimeZoneSchema, await request.formData());
		if (!validation.success) return fail(400, { errors: validation.errors });
		return lessonVerdict(await setClassTimeZone(locals.supabase, validation.data));
	},

	/** Cours particuliers : vacances d'une académie, à la main ou aucune. */
	setHolidayMode: async ({ request, locals }) => {
		await requireRoles(locals, ['teacher', 'admin']);
		const validation = validateFormData(setHolidayModeSchema, await request.formData());
		if (!validation.success) return fail(400, { errors: validation.errors });
		// `fetch` global, pas celui de l'action : celui-ci envoie l'adresse du site au calendrier officiel.
		return lessonVerdict(await setHolidayMode(locals.supabase, validation.data));
	},

	saveHoliday: async ({ request, locals }) => {
		await requireRoles(locals, ['teacher', 'admin']);
		const validation = validateFormData(saveHolidaySchema, await request.formData());
		if (!validation.success) return fail(400, { errors: validation.errors });
		return lessonVerdict(await saveHoliday(locals.supabase, validation.data));
	},

	deleteHoliday: async ({ request, locals }) => {
		await requireRoles(locals, ['teacher', 'admin']);
		const validation = validateFormData(holidayIdSchema, await request.formData());
		if (!validation.success) return fail(400, { errors: validation.errors });
		return lessonVerdict(await deleteHoliday(locals.supabase, validation.data.holidayId));
	},

	keepSeries: async ({ request, locals }) => {
		await requireRoles(locals, ['teacher', 'admin']);
		const validation = validateFormData(keepSeriesSchema, await request.formData());
		if (!validation.success) return fail(400, { errors: validation.errors });
		return lessonVerdict(await keepSeriesDuringHolidays(locals.supabase, validation.data));
	},

	/**
	 * Create new schedule entry
	 *
	 * SECURITY:
	 * - Verifies user is authenticated
	 * - Validates day_of_week is 0-6 (Sunday-Saturday)
	 * - Requires the teacher role (mono-teacher: classes have no per-teacher owner; RLS scopes the write)
	 *
	 * PROCESS:
	 * 1. Extract form data (class_id, day_of_week, times, optional fields)
	 * 2. Validate required fields and day range
	 * 3. Verify teacher/admin role (RLS scopes the write)
	 * 4. Insert new schedule entry into database
	 */
	createScheduleEntry: async ({ request, locals }) => {
		const { supabase } = locals;
		await requireRoles(locals, ['teacher', 'admin']);

		const formData = await request.formData();

		const validation = validateFormData(createScheduleEntrySchema, formData);
		if (!validation.success) {
			return fail(400, { errors: validation.errors });
		}

		const {
			class_id: classId,
			day_of_week: dayOfWeek,
			period_number: periodNumber,
			start_time: startTime,
			end_time: endTime,
			subject,
			room,
			notes
		} = validation.data;

		// Mono-teacher: the sole teacher/admin owns every class; RLS enforces write
		// access. Just verify the class exists.
		const { data: classData, error: classError } = await supabase
			.from('classes')
			.select('id')
			.eq('id', classId)
			.single();

		if (classError || !classData) {
			return fail(404, { message: 'Classe introuvable' });
		}

		// Insert schedule entry
		const { error: insertError } = await supabase.from('class_schedules').insert({
			class_id: classId,
			day_of_week: dayOfWeek,
			period_number: periodNumber,
			start_time: startTime,
			end_time: endTime,
			subject: subject || null,
			room: room || null,
			notes: notes || null
		});

		if (insertError) {
			logger.error('Error creating schedule entry:', insertError);
			return fail(500, { message: 'Impossible de créer le créneau' });
		}

		return { success: true, message: 'Créneau créé avec succès' };
	},

	/**
	 * Update existing schedule entry
	 *
	 * SECURITY:
	 * - Verifies user is authenticated
	 * - Validates day_of_week is 0-6 (Sunday-Saturday)
	 * - Requires the teacher role; RLS scopes the write (mono-teacher: no per-teacher owner)
	 *
	 * PROCESS:
	 * 1. Extract form data (id, day_of_week, times, optional fields)
	 * 2. Validate required fields and day range
	 * 3. Verify teacher/admin role (RLS scopes the write)
	 * 4. Update schedule entry in database
	 */
	updateScheduleEntry: async ({ request, locals }) => {
		const { supabase } = locals;
		await requireRoles(locals, ['teacher', 'admin']);

		const formData = await request.formData();

		const validation = validateFormData(updateScheduleEntrySchema, formData);
		if (!validation.success) {
			return fail(400, { errors: validation.errors });
		}

		const {
			id,
			day_of_week: dayOfWeek,
			period_number: periodNumber,
			start_time: startTime,
			end_time: endTime,
			subject,
			room,
			notes
		} = validation.data;

		// Mono-teacher: the sole teacher/admin owns every schedule entry; RLS enforces
		// write access. Just verify the entry exists.
		const { data: scheduleData, error: scheduleError } = await supabase
			.from('class_schedules')
			.select('id')
			.eq('id', id)
			.single();

		if (scheduleError || !scheduleData) {
			return fail(404, { message: 'Créneau introuvable' });
		}

		// ⚠️ `.select()` n'est pas décoratif : une écriture refusée par la RLS ne
		// rend PAS d'erreur, elle rend zéro ligne. Sans les lignes rendues, cette
		// action ne sait pas si elle a modifié quoi que ce soit, et annonce un
		// succès dans les deux cas.
		const { data: updated, error: updateError } = await supabase
			.from('class_schedules')
			.update({
				day_of_week: dayOfWeek,
				period_number: periodNumber,
				start_time: startTime,
				end_time: endTime,
				subject: subject || null,
				room: room || null,
				notes: notes || null
			})
			.eq('id', id)
			.select('id');

		if (updateError) {
			logger.error('Error updating schedule entry:', updateError);
			return fail(500, { message: 'Impossible de modifier le créneau' });
		}

		if (!updated || updated.length === 0) {
			logger.error('[updateScheduleEntry] Aucune ligne modifiée pour', id);
			return fail(403, { message: 'Créneau non modifié : droits insuffisants' });
		}

		return { success: true, message: 'Créneau modifié avec succès' };
	},

	/**
	 * Delete schedule entry
	 *
	 * SECURITY:
	 * - Verifies user is authenticated
	 * - Requires the teacher role; RLS scopes the write (mono-teacher: no per-teacher owner)
	 *
	 * PROCESS:
	 * 1. Extract schedule entry ID from form data
	 * 2. Verify teacher/admin role (RLS scopes the write)
	 * 3. Delete entry from database (cascades automatically)
	 */
	deleteScheduleEntry: async ({ request, locals }) => {
		const { supabase } = locals;
		await requireRoles(locals, ['teacher', 'admin']);

		const formData = await request.formData();

		const validation = validateFormData(deleteScheduleEntrySchema, formData);
		if (!validation.success) {
			return fail(400, { errors: validation.errors });
		}

		const { id } = validation.data;

		// Mono-teacher: the sole teacher/admin owns every schedule entry; RLS enforces
		// write access. Just verify the entry exists.
		const { data: scheduleData, error: scheduleError } = await supabase
			.from('class_schedules')
			.select('id')
			.eq('id', id)
			.single();

		if (scheduleError || !scheduleData) {
			return fail(404, { message: 'Créneau introuvable' });
		}

		// Même piège que sur l'update : une suppression refusée affecte zéro ligne
		// en silence. L'écran a déjà annoncé des suppressions qui n'avaient pas eu
		// lieu (cf. docs/pratiques/rls-echecs-silencieux.md).
		const { data: deleted, error: deleteError } = await supabase
			.from('class_schedules')
			.delete()
			.eq('id', id)
			.select('id');

		if (deleteError) {
			logger.error('Error deleting schedule entry:', deleteError);
			return fail(500, { message: 'Impossible de supprimer le créneau' });
		}

		if (!deleted || deleted.length === 0) {
			logger.error('[deleteScheduleEntry] Aucune ligne supprimée pour', id);
			return fail(403, { message: 'Créneau non supprimé : droits insuffisants' });
		}

		return { success: true, message: 'Créneau supprimé avec succès' };
	},

	/**
	 * Associate a Google Classroom course with a class
	 *
	 * SECURITY:
	 * - Verifies user is authenticated teacher
	 * - Requires the teacher role (mono-teacher: classes have no per-teacher owner)
	 * - Validates course belongs to teacher (if provided) — google_classroom_courses.teacher_id
	 *
	 * PROCESS:
	 * 1. Extract and validate classId and courseId from form data
	 * 2. Verify teacher/admin role (RLS scopes the write)
	 * 3. Verify course ownership (if courseId provided)
	 * 4. Update class with google_classroom_course_id
	 */
	associateCourse: async ({ request, locals }) => {
		const { user } = await requireRole(locals, 'teacher');

		const formData = await request.formData();

		const validation = validateFormData(associateCourseSchema, formData);
		if (!validation.success) {
			return fail(400, { errors: validation.errors });
		}

		const { classId, courseId } = validation.data;

		// Mono-teacher: the sole teacher/admin owns every class; RLS enforces write
		// access. Just verify the class exists.
		const { data: classData, error: classError } = await locals.supabase
			.from('classes')
			.select('id')
			.eq('id', classId)
			.single();

		if (classError || !classData) {
			return fail(404, { message: 'Classe introuvable' });
		}

		// If courseId provided, verify teacher owns this course
		if (courseId) {
			const { data: courseData, error: courseError } = await locals.supabase
				.from('google_classroom_courses')
				.select('teacher_id')
				.eq('id', courseId)
				.single();

			if (courseError || !courseData) {
				return fail(404, { message: 'Cours Google Classroom introuvable' });
			}

			if (courseData.teacher_id !== user.id) {
				return fail(403, { message: 'Accès refusé à ce cours' });
			}
		}

		// Update the class (mono-teacher: RLS scopes write access to the teacher/admin)
		const { error: updateError } = await locals.supabase
			.from('classes')
			.update({ google_classroom_course_id: courseId })
			.eq('id', classId);

		if (updateError) {
			logger.error('Error updating class association:', updateError);
			return fail(500, { message: "Erreur lors de la mise à jour de l'association" });
		}

		return { success: true };
	},

	/**
	 * « Nouveau code » : remplace le code d'une classe. Les liens et QR codes déjà distribués ne
	 * marchent plus ; les élèves déjà inscrits ne sont pas touchés. La page demande une
	 * confirmation avant d'appeler l'action (décision de David du 2026-12-08, chantier
	 * `lien-inscription-classe` : l'ancien « Régénérer » à un clic tuait les liens sans prévenir).
	 */
	newJoinCode: async ({ request, locals }) => {
		await requireRole(locals, 'teacher');

		const validation = validateFormData(newJoinCodeSchema, await request.formData());
		if (!validation.success) {
			return fail(400, { errors: validation.errors });
		}
		const { classId } = validation.data;

		// Code neuf et unique, tiré par la base
		const { data: newCode, error: genError } = await locals.supabase.rpc('generate_join_code');
		if (genError || !newCode) {
			logger.error('Error generating join code:', genError);
			return fail(500, { message: 'Erreur lors de la génération du code' });
		}

		// Mono-professeur : la RLS borne l'écriture au prof et à l'admin. Un refus de la RLS (ou
		// une classe inconnue) touche zéro ligne sans erreur : sans les lignes rendues, l'écran
		// afficherait un code qui n'existe nulle part.
		const { data: updatedClasses, error: updateError } = await locals.supabase
			.from('classes')
			.update({ join_code: newCode })
			.eq('id', classId)
			.select('id');
		if (updateError) {
			logger.error('Error updating join code:', updateError);
			return fail(500, { message: 'Erreur lors de la mise à jour du code' });
		}
		if (!updatedClasses || updatedClasses.length === 0) {
			logger.error('[newJoinCode] Aucune ligne modifiée pour', classId);
			return fail(404, { message: 'Classe introuvable : code non modifié' });
		}

		return { success: true, joinCode: newCode };
	},

	/**
	 * Open/close self-registration for a class (controls whether a student can create an
	 * account with this class's join code).
	 */
	toggleRegistration: async ({ request, locals }) => {
		await requireRole(locals, 'teacher');

		const validation = validateFormData(toggleRegistrationSchema, await request.formData());
		if (!validation.success) {
			return fail(400, { errors: validation.errors });
		}
		const { classId, open } = validation.data;

		// Cours particuliers : on n'entre que par l'invitation au parent (D8). La base refuse
		// déjà le code (`resolve_open_class_by_code`) ; ici, on ne dit pas « ouvertes » à tort.
		if (open) {
			const { data: target, error: targetError } = await locals.supabase
				.from('classes')
				.select('school:schools(is_private_lessons)')
				.eq('id', classId)
				.maybeSingle();
			if (targetError) {
				logger.error('[toggleRegistration] École illisible :', targetError);
				return fail(500, { message: "Erreur lors du changement d'état de l'inscription" });
			}
			if (target?.school?.is_private_lessons) {
				return fail(409, {
					message: 'Cours particuliers : l’inscription passe par l’invitation au parent'
				});
			}
		}

		// Même piège : zéro ligne touchée n'est pas un succès.
		const { data: updatedClasses, error: updateError } = await locals.supabase
			.from('classes')
			.update({ registration_open: open })
			.eq('id', classId)
			.select('id');
		if (updateError) {
			logger.error('Error toggling registration:', updateError);
			return fail(500, { message: "Erreur lors du changement d'état de l'inscription" });
		}
		if (!updatedClasses || updatedClasses.length === 0) {
			logger.error('[toggleRegistration] Aucune ligne modifiée pour', classId);
			return fail(404, { message: 'Classe introuvable : inscription inchangée' });
		}

		return { success: true };
	},

	/** Groupes de la classe (ADR 0054) : créer un groupe vide */
	createGroup: async ({ request, locals }) => {
		await requireRole(locals, 'teacher');
		const validation = validateFormData(createGroupSchema, await request.formData());
		if (!validation.success) return fail(400, { errors: validation.errors });
		return groupVerdict(await createClassGroup(locals.supabase, validation.data));
	},

	/** Groupes de la classe : renommer */
	renameGroup: async ({ request, locals }) => {
		await requireRole(locals, 'teacher');
		const validation = validateFormData(renameGroupSchema, await request.formData());
		if (!validation.success) return fail(400, { errors: validation.errors });
		return groupVerdict(await renameClassGroup(locals.supabase, validation.data));
	},

	/** Groupes de la classe : supprimer (les élèves rejoignent le reste de la classe) */
	deleteGroup: async ({ request, locals }) => {
		await requireRole(locals, 'teacher');
		const validation = validateFormData(deleteGroupSchema, await request.formData());
		if (!validation.success) return fail(400, { errors: validation.errors });
		return groupVerdict(await deleteClassGroup(locals.supabase, validation.data));
	},

	/** Groupes de la classe : fixer les élèves d'un groupe (ceux d'un autre groupe en changent) */
	setGroupMembers: async ({ request, locals }) => {
		await requireRole(locals, 'teacher');
		const validation = validateFormData(setGroupMembersSchema, await request.formData());
		if (!validation.success) return fail(400, { errors: validation.errors });
		return groupVerdict(await setClassGroupMembers(locals.supabase, validation.data));
	}
};

/**
 * Verdict d'une écriture de groupe → réponse d'action.
 */
function groupVerdict<T>(result: GroupWriteResult<T>) {
	if (!result.ok) return fail(result.status, { message: result.message });
	return { success: true, ...result.data };
}
