import type { PageServerLoad, Actions } from './$types';
import { parseExerciseFilters, withKnownClass } from '#lib/exercises/filters.ts';
import { loadExerciseFilterOptions } from '#lib/server/exercise-filter-options.ts';
import { error, redirect, fail } from '@sveltejs/kit';
import { z } from 'zod';
import {
	getTeacherExercises,
	deleteExercise,
	EXERCISE_NOT_DELETED,
	ExerciseInWorksheetError,
	exerciseInWorksheetMessage,
	worksheetsLosingExercise,
	worksheetsLosingExerciseMessage
} from '#lib/server/exercises.ts';
import { requireRoles } from '#lib/server/middleware/auth.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('(protected)/dashboard/teacher/contenu/exercices/+page.server');

/** Identifiant d'exercice reçu par l'action « delete ». */
const exerciseIdSchema = z.string().uuid();

/** Au-delà, l'écart (offset) déborderait en base : 500. */
const MAX_PAGE = 1000;

/**
 * Load teacher's exercises with optional filters
 */
export const load: PageServerLoad = async ({ locals, url }) => {
	const { user } = await locals.safeGetSession();
	if (!user) {
		throw redirect(303, '/auth/login');
	}

	// Filtres de l'adresse (ADR 0058 point 9) : une valeur invalide est ignorée.
	const filters = parseExerciseFilters(url.searchParams);
	const page = Math.min(MAX_PAGE, Math.max(1, parseInt(url.searchParams.get('page') || '1') || 1));
	const limit = Math.min(100, Math.max(1, parseInt(url.searchParams.get('limit') || '50') || 50));
	const sortByParam = url.searchParams.get('sortBy');
	const sortBy: 'title' | 'updated_at' = sortByParam === 'title' ? 'title' : 'updated_at';
	const sortOrder: 'asc' | 'desc' = url.searchParams.get('order') === 'asc' ? 'asc' : 'desc';

	// Fetch exercises
	const [result, filterOptions] = await Promise.all([
		getTeacherExercises(locals.supabase, user.id, filters, { page, limit, sortBy, sortOrder }),
		loadExerciseFilterOptions(locals.supabase)
	]);

	if (result.error) {
		logger.error('Error fetching exercises:', result.error);
		throw error(500, 'Erreur lors du chargement des exercices');
	}

	return {
		exercises: result.data || [],
		pagination: {
			page: result.page,
			limit: result.limit,
			total: result.count,
			totalPages: result.totalPages
		},
		filters: withKnownClass(filters, filterOptions.classes),
		filterOptions,
		sortBy,
		sortOrder
	};
};

/**
 * Actions for exercise management
 */
export const actions: Actions = {
	/**
	 * Avant la confirmation de suppression : fiches qui perdront l'exercice (L198)
	 */
	deletePreview: async ({ request, locals }) => {
		await requireRoles(locals, ['teacher', 'admin']);

		const formData = await request.formData();
		const parsed = exerciseIdSchema.safeParse(formData.get('exercise_id'));
		if (!parsed.success) {
			return fail(400, { message: "ID de l'exercice manquant ou invalide" });
		}

		const { data, error } = await worksheetsLosingExercise(locals.supabase, parsed.data);
		if (error || !data) {
			return fail(500, { message: 'Impossible de vérifier les fiches qui la contiennent' });
		}
		return { warning: worksheetsLosingExerciseMessage(data) };
	},

	/**
	 * Delete an exercise
	 */
	delete: async ({ request, locals }) => {
		const { user } = await requireRoles(locals, ['teacher', 'admin']);

		const formData = await request.formData();
		const parsed = exerciseIdSchema.safeParse(formData.get('exercise_id'));

		if (!parsed.success) {
			return fail(400, { message: "ID de l'exercice manquant ou invalide" });
		}
		const exerciseId = parsed.data;

		// Delete exercise
		const result = await deleteExercise(locals.supabase, exerciseId, user.id);

		if (result.error instanceof ExerciseInWorksheetError) {
			return fail(409, { message: exerciseInWorksheetMessage(result.error.worksheetTitles) });
		}
		if (result.error) {
			logger.error('Error deleting exercise:', result.error);
			if (result.error.message === 'Exercise not found') {
				return fail(404, { message: 'Exercice introuvable' });
			}
			if (result.error.message === 'Unauthorized') {
				return fail(403, { message: "Seul l'auteur de l'exercice peut le supprimer" });
			}
			// La base n'a supprimé aucune ligne (refus RLS silencieux) : jamais un succès.
			if (result.error.message === EXERCISE_NOT_DELETED) {
				return fail(403, { message: "La suppression de l'exercice a été refusée" });
			}
			return fail(500, { message: "Erreur lors de la suppression de l'exercice" });
		}

		return { success: true, message: 'Exercice supprimé avec succès' };
	}
};
