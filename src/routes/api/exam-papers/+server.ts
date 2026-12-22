/**
 * /api/exam-papers — sujets d'examen (ADR 0058, PR 3)
 *
 * POST { source_type_id, year, month, centre, day, variant } — crée un sujet
 * depuis l'éditeur d'un exercice. Rend `{ paper, existed }` : un sujet déjà
 * enregistré (mêmes six champs, centre sans casse) est rendu tel quel, avec
 * `existed: true`, au lieu d'un refus.
 *
 * Prof ou admin (mêmes droits que la base : policy « Teachers and admins can
 * create exam papers »). Modifier ou supprimer un sujet : l'admin seul, pas ici.
 */
import type { RequestHandler } from './$types';
import { requireRoles } from '#lib/server/middleware/auth.ts';
import { createExamPaper, examPaperInputSchema } from '#lib/server/exam-papers.ts';

export const POST: RequestHandler = async ({ request, locals }) => {
	await requireRoles(locals, ['teacher', 'admin']);

	let raw: unknown;
	try {
		raw = await request.json();
	} catch {
		return Response.json({ error: 'Sujet invalide' }, { status: 400 });
	}
	const body = examPaperInputSchema.safeParse(raw);
	if (!body.success) return Response.json({ error: 'Sujet invalide' }, { status: 400 });

	const created = await createExamPaper(locals.supabase, body.data);
	if (!created.ok) return Response.json({ error: created.message }, { status: created.status });
	return Response.json(
		{ paper: created.paper, existed: created.existed },
		{ status: created.existed ? 200 : 201 }
	);
};
