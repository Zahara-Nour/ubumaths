/**
 * Carnet de liaison — rejets signalés par Brevo après l'envoi (écart L78)
 * =======================================================================
 *
 * Brevo accepte un courriel, puis apprend que la boîte n'existe pas : il appelle
 * `POST /api/webhooks/brevo`. Sans ce retour, l'adresse restait « confirmée » et
 * les courriels suivants se perdaient sans que le professeur le sache.
 *
 * - `hard_bounce`, `invalid_email` : les adresses de parents qui ont cette
 *   empreinte (en attente ou confirmées) passent `invalid` ; le professeur lit
 *   « Adresse rejetée par la messagerie », la place se libère (A3).
 * - `spam` : comme « Ne plus recevoir » (`emails_stopped_at`), adresses confirmées.
 * - Tout autre événement, toute adresse inconnue (courriel d'inscription, de
 *   professeur…) : rien.
 *
 * Le lien actif du parent reste valable (décision du 2026-11-28). L'adresse reçue
 * n'est ni stockée ni journalisée : seule son empreinte sert à chercher.
 */

import { createHash, timingSafeEqual } from 'node:crypto';
import { z } from 'zod';
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import { createServiceRoleClient } from '#lib/server/serviceRoleClient.ts';
import { createServerLogger } from '#lib/utils/logger.ts';
import { hashParentEmail, parentEmailSchema } from './envois';

// Types

type SB = SupabaseClient<Database>;

export interface BrevoEventsReport {
	invalid: number;
	stopped: number;
}

// Constantes

const logger = createServerLogger('server/carnet/rejets');

/** Rejets définitifs : la boîte n'existe pas ou l'adresse est mal formée. */
const INVALID_EVENTS = new Set(['hard_bounce', 'invalid_email']);
const SPAM_EVENT = 'spam';

/** Événements lus par lot au plus (Brevo en envoie un par appel, ou un lot). */
export const MAX_EVENTS = 100;

const brevoEventSchema = z.object({
	event: z.string().max(64),
	email: z.string().max(320).nullish()
});

/**
 * Dans un lot, une entrée illisible est ignorée au lieu de faire rejeter le lot
 * entier : Brevo renverrait le même corps, et les vrais rejets du lot seraient perdus.
 */
const batchEntrySchema = brevoEventSchema.catch({ event: '', email: undefined });

/** Corps d'un appel de Brevo : un événement, ou un lot d'événements. */
export const brevoWebhookSchema = z.union([
	brevoEventSchema,
	z.array(batchEntrySchema).max(MAX_EVENTS)
]);

export type BrevoWebhookBody = z.infer<typeof brevoWebhookSchema>;

// Functions

/**
 * Vrai si l'en-tête `Authorization` porte le secret du webhook. Comparaison sur
 * des empreintes de même longueur, en temps constant.
 */
export function isBrevoWebhookToken(authorization: string | null, expected: string): boolean {
	const match = /^Bearer\s+(\S+)$/i.exec(authorization ?? '');
	if (!match) return false;
	const digest = (text: string) => createHash('sha256').update(text, 'utf8').digest();
	return timingSafeEqual(digest(match[1]), digest(expected));
}

/** Empreinte de l'adresse d'un événement, `null` si elle n'en est pas une. */
function eventEmailHash(email: string | null | undefined): string | null {
	const parsed = parentEmailSchema.safeParse(email);
	return parsed.success ? hashParentEmail(parsed.data) : null;
}

/**
 * Applique les événements de Brevo aux adresses de parents. Rend le nombre
 * d'adresses marquées ; lève une erreur si la base échoue (Brevo réessaie).
 */
export async function applyBrevoEvents(
	body: BrevoWebhookBody,
	service: SB = createServiceRoleClient()
): Promise<BrevoEventsReport> {
	const events = Array.isArray(body) ? body : [body];
	const report: BrevoEventsReport = { invalid: 0, stopped: 0 };

	for (const item of events) {
		const isInvalid = INVALID_EVENTS.has(item.event);
		if (!isInvalid && item.event !== SPAM_EVENT) continue;
		const emailHash = eventEmailHash(item.email);
		if (!emailHash) continue;

		if (isInvalid) {
			const { data, error } = await service
				.from('parent_contacts')
				.update({ status: 'invalid' })
				.eq('email_hash', emailHash)
				.in('status', ['pending', 'confirmed'])
				.select('id');
			if (error) {
				logger.error('[parent_contacts] rejet définitif', error.code ?? error.message);
				throw new Error('Rejet non enregistré');
			}
			report.invalid += data?.length ?? 0;
		} else {
			const { data, error } = await service
				.from('parent_contacts')
				.update({ emails_stopped_at: new Date().toISOString() })
				.eq('email_hash', emailHash)
				.eq('status', 'confirmed')
				.is('emails_stopped_at', null)
				.select('id');
			if (error) {
				logger.error('[parent_contacts] signalement en spam', error.code ?? error.message);
				throw new Error('Signalement non enregistré');
			}
			report.stopped += data?.length ?? 0;
		}
	}

	return report;
}
