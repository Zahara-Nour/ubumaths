/**
 * POST /api/grand-prix — lancer un Grand Prix (prof) — ADR 0051, 0052.
 *
 * Corps (Zod) : { seriesId, classId, format: 'teams' | 'solo', teamCount (2-6,
 * écuries), length: 'short' | 'normal' | 'long' }.
 * Réponse : { raceId, joinCode, existing } ; `existing` : la classe avait déjà
 * une course non finie, c'est elle (rien n'est créé).
 * Erreurs : 400, 403 (pas prof), 404 (classe, série), 409 (série sans question
 * corrigeable), 429.
 */
import type { RequestHandler } from './$types';
import { json } from '@sveltejs/kit';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { rateLimit } from '#lib/server/middleware/rateLimit.ts';
import { launchRaceSchema } from '#lib/server/validation/grand-prix.ts';
import { launchRace } from '#lib/server/grand-prix/race.ts';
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

	try {
		return json(
			await launchRace(raceActors(locals, { userId: user.id, role: profile.role }), validation.data)
		);
	} catch (e) {
		return raceErrorResponse(e);
	}
};
