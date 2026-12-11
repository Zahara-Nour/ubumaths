/**
 * Student Journal Entry Detail Page Server
 * =========================================
 *
 * Displays a single published journal entry (read-only).
 * Students can only see entries that are:
 * - Published (is_published = true)
 * - From their active class memberships
 * - Entry date <= today
 */

import { fetchStaffDirectory, soleTeacher } from '#lib/server/staff-directory.ts';
import { contentForReader, homeworkForReader } from '#lib/resources/references.ts';
import { assessmentMaskFor } from '#lib/server/journal-assessments.ts';
import type { PageServerLoad } from './$types';
import { error } from '@sveltejs/kit';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { z } from 'zod';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger(
	'(protected)/dashboard/student/cahier-texte/[entryId]/+page.server'
);

// UUID validation schema
const uuidSchema = z.string().uuid('ID invalide');

export const load: PageServerLoad = async ({ locals, params }) => {
	// Only students can view this page
	const { user } = await requireRole(locals, 'student');

	const { entryId } = params;

	// Validate entry ID
	const entryIdResult = uuidSchema.safeParse(entryId);
	if (!entryIdResult.success) {
		throw error(400, 'Identifiant d’entrée invalide');
	}

	const today = new Date().toISOString().split('T')[0];

	// Get student's active class memberships
	const { data: memberships, error: membershipError } = await locals.supabase
		.from('class_members')
		.select('class_id')
		.eq('student_id', user.id)
		.eq('status', 'active');

	if (membershipError) {
		logger.error('[Student Entry Detail] Error fetching memberships:', membershipError);
		throw error(500, 'Erreur lors du chargement');
	}

	const classIds = (memberships || []).map((m) => m.class_id);

	if (classIds.length === 0) {
		throw error(404, 'Entrée introuvable');
	}

	// Fetch the entry (must be published, from student's class, and date <= today)
	const { data: entry, error: entryError } = await locals.supabase
		.from('class_journal_entries')
		.select(
			`
			id,
			entry_date,
			lesson_content,
			journal_entry_homework(id, content, due_date, display_order),
			is_published,
			class_id,
			created_at,
			updated_at,
			classes!inner(name, grade)
		`
		)
		.eq('id', entryId)
		.in('class_id', classIds)
		.eq('is_published', true)
		.lte('entry_date', today)
		.single();

	if (entryError) {
		if (entryError.code === 'PGRST116') {
			// No rows returned - either doesn't exist, not published, or not in student's class
			throw error(404, 'Entrée introuvable');
		}
		logger.error('[Student Entry Detail] Error fetching entry:', entryError);
		throw error(500, 'Erreur lors du chargement');
	}

	// Transform to application format
	const classData = entry.classes as unknown as { name: string; grade: string | null };

	// `class_journal_entries` n'a plus de `teacher_id` : il a été retiré par le
	// refactor mono-professeur, et `profiles` n'a pas de `display_name`. L'embed
	// était donc doublement impossible. Le professeur étant unique, on lit
	// simplement son nom.
	//
	// ⚠️ Par l'ANNUAIRE, pas par `profiles` : la lecture des profils est bornée
	// aux camarades, amis et co-participants, et un professeur n'entre dans
	// aucune de ces cases. Un `.from('profiles')` rendrait `null` en silence.
	const teacher = soleTeacher(await fetchStaffDirectory(locals.supabase));

	// Sujets d'évaluation encore cachés : retirés avant l'envoi (ni lien, ni nom)
	const hide = await assessmentMaskFor(locals.supabase, [
		entry.lesson_content,
		...entry.journal_entry_homework.map((h) => h.content)
	]);

	return {
		entry: {
			id: entry.id,
			entryDate: entry.entry_date,
			// Pastilles de points retirées avant l'envoi (invisibles pour l'élève)
			lessonContent: contentForReader(entry.lesson_content, hide),
			// Un travail par échéance, dans l'ordre voulu par le professeur.
			homework: homeworkForReader(entry.journal_entry_homework, hide)
				.sort((a, b) => a.display_order - b.display_order)
				.map((h) => ({ id: h.id, content: h.content, dueDate: h.due_date })),
			isPublished: entry.is_published,
			createdAt: entry.created_at,
			updatedAt: entry.updated_at
		},
		classData: {
			id: entry.class_id,
			name: classData.name,
			grade: classData.grade
		},
		teacherName: teacher?.full_name || 'Professeur'
	};
};
