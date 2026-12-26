/**
 * Groupes d'une distribution de fiche (ADR 0054, points 6 à 9)
 * ============================================================
 *
 * GET : les groupes de la distribution (nom, déclinaison, guidage, élèves).
 * PUT : les remplace tous, d'un geste. Corps `{ groups, confirm? }` ; liste vide = la distribution
 *       ne différencie plus. Des élèves qui ont commencé changent de déclinaison et `confirm` est
 *       absent : 409 `{ startedCount, message }`, rien n'est écrit (Q4). `dry_run` : la même
 *       vérification, sans rien écrire (le formulaire vérifie AVANT d'enregistrer le reste) ;
 *       `rest_track_id` : déclinaison du reste de la classe après cet enregistrement.
 *
 * Professeur créateur de la distribution ou admin seulement : un élève ne lit jamais un groupe.
 */

import { error } from '@sveltejs/kit';
import { z } from 'zod';
import type { RequestHandler } from './$types';
import { requireRoles } from '#lib/server/middleware/auth.ts';
import {
	putAssignmentGroupsSchema,
	readAssignmentGroups,
	writeAssignmentGroups
} from '#lib/server/worksheets/assignment-groups.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/worksheets/assignments/[assignmentId]/groups/+server');

const paramsSchema = z.object({ assignmentId: z.string().uuid('Identifiant invalide') });

/** La distribution, si l'appelant en est le créateur ou l'admin ; 404 / 403 sinon */
async function authorizedAssignment(
	locals: App.Locals,
	params: Record<string, string>
): Promise<{ id: string; worksheet_version_id: string; worksheet_track_id: string }> {
	const { user, profile } = await requireRoles(locals, ['teacher', 'admin']);
	const parsed = paramsSchema.safeParse(params);
	if (!parsed.success) throw error(400, parsed.error.issues[0].message);

	const { data, error: readError } = await locals.supabase
		.from('worksheet_assignments')
		.select('id, created_by, worksheet_version_id, worksheet_track_id')
		.eq('id', parsed.data.assignmentId)
		.maybeSingle();
	if (readError) {
		logger.error('Distribution illisible :', readError);
		throw error(500, 'Impossible de charger la distribution');
	}
	if (!data) throw error(404, 'Distribution introuvable');
	if (data.created_by !== user.id && profile.role !== 'admin') {
		throw error(403, 'Accès refusé');
	}
	return data;
}

export const GET: RequestHandler = async ({ locals, params }) => {
	const assignment = await authorizedAssignment(locals, params);
	try {
		return Response.json({ groups: await readAssignmentGroups(locals.supabase, assignment.id) });
	} catch {
		throw error(500, 'Impossible de charger les groupes');
	}
};

export const PUT: RequestHandler = async ({ locals, params, request }) => {
	const assignment = await authorizedAssignment(locals, params);

	const body = await request.json().catch(() => null);
	const parsed = putAssignmentGroupsSchema.safeParse(body);
	if (!parsed.success) throw error(400, parsed.error.issues[0].message);

	let result;
	try {
		result = await writeAssignmentGroups(locals.supabase, assignment, parsed.data.groups, {
			confirm: parsed.data.confirm,
			dryRun: parsed.data.dry_run,
			restTrackAfter: parsed.data.rest_track_id
		});
	} catch (cause) {
		logger.error('Groupes non écrits :', cause);
		throw error(500, 'Impossible d’enregistrer les groupes');
	}

	if (result.ok) {
		return Response.json({ success: true, groups: parsed.data.groups });
	}
	if ('startedCount' in result) {
		return Response.json(
			{ message: result.message, startedCount: result.startedCount },
			{ status: 409 }
		);
	}
	throw error(result.status, result.message);
};
