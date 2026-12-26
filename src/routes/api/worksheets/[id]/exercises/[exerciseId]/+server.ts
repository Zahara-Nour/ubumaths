/**
 * API Route: /api/worksheets/[id]/exercises/[exerciseId]
 * GET - Get a specific worksheet exercise
 * PUT - Update a worksheet exercise configuration
 * DELETE - Remove an exercise from the worksheet
 */

import { error } from '@sveltejs/kit';
import {
	HEAD_NOT_MAIN_MESSAGE,
	isHeadNotMainError
} from '#lib/server/worksheets/worksheet-tracks.ts';
import type { RequestHandler } from './$types';
import { requireRoles } from '#lib/server/middleware/auth.ts';
import {
	validateUpdateWorksheetExercise,
	worksheetExerciseResponseSchema
} from '#lib/server/validation/worksheets.ts';
import { verifyWorksheetLineAccess } from '#lib/server/worksheets/worksheet-line-access.ts';
import {
	assertWorksheetVersionEditable,
	requestedWorksheetVersionId
} from '#lib/server/worksheets/worksheet-version.ts';
import { validateJsonResponse } from '#lib/server/validation/response-utils.ts';
import type { TablesUpdate } from '#lib/types/database.ts';
import { toJson } from '#lib/types/database-helpers.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/worksheets/[id]/exercises/[exerciseId]/+server');

type ZodIssue = { path: (string | number)[]; message: string };

/**
 * GET /api/worksheets/[id]/exercises/[exerciseId]
 * Get a specific worksheet exercise
 */
export const GET: RequestHandler = async ({ locals, params, url }) => {
	const { user, profile } = await requireRoles(locals, ['teacher', 'admin']);

	const { worksheetExercise } = await verifyWorksheetLineAccess(
		locals.supabase,
		params.id,
		params.exerciseId,
		user.id,
		profile.role as string,
		profile.school_id,
		requestedWorksheetVersionId(url)
	);

	const validated = validateJsonResponse(
		worksheetExerciseResponseSchema,
		worksheetExercise,
		'GET /api/worksheets/[id]/exercises/[exerciseId]'
	);

	return Response.json({ exercise: validated });
};

/**
 * PUT /api/worksheets/[id]/exercises/[exerciseId]
 * Update a worksheet exercise configuration
 */
export const PUT: RequestHandler = async ({ locals, params, request, url }) => {
	const { user, profile } = await requireRoles(locals, ['teacher', 'admin']);

	const { worksheet, version } = await verifyWorksheetLineAccess(
		locals.supabase,
		params.id,
		params.exerciseId,
		user.id,
		profile.role as string,
		profile.school_id,
		requestedWorksheetVersionId(url)
	);

	// Brouillon, ou version en préparation (ADR 0050)
	assertWorksheetVersionEditable(worksheet.status, version, 'modifier les exercices');

	// Parse and validate request body
	let body: unknown;
	try {
		body = await request.json();
	} catch {
		throw error(400, 'Corps de requête JSON invalide');
	}

	const validation = validateUpdateWorksheetExercise(body);
	if (!validation.success) {
		const errorMsg = validation.error.issues
			.map((e) => `${(e as ZodIssue).path.join('.')}: ${(e as ZodIssue).message}`)
			.join('; ');
		throw error(400, `Données invalides : ${errorMsg}`);
	}

	const data = validation.data;

	// Verify section exists if provided
	if (data.section_id) {
		const { data: sectionExists, error: sectionError } = await locals.supabase
			.from('worksheet_sections')
			.select('id')
			.eq('id', data.section_id)
			.eq('worksheet_id', params.id)
			// Une section de la version de la ligne (ADR 0050)
			.eq('worksheet_version_id', version.id)
			.single();

		if (sectionError || !sectionExists) {
			throw error(404, 'Section introuvable dans cette version de la fiche');
		}
	}

	// Build update object
	const updateData: TablesUpdate<'worksheet_exercises'> = {};
	if (data.section_id !== undefined) updateData.section_id = data.section_id;
	if (data.position !== undefined) updateData.position = data.position;
	if (data.points !== undefined) updateData.points = data.points;
	if (data.variant_mode !== undefined) updateData.variant_mode = data.variant_mode;
	// Deux colonnes jsonb : converties, pas passées telles quelles.
	if (data.variant_config !== undefined) updateData.variant_config = toJson(data.variant_config);
	if (data.custom_instructions !== undefined)
		updateData.custom_instructions = data.custom_instructions;
	if (data.translations !== undefined) updateData.translations = toJson(data.translations);
	if (data.is_essential !== undefined) updateData.is_essential = data.is_essential;
	// Lignes des cadres de réponse (ADR 0030, lot 4) ; `null` : tout automatique
	if (data.answer_frame_lines !== undefined) {
		updateData.answer_frame_lines = toJson(data.answer_frame_lines);
	}

	// Update exercise
	const { data: exerciseData, error: dbError } = await locals.supabase
		.from('worksheet_exercises')
		.update(updateData)
		.eq('id', params.exerciseId)
		.eq('worksheet_id', params.id)
		.select()
		.single();

	// La RLS échoue en silence : une écriture refusée ne rend aucune ligne
	// (`single` → PGRST116), jamais un succès
	if ((dbError && dbError.code === 'PGRST116') || (!dbError && !exerciseData)) {
		logger.error('Exercise update returned no row:', dbError);
		throw error(404, 'Aucune modification enregistrée : exercice introuvable ou accès refusé');
	}
	// Un « + » en tête de fiche (ADR 0050, Q26)
	if (isHeadNotMainError(dbError)) {
		throw error(409, HEAD_NOT_MAIN_MESSAGE);
	}
	if (dbError) {
		logger.error('Failed to update exercise:', dbError);
		throw error(500, 'Impossible de modifier l’exercice');
	}

	const validated = validateJsonResponse(
		worksheetExerciseResponseSchema,
		exerciseData,
		'PUT /api/worksheets/[id]/exercises/[exerciseId]'
	);

	return Response.json({ exercise: validated });
};

/**
 * DELETE /api/worksheets/[id]/exercises/[exerciseId]
 * Remove an exercise from the worksheet (does not delete the exercise itself)
 */
export const DELETE: RequestHandler = async ({ locals, params, url }) => {
	const { user, profile } = await requireRoles(locals, ['teacher', 'admin']);

	const { worksheet, version } = await verifyWorksheetLineAccess(
		locals.supabase,
		params.id,
		params.exerciseId,
		user.id,
		profile.role as string,
		profile.school_id,
		requestedWorksheetVersionId(url)
	);

	// Brouillon, ou version en préparation (ADR 0050)
	assertWorksheetVersionEditable(worksheet.status, version, 'retirer des exercices');

	// Delete the worksheet exercise record. La RLS échoue en silence : ligne rendue vérifiée
	const { data: deleted, error: deleteError } = await locals.supabase
		.from('worksheet_exercises')
		.delete()
		.eq('id', params.exerciseId)
		.eq('worksheet_id', params.id)
		.eq('worksheet_version_id', version.id)
		.select('id');

	// Un « + » en tête de fiche (ADR 0050, Q26)
	if (isHeadNotMainError(deleteError)) {
		throw error(409, HEAD_NOT_MAIN_MESSAGE);
	}
	if (deleteError || deleted?.length !== 1) {
		logger.error('Failed to remove exercise:', deleteError ?? 'no row deleted');
		throw error(500, 'Impossible de retirer l’exercice de la fiche');
	}

	return Response.json({ success: true, message: 'Exercice retiré de la fiche' });
};
