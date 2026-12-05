/**
 * En-tête Referrer-Policy (hooks.server.ts)
 * ==========================================
 *
 * - Le site : `strict-origin-when-cross-origin` (l'adresse complète vers le site
 *   lui-même, l'origine seule vers les autres).
 * - Les pages dont l'adresse porte un jeton (carnet de liaison, invitation) :
 *   `strict-origin`, l'origine seule partout. Leur balise
 *   `<meta name="referrer" content="strict-origin">` ne suffit pas : ce qui la
 *   précède dans le `<head>` (icônes de `app.html`, feuilles CSS préchargées)
 *   peut partir avant elle avec l'adresse complète, jeton compris (écart L148).
 *   L'en-tête vaut dès le premier octet. Pas `no-referrer` : un formulaire envoyé avant le JavaScript
 *   serait refusé par la garde d'origine (écart E98).
 *
 * @module server/referrer-policy
 */

const SITE_POLICY = 'strict-origin-when-cross-origin';
const TOKEN_PAGE_POLICY = 'strict-origin';

/**
 * Routes dont l'adresse porte un jeton (identifiants de route SvelteKit). ⚠️ Un
 * dossier renommé sous `src/routes` retire la protection sans erreur : le test
 * vérifie que chaque dossier existe.
 */
export const TOKEN_ROUTE_IDS: ReadonlySet<string> = new Set([
	'/(public)/carnet/[token]',
	'/(public)/carnet/confirmer/[token]',
	'/(public)/auth/register/invitation/[token]'
]);

/**
 * Valeur de l'en-tête Referrer-Policy pour une route.
 * `routeId` vaut `null` quand SvelteKit n'a trouvé aucune route (404).
 */
export function referrerPolicyFor(routeId: string | null): string {
	return routeId !== null && TOKEN_ROUTE_IDS.has(routeId) ? TOKEN_PAGE_POLICY : SITE_POLICY;
}
