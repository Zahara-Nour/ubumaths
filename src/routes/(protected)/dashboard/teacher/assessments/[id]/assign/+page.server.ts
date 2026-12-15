/**
 * Assigner une évaluation publiée à des classes et/ou à des élèves de ces
 * classes (D23) ; retirer une assignation.
 */

import { error, fail, redirect } from '@sveltejs/kit';
import type { Actions, PageServerLoad } from './$types';
import { requireRoles } from '#lib/server/middleware/auth.ts';
import { uuidSchema } from '#lib/server/validation/common.ts';
import { assignTargetsFieldSchema } from '#lib/server/validation/evaluations.ts';
import {
	assignEvaluation,
	EvaluationError,
	getAssignableClasses,
	getEvaluation,
	getEvaluationAssignments,
	planStudentAssignments,
	removeAssignment
} from '#lib/server/evaluations.ts';
import { notifyNewAssessment } from '#lib/server/auto-notifications.ts';
import { getTeacherClassesWithCounts } from '#lib/server/students.ts';
import { getTeacherTestMode } from '#lib/server/test-mode.ts';
import { validateUuidParam } from '#lib/server/validation/params.ts';
import type { AssignableClass } from '#lib/types/evaluation.ts';
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';

/**
 * Classes du prof et leurs membres actifs, dans son mode (test ou vrais élèves).
 * `teacherId` : le propriétaire du contrôle, même quand un admin assigne.
 */
async function loadAssignableClasses(
	supabase: SupabaseClient<Database>,
	teacherId: string
): Promise<{
	classes: Awaited<ReturnType<typeof getTeacherClassesWithCounts>>;
	assignable: AssignableClass[];
}> {
	const [classes, isTestMode] = await Promise.all([
		getTeacherClassesWithCounts(teacherId, supabase),
		getTeacherTestMode(teacherId, supabase)
	]);
	const assignable = await getAssignableClasses(supabase, classes, isTestMode);
	return { classes, assignable };
}

export const load: PageServerLoad = async ({ params, locals }) => {
	const { user, profile } = await requireRoles(locals, ['teacher', 'admin']);
	const id = validateUuidParam(params.id);

	try {
		const evaluation = await getEvaluation(locals.supabase, id);
		if (!evaluation) throw error(404, 'Contrôle introuvable');
		if (evaluation.created_by !== user.id && profile.role !== 'admin') {
			throw error(403, 'Non autorisé');
		}
		// Seule une évaluation publiée s'assigne
		if (evaluation.status !== 'published') {
			throw redirect(303, '/dashboard/teacher/assessments');
		}

		const [{ classes: classesWithData, assignable }, existingAssignments] = await Promise.all([
			loadAssignableClasses(locals.supabase, evaluation.created_by),
			getEvaluationAssignments(locals.supabase, evaluation.id)
		]);

		const classes = classesWithData.map((c) => ({
			id: c.id,
			name: c.name,
			level: c.description,
			student_count: c.student_count,
			is_assigned: existingAssignments.some((a) => a.class_id === c.id)
		}));

		// Élèves rangés par classe ; ceux qui ont déjà le contrôle sont marqués
		const assignedClassIds = new Set(
			existingAssignments.flatMap((a) => (a.class_id ? [a.class_id] : []))
		);
		const namedIds = new Set(
			existingAssignments.flatMap((a) => (a.student_id ? [a.student_id] : []))
		);
		const coveredIds = new Set(
			assignable
				.filter((c) => assignedClassIds.has(c.id))
				.flatMap((c) => c.students.map((st) => st.id))
		);
		const studentGroups = assignable
			.filter((c) => c.students.length > 0)
			.map((c) => ({
				id: c.id,
				name: c.name,
				students: c.students.map((st) => ({
					...st,
					has_evaluation: namedIds.has(st.id) || coveredIds.has(st.id)
				}))
			}));

		return { evaluation, classes, studentGroups, existingAssignments };
	} catch (e) {
		if (e instanceof EvaluationError) throw error(e.status, e.message);
		throw e;
	}
};

export const actions: Actions = {
	assign: async ({ request, params, locals }) => {
		const { user, profile } = await requireRoles(locals, ['teacher', 'admin']);
		const id = validateUuidParam(params.id);

		const formData = await request.formData();
		const targets = assignTargetsFieldSchema.safeParse({
			class_ids: formData.get('class_ids'),
			student_ids: formData.get('student_ids')
		});
		if (!targets.success) {
			return fail(400, { message: targets.error.issues[0].message });
		}
		const classIds = targets.data.class_ids;
		const studentIds = targets.data.student_ids;

		try {
			const evaluation = await getEvaluation(locals.supabase, id);
			if (!evaluation) return fail(404, { message: 'Contrôle introuvable' });

			// Un élève se nomme seulement s'il est membre actif d'une classe du prof
			// propriétaire, dans son mode (un admin assigne pour lui)
			let toAssign: string[] = [];
			let alreadyCovered: string[] = [];
			if (studentIds.length > 0) {
				const [{ assignable }, existing] = await Promise.all([
					loadAssignableClasses(locals.supabase, evaluation.created_by),
					getEvaluationAssignments(locals.supabase, evaluation.id)
				]);
				const known = new Set(assignable.flatMap((c) => c.students.map((st) => st.id)));
				if (studentIds.some((studentId) => !known.has(studentId))) {
					return fail(400, { message: "Cet élève n'est dans aucune de vos classes" });
				}
				({ toAssign, alreadyCovered } = planStudentAssignments({
					studentIds,
					selectedClassIds: classIds,
					existing,
					classes: assignable
				}));
			}
			if (classIds.length === 0 && toAssign.length === 0) {
				return fail(400, {
					message:
						alreadyCovered.length > 1
							? 'Ces élèves ont déjà ce contrôle'
							: 'Cet élève a déjà ce contrôle'
				});
			}

			await assignEvaluation(
				locals.supabase,
				evaluation.id,
				{ class_ids: classIds, student_ids: toAssign },
				{ id: user.id, isAdmin: profile.role === 'admin' }
			);

			// Prévenir les élèves ; un échec de notification n'annule pas l'assignation.
			// Classes et élèves nommés : deux notifications (une seule cible par envoi).
			const teacherName =
				profile.firstname && profile.lastname
					? `${profile.firstname} ${profile.lastname}`
					: 'Votre professeur';
			const notice = {
				assessmentId: evaluation.id,
				assessmentTitle: evaluation.series.title,
				teacherName
			};
			if (classIds.length > 0) await notifyNewAssessment({ ...notice, classIds });
			if (toAssign.length > 0) await notifyNewAssessment({ ...notice, studentIds: toAssign });

			return {
				success: true,
				classCount: classIds.length,
				studentCount: toAssign.length,
				alreadyCoveredCount: alreadyCovered.length
			};
		} catch (e) {
			if (e instanceof EvaluationError) return fail(e.status, { message: e.message });
			throw e;
		}
	},

	unassign: async ({ request, params, locals }) => {
		await requireRoles(locals, ['teacher', 'admin']);
		const id = validateUuidParam(params.id);

		const assignmentId = uuidSchema.safeParse((await request.formData()).get('assignment_id'));
		if (!assignmentId.success) {
			return fail(400, { message: "Identifiant d'assignation manquant" });
		}

		try {
			// L'URL peut porter un ancien id d'assessment : on retrouve l'évaluation
			const evaluation = await getEvaluation(locals.supabase, id);
			if (!evaluation) return fail(404, { message: 'Contrôle introuvable' });
			await removeAssignment(locals.supabase, assignmentId.data, evaluation.id);
			return { success: true };
		} catch (e) {
			if (e instanceof EvaluationError) return fail(e.status, { message: e.message });
			throw e;
		}
	}
};
