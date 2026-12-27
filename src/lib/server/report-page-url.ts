/**
 * Adresse de la page d'un signalement, sans ses secrets
 * =====================================================
 *
 * ⚠️ Liste BLANCHE : seuls les réglages d'affichage connus gardent leur valeur. Tout autre
 * paramètre est masqué, car il peut porter un jeton (`/auth/reset-password/parent?u=…&t=…` ouvre
 * le compte d'un enfant), l'objet d'un message privé (`subject`) ou un nom cherché (`q`). Un
 * paramètre ajouté demain est masqué d'office. Le nom du paramètre reste : il aide à comprendre.
 */

import { redactSecretUrl } from '#lib/utils/analytics-redact.ts';

// Constantes
const DISPLAY_PARAMS: ReadonlySet<string> = new Set([
	'categories',
	'chapitre',
	'corrections',
	'graine',
	'grades',
	'inferieurs',
	'kinds',
	'limit',
	'mode',
	'niveau',
	'notion',
	'offset',
	'onglet',
	'order',
	'page',
	'point',
	'sort',
	'sortBy',
	'states',
	'status',
	'tab',
	'time',
	'variation',
	'vue'
]);
const MASK = 'masque';
const MAX_LENGTH = 500;

// Functions

/** Les paramètres d'une adresse, valeurs masquées sauf les réglages d'affichage connus. */
export function maskedSearchParams(searchParams: URLSearchParams): URLSearchParams {
	const params = new URLSearchParams();
	for (const [name, value] of searchParams) {
		params.append(name, DISPLAY_PARAMS.has(name) ? value : MASK);
	}
	return params;
}

export function reportPageUrl(raw: string | undefined): string | undefined {
	if (!raw) return undefined;
	let url: URL;
	try {
		url = new URL(raw);
	} catch {
		return undefined;
	}
	if (url.protocol !== 'https:' && url.protocol !== 'http:') return undefined;

	const params = maskedSearchParams(url.searchParams);
	const search = params.size > 0 ? `?${params}` : '';
	return `${redactSecretUrl(`${url.origin}${url.pathname}`)}${search}`.slice(0, MAX_LENGTH);
}
