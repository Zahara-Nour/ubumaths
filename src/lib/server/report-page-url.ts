/**
 * Adresse de la page d'un signalement, sans ses secrets
 * =====================================================
 *
 * Les paramètres utiles (`?onglet=2`, une graine) restent ; les codes d'accès, le fragment et
 * les jetons des liens personnels sont masqués. Coupée ensuite : une adresse trop longue
 * (l'Atelier y range son état) ne doit pas faire refuser le signalement.
 */

import { redactSecretUrl } from '#lib/utils/analytics-redact.ts';

// Constantes
const SECRET_PARAM = /token|key|secret|password|auth|session|code|state|email/i;
const MAX_LENGTH = 500;

// Functions
export function reportPageUrl(raw: string | undefined): string | undefined {
	if (!raw) return undefined;
	let url: URL;
	try {
		url = new URL(raw);
	} catch {
		return undefined;
	}
	for (const name of [...url.searchParams.keys()]) {
		if (SECRET_PARAM.test(name)) url.searchParams.set(name, 'masque');
	}
	return redactSecretUrl(`${url.origin}${url.pathname}${url.search}`).slice(0, MAX_LENGTH);
}
