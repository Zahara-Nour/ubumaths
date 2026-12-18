/**
 * Question Template API - Single Template
 * ========================================
 *
 * GET /api/questions/templates/[id] - Get template by ID
 * PUT /api/questions/templates/[id] - Update template
 * DELETE /api/questions/templates/[id] - Delete template
 */

import { error } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import type { QuestionTemplate } from '#lib/questions/types.ts';
import { getQuestionType, mapDbTemplateToForm } from '#lib/questions/types.ts';
import { choiceAnswerCountErrors } from '#lib/questions/validators/choice-answer-count.ts';
import { classificationNodeErrorMessage } from '#lib/server/classification-node-error.ts';
import { updateQuestionTemplateSchema, validateRequest } from '#lib/server/validation/index.ts';
import { requireAdmin, requireRoles } from '#lib/server/middleware/auth.ts';
import { validateUuidParam } from '#lib/server/validation/params.ts';
import { toJson } from '#lib/types/database-helpers.ts';
import type { Database } from '#lib/types/database.ts';
import { toQuestionTemplate } from '#lib/types/question-template.ts';
import { withoutDbMetadata } from '#lib/server/questions-bulk-status.ts';
import { templatePublicationErrors } from '#lib/server/template-publication.ts';
import {
	assumptionCollisionMessage,
	findAssumptionCollisions
} from '#lib/questions/answer-assumptions.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/questions/templates/[id]/+server');

/**
 * GET /api/questions/templates/[id]
 *
 * Retrieve a single template by ID
 */
export const GET: RequestHandler = async ({ params, locals }) => {
	const id = validateUuidParam(params.id);
	await requireRoles(locals, ['teacher', 'admin']);

	try {
		const { data: template, error: queryError } = await locals.supabase
			.from('question_templates')
			.select('*')
			.eq('id', id)
			.single();

		if (queryError || !template) {
			throw error(404, 'Template not found');
		}

		return Response.json(mapDbTemplateToForm(template as unknown as Record<string, unknown>));
	} catch (err) {
		logger.error('Error fetching template:', err);

		if (err && typeof err === 'object' && 'status' in err) {
			throw err;
		}

		throw error(500, 'Internal server error');
	}
};

/** Clés du corps qui touchent au type recalculé (`getQuestionType`) */
const TYPE_SOURCE_KEYS = ['variations', 'shared', 'options'] as const;

type TemplateUpdate = Database['public']['Tables']['question_templates']['Update'];

/** Clé présente dans le corps validé (même à `null`) */
function isProvided(data: object, key: string): boolean {
	return Object.hasOwn(data, key);
}

/**
 * Modèle fusionné : la ligne en base, recouverte par chaque clé PRÉSENTE du
 * corps. Une clé à `null` vide le champ (→ `undefined` côté modèle).
 */
function mergeTemplate(
	current: QuestionTemplate,
	provided: Record<string, unknown>
): QuestionTemplate {
	const merged: Record<string, unknown> = { ...current };
	for (const [key, value] of Object.entries(provided)) {
		merged[key] = value ?? undefined;
	}
	return merged as unknown as QuestionTemplate;
}

/**
 * Objet d'écriture : uniquement les colonnes dont la clé a été envoyée.
 * Chaque conversion reprend l'expression de l'ancienne route (PUT complet de
 * l'éditeur → même objet qu'avant). `type` est recalculé sur le FUSIONNÉ dès
 * que variations / shared / options sont envoyés.
 */
function buildTemplateUpdate(
	data: Partial<QuestionTemplate>,
	merged: QuestionTemplate
): TemplateUpdate {
	const update: TemplateUpdate = {};
	if (TYPE_SOURCE_KEYS.some((key) => isProvided(data, key))) {
		update.type = getQuestionType({ options: merged.options });
	}
	if (isProvided(data, 'title') && data.title !== undefined) update.title = data.title;
	if (isProvided(data, 'description')) update.description = data.description || null;
	if (isProvided(data, 'shared')) update.shared = toJson(data.shared ?? null);
	if (isProvided(data, 'defaultDisplayOptions'))
		update.default_display_options = toJson(data.defaultDisplayOptions ?? null);
	if (isProvided(data, 'variations') && data.variations !== undefined)
		update.variations = toJson(data.variations);
	if (isProvided(data, 'exerciseInstruction'))
		update.exercise_instruction = data.exerciseInstruction || null;
	if (isProvided(data, 'options')) update.options = toJson(data.options ?? null);
	if (isProvided(data, 'grades') && data.grades !== undefined) update.grades = data.grades;
	// Rangement : nœud de l'arbre, `null` le vide. L'ancien quadruplet (thème, domaine,
	// sous-domaine) n'est jamais écrit : il reste en base pour les anciens liens.
	if (isProvided(data, 'classification_node_id'))
		update.classification_node_id = data.classification_node_id ?? null;
	if (isProvided(data, 'level') && data.level !== undefined) update.level = data.level;
	if (isProvided(data, 'status') && data.status !== undefined) update.status = data.status;
	if (isProvided(data, 'delay')) update.delay = data.delay || null;
	if (isProvided(data, 'testSpecs')) update.test_specs = toJson(data.testSpecs ?? null);
	return update;
}

/**
 * PUT /api/questions/templates/[id]
 *
 * Mise à jour d'un modèle, sémantique PATCH : une clé absente du corps garde
 * la valeur en base, une clé présente (même `null`) la remplace. Les contrôles
 * (publication, hypothèses de l'énoncé) portent sur le modèle FUSIONNÉ.
 */
export const PUT: RequestHandler = async ({ params, request, locals }) => {
	const id = validateUuidParam(params.id);
	// Prof en mode administration, ou vrai compte admin : la RLS réserve l'écriture à l'admin
	const { supabase } = await requireAdmin(locals);

	try {
		// ====================================================================
		// SECURITY: Input Validation
		// ====================================================================
		const body = await request.json();
		const validation = validateRequest(updateQuestionTemplateSchema, body);

		if (!validation.success) {
			return Response.json(
				{
					success: false,
					errors: [validation.error]
				},
				{ status: 400 }
			);
		}

		// `type` n'est jamais écrit tel quel : il est recalculé (getQuestionType).
		// L'ancien quadruplet d'un vieil onglet a déjà été retiré par le schéma (ADR 0035).
		const { type: _ignoredType, ...provided } = validation.data;
		const templateData = provided as Partial<QuestionTemplate>;

		// ====================================================================
		// Ligne actuelle : absente (ou masquée par la RLS, zéro ligne) → 404
		// ====================================================================
		const { data: currentRow, error: readError } = await supabase
			.from('question_templates')
			.select('*')
			.eq('id', id)
			.maybeSingle();

		if (readError && readError.code !== 'PGRST116') {
			logger.error('Error reading template before update:', readError);
			throw error(500, 'Failed to read template');
		}
		if (!currentRow) {
			throw error(404, 'Template not found');
		}

		const merged = mergeTemplate(
			withoutDbMetadata(toQuestionTemplate(currentRow)),
			provided as Record<string, unknown>
		);

		const update = buildTemplateUpdate(templateData, merged);
		if (Object.keys(update).length === 0) {
			return Response.json(
				{ success: false, errors: ['Aucun champ à mettre à jour'] },
				{ status: 400 }
			);
		}

		// Hypothèses de l'énoncé (ADR 0012) : jamais sur une variable tirée,
		// vérifié sur le fusionné dès qu'une des trois sources change
		if (TYPE_SOURCE_KEYS.some((key) => isProvided(templateData, key))) {
			const collisions = findAssumptionCollisions(merged.options?.answerAssumptions, merged);
			if (collisions.length > 0) {
				return Response.json(
					{ success: false, errors: collisions.map(assumptionCollisionMessage) },
					{ status: 400 }
				);
			}
		}

		// Case choix (V1) : jamais plusieurs bonnes réponses sans `plusieurs: oui`, même
		// en brouillon ; « aucune » n'est refusée qu'à la publication (validateTemplate)
		if (merged.status !== 'published') {
			const countErrors = choiceAnswerCountErrors(merged, { draft: true });
			if (countErrors.length > 0) {
				return Response.json({ success: false, errors: countErrors }, { status: 400 });
			}
		}

		// Même contrôle que la publication par lot, y compris pour toute
		// modification d'un modèle déjà publié
		if (merged.status === 'published') {
			const errors = templatePublicationErrors(merged);
			if (errors.length > 0) {
				return Response.json({ success: false, errors }, { status: 400 });
			}
		}

		// Écriture des seules colonnes envoyées ; zéro ligne rendue = refus RLS
		// silencieux ou ligne disparue entre-temps → 404
		const { data: template, error: updateError } = await supabase
			.from('question_templates')
			.update(update)
			.eq('id', id)
			.select()
			.single();

		if (updateError?.code === 'PGRST116' || (!updateError && !template)) {
			throw error(404, 'Template not found');
		}
		if (updateError) {
			// Nœud refusé par la base (branche, archivé, inexistant) : faute de saisie, pas panne
			const nodeMessage = classificationNodeErrorMessage(updateError);
			if (nodeMessage) {
				return Response.json({ success: false, errors: [nodeMessage] }, { status: 400 });
			}
			logger.error('Error updating template:', updateError);
			throw error(500, 'Failed to update template');
		}

		return Response.json({
			success: true,
			template
		});
	} catch (err) {
		logger.error('Error in PUT /api/questions/templates/[id]:', err);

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

/**
 * DELETE /api/questions/templates/[id]
 *
 * Delete a template
 */
export const DELETE: RequestHandler = async ({ params, locals }) => {
	const id = validateUuidParam(params.id);
	// Prof en mode administration, ou vrai compte admin : la RLS réserve l'écriture à l'admin
	const { supabase } = await requireAdmin(locals);

	try {
		// Check if template exists first
		const { data: existing, error: existingError } = await supabase
			.from('question_templates')
			.select('id')
			.eq('id', id)
			.single();

		// PGRST116 = la ligne n'existe pas, ce que la suite traite déjà. Une AUTRE
		// panne prenait le même visage et faisait conclure « rien ici », donc créer
		// par-dessus ce qu'on n'avait simplement pas su lire.
		if (existingError && existingError.code !== 'PGRST116') {
			logger.error('Lecture impossible :', existingError);
			throw error(500, 'Impossible de vérifier l’état actuel');
		}

		if (!existing) {
			throw error(404, 'Template not found');
		}

		// Delete template
		// `.select()` : un refus RLS ne lève aucune erreur, il ne supprime rien
		const { data: deleted, error: deleteError } = await supabase
			.from('question_templates')
			.delete()
			.eq('id', id)
			.select('id');

		// Modèle déjà servi à des élèves : la base refuse, on dit quoi faire.
		// - 23503 : tiré dans une tentative d'évaluation (NO ACTION) ; sans lui, la
		//   tentative ne se régénère plus (ni correction, ni vérification de la note).
		// - 23514 : réponses enregistrées (`skill_attempts.template_id` passerait à
		//   NULL, ce que refuse `chk_attempt_regime`). Mesuré le 2026-10-01 : c'est
		//   ce code qui sort dès qu'une tentative a été envoyée.
		if (deleteError?.code === '23503' || deleteError?.code === '23514') {
			return Response.json(
				{
					success: false,
					error:
						'Ce modèle a déjà servi à des élèves (contrôle ou révisions) : il ne peut plus être supprimé. Passe-le en brouillon.'
				},
				{ status: 409 }
			);
		}
		if (deleteError) {
			logger.error('Error deleting template:', deleteError);
			throw error(500, 'Failed to delete template');
		}
		if (!deleted || deleted.length === 0) {
			throw error(404, 'Template not found');
		}

		return Response.json({ success: true }, { status: 200 });
	} catch (err) {
		logger.error('Error in DELETE /api/questions/templates/[id]:', err);

		if (err && typeof err === 'object' && 'status' in err) {
			throw err;
		}

		return Response.json(
			{
				success: false,
				error: 'Internal server error'
			},
			{ status: 500 }
		);
	}
};
