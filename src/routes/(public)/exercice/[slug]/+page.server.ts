/**
 * Public exercise page - load exercise by slug or ID
 *
 * Supports:
 * - Public exercises (is_public=true)
 * - Private exercises via share token (?token=...)
 * - URL params for variation and seed (?variation=...&seed=...)
 *
 * `noindex` : vrai sauf pour un exercice public coché « Afficher sur Google »
 * ouvert sans jeton — la page pose alors `<meta name="robots" content="noindex">`.
 */

import { error, redirect } from '@sveltejs/kit';
import type { PageServerLoad } from './$types';
import { getExerciseBySlug, getExercise, isPrivateExercise } from '#lib/server/exercises.ts';
import { getExerciseByShareToken } from '#lib/server/exercise-share-tokens.ts';
import type { Exercise } from '#lib/exercises/types.ts';
import { asExerciseCategory, asExerciseFormat } from '#lib/types/exercise-row.ts';

/**
 * Check if string is a valid UUID v4
 */
function isUUID(str: string): boolean {
	const uuidRegex = /^[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$/i;
	return uuidRegex.test(str);
}

/**
 * Convert database row to Exercise type
 */
function dbRowToExercise(
	dbExercise: NonNullable<Awaited<ReturnType<typeof getExerciseBySlug>>['data']>
): Exercise {
	return {
		id: dbExercise.id,
		slug: dbExercise.slug ?? undefined,
		title: dbExercise.title ?? undefined,
		source: dbExercise.source ?? undefined,
		// Ancienne valeur « automatisme » lue comme « technique » (ADR 0058)
		category: asExerciseCategory(dbExercise.category),
		format: asExerciseFormat(dbExercise.format),
		tags: (dbExercise.tags as string[]) || [],
		variables: dbExercise.variables as unknown as Exercise['variables'],
		distribution_mode: dbExercise.distribution_mode as Exercise['distribution_mode'],
		is_public: dbExercise.is_public,
		grades: (dbExercise.grades as Exercise['grades']) ?? undefined,
		// Niveau calculé (ADR 0058), lu par `getExerciseBySlug` / `getExercise`
		level: dbExercise.level,
		topic: dbExercise.topic ?? undefined,
		resources: dbExercise.resources as unknown as Exercise['resources'],
		created_at: dbExercise.created_at,
		updated_at: dbExercise.updated_at,
		created_by: dbExercise.created_by,
		// Variations support
		shared: dbExercise.shared as unknown as Exercise['shared'],
		variations: dbExercise.variations as unknown as Exercise['variations'],
		generic_functions: dbExercise.generic_functions ?? undefined
	};
}

const PRIVATE_EXERCISE = "Cet exercice n'est pas public. Un lien de partage est requis.";

export const load: PageServerLoad = async ({ params, locals, url }) => {
	const { slug } = params;
	const token = url.searchParams.get('token');
	const variationParam = url.searchParams.get('variation');
	const seedParam = url.searchParams.get('seed');

	let dbExercise: Awaited<ReturnType<typeof getExerciseBySlug>>['data'] = null;
	let accessViaToken = false;
	let tokenError: string | null = null;

	// Strategy 1: If token is provided, try to use it
	if (token) {
		const tokenResult = await getExerciseByShareToken(locals.supabase, token);
		if (tokenResult.error) {
			// Store error but don't throw yet - exercise might be public
			tokenError = tokenResult.error;
		} else if (tokenResult.data) {
			// Le jeton prime : s'il est valide mais que l'adresse ne nomme pas son
			// exercice (slug renommé depuis la création du lien, ou jeton d'un autre
			// exercice), on redirige vers l'adresse réelle, query gardée. Un ancien
			// lien continue de marcher, et l'adresse affichée n'est jamais trompeuse.
			if (tokenResult.data.slug !== slug && tokenResult.data.id !== slug) {
				const target = encodeURIComponent(tokenResult.data.slug || tokenResult.data.id);
				throw redirect(307, `/exercice/${target}${url.search}`);
			}
			// Cast Exercise back to DB row format for consistency
			// (getExerciseByShareToken returns Exercise type directly)
			dbExercise = tokenResult.data as unknown as typeof dbExercise;
			accessViaToken = true;
			// Access accounting is done inside get_exercise_by_share_token (H8).
		}
	}

	// Exercice privé sans jeton valable : refus AVANT de lire son contenu, que la base ne donne pas à
	// l'élève qui n'a l'exercice que par une fiche
	if (
		!dbExercise &&
		((await isPrivateExercise(locals.supabase, slug, 'slug')) ||
			(isUUID(slug) && (await isPrivateExercise(locals.supabase, slug, 'id'))))
	) {
		throw error(403, tokenError ?? PRIVATE_EXERCISE);
	}

	// Strategy 2: Try to fetch by slug
	if (!dbExercise) {
		const result = await getExerciseBySlug(locals.supabase, slug);
		if (result.data) {
			dbExercise = result.data;
		}
	}

	// Strategy 3: Fallback to fetch by ID if slug looks like UUID
	if (!dbExercise && isUUID(slug)) {
		const result = await getExercise(locals.supabase, slug);
		if (result.data) {
			dbExercise = result.data;
		}
	}

	// No exercise found
	if (!dbExercise) {
		throw error(404, 'Exercice introuvable');
	}

	// Access control: public OR valid token
	// If exercise is public, allow access regardless of token validity
	// If exercise is private and token failed, show the token error
	if (!dbExercise.is_public && !accessViaToken) {
		if (tokenError) {
			throw error(403, tokenError);
		}
		throw error(403, PRIVATE_EXERCISE);
	}

	// Convert to Exercise type
	const exercise = dbRowToExercise(dbExercise);

	// Parse URL params
	const initialSeed = seedParam ? parseInt(seedParam, 10) : undefined;
	const initialVariation = variationParam || undefined;

	// Google : seulement un exercice public coché « Afficher sur Google », ouvert
	// par son adresse publique. Une adresse à jeton n'est jamais indexée, même
	// cochée : le jeton de partage ne doit pas finir dans les résultats.
	const noindex = !(dbExercise.is_public && dbExercise.search_indexed === true) || !!token;

	return {
		exercise,
		initialVariation,
		initialSeed: Number.isNaN(initialSeed) ? undefined : initialSeed,
		hasToken: !!token,
		noindex
	};
};
