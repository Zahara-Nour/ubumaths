/**
 * API — état pour la classe des exercices Blocs cités par les travaux à faire.
 *
 * POST /api/teacher/journal/cited-blocks
 * { classId, exerciseIds } → { states: { "<exerciseId>": "open" | "closed" | "archived" | "unknown" } }
 *
 * L'éditeur du cahier de texte (mon-travail PR 4) montre, sous chaque ligne, si
 * chaque exercice Blocs cité est ouvert à la classe, et sinon propose « L'ouvrir à
 * la classe » (pas pour un exercice archivé). Rien n'est écrit. POST : la liste
 * peut être longue.
 *
 * Professeur ; exercices et affectations lus sous RLS.
 */

import type { RequestHandler } from './$types';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { citedBlocksSchema } from '#lib/server/validation/journal.ts';
import { readClassBlocklyStates } from '#lib/server/journal-homework-blockly.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/teacher/journal/cited-blocks/+server');

export const POST: RequestHandler = async ({ request, locals }) => {
	await requireRole(locals, 'teacher');

	let body: unknown;
	try {
		body = await request.json();
	} catch {
		return Response.json({ error: 'Corps de requête invalide' }, { status: 400 });
	}
	const parsed = citedBlocksSchema.safeParse(body);
	if (!parsed.success) {
		return Response.json({ error: parsed.error.issues[0].message }, { status: 400 });
	}

	try {
		const states = await readClassBlocklyStates(
			locals.supabase,
			parsed.data.classId,
			parsed.data.exerciseIds
		);
		return Response.json({ states });
	} catch (e) {
		logger.error('[cahier] état des exercices Blocs cités illisible :', e);
		return Response.json({ error: 'État illisible' }, { status: 500 });
	}
};
