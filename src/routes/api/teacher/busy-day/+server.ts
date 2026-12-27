/**
 * GET /api/teacher/busy-day?date=AAAA-MM-JJ
 *
 * La journée du professeur connecté : ses cours particuliers et les heures prises dans SES
 * agendas personnels. Des heures seulement, jamais un titre ni un lien (S6).
 */

import { error, json } from '@sveltejs/kit';
import { z } from 'zod';
import type { RequestHandler } from './$types';
import { loadBusyDay } from '#lib/server/busy-calendars.ts';
import { dateSchema } from '#lib/server/class-lessons.ts';
import { requireRoles } from '#lib/server/middleware/auth.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/teacher/busy-day');

const querySchema = z.object({ date: dateSchema });

export const GET: RequestHandler = async ({ locals, url }) => {
	const { user } = await requireRoles(locals, ['teacher', 'admin']);
	const query = querySchema.safeParse({ date: url.searchParams.get('date') });
	if (!query.success) throw error(400, 'Date invalide');
	try {
		return json(await loadBusyDay(locals.supabase, user.id, query.data.date), {
			headers: { 'Cache-Control': 'private, no-store' }
		});
	} catch (reason) {
		logger.error('Journée illisible :', reason);
		throw error(500, 'Journée illisible');
	}
};
