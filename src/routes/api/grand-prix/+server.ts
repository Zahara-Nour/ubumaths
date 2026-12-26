/**
 * POST /api/grand-prix — lancer un Grand Prix (prof) — ADR 0051, 0052.
 *
 * Corps (Zod) : { seriesId OU items (composition du panier, non enregistrée), classId,
 * format: 'teams' | 'solo', teamCount (2-6, écuries), length: 'short' | 'normal' | 'long' }.
 * Réponse : { raceId, joinCode, existing } ; `existing` : la classe avait déjà
 * une course non finie, c'est elle (rien n'est créé).
 * Erreurs : 400 (dont série ET panier, ou aucun), 403 (pas prof), 404 (classe, série),
 * 409 (série ou panier sans question corrigeable), 429.
 */
import type { RequestHandler } from './$types';
import { json } from '@sveltejs/kit';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { rateLimit } from '#lib/server/middleware/rateLimit.ts';
import { launchRaceSchema } from '#lib/server/validation/grand-prix.ts';
import { launchRace, type LaunchInput } from '#lib/server/grand-prix/race.ts';
import { raceActors, raceErrorResponse } from '#lib/server/grand-prix/http.ts';

export const POST: RequestHandler = async ({ locals, request }) => {
	const { user, profile } = await requireRole(locals, 'teacher');
	// Tirer et générer les questions coûte
	await rateLimit(`grand-prix-launch:${user.id}`, 10, 60_000);

	const body: unknown = await request.json().catch(() => null);
	const validation = launchRaceSchema.safeParse(body);
	if (!validation.success) {
		return json({ error: validation.error.issues[0].message }, { status: 400 });
	}

	// Série enregistrée ou panier : le schéma garantit exactement l'un des deux
	const { seriesId, items, ...options } = validation.data;
	let input: LaunchInput | null = null;
	if (items) input = { ...options, items };
	else if (seriesId) input = { ...options, seriesId };
	if (!input)
		return json(
			{ error: 'Lancer depuis une série ou depuis ma série : l’une des deux' },
			{ status: 400 }
		);

	try {
		return json(
			await launchRace(raceActors(locals, { userId: user.id, role: profile.role }), input)
		);
	} catch (e) {
		return raceErrorResponse(e);
	}
};
