/**
 * GET/POST /api/student/buddy
 * ============================
 *
 * GET: Fetch the student's buddy state
 * POST: Choose the buddy (quiz, or the dashboard reminder) : creates it, or replaces the
 *       palotin drawn at random at account creation while not yet chosen
 *
 * AUTH: Student only
 */

import { error } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { getStudentBuddy, chooseStudentPalotin } from '#lib/server/buddy-queries.ts';
import { chooseBuddySchema } from '#lib/server/validation/buddy.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/student/buddy/+server');

export const GET: RequestHandler = async ({ locals }) => {
	const { user } = await requireRole(locals, 'student');

	try {
		const buddy = await getStudentBuddy(locals.supabase, user.id);
		return Response.json({ buddy });
	} catch (err) {
		logger.error('❌ [API] GET /api/student/buddy:', err);
		throw error(500, 'Erreur lors de la recuperation du buddy');
	}
};

export const POST: RequestHandler = async ({ locals, request }) => {
	const { user } = await requireRole(locals, 'student');

	// Validate body
	let body: unknown;
	try {
		body = await request.json();
	} catch {
		throw error(400, 'Corps de requete invalide (JSON attendu)');
	}

	const validation = chooseBuddySchema.safeParse(body);
	if (!validation.success) {
		throw error(400, validation.error.issues[0].message);
	}

	const { palotinType } = validation.data;

	try {
		// Écriture au client service, identité de la session. Un Palotin tiré au hasard et pas
		// encore choisi est remplacé, gratuitement (chantier `palotin-par-defaut`).
		const result = await chooseStudentPalotin(user.id, palotinType);
		if (result.status === 'already') throw error(409, 'Un Palotin a deja ete choisi');
		if (result.status === 'conflict') throw error(409, 'Choix en cours ailleurs, reessayer');
		return Response.json(
			{ buddy: result.buddy },
			{ status: result.status === 'created' ? 201 : 200 }
		);
	} catch (err) {
		if (err && typeof err === 'object' && 'status' in err) throw err;
		logger.error('❌ [API] POST /api/student/buddy:', err);
		throw error(500, 'Erreur lors de la creation du buddy');
	}
};
