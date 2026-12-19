/**
 * API Route: /api/worksheets/[id]/sections/[sectionId]
 * GET - Get a specific section
 * PUT - Update a section
 * DELETE - Delete a section
 */

import { error } from '@sveltejs/kit';
import {
	HEAD_NOT_MAIN_MESSAGE,
	isHeadNotMainError
} from '#lib/server/worksheets/worksheet-tracks.ts';
import type { RequestHandler } from './$types';
import { requireRoles } from '#lib/server/middleware/auth.ts';
import {
	validateUpdateWorksheetSection,
	worksheetSectionResponseSchema
} from '#lib/server/validation/worksheets.ts';
import { uuidSchema } from '#lib/server/validation/common.ts';
import { validateJsonResponse } from '#lib/server/validation/response-utils.ts';
import type { TablesUpdate } from '#lib/types/database.ts';
import { createServerLogger } from '#lib/utils/logger.ts';
import {
	assertWorksheetVersionEditable,
	fetchWorksheetVersion,
	requestedWorksheetVersionId
} from '#lib/server/worksheets/worksheet-version.ts';

const logger = createServerLogger('api/worksheets/[id]/sections/[sectionId]/+server');

type ZodIssue = { path: (string | number)[]; message: string };

/**
 * Verify worksheet and section exist and user has permission. Si l'éditeur dit quelle version il
 * affiche (`?version=<id>`), la section doit être de CETTE version (ADR 0050).
 */
async function verifyAccess(
	supabase: App.Locals['supabase'],
	worksheetId: string,
	sectionId: string,
	userId: string,
	role: string,
	schoolId: string | null,
	requestedVersionId: string | null
) {
	// Validate UUID formats
	const worksheetIdValidation = uuidSchema.safeParse(worksheetId);
	if (!worksheetIdValidation.success) {
		throw error(400, 'Identifiant de fiche invalide');
	}

	const sectionIdValidation = uuidSchema.safeParse(sectionId);
	if (!sectionIdValidation.success) {
		throw error(400, 'Identifiant de section invalide');
	}

	// Fetch worksheet
	const { data: worksheet, error: worksheetError } = await supabase
		.from('worksheets')
		.select('id, created_by, school_id, status')
		.eq('id', worksheetId)
		.single();

	if (worksheetError || !worksheet) {
		throw error(404, 'Fiche introuvable');
	}

	// Verify ownership/authorization
	if (role === 'teacher' && worksheet.created_by !== userId) {
		throw error(403, 'Accès réservé à l’auteur de la fiche');
	}

	if (role === 'admin' && schoolId && worksheet.school_id !== schoolId) {
		throw error(403, 'Cette fiche appartient à une autre école');
	}

	// Fetch section
	const { data: section, error: sectionError } = await supabase
		.from('worksheet_sections')
		.select('*')
		.eq('id', sectionId)
		.eq('worksheet_id', worksheetId)
		.single();

	if (sectionError || !section) {
		throw error(404, 'Section introuvable');
	}
	if (requestedVersionId && section.worksheet_version_id !== requestedVersionId) {
		throw error(404, 'Section introuvable dans cette version de la fiche');
	}

	const version = await fetchWorksheetVersion(supabase, worksheetId, section.worksheet_version_id);
	if (!version) {
		throw error(404, 'Version de fiche introuvable');
	}

	return { worksheet, section, version };
}

/**
 * GET /api/worksheets/[id]/sections/[sectionId]
 * Get a specific section
 */
export const GET: RequestHandler = async ({ locals, params, url }) => {
	const { user, profile } = await requireRoles(locals, ['teacher', 'admin']);

	const { section } = await verifyAccess(
		locals.supabase,
		params.id,
		params.sectionId,
		user.id,
		profile.role as string,
		profile.school_id,
		requestedWorksheetVersionId(url)
	);

	const validated = validateJsonResponse(
		worksheetSectionResponseSchema,
		section,
		'GET /api/worksheets/[id]/sections/[sectionId]'
	);

	return Response.json({ section: validated });
};

/**
 * PUT /api/worksheets/[id]/sections/[sectionId]
 * Update a section
 */
export const PUT: RequestHandler = async ({ locals, params, request, url }) => {
	const { user, profile } = await requireRoles(locals, ['teacher', 'admin']);

	const { worksheet, version } = await verifyAccess(
		locals.supabase,
		params.id,
		params.sectionId,
		user.id,
		profile.role as string,
		profile.school_id,
		requestedWorksheetVersionId(url)
	);

	// Brouillon, ou version en préparation (ADR 0050)
	assertWorksheetVersionEditable(worksheet.status, version, 'modifier les sections');

	// Parse and validate request body
	let body: unknown;
	try {
		body = await request.json();
	} catch {
		throw error(400, 'Corps de requête JSON invalide');
	}

	const validation = validateUpdateWorksheetSection(body);
	if (!validation.success) {
		const errorMsg = validation.error.issues
			.map((e) => `${(e as ZodIssue).path.join('.')}: ${(e as ZodIssue).message}`)
			.join('; ');
		throw error(400, `Données invalides : ${errorMsg}`);
	}

	const data = validation.data;

	// Build update object
	const updateData: TablesUpdate<'worksheet_sections'> = {};
	if (data.title !== undefined) updateData.title = data.title;
	if (data.instructions !== undefined) updateData.instructions = data.instructions;
	if (data.translations !== undefined) updateData.translations = data.translations;
	if (data.position !== undefined) updateData.position = data.position;
	if (data.points_total !== undefined) updateData.points_total = data.points_total;

	// Update section
	const { data: section, error: dbError } = await locals.supabase
		.from('worksheet_sections')
		.update(updateData)
		.eq('id', params.sectionId)
		.eq('worksheet_id', params.id)
		.select()
		.single();

	// Un « + » en tête de fiche (ADR 0050, Q26)
	if (isHeadNotMainError(dbError)) {
		throw error(409, HEAD_NOT_MAIN_MESSAGE);
	}
	if (dbError) {
		logger.error('Failed to update section:', dbError);
		throw error(500, 'Impossible de modifier la section');
	}

	const validated = validateJsonResponse(
		worksheetSectionResponseSchema,
		section,
		'PUT /api/worksheets/[id]/sections/[sectionId]'
	);

	return Response.json({ section: validated });
};

/**
 * DELETE /api/worksheets/[id]/sections/[sectionId]
 * Delete a section (moves exercises to unsectioned)
 */
export const DELETE: RequestHandler = async ({ locals, params, url }) => {
	const { user, profile } = await requireRoles(locals, ['teacher', 'admin']);

	const { worksheet, section, version } = await verifyAccess(
		locals.supabase,
		params.id,
		params.sectionId,
		user.id,
		profile.role as string,
		profile.school_id,
		requestedWorksheetVersionId(url)
	);

	// Brouillon, ou version en préparation (ADR 0050)
	assertWorksheetVersionEditable(worksheet.status, version, 'supprimer une section');

	// Sortir les exercices de la section vers « Sans section », APRÈS ceux qui y
	// sont déjà. `position` redémarre à 1 dans chaque groupe, et l'index unique
	// `worksheet_exercises_unique_position_in_version` met tous les exercices hors
	// section d'une version dans le même groupe : garder leur rang heurtait celui des autres
	// (23505), et la suppression échouait.
	const { data: rows, error: readError } = await locals.supabase
		.from('worksheet_exercises')
		.select('id, section_id, position')
		// Les lignes de la version de la section (ADR 0050) : les positions y sont uniques
		.eq('worksheet_version_id', section.worksheet_version_id);

	if (readError) {
		logger.error('Failed to read exercises:', readError);
		throw error(500, 'Impossible de lire les exercices de la fiche');
	}

	// Comparé à l'identifiant RENDU par la base (`verifyAccess`), pas au paramètre :
	// un UUID reçu en majuscules ne correspondrait à aucune ligne, et la FK
	// (`ON DELETE SET NULL`) sortirait ensuite les exercices à leur ancien rang.
	const toMove = rows
		.filter((r) => r.section_id === section.id)
		.sort((a, b) => a.position - b.position);
	let nextPosition = Math.max(
		0,
		...rows.filter((r) => r.section_id === null).map((r) => r.position)
	);

	// Un par un : chaque rang visé est libre (au-delà du dernier hors section).
	// Du DERNIER au premier, aux rangs décroissants : la tête de la section reste
	// en place jusqu'au dernier déplacement, qui donne l'état final ; un exercice
	// réservé à une déclinaison ne passe jamais en tête en cours de route (VF013,
	// ADR 0050 Q26 : chaque écriture est sa propre transaction).
	// La RLS échoue en silence : on vérifie la ligne rendue.
	const lastPosition = nextPosition + toMove.length;
	for (const [index, row] of [...toMove.entries()].reverse()) {
		nextPosition = lastPosition - (toMove.length - 1 - index);
		const { data: moved, error: moveError } = await locals.supabase
			.from('worksheet_exercises')
			.update({ section_id: null, position: nextPosition })
			.eq('id', row.id)
			.eq('worksheet_id', params.id)
			.select('id');

		// Un « + » en tête de fiche (ADR 0050, Q26) : les exercices déjà sortis restent hors
		// section, la fiche reste valide
		if (isHeadNotMainError(moveError)) {
			throw error(409, HEAD_NOT_MAIN_MESSAGE);
		}
		if (moveError || moved?.length !== 1) {
			logger.error('Failed to move exercise:', moveError ?? 'no row updated');
			throw error(500, 'Impossible de sortir les exercices de la section');
		}
	}

	// Delete the section
	const { data: deleted, error: deleteError } = await locals.supabase
		.from('worksheet_sections')
		.delete()
		.eq('id', section.id)
		.eq('worksheet_id', params.id)
		.select('id');

	if (isHeadNotMainError(deleteError)) {
		throw error(409, HEAD_NOT_MAIN_MESSAGE);
	}
	if (deleteError || deleted?.length !== 1) {
		logger.error('Failed to delete section:', deleteError ?? 'no row deleted');
		throw error(500, 'Impossible de supprimer la section');
	}

	return Response.json({ success: true, message: 'Section supprimée' });
};
