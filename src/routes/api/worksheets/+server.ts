/**
 * API Route: /api/worksheets
 * GET - List worksheets for current teacher with filters and pagination
 * POST - Create new worksheet
 */

import { error } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { requireRoles } from '#lib/server/middleware/auth.ts';
import { fetchTagNamesForResources, tagNewResourceOrUndo } from '#lib/server/resource-tags.ts';
import {
	validateListWorksheetsQuery,
	validateCreateWorksheet,
	worksheetListResponseSchema,
	createWorksheetResponseSchema
} from '#lib/server/validation/worksheets.ts';
import { validateJsonResponse } from '#lib/server/validation/response-utils.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/worksheets/+server');

type ZodIssue = { path: (string | number)[]; message: string };

/**
 * GET /api/worksheets
 * List worksheets for the current teacher with optional filters and pagination
 * Teachers and admins only
 */
export const GET: RequestHandler = async ({ locals, url }) => {
	const { user, profile } = await requireRoles(locals, ['teacher', 'admin']);

	// Validate query parameters
	const queryValidation = validateListWorksheetsQuery(url.searchParams);
	if (!queryValidation.success) {
		const errorMsg = queryValidation.error.issues
			.map((e) => `${(e as ZodIssue).path.join('.')}: ${(e as ZodIssue).message}`)
			.join('; ');
		throw error(400, `Paramètres invalides : ${errorMsg}`);
	}

	const { page, limit, status, type, search } = queryValidation.data;

	// Build query - include exercise count via relation : par version (ADR 0050), celle de la
	// dernière version est retenue plus bas (celle qu'ouvre l'éditeur)
	let query = locals.supabase
		.from('worksheets')
		.select('*, versions:worksheet_versions(number, lines:worksheet_exercises(count))', {
			count: 'exact'
		})
		.order('created_at', { ascending: false });

	// Filter by creator (teachers see their own, admins see all from their school)
	if (profile.role === 'teacher') {
		query = query.eq('created_by', user.id);
	} else if (profile.role === 'admin' && profile.school_id) {
		query = query.eq('school_id', profile.school_id);
	}

	// Apply optional filters
	if (status) {
		query = query.eq('status', status);
	}

	if (type) {
		query = query.eq('type', type);
	}

	if (search) {
		// SECURITY (finding M10): `search` is spliced into PostgREST's filter grammar;
		// strip the metacharacters (`,` `(` `)`) that could inject extra OR-branches.
		const safe = search.replace(/[,()]/g, ' ');
		query = query.or(`title.ilike.%${safe}%,description.ilike.%${safe}%`);
	}

	// Apply pagination
	const from = (page - 1) * limit;
	const to = from + limit - 1;
	query = query.range(from, to);

	const { data: worksheets, error: dbError, count } = await query;

	if (dbError) {
		logger.error('Failed to fetch worksheets:', dbError);
		throw error(500, 'Impossible de charger les fiches');
	}

	// Les étiquettes ne sont plus une colonne de `worksheets` (migration
	// 20260908180000) : elles vivent dans `resource_tags`. Une lecture groupée,
	// pas une par fiche.
	//
	// C'est bien ici qu'il faut les rechercher, et non assouplir le schéma de
	// réponse : le contrat dit qu'une fiche porte des étiquettes, et c'est
	// toujours vrai — seul leur rangement a changé. Sans cette lecture, la liste
	// renvoyait `tags: undefined` et le schéma rejetait les douze fiches, ce qui
	// s'affichait comme « Aucune feuille trouvée ».
	const tagsByWorksheet = await fetchTagNamesForResources(
		locals.supabase,
		'worksheet',
		(worksheets ?? []).map((w) => w.id)
	);

	// Transform worksheets to include exercise_count : celui de la dernière version
	const worksheetsWithCount = (worksheets ?? []).map((w) => {
		const { versions, ...rest } = w;
		const latest = [...(versions ?? [])].sort((a, b) => b.number - a.number)[0];
		return {
			...rest,
			tags: tagsByWorksheet.get(w.id) ?? [],
			exercise_count: latest?.lines?.[0]?.count ?? 0
		};
	});

	const total = count ?? 0;
	const totalPages = Math.ceil(total / limit);

	// Validate response
	const validated = validateJsonResponse(
		worksheetListResponseSchema,
		{
			worksheets: worksheetsWithCount,
			pagination: {
				page,
				limit,
				total,
				totalPages
			}
		},
		'GET /api/worksheets'
	);

	return Response.json(validated);
};

/**
 * POST /api/worksheets
 * Create a new worksheet
 * Teachers and admins only
 */
export const POST: RequestHandler = async ({ locals, request }) => {
	const { user, profile } = await requireRoles(locals, ['teacher', 'admin']);

	// Parse and validate request body
	let body: unknown;
	try {
		body = await request.json();
	} catch {
		throw error(400, 'Corps de requête JSON invalide');
	}

	const validation = validateCreateWorksheet(body);
	if (!validation.success) {
		const errorMsg = validation.error.issues
			.map((e) => `${(e as ZodIssue).path.join('.')}: ${(e as ZodIssue).message}`)
			.join('; ');
		throw error(400, `Données invalides : ${errorMsg}`);
	}

	const data = validation.data;

	// Create worksheet
	const { data: worksheet, error: dbError } = await locals.supabase
		.from('worksheets')
		.insert({
			title: data.title,
			description: data.description ?? null,
			type: data.type,
			config: data.config ?? {},
			translations: data.translations ?? null,
			status: 'draft',
			version: 1,
			style_id: data.style_id ?? null,
			estimated_duration_minutes: data.estimated_duration_minutes ?? null,
			total_points: data.total_points ?? null,
			grades: data.grades ?? [],
			created_by: user.id,
			school_id: profile.school_id ?? null
		})
		.select()
		.single();

	if (dbError) {
		// Trigger de `worksheets.style_id` : style d'un autre auteur
		if (dbError.code === '42501') {
			throw error(403, 'Ce style n’est pas disponible pour cette fiche');
		}
		logger.error('Failed to create worksheet:', dbError);
		throw error(500, 'Impossible de créer la fiche');
	}

	// Les tags vivent dans `resource_tags`, plus dans une colonne de la fiche.
	const tagsOutcome = await tagNewResourceOrUndo(
		locals.supabase,
		'worksheet',
		'worksheets',
		worksheet.id,
		data.tags ?? []
	);
	if (tagsOutcome === 'undone') {
		throw error(500, 'Impossible d’enregistrer les tags : la fiche n’a pas été créée');
	}
	if (tagsOutcome === 'kept') {
		throw error(500, 'La fiche existe déjà, mais ses tags n’ont pas été enregistrés');
	}

	// Validate response
	const validated = validateJsonResponse(
		createWorksheetResponseSchema,
		{ worksheet: { ...worksheet, tags: data.tags ?? [] } },
		'POST /api/worksheets'
	);

	return Response.json(validated, { status: 201 });
};
