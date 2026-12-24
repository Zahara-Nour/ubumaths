/**
 * API Route: /api/worksheets/[id]/assignments/[assignmentId]/reports/[reportId]
 *
 * Teacher API for reviewing a specific error report.
 *
 * GET - Get detailed error report with exercise content for review
 * PUT - Review an error report (mark as fixed/rejected with optional response)
 */

import { EXERCISE_THEME_LINKS } from '#lib/server/exercise-themes.ts';
import { error } from '@sveltejs/kit';
import {
	WORKSHEET_LINE_VERSION,
	withLineVersion,
	writeVersionContent
} from '#lib/server/exercise-versions.ts';
import type { RequestHandler } from './$types';
import { requireRoles } from '#lib/server/middleware/auth.ts';
import { fetchCopyNumbering } from '#lib/server/worksheets/display-number.ts';
import { isStudentOfAssignment } from '#lib/server/worksheets/assignment-recipients.ts';
import {
	validateErrorReportParams,
	validateReviewErrorReport,
	reviewErrorReportResponseSchema,
	getErrorReportDetailResponseSchema
} from '#lib/server/validation/worksheets.ts';
import { validateJsonResponse } from '#lib/server/validation/response-utils.ts';
import {
	notifyErrorReportValidated,
	notifyErrorReportRejected
} from '#lib/server/auto-notifications.ts';
import type { TeacherErrorReportView, ErrorReportStatus } from '#lib/types/worksheets.ts';
import { toJson } from '#lib/types/database-helpers.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger(
	'api/worksheets/[id]/assignments/[assignmentId]/reports/[reportId]/+server'
);

// ============================================================================
// HELPER FUNCTIONS
// ============================================================================

/**
 * Verify worksheet exists and teacher has permission
 */
async function verifyTeacherWorksheetAccess(
	supabase: App.Locals['supabase'],
	worksheetId: string,
	userId: string
) {
	const { data: worksheet, error: worksheetError } = await supabase
		.from('worksheets')
		.select('id, created_by, title')
		.eq('id', worksheetId)
		.single();

	if (worksheetError || !worksheet) {
		throw error(404, 'Fiche introuvable');
	}

	if (worksheet.created_by !== userId) {
		throw error(403, 'Accès refusé à cette fiche');
	}

	return worksheet;
}

// ============================================================================
// GET HANDLER - Get error report detail for review
// ============================================================================

/**
 * GET /api/worksheets/[id]/assignments/[assignmentId]/reports/[reportId]
 *
 * Get detailed error report with original exercise content for teacher review.
 *
 * Response:
 * {
 *   report: TeacherErrorReportView & { statement_md, solution_md },
 *   context: { worksheet_title, student_name, exercise_position },
 *   next_pending_report_id: string | null
 * }
 */
export const GET: RequestHandler = async ({ locals, params }) => {
	const { user } = await requireRoles(locals, ['teacher', 'admin']);

	// Validate URL parameters
	const paramsValidation = validateErrorReportParams({
		id: params.id,
		assignmentId: params.assignmentId,
		reportId: params.reportId
	});
	if (!paramsValidation.success) {
		throw error(400, 'Identifiant invalide');
	}

	const { id: worksheetId, assignmentId, reportId } = paramsValidation.data;

	// Verify teacher access to worksheet
	const worksheet = await verifyTeacherWorksheetAccess(locals.supabase, worksheetId, user.id);

	try {
		// Step 1: Fetch the report with all related data
		const { data: reportData, error: reportError } = await locals.supabase
			.from('worksheet_error_reports')
			.select(
				`
				id,
				assignment_id,
				worksheet_exercise_id,
				student_id,
				description,
				status,
				response,
				variation_index,
				seed,
				created_at,
				updated_at,
				student:profiles!worksheet_error_reports_student_id_fkey (
					firstname,
					lastname
				),
				worksheet_exercise:worksheet_exercises!worksheet_error_reports_worksheet_exercise_id_fkey (
					id,
					position,
					exercise_id,
					exercise:exercises!worksheet_exercises_exercise_id_fkey (
						id,
						slug,
						${EXERCISE_THEME_LINKS}
					),
					${WORKSHEET_LINE_VERSION}
				)
			`
			)
			.eq('id', reportId)
			.eq('assignment_id', assignmentId)
			.single();

		if (reportError || !reportData) {
			logger.error('[API] Error fetching report:', reportError);
			throw error(404, 'Signalement introuvable');
		}

		// Extract nested data safely
		const studentData = reportData.student;
		const student = Array.isArray(studentData) ? studentData[0] : studentData;

		const worksheetExerciseData = reportData.worksheet_exercise;
		const worksheetExercise = Array.isArray(worksheetExerciseData)
			? worksheetExerciseData[0]
			: worksheetExerciseData;

		if (!worksheetExercise) {
			throw error(500, 'Exercice du signalement introuvable');
		}

		// Contenu : la version de la fiche signalée (ADR 0044), celle que l'élève a vue
		const exerciseData = withLineVersion(worksheetExercise).exercise;
		const exercise = Array.isArray(exerciseData) ? exerciseData[0] : exerciseData;

		if (!exercise) {
			throw error(500, 'Données de l’exercice introuvables');
		}

		// Step 2: Find next pending report for this assignment (for navigation)
		const { data: nextPendingReports, error: nextError } = await locals.supabase
			.from('worksheet_error_reports')
			.select('id')
			.eq('assignment_id', assignmentId)
			.eq('status', 'pending')
			.neq('id', reportId)
			.order('created_at', { ascending: true })
			.limit(1);

		if (nextError) {
			logger.error('[API] Error fetching next pending report:', nextError);
		}

		const nextPendingReportId = nextPendingReports?.[0]?.id ?? null;

		// Step 3: le numéro de l'exercice DANS LA COPIE de l'élève (D6), celui
		// qu'il a lu et cite dans son signalement — ordre mélangé compris.
		// Inconnu (fiche illisible) : null, jamais un numéro faux.
		const numbering = await fetchCopyNumbering(
			locals.supabase,
			worksheetId,
			[assignmentId],
			'teacher'
		);
		const copyNumber = numbering.numberOf(
			assignmentId,
			reportData.student_id,
			reportData.worksheet_exercise_id
		);

		// L'auteur est-il encore destinataire de l'affectation ? Sinon, l'aperçu
		// « vue élève » ne peut pas montrer sa copie : la page ne propose pas le
		// lien. Lecture en panne : inconnu (null), pas « a quitté la classe ».
		let studentIsRecipient: boolean | null;
		try {
			studentIsRecipient = await isStudentOfAssignment(
				locals.supabase,
				assignmentId,
				reportData.student_id
			);
		} catch (recipientError) {
			logger.error('[API] Destinataires de l’affectation illisibles :', recipientError);
			studentIsRecipient = null;
		}

		// Step 4: Build response
		const studentName =
			student?.firstname && student?.lastname
				? `${student.firstname} ${student.lastname}`
				: (student?.firstname ?? student?.lastname ?? 'Élève inconnu');

		const reportView = {
			id: reportData.id,
			assignment_id: reportData.assignment_id,
			worksheet_exercise_id: reportData.worksheet_exercise_id,
			exercise_position: copyNumber,
			student_id: reportData.student_id,
			student_first_name: student?.firstname ?? null,
			student_last_name: student?.lastname ?? null,
			description: reportData.description,
			status: reportData.status as ErrorReportStatus,
			response: reportData.response,
			variation_index: reportData.variation_index ?? null,
			seed: reportData.seed ?? null,
			created_at: reportData.created_at,
			updated_at: reportData.updated_at
		};

		// Build exercise data with all variations
		const exerciseView = {
			id: exercise.id,
			slug: exercise.slug ?? '',
			variations:
				(exercise.variations as Array<{
					label: string;
					statement_md: string;
					solution_md: string;
					hints?: unknown[];
					variables?: unknown[];
				}>) ?? [],
			shared: exercise.shared ?? null,
			generic_functions: (exercise.generic_functions as string[]) ?? null,
			// Sens de `AB` dans l'aperçu, d'après les thèmes (Q-J)
			capital_pairs: exercise.capital_pairs
		};

		const responseData = {
			report: reportView,
			exercise: exerciseView,
			context: {
				worksheet_title: worksheet.title,
				student_name: studentName,
				exercise_position: copyNumber,
				student_is_recipient: studentIsRecipient
			},
			next_pending_report_id: nextPendingReportId
		};

		// Validate response
		const validated = validateJsonResponse(
			getErrorReportDetailResponseSchema,
			responseData,
			'GET /api/worksheets/[id]/assignments/[assignmentId]/reports/[reportId]'
		);

		return Response.json(validated);
	} catch (err) {
		// Re-throw SvelteKit errors
		if (err && typeof err === 'object' && 'status' in err) {
			throw err;
		}

		logger.error(
			'[API] Unexpected error in GET /api/worksheets/[id]/assignments/[assignmentId]/reports/[reportId]:',
			err
		);
		throw error(500, 'Une erreur inattendue s’est produite');
	}
};

// ============================================================================
// PUT HANDLER - Review an error report
// ============================================================================

/**
 * PUT /api/worksheets/[id]/assignments/[assignmentId]/reports/[reportId]
 *
 * Review an error report by marking it as fixed or rejected.
 * When status is 'fixed':
 * - Updates the original exercise content (statement_md, solution_md)
 * - Awards 1 bonus point to the student
 * - Creates a notification for the student
 *
 * When status is 'rejected':
 * - Requires a response (rejection reason)
 * - Creates a notification for the student
 *
 * Request body:
 * {
 *   status: 'fixed' | 'rejected',
 *   response?: string | null,
 *   statement_md?: string (required if fixed),
 *   solution_md?: string | null (optional if fixed)
 * }
 *
 * Response:
 * {
 *   success: true,
 *   report: TeacherErrorReportView
 * }
 */
export const PUT: RequestHandler = async ({ locals, params, request }) => {
	const { user } = await requireRoles(locals, ['teacher', 'admin']);

	// Validate URL parameters
	const paramsValidation = validateErrorReportParams({
		id: params.id,
		assignmentId: params.assignmentId,
		reportId: params.reportId
	});
	if (!paramsValidation.success) {
		throw error(400, 'Identifiant invalide');
	}

	const { id: worksheetId, assignmentId, reportId } = paramsValidation.data;

	// Validate request body
	let body: unknown;
	try {
		body = await request.json();
	} catch {
		throw error(400, 'Corps de requête JSON invalide');
	}

	const bodyValidation = validateReviewErrorReport(body);
	if (!bodyValidation.success) {
		throw error(400, bodyValidation.error.issues[0].message);
	}

	const {
		status: newStatus,
		response: teacherResponse,
		variations: newVariations,
		statement_md: newStatementMd,
		solution_md: newSolutionMd
	} = bodyValidation.data;

	// Verify teacher access to worksheet
	const worksheet = await verifyTeacherWorksheetAccess(locals.supabase, worksheetId, user.id);

	try {
		// Step 1: Verify the report exists and belongs to this assignment
		const { data: existingReport, error: fetchError } = await locals.supabase
			.from('worksheet_error_reports')
			.select(
				`
				id,
				assignment_id,
				worksheet_exercise_id,
				student_id,
				description,
				status,
				response,
				created_at,
				updated_at
			`
			)
			.eq('id', reportId)
			.eq('assignment_id', assignmentId)
			.single();

		if (fetchError || !existingReport) {
			throw error(404, 'Signalement introuvable');
		}

		// Check that report is still pending
		if (existingReport.status !== 'pending') {
			throw error(400, 'Ce signalement a déjà été traité');
		}

		// Step 2: Get exercise data (position and exercise_id)
		const { data: worksheetExerciseData, error: worksheetExerciseError } = await locals.supabase
			.from('worksheet_exercises')
			.select('id, position, exercise_id, exercise_version_id, worksheet_id')
			.eq('id', existingReport.worksheet_exercise_id)
			.single();

		if (worksheetExerciseError || !worksheetExerciseData) {
			logger.error('[API] Error fetching worksheet exercise:', worksheetExerciseError);
			throw error(500, 'Exercice du signalement introuvable');
		}

		const exerciseId = worksheetExerciseData.exercise_id;
		// La correction touche la version de la fiche signalée (ADR 0044), pas la dernière
		const exerciseVersionId = worksheetExerciseData.exercise_version_id;

		// Le numéro ANNONCÉ À L'ÉLÈVE est celui qu'il lit sur SA copie (D6) :
		// ordre mélangé compris, même calcul que la copie. Ni `position` (elle
		// redémarre à 1 dans chaque section, et l'ancien `position + 1` décalait
		// en plus d'un rang), ni l'ordre des positions d'une fiche mélangée. Fiche
		// illisible : `null`, la notification ne cite alors aucun numéro — un
		// numéro faux est pire que pas de numéro.
		const numbering = await fetchCopyNumbering(
			locals.supabase,
			worksheetExerciseData.worksheet_id,
			[assignmentId],
			'teacher'
		);
		const displayNumber = numbering.numberOf(
			assignmentId,
			existingReport.student_id,
			worksheetExerciseData.id
		);

		// Step 3 : la classe par laquelle CET élève est concerné par l'affectation.
		//
		// `update_student_bonus` exige que l'élève soit membre ACTIF de la classe
		// passée, sinon elle lève. Ce n'est donc pas « la classe de l'affectation »
		// qu'il faut, mais l'intersection entre les classes visées et les siennes.
		//
		// L'ancienne version lisait `worksheet_assignments.class_id`, la colonne
		// historique, qui ne porte que la PREMIÈRE classe : un élève de la seconde
		// faisait lever la fonction, l'erreur était avalée plus bas (« nice-to-have »)
		// et sa gidouille disparaissait sans trace. Invisible tant qu'on ne
		// distribue qu'à une classe à la fois.
		const { data: targetClasses, error: targetClassesError } = await locals.supabase
			.from('worksheet_assignment_classes')
			.select('class_id')
			.eq('assignment_id', assignmentId);

		// Une lecture en panne et une absence légitime donnent la même sortie — pas
		// de gidouille — mais pas le même diagnostic. On retient laquelle c'était,
		// pour ne pas accuser l'élève d'un refus de lecture.
		let readFailed = Boolean(targetClassesError);
		if (targetClassesError) {
			logger.error('[API] Classes de l’affectation illisibles :', targetClassesError.message);
		}

		let classId: string | undefined;
		const targetClassIds = (targetClasses ?? []).map((c) => c.class_id);

		if (targetClassIds.length > 0) {
			const { data: membership, error: membershipError } = await locals.supabase
				.from('class_members')
				.select('class_id')
				.eq('student_id', existingReport.student_id)
				.eq('status', 'active')
				.in('class_id', targetClassIds)
				.limit(1)
				.maybeSingle();

			if (membershipError) {
				readFailed = true;
				logger.error('[API] Appartenance de classe illisible :', membershipError.message);
			}

			classId = membership?.class_id;
		}

		// Step 4: If status is 'fixed', update the exercise content in variations
		if (newStatus === 'fixed') {
			let updatedVariations: Array<Record<string, unknown>>;

			if (newVariations && newVariations.length > 0) {
				// New format: Use the full variations array from the request
				updatedVariations = newVariations;
			} else if (newStatementMd) {
				// Legacy format: Update only the first variation with statement_md/solution_md
				const { data: currentExercise, error: fetchExerciseError } = await locals.supabase
					.from('exercise_versions')
					.select('variations')
					.eq('id', exerciseVersionId)
					.eq('exercise_id', exerciseId)
					.single();

				if (fetchExerciseError || !currentExercise) {
					logger.error('[API] Error fetching exercise:', fetchExerciseError);
					throw error(500, 'Impossible de charger l’exercice');
				}

				const existingVariations =
					(currentExercise.variations as Array<Record<string, unknown>>) || [];
				updatedVariations = [...existingVariations];

				if (updatedVariations.length === 0) {
					updatedVariations.push({
						label: 'default',
						statement_md: newStatementMd,
						solution_md: newSolutionMd ?? ''
					});
				} else {
					updatedVariations[0] = {
						...updatedVariations[0],
						statement_md: newStatementMd,
						...(newSolutionMd !== undefined && { solution_md: newSolutionMd })
					};
				}
			} else {
				throw error(400, 'Les niveaux de guidage ou l’énoncé corrigé sont requis');
			}

			// Colonne jsonb : conversion réelle plutôt que passage direct. `writeVersionContent`
			// vérifie la ligne rendue : un refus RLS ne passe plus en silence.
			try {
				await writeVersionContent(
					locals.supabase,
					exerciseId,
					{ variations: toJson(updatedVariations) },
					exerciseVersionId
				);
			} catch (exerciseUpdateError) {
				logger.error('[API] Error updating exercise variations:', exerciseUpdateError);
				throw error(500, 'Impossible de modifier l’exercice');
			}

			// Step 5 : la gidouille, si l'élève appartient bien à l'une des classes
			// visées. Un élève NOMMÉMENT désigné et membre d'aucune d'elles n'en
			// reçoit pas — `update_student_bonus` ne sait pas créditer sans classe.
			// C'est un défaut connu, laissé en l'état sur décision du PO.
			if (classId) {
				const { error: bonusError } = await locals.supabase.rpc('update_student_bonus', {
					p_student_id: existingReport.student_id,
					p_class_id: classId,
					p_delta: 1,
					p_reason: "Correction d'une erreur"
				});

				if (bonusError) {
					// Log but don't fail the request - bonus is a nice-to-have
					logger.error('[API] Error awarding bonus:', bonusError);
				}
			} else {
				logger.warn(
					readFailed
						? '[API] Classe indéterminable (lecture en panne) : pas de gidouille pour'
						: '[API] Élève membre d’aucune classe visée par l’affectation : pas de gidouille pour',
					existingReport.student_id
				);
			}
		}

		// Step 6: Update the report
		const { data: updatedReport, error: updateError } = await locals.supabase
			.from('worksheet_error_reports')
			.update({
				status: newStatus,
				response: teacherResponse,
				reviewed_by: user.id,
				reviewed_at: new Date().toISOString()
			})
			.eq('id', reportId)
			.select(
				`
				id,
				assignment_id,
				worksheet_exercise_id,
				student_id,
				description,
				status,
				response,
				variation_index,
				seed,
				created_at,
				updated_at,
				student:profiles!worksheet_error_reports_student_id_fkey (
					firstname,
					lastname
				)
			`
			)
			.single();

		if (updateError || !updatedReport) {
			logger.error('[API] Error updating report:', updateError);
			throw error(500, 'Impossible de modifier le signalement');
		}

		// Step 7: Create notification for student
		if (newStatus === 'fixed') {
			await notifyErrorReportValidated({
				studentId: existingReport.student_id,
				worksheetTitle: worksheet.title,
				exerciseNumber: displayNumber,
				assignmentId,
				worksheetExerciseId: worksheetExerciseData.id
			});
		} else {
			await notifyErrorReportRejected({
				studentId: existingReport.student_id,
				worksheetTitle: worksheet.title,
				exerciseNumber: displayNumber,
				assignmentId,
				worksheetExerciseId: worksheetExerciseData.id,
				response: teacherResponse ?? undefined
			});
		}

		// Step 8: Build response
		const studentData = updatedReport.student;
		const student = Array.isArray(studentData) ? studentData[0] : studentData;

		const reportView: TeacherErrorReportView = {
			id: updatedReport.id,
			assignment_id: updatedReport.assignment_id,
			worksheet_exercise_id: updatedReport.worksheet_exercise_id,
			exercise_position: displayNumber,
			student_id: updatedReport.student_id,
			student_first_name: student?.firstname ?? null,
			student_last_name: student?.lastname ?? null,
			description: updatedReport.description,
			status: updatedReport.status as ErrorReportStatus,
			response: updatedReport.response,
			variation_index: updatedReport.variation_index ?? null,
			seed: updatedReport.seed ?? null,
			created_at: updatedReport.created_at,
			updated_at: updatedReport.updated_at
		};

		// Validate response
		const validated = validateJsonResponse(
			reviewErrorReportResponseSchema,
			{
				success: true as const,
				report: reportView
			},
			'PUT /api/worksheets/[id]/assignments/[assignmentId]/reports/[reportId]'
		);

		return Response.json(validated);
	} catch (err) {
		// Re-throw SvelteKit errors
		if (err && typeof err === 'object' && 'status' in err) {
			throw err;
		}

		logger.error(
			'[API] Unexpected error in PUT /api/worksheets/[id]/assignments/[assignmentId]/reports/[reportId]:',
			err
		);
		throw error(500, 'Une erreur inattendue s’est produite');
	}
};
