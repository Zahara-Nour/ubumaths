/**
 * API Route: /api/worksheets/[id]/assignments/[assignmentId]/corrections
 *
 * Teacher API for managing correction visibility settings.
 *
 * GET - Get correction settings (global + per-exercise overrides)
 * PUT - Update correction settings (global, per-exercise, or bulk)
 */

import {
	fetchDistributionTrackLabels,
	mergeTrackLabels
} from '#lib/server/worksheets/track-labels.ts';
import { readAssignmentGroups } from '#lib/server/worksheets/assignment-groups.ts';
import { error } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { requireRoles } from '#lib/server/middleware/auth.ts';
import {
	validateAssignmentParams,
	updateCorrectionSettingsSchema,
	updateExerciseCorrectionSchema,
	bulkUpdateExerciseCorrectionsSchema,
	correctionSettingsResponseSchema,
	updateCorrectionSettingsResponseSchema,
	updateExerciseCorrectionResponseSchema
} from '#lib/server/validation/worksheets.ts';
import { validateJsonResponse } from '#lib/server/validation/response-utils.ts';
import { z } from 'zod';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger(
	'api/worksheets/[id]/assignments/[assignmentId]/corrections/+server'
);

// ============================================================================
// REQUEST/RESPONSE SCHEMAS
// ============================================================================

const bulkUpdateResponseSchema = z.object({
	success: z.literal(true),
	updated_count: z.number().int().nonnegative()
});

// Union schema for PUT request body - validates all three update types
const putRequestSchema = z.union([
	updateCorrectionSettingsSchema,
	updateExerciseCorrectionSchema,
	bulkUpdateExerciseCorrectionsSchema
]);

// ============================================================================
// HELPER FUNCTIONS
// ============================================================================

/**
 * Verify worksheet and assignment exist and user has permission
 * Returns the assignment if found and authorized
 */
async function verifyAssignmentAccess(
	supabase: App.Locals['supabase'],
	worksheetId: string,
	assignmentId: string,
	userId: string,
	role: string
) {
	// Validate UUID formats
	const paramsValidation = validateAssignmentParams({ id: worksheetId, assignmentId });
	if (!paramsValidation.success) {
		throw error(400, 'Identifiant invalide');
	}

	// Fetch worksheet with ownership check
	const { data: worksheet, error: worksheetError } = await supabase
		.from('worksheets')
		.select('id, created_by')
		.eq('id', worksheetId)
		.single();

	if (worksheetError || !worksheet) {
		throw error(404, 'Fiche introuvable');
	}

	// Verify ownership (teachers can only access their own worksheets)
	if (role === 'teacher' && worksheet.created_by !== userId) {
		throw error(403, 'Accès refusé à cette fiche');
	}

	// Fetch assignment and verify it belongs to this worksheet
	const { data: assignment, error: assignmentError } = await supabase
		.from('worksheet_assignments')
		.select(
			'id, worksheet_id, worksheet_version_id, worksheet_track_id, created_by, show_corrections'
		)
		.eq('id', assignmentId)
		.eq('worksheet_id', worksheetId)
		.single();

	if (assignmentError || !assignment) {
		throw error(404, 'Affectation introuvable');
	}

	// Additional ownership check for assignment
	if (role === 'teacher' && assignment.created_by !== userId) {
		throw error(403, 'Accès refusé à cette affectation');
	}

	return { worksheet, assignment };
}

// ============================================================================
// GET HANDLER - Get correction settings
// ============================================================================

/**
 * GET /api/worksheets/[id]/assignments/[assignmentId]/corrections
 *
 * Returns global correction setting and per-exercise overrides
 */
export const GET: RequestHandler = async ({ locals, params }) => {
	const { user, profile } = await requireRoles(locals, ['teacher', 'admin']);

	// Verify access and get assignment
	const { assignment } = await verifyAssignmentAccess(
		locals.supabase,
		params.id,
		params.assignmentId,
		user.id,
		profile.role as string
	);

	// Fetch per-exercise correction settings
	const { data: exerciseSettings, error: fetchError } = await locals.supabase
		.from('worksheet_assignment_exercise_settings')
		.select('worksheet_exercise_id, show_correction')
		.eq('assignment_id', params.assignmentId);

	if (fetchError) {
		logger.error('Failed to fetch exercise settings:', fetchError);
		throw error(500, 'Impossible de charger les réglages');
	}

	// Les exercices des copies : ceux de la déclinaison de l'affectation et, distribution par
	// groupes (ADR 0054), ceux des déclinaisons des groupes, dans l'ordre de la fiche
	const groups = await readAssignmentGroups(locals.supabase, assignment.id).catch(() => {
		throw error(500, 'Impossible de charger les groupes de la distribution');
	});
	const trackLabels = mergeTrackLabels([
		...(await fetchDistributionTrackLabels(locals.supabase, assignment, groups)).values()
	]);

	// Validate response
	const validated = validateJsonResponse(
		correctionSettingsResponseSchema,
		{
			show_corrections: assignment.show_corrections ?? false,
			exercise_settings: exerciseSettings ?? [],
			track_lines: [...trackLabels].map(([worksheet_exercise_id, label]) => ({
				worksheet_exercise_id,
				label
			}))
		},
		'GET /api/worksheets/[id]/assignments/[assignmentId]/corrections'
	);

	return Response.json(validated);
};

// ============================================================================
// PUT HANDLER - Update correction settings
// ============================================================================

/**
 * PUT /api/worksheets/[id]/assignments/[assignmentId]/corrections
 *
 * Update correction settings. Supports three modes:
 * 1. Global update: { show_corrections: boolean }
 * 2. Per-exercise update: { worksheet_exercise_id: UUID, show_correction: boolean }
 * 3. Bulk update: { settings: [{ worksheet_exercise_id, show_correction }] }
 */
export const PUT: RequestHandler = async ({ locals, params, request }) => {
	const { user, profile } = await requireRoles(locals, ['teacher', 'admin']);

	// Verify access
	const { assignment } = await verifyAssignmentAccess(
		locals.supabase,
		params.id,
		params.assignmentId,
		user.id,
		profile.role as string
	);

	// Parse and validate request body with union schema
	let body: unknown;
	try {
		body = await request.json();
	} catch {
		throw error(400, 'Corps de requête JSON invalide');
	}

	// Validate against union schema - ESLint requires Zod validation after request.json()
	const validation = putRequestSchema.safeParse(body);
	if (!validation.success) {
		throw error(
			400,
			'Requête invalide : show_corrections, worksheet_exercise_id ou settings attendu'
		);
	}

	const validatedData = validation.data;

	// Route to appropriate handler based on validated data shape
	if ('settings' in validatedData) {
		return handleBulkUpdate(
			locals,
			assignment.worksheet_version_id,
			params.assignmentId,
			validatedData
		);
	}

	if ('worksheet_exercise_id' in validatedData) {
		return handleExerciseUpdate(
			locals,
			assignment.worksheet_version_id,
			params.assignmentId,
			validatedData
		);
	}

	// Must be global update (has show_corrections)
	return handleGlobalUpdate(locals, params.assignmentId, validatedData);
};

// ============================================================================
// UPDATE HANDLERS
// ============================================================================

// Type aliases for validated data
type GlobalUpdateData = z.infer<typeof updateCorrectionSettingsSchema>;
type ExerciseUpdateData = z.infer<typeof updateExerciseCorrectionSchema>;
type BulkUpdateData = z.infer<typeof bulkUpdateExerciseCorrectionsSchema>;

/**
 * Handle global correction setting update
 */
async function handleGlobalUpdate(
	locals: App.Locals,
	assignmentId: string,
	data: GlobalUpdateData
) {
	const { show_corrections } = data;

	// Update the assignment's global correction setting
	const { error: updateError } = await locals.supabase
		.from('worksheet_assignments')
		.update({ show_corrections })
		.eq('id', assignmentId);

	if (updateError) {
		logger.error('Failed to update correction settings:', updateError);
		throw error(500, 'Impossible de modifier les réglages');
	}

	// Validate response
	const validated = validateJsonResponse(
		updateCorrectionSettingsResponseSchema,
		{
			success: true as const,
			show_corrections
		},
		'PUT /api/worksheets/[id]/assignments/[assignmentId]/corrections (global)'
	);

	return Response.json(validated);
}

/**
 * Handle per-exercise correction setting update
 */
async function handleExerciseUpdate(
	locals: App.Locals,
	/** Version de la fiche que désigne l'affectation (ADR 0050) : ses lignes seulement */
	versionId: string,
	assignmentId: string,
	data: ExerciseUpdateData
) {
	const { worksheet_exercise_id, show_correction } = data;

	// Verify the exercise belongs to the assignment's version of this worksheet
	const { data: exercise, error: exerciseError } = await locals.supabase
		.from('worksheet_exercises')
		.select('id')
		.eq('id', worksheet_exercise_id)
		.eq('worksheet_version_id', versionId)
		.single();

	if (exerciseError || !exercise) {
		throw error(404, 'Exercice introuvable dans cette fiche');
	}

	// Upsert the exercise setting
	const { error: upsertError } = await locals.supabase
		.from('worksheet_assignment_exercise_settings')
		.upsert(
			{
				assignment_id: assignmentId,
				worksheet_exercise_id,
				show_correction
			},
			{ onConflict: 'assignment_id,worksheet_exercise_id' }
		);

	if (upsertError) {
		logger.error('Failed to update exercise correction setting:', upsertError);
		throw error(500, 'Impossible de modifier le réglage');
	}

	// Validate response
	const validated = validateJsonResponse(
		updateExerciseCorrectionResponseSchema,
		{
			success: true as const,
			worksheet_exercise_id,
			show_correction
		},
		'PUT /api/worksheets/[id]/assignments/[assignmentId]/corrections (exercise)'
	);

	return Response.json(validated);
}

/**
 * Handle bulk exercise correction settings update
 */
async function handleBulkUpdate(
	locals: App.Locals,
	/** Version de la fiche que désigne l'affectation (ADR 0050) : ses lignes seulement */
	versionId: string,
	assignmentId: string,
	data: BulkUpdateData
) {
	const { settings } = data;

	// Extract all exercise IDs for validation
	const exerciseIds = settings.map((s) => s.worksheet_exercise_id);

	// Verify all exercises belong to the assignment's version of this worksheet
	const { data: exercises, error: exercisesError } = await locals.supabase
		.from('worksheet_exercises')
		.select('id')
		.eq('worksheet_version_id', versionId)
		.in('id', exerciseIds);

	if (exercisesError) {
		logger.error('Failed to verify exercises:', exercisesError);
		throw error(500, 'Impossible de vérifier les exercices');
	}

	const validExerciseIds = new Set((exercises ?? []).map((e) => e.id));
	const invalidIds = exerciseIds.filter((id) => !validExerciseIds.has(id));

	if (invalidIds.length > 0) {
		throw error(400, `Certains exercices n’appartiennent pas à cette fiche (${invalidIds.length})`);
	}

	// Prepare upsert data
	const upsertData = settings.map((s) => ({
		assignment_id: assignmentId,
		worksheet_exercise_id: s.worksheet_exercise_id,
		show_correction: s.show_correction
	}));

	// Bulk upsert
	const { error: upsertError } = await locals.supabase
		.from('worksheet_assignment_exercise_settings')
		.upsert(upsertData, { onConflict: 'assignment_id,worksheet_exercise_id' });

	if (upsertError) {
		logger.error('Failed to bulk update exercise settings:', upsertError);
		throw error(500, 'Impossible de modifier les réglages');
	}

	// Validate response
	const validated = validateJsonResponse(
		bulkUpdateResponseSchema,
		{
			success: true as const,
			updated_count: settings.length
		},
		'PUT /api/worksheets/[id]/assignments/[assignmentId]/corrections (bulk)'
	);

	return Response.json(validated);
}
