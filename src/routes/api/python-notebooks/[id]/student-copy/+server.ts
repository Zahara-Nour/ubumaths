/**
 * API Route: POST /api/python-notebooks/[id]/student-copy
 *
 * V265 (décisions de David, 2026-12-18) : la copie de l'élève d'un carnet
 * assigné non verrouillé, créée la première fois, retrouvée ensuite. Appelée
 * par la page `/python-notebook/[id]` quand l'élève n'a pas encore de copie :
 * la création passe par un POST, jamais par le `load` de la page, qui tourne
 * aussi au simple survol d'un lien (préchargement SvelteKit).
 *
 * Réponse : `{ kind: 'copy', id }` ou `{ kind: 'limit' }` (50 carnets).
 * Pas de corps. Aucun droit nouveau : l'insertion passe par le client de
 * l'élève, sous la RLS d'insertion de ses propres carnets.
 */

import { error } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { requireAuth } from '#lib/server/middleware/auth.ts';
import { validateUuidParam } from '#lib/server/validation/params.ts';
import {
	findOrCreateStudentCopy,
	readAssignmentAccess,
	type StudentCopyResult
} from '#lib/server/python/notebook-student-copy.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/python-notebooks/[id]/student-copy/+server');

export const POST: RequestHandler = async ({ locals, params }) => {
	const notebookId = validateUuidParam(params.id);
	const { user, profile } = await requireAuth(locals);

	if (profile.role !== 'student') {
		throw error(403, 'Réservé aux élèves');
	}

	// Carnet d'origine — la RLS ne le rend que s'il est lisible par l'élève.
	const { data: origin, error: originError } = await locals.supabase
		.from('python_notebooks')
		.select('id, title, description, content, author_id')
		.eq('id', notebookId)
		.maybeSingle();

	if (originError) {
		logger.error('Lecture du carnet d’origine impossible :', originError);
		throw error(500, 'Impossible d’ouvrir ta copie de ce carnet');
	}
	if (!origin) throw error(404, 'Carnet introuvable');
	if (origin.author_id === user.id) throw error(400, 'Ce carnet est déjà le tien');

	let access;
	try {
		access = await readAssignmentAccess(locals.supabase, notebookId);
	} catch (accessError) {
		logger.error('Contrôle d’accès impossible :', accessError);
		throw error(500, 'Impossible de vérifier l’accès');
	}
	if (!access.assigned) throw error(403, 'Ce carnet ne t’est pas assigné');
	if (access.readonly) throw error(403, 'Ce carnet est en lecture seule');

	let result: StudentCopyResult;
	try {
		result = await findOrCreateStudentCopy(locals.supabase, user.id, origin);
	} catch (copyError) {
		logger.error('Copie de l’élève impossible :', copyError);
		throw error(500, 'Impossible d’ouvrir ta copie de ce carnet');
	}

	return Response.json(result);
};
