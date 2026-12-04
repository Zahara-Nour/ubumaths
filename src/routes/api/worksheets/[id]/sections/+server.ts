/**
 * API Route: /api/worksheets/[id]/sections
 * GET - List sections for a worksheet
 * POST - Create a new section
 * PUT - Reorder sections in the worksheet
 */

import { throwServerError } from '#lib/server/utils/error-handler.ts';
import {
	assertWorksheetVersionEditable,
	requestedWorksheetVersionId,
	resolveEditedWorksheetVersion
} from '#lib/server/worksheets/worksheet-version.ts';
import { error } from '@sveltejs/kit';
import {
	HEAD_NOT_MAIN_MESSAGE,
	isHeadNotMainError
} from '#lib/server/worksheets/worksheet-tracks.ts';
import type { RequestHandler } from './$types';
import { requireRoles } from '#lib/server/middleware/auth.ts';
import {
	validateCreateWorksheetSection,
	validateReorderSections,
	worksheetSectionsResponseSchema,
	createSectionResponseSchema,
	reorderSectionsResponseSchema
} from '#lib/server/validation/worksheets.ts';
import { uuidSchema } from '#lib/server/validation/common.ts';
import { validateJsonResponse } from '#lib/server/validation/response-utils.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/worksheets/[id]/sections/+server');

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
 * GET /api/worksheets/[id]/sections
 * List all sections for a worksheet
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

	// Fetch sections
	const { data: sections, error: dbError } = await locals.supabase
		.from('worksheet_sections')
		.select('*')
		.eq('worksheet_version_id', versionId)
		.order('position', { ascending: true });

	if (dbError) {
		logger.error('Failed to fetch sections:', dbError);
		throw error(500, 'Impossible de charger les sections');
	}

	// Validate response
	const validated = validateJsonResponse(
		worksheetSectionsResponseSchema,
		{ sections: sections ?? [] },
		'GET /api/worksheets/[id]/sections'
	);

	return Response.json(validated);
};

/**
 * POST /api/worksheets/[id]/sections
 * Create a new section in the worksheet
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
	assertWorksheetVersionEditable(worksheet.status, version, 'ajouter des sections');

	// Parse and validate request body
	let body: unknown;
	try {
		body = await request.json();
	} catch {
		throw error(400, 'Corps de requête JSON invalide');
	}

	const validation = validateCreateWorksheetSection(body);
	if (!validation.success) {
		const errorMsg = validation.error.issues
			.map((e) => `${(e as ZodIssue).path.join('.')}: ${(e as ZodIssue).message}`)
			.join('; ');
		throw error(400, `Données invalides : ${errorMsg}`);
	}

	const data = validation.data;

	// Section neuve : sa référence fixe est son propre id (ADR 0050)
	const sectionId = crypto.randomUUID();

	// Create section
	const { data: section, error: dbError } = await locals.supabase
		.from('worksheet_sections')
		.insert({
			id: sectionId,
			line_id: sectionId,
			worksheet_id: params.id,
			worksheet_version_id: versionId,
			title: data.title,
			instructions: data.instructions ?? null,
			translations: data.translations ?? null,
			position: data.position,
			points_total: data.points_total ?? null
		})
		.select()
		.single();

	if (dbError) {
		logger.error('Failed to create section:', dbError);

		// Handle unique constraint violation (duplicate position)
		if (dbError.code === '23505') {
			throw error(400, 'Une section occupe déjà cette position');
		}

		throw error(500, 'Impossible de créer la section');
	}

	// Validate response
	const validated = validateJsonResponse(
		createSectionResponseSchema,
		{ section },
		'POST /api/worksheets/[id]/sections'
	);

	return Response.json(validated, { status: 201 });
};

/**
 * PUT /api/worksheets/[id]/sections
 * Reorder sections in the worksheet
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
	assertWorksheetVersionEditable(worksheet.status, version, 'réordonner les sections');

	// Parse and validate request body
	let body: unknown;
	try {
		body = await request.json();
	} catch {
		throw error(400, 'Corps de requête JSON invalide');
	}

	const validation = validateReorderSections(body);
	if (!validation.success) {
		const errorMsg = validation.error.issues
			.map((e) => `${(e as ZodIssue).path.join('.')}: ${(e as ZodIssue).message}`)
			.join('; ');
		throw error(400, `Données invalides : ${errorMsg}`);
	}

	const { sections } = validation.data;

	// Verify all sections belong to this worksheet, in the edited version
	const sectionIds = sections.map((s) => s.id);
	const { data: existingSections, error: fetchError } = await locals.supabase
		.from('worksheet_sections')
		.select('id')
		.eq('worksheet_version_id', versionId)
		.in('id', sectionIds);

	if (fetchError) {
		logger.error('Failed to verify sections:', fetchError);
		throw error(500, 'Impossible de vérifier les sections');
	}

	const existingIds = new Set(existingSections?.map((s) => s.id) ?? []);
	const invalidIds = sectionIds.filter((id) => !existingIds.has(id));

	if (invalidIds.length > 0) {
		throw error(
			400,
			`Certaines sections n’appartiennent pas à cette fiche : ${invalidIds.join(', ')}`
		);
	}

	// Use RPC for atomic update in a single transaction
	const { data: updatedCount, error: rpcError } = await locals.supabase.rpc(
		'reorder_worksheet_sections',
		{
			p_worksheet_id: params.id,
			p_sections: sections.map((s) => ({
				id: s.id,
				new_position: s.position
			}))
		}
	);

	// Un « + » en tête de fiche (ADR 0050, Q26)
	if (isHeadNotMainError(rpcError)) {
		throw error(409, HEAD_NOT_MAIN_MESSAGE);
	}
	if (rpcError) {
		throwServerError(
			'api/worksheets/sections/reorder',
			rpcError,
			'Impossible de réordonner les sections'
		);
	}

	// Validate response
	const count = updatedCount ?? sections.length;
	const validated = validateJsonResponse(
		reorderSectionsResponseSchema,
		{
			success: true as const,
			message: `Sections réordonnées : ${count}`,
			updated_count: count
		},
		'PUT /api/worksheets/[id]/sections'
	);

	return Response.json(validated);
};
