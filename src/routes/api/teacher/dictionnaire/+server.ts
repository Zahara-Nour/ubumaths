/**
 * /api/teacher/dictionnaire — le dictionnaire vu par le prof (ADR 0022)
 *
 * - GET : toutes les entrées, masquées comprises.
 * - POST : ajouter une entrée. Refus de cohérence → 400 avec les messages en
 *   français, rien n'est écrit.
 *
 * Prof seulement, avec son propre client, sans élévation (écart D43) : `requireRole`.
 */

import { error } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { dictionaryEntryInputSchema } from '#lib/dictionary/entry-schema.ts';
import { createEntry, inputProblem, loadEditorDictionary } from '#lib/server/dictionary/editor.ts';

export const GET: RequestHandler = async ({ locals }) => {
	await requireRole(locals, 'teacher');
	const supabase = locals.supabase;
	return Response.json(await loadEditorDictionary(supabase));
};

export const POST: RequestHandler = async ({ locals, request }) => {
	await requireRole(locals, 'teacher');
	const supabase = locals.supabase;
	const parsed = dictionaryEntryInputSchema.safeParse(await request.json().catch(() => null));
	if (!parsed.success) throw error(400, inputProblem(parsed.error));

	const result = await createEntry(supabase, parsed.data);
	if (!result.ok) {
		return Response.json(
			{ message: result.problems.join('\n'), problems: result.problems },
			{ status: result.status }
		);
	}
	return Response.json(result.row, { status: 201 });
};
