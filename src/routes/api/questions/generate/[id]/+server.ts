/**
 * Question Instance Generator API
 * ================================
 *
 * POST /api/questions/generate/[id] - Generate instance from template
 */

import { error } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { generateInstance } from '#lib/questions/index.ts';
import { generateQuestionSchema } from '#lib/server/validation/questions.ts';
import { toQuestionTemplate } from '#lib/types/question-template.ts';
import { requireRoles } from '#lib/server/middleware/auth.ts';
import { validateUuidParam } from '#lib/server/validation/params.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/questions/generate/[id]/+server');

/**
 * POST /api/questions/generate/[id]
 *
 * Generate a question instance from a template
 *
 * Body (optional):
 * - seed?: number - Seed for reproducible generation
 *
 * Returns: GenerationResult { success, instance? | errors? }
 * - 400 : erreur du modèle, `errors` donne la raison à l'auteur
 * - 404 : modèle absent ; 500 : panne (base ou générateur), détail au journal
 */
export const POST: RequestHandler = async ({ params, request, locals }) => {
	const id = validateUuidParam(params.id);
	// L'aperçu est une page admin : le rôle admin doit passer, pas seulement teacher.
	await requireRoles(locals, ['teacher', 'admin']);
	const supabase = locals.supabase;

	try {
		// Fetch template
		const { data: template, error: queryError } = await supabase
			.from('question_templates')
			.select('*')
			.eq('id', id)
			.single();

		// PGRST116 = la ligne n'existe pas. Une AUTRE erreur est une panne : journal et 500
		if (queryError && queryError.code !== 'PGRST116') {
			throw queryError;
		}
		if (!template) {
			throw error(404, 'Template not found');
		}

		// ====================================================================
		// SECURITY: Validate input with Zod
		// ====================================================================
		let seed: number | undefined;
		try {
			const body = await request.json();
			const validation = generateQuestionSchema.safeParse(body);
			if (!validation.success) {
				throw error(400, validation.error.issues[0].message);
			}
			seed = validation.data.seed;
			// Note: variationIndex is validated but not currently used in generateInstance
		} catch (err) {
			// No body or invalid JSON - use random seed
			if (err && typeof err === 'object' && 'status' in err) {
				throw err; // Re-throw validation errors
			}
		}

		// Conversion commune (`shared` et `default_display_options` compris)
		const questionTemplate = toQuestionTemplate(template);

		// Generate instance
		const result = generateInstance(questionTemplate, seed);

		// Return appropriate status code
		if (result.success) {
			return Response.json(result, { status: 200 });
		} else {
			// Bug du générateur (déjà journalisé) : 500 ; erreur du modèle : 400 et sa raison
			return Response.json(result, { status: result.internal ? 500 : 400 });
		}
	} catch (err) {
		logger.error('Error in POST /api/questions/generate/[id]:', err);

		if (err && typeof err === 'object' && 'status' in err) {
			throw err;
		}

		// 500, corps fixe : le détail de la panne reste dans le journal du serveur
		return Response.json(
			{
				success: false,
				errors: ['Internal server error']
			},
			{ status: 500 }
		);
	}
};
