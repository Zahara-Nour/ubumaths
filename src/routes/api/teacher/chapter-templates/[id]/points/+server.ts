/**
 * API Route: /api/teacher/chapter-templates/[id]/points
 * GET    - Points du programme reliés au modèle
 * POST   - Relie un point au modèle ({ point_id }) ; relier deux fois ne change rien
 * DELETE - Retire un point du modèle (?point_id=)
 *
 * Le balisage d'un modèle par les points qu'il traite (ADR 0055). Il ne coche
 * rien dans le suivi du programme d'une classe. Seul l'auteur du modèle y touche
 * (la policy de `chapter_template_points` est la garde réelle). Comme pour tout
 * le contenu d'un modèle (`requireOwnedTemplate`), l'admin n'a pas d'écran ici :
 * sa policy sert aux écritures par la base (migrations, éditeur SQL).
 */

import { error } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { requireOwnedTemplate } from '#lib/server/template-guard.ts';
import { templatePointSchema } from '#lib/server/validation/chapter-templates.ts';
import { readPointStatus } from '#lib/server/curriculum-point-status.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

// Constantes
const logger = createServerLogger('api/teacher/chapter-templates/[id]/points');

// Functions
function parsePointId(raw: unknown): string {
	const parsed = templatePointSchema.safeParse(raw);
	if (!parsed.success) {
		throw error(400, `Validation échouée : ${parsed.error.issues[0].message}`);
	}
	return parsed.data.point_id;
}

export const GET: RequestHandler = async ({ locals, params }) => {
	const { user } = await requireRole(locals, 'teacher');
	const templateId = await requireOwnedTemplate(params.id, user.id, locals.supabase);

	const { data, error: readError } = await locals.supabase
		.from('chapter_template_points')
		.select('point_id')
		.eq('template_id', templateId);
	if (readError) {
		logger.error('Lecture des points impossible :', readError);
		throw error(500, 'Impossible de lire les points du modèle');
	}

	return Response.json({ points: data ?? [] });
};

export const POST: RequestHandler = async ({ locals, params, request }) => {
	const { user } = await requireRole(locals, 'teacher');
	const templateId = await requireOwnedTemplate(params.id, user.id, locals.supabase);

	let body: unknown;
	try {
		body = await request.json();
	} catch {
		throw error(400, 'Corps de requête invalide');
	}
	const pointId = parsePointId(body);

	// Un point archivé ne s'ajoute plus ; le retirer reste permis (DELETE).
	let status: Awaited<ReturnType<typeof readPointStatus>>;
	try {
		status = await readPointStatus(locals.supabase, pointId);
	} catch (e) {
		logger.error('Lecture du point impossible :', e);
		throw error(500, 'Erreur serveur');
	}
	if (status === 'introuvable') {
		return Response.json({ error: 'Point du programme introuvable' }, { status: 400 });
	}
	if (status === 'archive') {
		return Response.json({ error: 'Point archivé' }, { status: 400 });
	}

	const { error: insertError } = await locals.supabase
		.from('chapter_template_points')
		.insert({ template_id: templateId, point_id: pointId });
	if (insertError) {
		// 23505 : déjà relié, l'état voulu est atteint.
		if (insertError.code === '23505') {
			return Response.json({ success: true, alreadyLinked: true });
		}
		logger.error('Lien impossible :', insertError);
		throw error(500, 'Impossible de relier le point');
	}

	return Response.json({ success: true }, { status: 201 });
};

export const DELETE: RequestHandler = async ({ locals, params, url }) => {
	const { user } = await requireRole(locals, 'teacher');
	const templateId = await requireOwnedTemplate(params.id, user.id, locals.supabase);
	const pointId = parsePointId({ point_id: url.searchParams.get('point_id') });

	// La RLS refuse en silence : on compte les lignes rendues.
	const { data, error: deleteError } = await locals.supabase
		.from('chapter_template_points')
		.delete()
		.eq('template_id', templateId)
		.eq('point_id', pointId)
		.select('point_id');
	if (deleteError) {
		logger.error('Retrait impossible :', deleteError);
		throw error(500, 'Impossible de retirer le point');
	}
	// Rien retiré : le lien n'existait déjà plus (autre onglet). L'état voulu est
	// atteint ; un 404 se confondrait avec « modèle introuvable ».
	return Response.json({ success: true, removed: (data ?? []).length > 0 });
};
