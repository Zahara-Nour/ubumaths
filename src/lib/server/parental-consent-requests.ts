/**
 * Demandes de consentement parental — côté serveur
 * ================================================
 *
 * L'adresse d'une demande accordée est celle où part le lien « Mot de passe oublié » d'un
 * enfant (R1). Changer l'adresse d'une demande en attente ne réécrit donc jamais la ligne :
 * le lien déjà parti à l'ancienne adresse l'accorderait à la nouvelle, que personne n'a
 * confirmée (contre-revue de la PR 3). L'ancienne demande est fermée, une nouvelle part.
 *
 * Le code du lien (`/consent/<code>`) n'est jamais gardé : la base n'en a que l'empreinte
 * SHA-256 (`consent_token_hash`), comme le carnet et les invitations (T52). Chaque envoi
 * fabrique donc un code neuf ; le lien du courriel précédent cesse de marcher.
 */

import { createHash, randomUUID } from 'node:crypto';
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

// Types

type ConsentStatus = Database['public']['Enums']['consent_status'];

/** `reuse` : même lien renvoyé · `replace` : ancienne fermée + nouvelle · `create` : nouvelle. */
export type ConsentRequestPlan = 'reuse' | 'replace' | 'create';

// Constantes

const logger = createServerLogger('server/parental-consent-requests');

// Functions

/** Empreinte du code d'un lien, telle que la cherchent `get_consent_info` et `grant_parental_consent`. */
export function consentTokenHash(token: string): string {
	return createHash('sha256').update(token).digest('hex');
}

/** Code neuf pour le lien envoyé au parent, et son empreinte, seule écrite en base. */
export function newConsentLink(): { token: string; hash: string } {
	const token = randomUUID();
	return { token, hash: consentTokenHash(token) };
}

/**
 * Renvoi d'une demande (`/api/consent/send-email`) : le même lien ne repart que vers la même
 * adresse. Une autre adresse sur une demande en attente → `replace`.
 */
export function consentRequestPlan(
	latest: { status: ConsentStatus; parent_email: string; expires_at: string } | null,
	parentEmail: string,
	now: Date = new Date()
): ConsentRequestPlan {
	if (!latest || latest.status !== 'pending' || new Date(latest.expires_at) < now) {
		return 'create';
	}
	return latest.parent_email === parentEmail ? 'reuse' : 'replace';
}

/**
 * Ferme une demande EN ATTENTE : statut `expired` ET échéance passée. `grant_parental_consent`
 * refuse l'un ou l'autre depuis la migration 20261222151115 (avant : l'échéance seule). Rend
 * `false` si la demande n'est pas (ou plus) en attente.
 *
 * Client SERVICE : l'appli ne modifie une demande que par le serveur, et la policy du prof ne
 * couvre pas un élève hors classe (T55). L'appelant a déjà vérifié l'accès à l'élève.
 */
export async function closePendingConsentRequest(
	service: SupabaseClient<Database>,
	requestId: string
): Promise<boolean> {
	const { data, error } = await service
		.from('parental_consents')
		.update({ status: 'expired', expires_at: new Date().toISOString() })
		.eq('id', requestId)
		.eq('status', 'pending')
		.select('id');
	if (error) {
		logger.error('Demande de consentement non fermée :', error.message);
		return false;
	}
	return data?.length === 1;
}
