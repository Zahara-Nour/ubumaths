/**
 * /api/exercises/[id]/notions — ranger un exercice sur ses notions (écart D41)
 *
 * POST   { node_id }        — ajoute une notion (la première devient principale)
 * PATCH  { node_id }        — fait de cette notion la principale
 * DELETE ?node_id=<uuid>    — retire une notion (refusé si un point coché en dépend)
 *
 * Chaque réponse rend `{ notions }`, la liste à jour. Prof auteur de l'exercice
 * seulement (mêmes droits que la base : policies « prof ET auteur »).
 */
import { z } from 'zod';
import type { RequestHandler } from './$types';
import { requireRole } from '#lib/server/middleware/auth.ts';
import {
	addExerciseNotion,
	removeExerciseNotion,
	setPrimaryExerciseNotion,
	type NotionChange
} from '#lib/server/exercise-notions.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

// ============================================================================
// Constantes
// ============================================================================

const exerciseIdSchema = z.string().uuid();
const nodeBodySchema = z.object({ node_id: z.string().uuid() }).strict();

const logger = createServerLogger('api/exercises/[id]/notions/+server');

// ============================================================================
// Fonctions
// ============================================================================

type Guard = { ok: true; exerciseId: string } | { ok: false; response: Response };

/** Prof connecté, identifiant valide, auteur de l'exercice. */
async function guard(locals: App.Locals, rawId: string): Promise<Guard> {
	const { user } = await requireRole(locals, 'teacher');
	const id = exerciseIdSchema.safeParse(rawId);
	if (!id.success) {
		return {
			ok: false,
			response: Response.json({ error: 'Identifiant invalide' }, { status: 400 })
		};
	}
	const { data, error } = await locals.supabase
		.from('exercises')
		.select('created_by')
		.eq('id', id.data)
		.maybeSingle();
	if (error) {
		logger.error('[notions] exercice illisible :', error);
		return { ok: false, response: Response.json({ error: 'Erreur serveur' }, { status: 500 }) };
	}
	if (!data) {
		return {
			ok: false,
			response: Response.json({ error: 'Exercice introuvable' }, { status: 404 })
		};
	}
	if (data.created_by !== user.id) {
		return {
			ok: false,
			response: Response.json(
				{ error: 'Seul l’auteur de l’exercice peut le ranger' },
				{ status: 403 }
			)
		};
	}
	return { ok: true, exerciseId: id.data };
}

async function nodeIdOfBody(request: Request): Promise<string | null> {
	let body: unknown;
	try {
		body = await request.json();
	} catch {
		return null;
	}
	const parsed = nodeBodySchema.safeParse(body);
	return parsed.success ? parsed.data.node_id : null;
}

function respond(change: NotionChange): Response {
	if (change.ok) return Response.json({ notions: change.notions });
	return Response.json({ error: change.message }, { status: change.status });
}

const BAD_NODE = () => Response.json({ error: 'Notion invalide' }, { status: 400 });

// ============================================================================
// Routes
// ============================================================================

export const POST: RequestHandler = async ({ params, request, locals }) => {
	const checked = await guard(locals, params.id);
	if (!checked.ok) return checked.response;
	const nodeId = await nodeIdOfBody(request);
	if (!nodeId) return BAD_NODE();
	return respond(await addExerciseNotion(locals.supabase, checked.exerciseId, nodeId));
};

export const PATCH: RequestHandler = async ({ params, request, locals }) => {
	const checked = await guard(locals, params.id);
	if (!checked.ok) return checked.response;
	const nodeId = await nodeIdOfBody(request);
	if (!nodeId) return BAD_NODE();
	return respond(await setPrimaryExerciseNotion(locals.supabase, checked.exerciseId, nodeId));
};

export const DELETE: RequestHandler = async ({ params, url, locals }) => {
	const checked = await guard(locals, params.id);
	if (!checked.ok) return checked.response;
	const nodeId = z.string().uuid().safeParse(url.searchParams.get('node_id'));
	if (!nodeId.success) return BAD_NODE();
	return respond(await removeExerciseNotion(locals.supabase, checked.exerciseId, nodeId.data));
};
