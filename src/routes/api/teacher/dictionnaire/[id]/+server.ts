/**
 * PATCH /api/teacher/dictionnaire/[id] — modifier une entrée, la masquer ou la
 * réafficher (ADR 0022). Pas de suppression : une entrée se masque.
 *
 * Refus de cohérence → 400 avec les messages en français, rien n'est écrit.
 * Prof seulement, avec son propre client, sans élévation (écart D43) : `requireRole`.
 */

import { error } from '@sveltejs/kit';
import { z } from 'zod';
import type { RequestHandler } from './$types';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { dictionaryEntryInputSchema } from '#lib/dictionary/entry-schema.ts';
import { inputProblem, updateEntry } from '#lib/server/dictionary/editor.ts';

const patchSchema = z
	.object({ entry: dictionaryEntryInputSchema.optional(), hidden: z.boolean().optional() })
	.strict()
	.refine((body) => body.entry !== undefined || body.hidden !== undefined, 'Rien à modifier');

export const PATCH: RequestHandler = async ({ locals, params, request }) => {
	await requireRole(locals, 'teacher');
	const supabase = locals.supabase;
	if (!z.string().uuid().safeParse(params.id).success) throw error(400, 'Identifiant invalide');
	const parsed = patchSchema.safeParse(await request.json().catch(() => null));
	if (!parsed.success) throw error(400, inputProblem(parsed.error));

	const result = await updateEntry(supabase, params.id, parsed.data);
	if (!result.ok) {
		return Response.json(
			{ message: result.problems.join('\n'), problems: result.problems },
			{ status: result.status }
		);
	}
	return Response.json(result.row);
};
