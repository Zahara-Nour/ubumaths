/**
 * GET /api/student/worksheets/[assignmentId]
 * ===========================================
 *
 * Returns the detailed view of a worksheet assignment with resolved exercises.
 * Exercises are resolved with deterministic parameters based on student ID.
 *
 * AUTH: Student only (must have access to the assignment)
 *
 * PARAMS:
 * - assignmentId: UUID of the worksheet assignment
 *
 * RESPONSE:
 * {
 *   assignment_id: string,
 *   worksheet_id: string,
 *   title: string,
 *   description: string | null,
 *   type: WorksheetType,
 *   instructions: string | null,
 *   available_from: string,
 *   closes_at: string | null,
 *   show_corrections: boolean,
 *   class_name: string | null,
 *   exercises: StudentExerciseView[]
 * }
 *
 * SECURITY:
 * - Access verified via resolveAssignmentAccess (can_access_assignment, puis
 *   can_read_assignment pour la relecture d'un ancien membre)
 * - Only active assignments with available_from <= NOW are accessible
 * - Correction visibility respects assignment and exercise settings
 *
 * COPIE DE L'ÉLÈVE (ADR 0023) :
 * - Recalculée à chaque lecture par `resolveWorksheetExerciseCopy` : version
 *   d'après le niveau de guidage de l'affectation (jamais tirée), valeurs
 *   d'après la graine de l'affectation (et de l'élève si elle est
 *   individualisée). Rien n'est lu dans `worksheet_instances`.
 * - Fiche qui mélange ses exercices : `exercises` dans l'ordre de la copie
 *   (`copyExerciseOrder`) et `shuffled: true`.
 */

import { EXERCISE_THEME_LINKS } from '#lib/server/exercise-themes.ts';
import { fetchStudentAssignmentView } from '#lib/server/worksheets/student-assignment-view.ts';
import { fetchStudentTrackLabels, keepTrackLines } from '#lib/server/worksheets/track-labels.ts';
import { withLineContents } from '#lib/server/worksheets/line-contents.ts';
import { worksheetVersionTotalPoints } from '#lib/server/worksheets/worksheet-version.ts';
import { error } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { resolveAssignmentAccess } from '#lib/server/worksheets/assignment-access.ts';
import { loadWorksheetClassifications } from '#lib/server/worksheets/worksheet-classification.ts';
import { isWorksheetCategory } from '#lib/worksheets/worksheet-title.ts';
import { loadAuthorStyleTemplate } from '#lib/server/worksheets/worksheet-styles.ts';
import {
	validateStudentWorksheetParam,
	studentWorksheetDetailResponseSchema
} from '#lib/server/validation/worksheets.ts';
import { validateJsonResponse } from '#lib/server/validation/response-utils.ts';
import { fetchAssignmentClasses } from '#lib/server/worksheets/assignment-classes.ts';
import { getCorrectionVisibilityMap } from '#lib/server/worksheets/correction-visibility.ts';
import { assignmentCopyScope } from '#lib/worksheets/worksheet-copy.ts';
import {
	buildStudentSheetContent,
	exerciseIdsOfLines
} from '#lib/server/worksheets/student-sheet-content.ts';
import {
	localizedText,
	asRowTranslations,
	worksheetLocale,
	asWorksheetConfig,
	viewTypeOptions,
	type RowTranslations
} from '#lib/types/worksheets.ts';
import type { StudentWorksheetView, WorksheetType } from '#lib/types/worksheets.ts';
import { createServerLogger } from '#lib/utils/logger.ts';
import { fetchTagNamesForResources } from '#lib/server/resource-tags.ts';

const logger = createServerLogger('api/student/worksheets/[assignmentId]/+server');

// ============================================================================
// MAIN HANDLER
// ============================================================================

export const GET: RequestHandler = async ({ locals, params }) => {
	// Auth check: Must be a student
	const { user } = await requireRole(locals, 'student');

	// Validate assignment ID parameter
	const paramValidation = validateStudentWorksheetParam(params);
	if (!paramValidation.success) {
		throw error(400, 'ID de devoir invalide');
	}

	const { assignmentId } = paramValidation.data;

	try {
		// Deux droits distincts : écrire (adhésion active) et relire (ancien
		// membre revenant sur ce qui lui avait été distribué). Le module dit
		// lequel s'applique ; une panne y lève un 500, jamais un refus.
		const { canRead, readOnly } = await resolveAssignmentAccess(locals.supabase, assignmentId);

		if (!canRead) {
			// Generic error to avoid information disclosure (don't reveal if assignment exists)
			throw error(404, 'Devoir non trouvé');
		}

		// Fetch assignment with worksheet details
		const { data: assignment, error: assignmentError } = await locals.supabase
			.from('worksheet_assignments')
			.select(
				`
				id,
				worksheet_id,
				individualized,
				instructions,
				available_from,
				closes_at,
				worksheets!inner (
					id,
					title,
					description,
					type,
					config,
					translations,
					style_id,
					created_by,
					estimated_duration_minutes,
					grades,
					category,
					custom_title
				)
			`
			)
			.eq('id', assignmentId)
			.single();

		if (assignmentError || !assignment) {
			logger.error('[API] Error fetching assignment:', assignmentError);
			throw error(404, 'Devoir non trouvé');
		}

		// La version et la déclinaison que CET élève lit : un ancien membre garde celles du jour de
		// son départ (ADR 0050, Q30), jamais celles où l'affectation est passée ensuite
		const view = await fetchStudentAssignmentView(locals.supabase, assignmentId);
		if (!view) {
			throw error(404, 'Devoir non trouvé');
		}

		// Helper to extract first element from join result (can be array or object)
		const getFirstOrSelf = <T>(val: T | T[]): T => (Array.isArray(val) ? val[0] : val);

		const worksheet = getFirstOrSelf(
			assignment.worksheets as unknown as {
				id: string;
				title: string;
				description: string | null;
				type: string;
				config: Record<string, unknown>;
				translations: RowTranslations | null;
				style_id: string | null;
				created_by: string;
				estimated_duration_minutes: number | null;
				grades: string[] | null;
				category: string | null;
				custom_title: boolean;
			}
		);
		// La classe rapportée à l'élève est la SIENNE : la RLS ne lui montre de la
		// jonction que les lignes de ses propres classes. La colonne historique
		// nommait la première classe de l'affectation, dont il pouvait n'être pas
		// membre.
		const studentClass = (await fetchAssignmentClasses(locals.supabase, assignmentId))[0] ?? null;

		// Fetch worksheet exercises with exercise data (R4: include variations, shared, resources)
		const { data: worksheetLines, error: exercisesError } = await locals.supabase
			.from('worksheet_exercises')
			.select(
				`
				id,
				line_id,
				position,
				points,
				custom_instructions,
				translations,
				correction_visible,
				variation_index,
				section_id,
				is_essential,
				answer_frame_lines,
				exercise:exercises (
					id,
					title,
					translations,
					resources,
					${EXERCISE_THEME_LINKS}
				)
			`
			)
			// La version de la fiche que lit l'élève (ADR 0050, Q30) ; la RLS ne lui montre de toute
			// façon que celle-là
			.eq('worksheet_version_id', view.worksheet_version_id)
			.order('position', { ascending: true });

		if (exercisesError) {
			logger.error('[API] Error fetching exercises:', exercisesError);
			throw error(500, 'Erreur lors de la récupération des exercices');
		}
		// Les lignes de la version ET de la déclinaison de CETTE affectation, avec leur numéro
		// (« 3+ », trous ; ADR 0050 point 10). La RLS montre à l'élève les lignes de toutes ses
		// affectations de la version (F2) : la copie ne garde que celles de celle-ci.
		const trackLabels = await fetchStudentTrackLabels(locals.supabase, assignmentId);
		// Contenu : la version choisie par la fiche (ADR 0044), pas la dernière. Lue par le serveur,
		// pour les seules lignes que la RLS vient de rendre : elle porte la correction
		const worksheetExercises = await withLineContents(
			keepTrackLines(worksheetLines ?? [], trackLabels)
		);

		// Fetch worksheet sections
		const { data: sections, error: sectionsError } = await locals.supabase
			.from('worksheet_sections')
			.select('id, line_id, title, instructions, translations, position')
			.eq('worksheet_version_id', view.worksheet_version_id)
			.order('position', { ascending: true });

		if (sectionsError) {
			logger.error('[API] Error fetching sections:', sectionsError);
			// Non-blocking: sections are optional, continue without them
		}

		// Get exercise IDs for correction visibility check
		const exerciseIds = (worksheetExercises ?? []).map((we) => we.id);

		// Get correction visibility map
		const visibilityMap = await getCorrectionVisibilityMap(
			locals.supabase,
			assignmentId,
			exerciseIds
		);

		// Mention « Grand classique », d'après le tag ; illisible : la fiche s'ouvre sans elle
		const tagsByExercise = await fetchTagNamesForResources(
			locals.supabase,
			'exercise',
			exerciseIdsOfLines(worksheetExercises)
		).catch((): Map<string, string[]> => new Map());

		// Language of the whole sheet: exercise content and PDF chrome alike.
		const locale = worksheetLocale(asWorksheetConfig(worksheet.config));

		// La copie de CET élève pour CETTE affectation (ADR 0023)
		const copyScope = assignmentCopyScope(
			// Le guidage de SON groupe (ADR 0054), pas celui de l'affectation
			{ ...assignment, guidance_level: view.guidance_level },
			{ studentId: user.id, locale }
		);

		const { exercises, sectionViews, shuffled } = buildStudentSheetContent({
			lines: worksheetExercises,
			sections,
			sectionsUnreadable: !!sectionsError,
			worksheet,
			copyScope,
			locale,
			visibility: visibilityMap,
			trackLabels,
			tagsByExercise
		});

		// Build response
		const response: StudentWorksheetView = {
			assignment_id: assignment.id,
			worksheet_id: worksheet.id,
			title:
				localizedText(
					worksheet.title,
					asRowTranslations(worksheet.translations),
					'title',
					locale
				) ?? worksheet.title,
			// Drives both the exercise content and the chrome of the student PDF.
			language: locale,
			// Options du type de la fiche (ADR 0030) : l'en-tête et les points du PDF
			// suivent la même règle que pour le prof
			...viewTypeOptions(worksheet.config),
			description: worksheet.description,
			type: worksheet.type as WorksheetType,
			instructions: assignment.instructions,
			available_from: assignment.available_from,
			closes_at: assignment.closes_at,
			// Ce que l'élève peut lire, pas l'interrupteur du prof (L239)
			show_corrections: exercises.some((exercise) => exercise.correction_visible),
			class_name: studentClass?.name || null,
			read_only: readOnly,
			...(shuffled ? { shuffled: true } : {}),
			exercises,
			sections: sectionViews,
			// Le style de la fiche et, pour un style de son auteur, sa mise en page
			// (D11) : l'accès de l'élève à l'affectation est vérifié plus haut
			style_id: worksheet.style_id,
			template: await loadAuthorStyleTemplate(worksheet),
			// Cartouche du gabarit, comme le PDF du prof : le total de la version de l'affectation
			// (ADR 0050, Q9), lu par la fonction réservée à l'élève de cette affectation
			total_points: await worksheetVersionTotalPoints(
				locals.supabase,
				view.worksheet_version_id,
				'student'
			),
			estimated_duration_minutes: worksheet.estimated_duration_minutes,
			// Badge du niveau et titre composé du PDF (ADR 0041) : l'accès à la
			// fiche est vérifié plus haut ; les notions se lisent sous sa RLS
			grades: worksheet.grades ?? [],
			category: isWorksheetCategory(worksheet.category) ? worksheet.category : null,
			custom_title: worksheet.custom_title,
			classifications: await loadWorksheetClassifications(locals.supabase, worksheet.id)
		};

		// Validate response
		const validated = validateJsonResponse(
			studentWorksheetDetailResponseSchema,
			response,
			'GET /api/student/worksheets/[assignmentId]'
		);

		return Response.json(validated);
	} catch (err) {
		// Re-throw SvelteKit errors
		if (err && typeof err === 'object' && 'status' in err) {
			throw err;
		}

		logger.error('[API] Unexpected error in GET /api/student/worksheets/[assignmentId]:', err);
		throw error(500, 'Une erreur inattendue est survenue');
	}
};
