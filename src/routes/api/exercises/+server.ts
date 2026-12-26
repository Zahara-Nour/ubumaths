/**
 * API Route: /api/exercises
 * GET - List exercises with filters and pagination
 * POST - Create new exercise
 */

import { error } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { getExercises, createExercise, type ExerciseFilters } from '#lib/server/exercises.ts';
import { parseExerciseFilters } from '#lib/exercises/filters.ts';
import type { Database } from '#lib/types/database.ts';
import {
	validateListExercisesQuery,
	validateCreateExercise,
	exerciseListResponseSchema,
	createExerciseResponseSchema
} from '#lib/server/validation/index.ts';
import { validateJsonResponse } from '#lib/server/validation/response-utils.ts';
import { requireRole } from '#lib/server/middleware/auth.ts';
import {
	SEARCH_INDEXED_REQUIRES_PUBLIC_MESSAGE,
	isSearchIndexedViolation
} from '#lib/server/exercise-search-indexed.ts';
import { examPaperWriteRefusal } from '#lib/server/exam-papers.ts';
import { offProgrammeWriteRefusal } from '#lib/server/exercise-off-programme.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/exercises/+server');

type ExerciseInsert = Database['public']['Tables']['exercises']['Insert'];

/**
 * GET /api/exercises
 * Get exercises with optional filters and pagination
 * Teachers only
 */
export const GET: RequestHandler = async ({ locals, url }) => {
	await requireRole(locals, 'teacher');

	// Validate and parse query parameters
	const queryValidation = validateListExercisesQuery(url.searchParams);
	if (!queryValidation.success) {
		const errorMsg = queryValidation.error.issues
			.map(
				(e: unknown) =>
					`${(e as { path: string[]; message: string }).path.join('.')}: ${(e as { path: string[]; message: string }).message}`
			)
			.join('; ');
		throw error(400, `Paramètres invalides : ${errorMsg}`);
	}

	const { page, limit } = queryValidation.data;

	// Filtres de l'adresse (ADR 0058 point 9), les mêmes que la bibliothèque.
	const filters: ExerciseFilters = parseExerciseFilters(url.searchParams);

	// Fetch exercises
	const result = await getExercises(locals.supabase, filters, { page, limit });

	if (result.error) {
		logger.error('Failed to fetch exercises:', result.error);
		throw error(500, 'Impossible de charger les exercices');
	}

	// Validate response
	const validated = validateJsonResponse(
		exerciseListResponseSchema,
		{
			exercises: result.data,
			pagination: {
				page: result.page,
				limit: result.limit,
				total: result.count,
				totalPages: result.totalPages
			}
		},
		'GET /api/exercises'
	);

	return Response.json(validated);
};

/**
 * POST /api/exercises
 * Create a new exercise
 * Teachers only
 */
export const POST: RequestHandler = async ({ locals, request }) => {
	const { user } = await requireRole(locals, 'teacher');

	// Parse and validate request body
	const body = await request.json();
	const validation = validateCreateExercise(body);

	if (!validation.success) {
		// « Privé + Google » : le message français seul, lisible tel quel par le professeur
		if (validation.error.issues.some((i) => i.message === SEARCH_INDEXED_REQUIRES_PUBLIC_MESSAGE)) {
			throw error(400, SEARCH_INDEXED_REQUIRES_PUBLIC_MESSAGE);
		}
		const errorMsg = validation.error.issues
			.map(
				(e: unknown) =>
					`${(e as { path: string[]; message: string }).path.join('.')}: ${(e as { path: string[]; message: string }).message}`
			)
			.join('; ');
		throw error(400, `Données invalides : ${errorMsg}`);
	}

	const data = validation.data as Omit<ExerciseInsert, 'created_by'>;

	// Create exercise
	const result = await createExercise(locals.supabase, data, user.id);

	if (result.error) {
		// « Privé + Google » : refus métier ou contrainte de la base (23514)
		if (isSearchIndexedViolation(result.error)) {
			throw error(400, SEARCH_INDEXED_REQUIRES_PUBLIC_MESSAGE);
		}
		// Sujet d'examen (ADR 0058) : numéro déjà pris dans ce sujet, ou sujet inconnu
		const examRefusal = examPaperWriteRefusal(result.error as { code?: string; message: string });
		if (examRefusal) throw error(examRefusal.status, examRefusal.message);
		// Hors programme (ADR 0058) : sans niveau, ou avec des points du programme
		const offProgrammeRefusal = offProgrammeWriteRefusal(result.error);
		if (offProgrammeRefusal) throw error(400, offProgrammeRefusal);
		logger.error('Failed to create exercise:', result.error);
		throw error(500, 'Impossible de créer l’exercice');
	}

	// Validate response
	const validated = validateJsonResponse(
		createExerciseResponseSchema,
		{ exercise: result.data },
		'POST /api/exercises'
	);

	return Response.json(validated, { status: 201 });
};
