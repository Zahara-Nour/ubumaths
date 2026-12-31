/**
 * GET /api/teacher/current-lesson
 *
 * Le cours particulier qui a lieu maintenant (heure de Paris), ou `null` : sa classe et ses heures.
 * Lu par les écrans qui cherchent « la classe en cours maintenant », avant l'emploi du temps.
 */

import { error, json } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { loadCurrentLesson } from '#lib/server/class-lessons.ts';
import { requireRoles } from '#lib/server/middleware/auth.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/teacher/current-lesson');

export const GET: RequestHandler = async ({ locals }) => {
	await requireRoles(locals, ['teacher', 'admin']);
	try {
		return json(
			{ lesson: await loadCurrentLesson(locals.supabase) },
			{ headers: { 'Cache-Control': 'private, no-store' } }
		);
	} catch (reason) {
		logger.error('Cours en cours illisible :', reason);
		throw error(500, 'Cours en cours illisible');
	}
};
