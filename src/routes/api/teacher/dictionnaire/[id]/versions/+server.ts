/**
 * GET /api/teacher/dictionnaire/[id]/versions — les versions précédentes d'une
 * entrée (date, auteur de la modification), prof seulement (ADR 0022, écart D43).
 */

import { error } from '@sveltejs/kit';
import { z } from 'zod';
import type { RequestHandler } from './$types';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { loadVersions } from '#lib/server/dictionary/editor.ts';

export const GET: RequestHandler = async ({ locals, params }) => {
	await requireRole(locals, 'teacher');
	const supabase = locals.supabase;
	if (!z.string().uuid().safeParse(params.id).success) throw error(400, 'Identifiant invalide');
	return Response.json(await loadVersions(supabase, params.id));
};
