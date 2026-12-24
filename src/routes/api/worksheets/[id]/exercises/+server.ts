/**
 * API Route: /api/worksheets/[id]/exercises
 * GET - List exercises in a worksheet
 * POST - Add an exercise to the worksheet
 * PUT - Reorder exercises in the worksheet
 */

import { EXERCISE_THEME_LINKS } from '#lib/server/exercise-themes.ts';
import { throwServerError } from '#lib/server/utils/error-handler.ts';
import {
	assertWorksheetVersionEditable,
	requestedWorksheetVersionId,
	resolveEditedWorksheetVersion
} from '#lib/server/worksheets/worksheet-version.ts';
import {
	latestVersionId,
	WORKSHEET_LINE_VERSION,
	withLineVersion
} from '#lib/server/exercise-versions.ts';
import { error } from '@sveltejs/kit';
import {
	HEAD_NOT_MAIN_MESSAGE,
	isHeadNotMainError
} from '#lib/server/worksheets/worksheet-tracks.ts';
import type { RequestHandler } from './$types';
import { requireRoles } from '#lib/server/middleware/auth.ts';
import {
	validateCreateWorksheetExercise,
	validateReorderExercises,
	worksheetExercisesResponseSchema,
	createWorksheetExerciseResponseSchema,
	reorderExercisesResponseSchema
} from '#lib/server/validation/worksheets.ts';
import { uuidSchema } from '#lib/server/validation/common.ts';
import { validateJsonResponse } from '#lib/server/validation/response-utils.ts';
import { toJson } from '#lib/types/database-helpers.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/worksheets/[id]/exercises/+server');

type ZodIssue = { path: (string | number)[]; message: string };

/**
 * Verify worksheet exists and user has permission to access it
 * Returns the worksheet if found and authorized
 */
async function verifyWorksheetAccess(
	supabase: App.Locals['supabase'],
	worksheetId: string,
	userId: string,
	role: string,
	schoolId: string | null
) {
	// Validate UUID format
	const idValidation = uuidSchema.safeParse(worksheetId);
	if (!idValidation.success) {
		throw error(400, 'Identifiant de fiche invalide');
	}

	// Fetch worksheet (only need id and ownership fields)
	const { data: worksheet, error: dbError } = await supabase
		.from('worksheets')
		.select('id, created_by, school_id, status')
		.eq('id', worksheetId)
		.single();

	if (dbError || !worksheet) {
		throw error(404, 'Fiche introuvable');
	}

	// Verify ownership/authorization
	if (role === 'teacher' && worksheet.created_by !== userId) {
		throw error(403, 'Accès réservé à l’auteur de la fiche');
	}

	if (role === 'admin' && schoolId && worksheet.school_id !== schoolId) {
		throw error(403, 'Cette fiche appartient à une autre école');
	}

	return worksheet;
}

/**
 * GET /api/worksheets/[id]/exercises
 * List all exercises in a worksheet with joined exercise data
 * Teachers and admins only
 */
export const GET: RequestHandler = async ({ locals, params, url }) => {
	const { user, profile } = await requireRoles(locals, ['teacher', 'admin']);

	// Verify worksheet access
	await verifyWorksheetAccess(
		locals.supabase,
		params.id,
		user.id,
		profile.role as string,
		profile.school_id
	);

	// La version affichée par l'éditeur (`?version=`), sinon la dernière (ADR 0050)
	const version = await resolveEditedWorksheetVersion(
		locals.supabase,
		params.id,
		requestedWorksheetVersionId(url)
	);
	const versionId = version.id;

	// Fetch worksheet exercises with joined exercise data
	const { data: exerciseLines, error: dbError } = await locals.supabase
		.from('worksheet_exercises')
		.select(
			`
			*,
			exercise:exercises (
				id,
				title,
				variables,
				${EXERCISE_THEME_LINKS}
			),
			${WORKSHEET_LINE_VERSION}
		`
		)
		.eq('worksheet_version_id', versionId)
		.order('position', { ascending: true });

	if (dbError) {
		logger.error('Failed to fetch exercises:', dbError);
		throw error(500, 'Impossible de charger les exercices');
	}
	// Contenu : la version choisie par la fiche (ADR 0044), pas la dernière
	const exercises = (exerciseLines ?? []).map((line) => withLineVersion(line));

	// Validate response
	const validated = validateJsonResponse(
		worksheetExercisesResponseSchema,
		{ exercises },
		'GET /api/worksheets/[id]/exercises'
	);

	return Response.json(validated);
};

/**
 * POST /api/worksheets/[id]/exercises
 * Add an exercise to the worksheet
 * Teachers and admins only
 */
export const POST: RequestHandler = async ({ locals, params, request, url }) => {
	const { user, profile } = await requireRoles(locals, ['teacher', 'admin']);

	// Verify worksheet access
	const worksheet = await verifyWorksheetAccess(
		locals.supabase,
		params.id,
		user.id,
		profile.role as string,
		profile.school_id
	);

	// La version affichée par l'éditeur (`?version=`), sinon la dernière (ADR 0050)
	const version = await resolveEditedWorksheetVersion(
		locals.supabase,
		params.id,
		requestedWorksheetVersionId(url)
	);
	const versionId = version.id;
	// Brouillon, ou version en préparation (ADR 0050)
	assertWorksheetVersionEditable(worksheet.status, version, 'ajouter des exercices');

	// Parse and validate request body
	let body: unknown;
	try {
		body = await request.json();
	} catch {
		throw error(400, 'Corps de requête JSON invalide');
	}

	const validation = validateCreateWorksheetExercise(body);
	if (!validation.success) {
		const errorMsg = validation.error.issues
			.map((e) => `${(e as ZodIssue).path.join('.')}: ${(e as ZodIssue).message}`)
			.join('; ');
		throw error(400, `Données invalides : ${errorMsg}`);
	}

	const data = validation.data;

	// Verify the exercise exists
	const { data: exerciseExists, error: exerciseError } = await locals.supabase
		.from('exercises')
		.select('id')
		.eq('id', data.exercise_id)
		.single();

	if (exerciseError || !exerciseExists) {
		throw error(404, 'Exercice introuvable');
	}

	// La fiche prend la DERNIÈRE version de l'exercice (ADR 0044, point 5) ; créer ensuite une
	// version ne change pas cette ligne.
	const exerciseVersionId = await latestVersionId(locals.supabase, data.exercise_id);
	if (!exerciseVersionId) {
		logger.error('Exercice sans version lisible :', data.exercise_id);
		throw error(500, "Impossible d'ajouter l'exercice à la fiche");
	}

	// Verify section exists if provided (in the edited version)
	if (data.section_id) {
		const { data: sectionExists, error: sectionError } = await locals.supabase
			.from('worksheet_sections')
			.select('id')
			.eq('id', data.section_id)
			.eq('worksheet_version_id', versionId)
			.single();

		if (sectionError || !sectionExists) {
			throw error(404, 'Section introuvable dans cette fiche');
		}
	}

	// Ligne neuve : sa référence fixe est son propre id (ADR 0050)
	const lineId = crypto.randomUUID();

	// Create worksheet exercise
	const { data: worksheetExercise, error: dbError } = await locals.supabase
		.from('worksheet_exercises')
		.insert({
			id: lineId,
			line_id: lineId,
			worksheet_id: params.id,
			worksheet_version_id: versionId,
			exercise_id: data.exercise_id,
			exercise_version_id: exerciseVersionId,
			section_id: data.section_id ?? null,
			position: data.position,
			points: data.points ?? null,
			variant_mode: data.variant_mode ?? 'none',
			// Deux colonnes jsonb : conversion réelle plutôt que passage direct d'un
			// objet métier, que le type d'écriture refuse.
			variant_config: toJson(data.variant_config ?? {}),
			custom_instructions: data.custom_instructions ?? null,
			translations: toJson(data.translations ?? null)
		})
		.select()
		.single();

	if (dbError) {
		logger.error('Failed to add exercise to worksheet:', dbError);

		// Handle duplicate exercise in worksheet
		if (dbError.code === '23505') {
			throw error(400, 'Cet exercice est déjà à cette position dans la fiche');
		}

		throw error(500, 'Impossible d’ajouter l’exercice à la fiche');
	}

	// Validate response
	const validated = validateJsonResponse(
		createWorksheetExerciseResponseSchema,
		{ exercise: worksheetExercise },
		'POST /api/worksheets/[id]/exercises'
	);

	return Response.json(validated, { status: 201 });
};

/**
 * PUT /api/worksheets/[id]/exercises
 * Reorder exercises in the worksheet
 * Teachers and admins only
 */
export const PUT: RequestHandler = async ({ locals, params, request, url }) => {
	const { user, profile } = await requireRoles(locals, ['teacher', 'admin']);

	// Verify worksheet access
	const worksheet = await verifyWorksheetAccess(
		locals.supabase,
		params.id,
		user.id,
		profile.role as string,
		profile.school_id
	);

	// La version affichée par l'éditeur (`?version=`), sinon la dernière (ADR 0050)
	const version = await resolveEditedWorksheetVersion(
		locals.supabase,
		params.id,
		requestedWorksheetVersionId(url)
	);
	const versionId = version.id;
	// Brouillon, ou version en préparation (ADR 0050)
	assertWorksheetVersionEditable(worksheet.status, version, 'réordonner les exercices');

	// Parse and validate request body
	let body: unknown;
	try {
		body = await request.json();
	} catch {
		throw error(400, 'Corps de requête JSON invalide');
	}

	const validation = validateReorderExercises(body);
	if (!validation.success) {
		const errorMsg = validation.error.issues
			.map((e) => `${(e as ZodIssue).path.join('.')}: ${(e as ZodIssue).message}`)
			.join('; ');
		throw error(400, `Données invalides : ${errorMsg}`);
	}

	const { exercises } = validation.data;

	// Verify all exercises belong to this worksheet, in the edited version
	const exerciseIds = exercises.map((e) => e.id);
	const { data: existingExercises, error: fetchError } = await locals.supabase
		.from('worksheet_exercises')
		.select('id')
		.eq('worksheet_version_id', versionId)
		.in('id', exerciseIds);

	if (fetchError) {
		logger.error('Failed to verify exercises:', fetchError);
		throw error(500, 'Impossible de vérifier les exercices');
	}

	const existingIds = new Set(existingExercises?.map((e) => e.id) ?? []);
	const invalidIds = exerciseIds.filter((id) => !existingIds.has(id));

	if (invalidIds.length > 0) {
		throw error(
			400,
			`Certains exercices n’appartiennent pas à cette fiche : ${invalidIds.join(', ')}`
		);
	}

	// Use RPC for atomic update in a single transaction
	// This avoids unique constraint conflicts and is much more efficient
	const { data: updatedCount, error: rpcError } = await locals.supabase.rpc(
		'reorder_worksheet_exercises',
		{
			p_worksheet_id: params.id,
			p_exercises: exercises.map((e) => ({
				id: e.id,
				new_position: e.position,
				new_section_id: e.section_id ?? null
			}))
		}
	);

	// Un « + » en tête de fiche (ADR 0050, Q26)
	if (isHeadNotMainError(rpcError)) {
		throw error(409, HEAD_NOT_MAIN_MESSAGE);
	}
	if (rpcError) {
		throwServerError(
			'api/worksheets/exercises/reorder',
			rpcError,
			'Impossible de réordonner les exercices'
		);
	}

	// Validate response
	const count = updatedCount ?? exercises.length;
	const validated = validateJsonResponse(
		reorderExercisesResponseSchema,
		{
			success: true as const,
			message: `Exercices réordonnés : ${count}`,
			updated_count: count
		},
		'PUT /api/worksheets/[id]/exercises'
	);

	return Response.json(validated);
};
