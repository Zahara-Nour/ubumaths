/**
 * Exercise Slug Generation API
 * =============================
 *
 * POST /api/exercises/generate-slug
 *
 * Generates a unique slug for a new exercise.
 * Used to get a slug before the exercise is saved, so images can be named properly.
 *
 * Request body:
 * - title?: string - Titre, début de l’adresse
 *
 * Response:
 * - slug: string - The generated unique slug
 */

import { error } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { requireAuth } from '#lib/server/middleware/auth.ts';
import { z } from 'zod';
import { generateExerciseSlug, isValidSlug } from '#lib/exercises/slug-generator.ts';

const generateSlugSchema = z.object({
	title: z.string().trim().max(200, 'Titre trop long').optional()
});

export const POST: RequestHandler = async ({ request, locals }) => {
	// Vérifie que l'utilisateur est connecté
	await requireAuth(locals);

	// Parse and validate request body
	let body: unknown;
	try {
		body = await request.json();
	} catch {
		throw error(400, 'JSON invalide');
	}

	const validation = generateSlugSchema.safeParse(body);
	if (!validation.success) {
		throw error(400, validation.error.issues[0].message);
	}

	const { title } = validation.data;

	// Generate unique slug
	const slug = generateExerciseSlug(title);

	// Verify it's valid (should always be, but just in case)
	if (!isValidSlug(slug)) {
		throw error(500, 'Impossible de générer le slug');
	}

	return Response.json({ slug });
};
