/**
 * GET /api/classes/[classId]/groups
 * =================================
 *
 * Les groupes de référence de la classe (ADR 0054), pour les recopier dans une distribution
 * (« Différencier par groupes »). Professeur ou admin seulement ; seuls les élèves actifs sont
 * rendus (`loadClassGroups`).
 */

import { error } from '@sveltejs/kit';
import { z } from 'zod';
import type { RequestHandler } from './$types';
import { requireRoles } from '#lib/server/middleware/auth.ts';
import { loadClassGroups } from '#lib/server/class-groups.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/classes/[classId]/groups/+server');

const paramsSchema = z.object({ classId: z.string().uuid('Identifiant de classe invalide') });

export const GET: RequestHandler = async ({ locals, params }) => {
	await requireRoles(locals, ['teacher', 'admin']);
	const parsed = paramsSchema.safeParse(params);
	if (!parsed.success) throw error(400, parsed.error.issues[0].message);

	try {
		const byClass = await loadClassGroups(locals.supabase, [parsed.data.classId]);
		return Response.json({ groups: byClass[parsed.data.classId] ?? [] });
	} catch (cause) {
		logger.error('Groupes de la classe illisibles :', cause);
		throw error(500, 'Impossible de charger les groupes de la classe');
	}
};
