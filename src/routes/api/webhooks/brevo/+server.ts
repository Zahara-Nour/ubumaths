/**
 * POST /api/webhooks/brevo : retours de Brevo après l'envoi (écart L78)
 * =====================================================================
 * Rejet définitif d'une adresse de parent → adresse `invalid` ; signalement en
 * spam → courriels arrêtés (`src/lib/server/carnet/rejets.ts`).
 *
 * AUTH : `Authorization: Bearer <BREVO_WEBHOOK_SECRET>`, posé à la déclaration du
 * webhook dans Brevo. Sans la variable sur le serveur, la route est fermée (503).
 * Pas de session. Réponse sans détail sur les adresses : Brevo n'en a pas besoin.
 */

import { error, json } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { getEnv } from '#lib/server/env.ts';
import {
	applyBrevoEvents,
	brevoWebhookSchema,
	isBrevoWebhookToken
} from '#lib/server/carnet/rejets.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/webhooks/brevo/+server');

export const POST: RequestHandler = async ({ request }) => {
	const expected = getEnv().BREVO_WEBHOOK_SECRET;
	if (!expected) {
		logger.error('BREVO_WEBHOOK_SECRET absent : webhook fermé');
		throw error(503, 'Webhook indisponible : secret non configuré');
	}
	if (!isBrevoWebhookToken(request.headers.get('authorization'), expected)) {
		logger.warn('Webhook Brevo refusé : secret absent ou invalide');
		throw error(401, 'Jeton invalide');
	}

	let raw: unknown;
	try {
		raw = await request.json();
	} catch {
		throw error(400, 'Corps illisible');
	}
	const parsed = brevoWebhookSchema.safeParse(raw);
	if (!parsed.success) throw error(400, 'Événement mal formé');

	try {
		await applyBrevoEvents(parsed.data);
	} catch (err) {
		// Brevo réessaie sur une réponse 5xx. Message seul : jamais l'adresse.
		logger.error('Événements Brevo non appliqués', err instanceof Error ? err.message : 'inconnu');
		throw error(500, 'Erreur serveur');
	}
	return json({ ok: true });
};
