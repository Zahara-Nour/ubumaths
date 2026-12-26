/**
 * Question Templates API
 * ======================
 *
 * CRUD endpoints for question templates
 *
 * GET /api/questions/templates - List templates with filters
 * POST /api/questions/templates - Create new template
 */

import { error } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import type { QuestionTemplate } from '#lib/questions/types.ts';
import { getQuestionType } from '#lib/questions/types.ts';
import { choiceAnswerCountErrors } from '#lib/questions/validators/choice-answer-count.ts';
import { classificationNodeErrorMessage } from '#lib/server/classification-node-error.ts';
import {
	createQuestionTemplateSchema,
	validateRequest,
	createQuestionTemplateResponseSchema,
	listQuestionsQuerySchema,
	questionTemplatesListResponseSchema
} from '#lib/server/validation/index.ts';
import { validateJsonResponse } from '#lib/server/validation/response-utils.ts';
import { requireAdmin, requireRoles } from '#lib/server/middleware/auth.ts';
import { toJson } from '#lib/types/database-helpers.ts';
import { templatePublicationErrors } from '#lib/server/template-publication.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/questions/templates/+server');

/**
 * GET /api/questions/templates
 *
 * List question templates with optional filters
 *
 * Query parameters:
 * - type: QuestionType (filter by question type)
 * - grades: GradeLevel[] (comma-separated, filter by grade)
 * - status: 'draft' | 'published' (filter by status)
 * - limit: number (default: 50, max: 100)
 * - offset: number (default: 0)
 *
 * Returns: { templates: QuestionTemplate[], total: number }
 */
export const GET: RequestHandler = async ({ url, locals }) => {
	await requireRoles(locals, ['teacher', 'admin']);

	try {
		// ====================================================================
		// SECURITY: Query Parameter Validation
		// ====================================================================
		const queryRaw = {
			type: url.searchParams.get('type'),
			grades: url.searchParams.get('grades'),
			status: url.searchParams.get('status'),
			limit: url.searchParams.get('limit'),
			offset: url.searchParams.get('offset')
		};
		const queryValidation = listQuestionsQuerySchema.safeParse(queryRaw);

		if (!queryValidation.success) {
			throw error(400, queryValidation.error.issues[0].message);
		}

		const {
			type: typeParam,
			grades: gradesParam,
			status: statusParam,
			page,
			limit
		} = queryValidation.data;

		const offset = (page - 1) * limit;

		// Build query
		let query = locals.supabase.from('question_templates').select('*', { count: 'exact' });

		// Apply filters
		if (typeParam) {
			query = query.eq('type', typeParam);
		}

		if (gradesParam) {
			query = query.overlaps('grades', gradesParam);
		}

		if (statusParam) {
			query = query.eq('status', statusParam);
		}

		// Apply pagination
		query = query.range(offset, offset + limit - 1).order('created_at', { ascending: false });

		const { data: templates, error: queryError, count } = await query;

		if (queryError) {
			logger.error('Error fetching templates:', queryError);
			throw error(500, 'Failed to fetch templates');
		}

		// Validate response
		const validated = validateJsonResponse(
			questionTemplatesListResponseSchema,
			{ templates: templates || [], total: count || 0 },
			'GET /api/questions/templates'
		);

		return Response.json(validated);
	} catch (err) {
		logger.error('Error in GET /api/questions/templates:', err);

		if (err && typeof err === 'object' && 'status' in err) {
			throw err;
		}

		throw error(500, 'Internal server error');
	}
};

/**
 * POST /api/questions/templates
 *
 * Create a new question template
 *
 * Body: QuestionTemplate (without id, timestamps)
 *
 * Returns: { success: true, template: QuestionTemplate } | { success: false, errors: string[] }
 */
export const POST: RequestHandler = async ({ request, locals }) => {
	// Prof en mode administration, ou vrai compte admin : la RLS réserve l'écriture à l'admin
	const { supabase, adminUserId } = await requireAdmin(locals);

	try {
		// ====================================================================
		// SECURITY: Input Validation
		// ====================================================================
		const body = await request.json();
		const validation = validateRequest(createQuestionTemplateSchema, body);

		if (!validation.success) {
			return Response.json(
				{
					success: false,
					errors: [validation.error]
				},
				{ status: 400 }
			);
		}

		// Le schéma Zod garantit déjà `title`, `grades`, `level` et `status`. Le double
		// cast vers `Partial<QuestionTemplate>` effaçait précisément ces garanties.
		// Un modèle se range par `classification_node_id` (ADR 0035) ; l'ancien quadruplet
		// d'un vieil onglet a déjà été retiré par le schéma.
		const templateData = validation.data;

		// Case choix (V1) : jamais plusieurs bonnes réponses sans `plusieurs: oui`, même
		// en brouillon ; « aucune » n'est refusée qu'à la publication (templatePublicationErrors)
		if (templateData.status !== 'published') {
			const countErrors = choiceAnswerCountErrors(templateData as QuestionTemplate, {
				draft: true
			});
			if (countErrors.length > 0) {
				return Response.json({ success: false, errors: countErrors }, { status: 400 });
			}
		}

		// Même contrôle que le PUT et la publication par lot ; `type` est recalculé
		// à l'insertion, le schéma strict le refuserait
		if (templateData.status === 'published') {
			const { type: _ignoredType, ...candidate } = templateData;
			const errors = templatePublicationErrors(candidate as QuestionTemplate);
			if (errors.length > 0) {
				return Response.json({ success: false, errors }, { status: 400 });
			}
		}

		// Insert template (map camelCase to snake_case for database)
		const { data: template, error: insertError } = await supabase
			.from('question_templates')
			.insert({
				type: getQuestionType({ options: templateData.options }),
				title: templateData.title,
				description: templateData.description || null,
				shared: toJson(templateData.shared ?? null),
				default_display_options: toJson(templateData.defaultDisplayOptions ?? null),
				// Facultatif côté requête, obligatoire en base : un modèle sans
				// variation est créé vide, l'auteur les ajoute ensuite.
				variations: toJson(templateData.variations ?? []),
				exercise_instruction: templateData.exerciseInstruction || null,
				options: toJson(templateData.options ?? null),
				grades: templateData.grades,
				// Rangement : notion ou sous-notion de l'arbre (facultatif). Ni thème, ni
				// domaine, ni sous-domaine : ils ne s'écrivent plus.
				classification_node_id: templateData.classification_node_id ?? null,
				// Niveau de difficulté : ordonne les modèles d'une même rubrique
				level: templateData.level,
				status: templateData.status || 'published',
				delay: templateData.delay || null,
				test_specs: toJson(templateData.testSpecs ?? null),
				created_by: adminUserId
			})
			.select()
			.single();

		if (insertError) {
			// Nœud refusé par la base (branche, archivé, inexistant) : faute de saisie, pas panne
			const nodeMessage = classificationNodeErrorMessage(insertError);
			if (nodeMessage) {
				return Response.json({ success: false, errors: [nodeMessage] }, { status: 400 });
			}
			logger.error('Error inserting template:', insertError);
			throw error(500, 'Failed to create template');
		}

		// Validate response
		const validated = validateJsonResponse(
			createQuestionTemplateResponseSchema,
			{
				success: true,
				template
			},
			'POST /api/questions/templates'
		);

		return Response.json(validated, { status: 201 });
	} catch (err) {
		logger.error('Error in POST /api/questions/templates:', err);

		if (err && typeof err === 'object' && 'status' in err) {
			throw err;
		}

		// 500 : une panne n'est pas un refus du modèle (le corps reste lu par l'éditeur)
		return Response.json(
			{
				success: false,
				errors: ['Internal server error']
			},
			{ status: 500 }
		);
	}
};
