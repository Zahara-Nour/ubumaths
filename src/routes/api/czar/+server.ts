/**
 * POST /api/czar — lancer une Bataille contre le Czar (prof) — ADR 0056.
 *
 * Corps (Zod) : { seriesId OU items (composition du panier, non enregistrée), classId,
 * length: 'short' | 'normal' | 'long', minutes: 5 | 8 | 12 }.
 * Réponse : { battleId, joinCode, existing } ; `existing` : la classe avait déjà
 * une bataille non finie, c'est elle (rien n'est créé).
 * Erreurs : 400 (dont série ET panier, ou aucun), 403 (pas prof), 404 (classe, série),
 * 409 (série ou panier sans question corrigeable ; Grand Prix ouvert dans la classe :
 * `openGame: { kind: 'grand_prix', id }` joint), 429.
 */
import type { RequestHandler } from './$types';
import { json } from '@sveltejs/kit';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { rateLimit } from '#lib/server/middleware/rateLimit.ts';
import { launchBattleSchema } from '#lib/server/validation/czar.ts';
import { launchBattle, type LaunchBattleInput } from '#lib/server/czar/battle.ts';
import type { CzarDurationMinutes } from '#lib/czar/rules.ts';
import { czarActors, czarErrorResponse } from '#lib/server/czar/http.ts';

export const POST: RequestHandler = async ({ locals, request }) => {
	const { user, profile } = await requireRole(locals, 'teacher');
	// Tirer et générer les questions coûte
	await rateLimit(`czar-launch:${user.id}`, 10, 60_000);

	const body: unknown = await request.json().catch(() => null);
	const validation = launchBattleSchema.safeParse(body);
	if (!validation.success) {
		return json({ error: validation.error.issues[0].message }, { status: 400 });
	}

	// Série enregistrée ou panier : le schéma garantit exactement l'un des deux
	const { seriesId, items, minutes, ...rest } = validation.data;
	const options = { ...rest, minutes: minutes as CzarDurationMinutes };
	let input: LaunchBattleInput | null = null;
	if (items) input = { ...options, items };
	else if (seriesId) input = { ...options, seriesId };
	if (!input)
		return json(
			{ error: 'Lancer depuis une série ou depuis ma série : l’une des deux' },
			{ status: 400 }
		);

	try {
		return json(
			await launchBattle(czarActors(locals, { userId: user.id, role: profile.role }), input)
		);
	} catch (e) {
		return czarErrorResponse(e);
	}
};
