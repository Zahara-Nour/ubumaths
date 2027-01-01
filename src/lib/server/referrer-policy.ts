/**
 * En-tête Referrer-Policy (hooks.server.ts)
 * ==========================================
 *
 * - Le site : `strict-origin-when-cross-origin` (l'adresse complète vers le site
 *   lui-même, l'origine seule vers les autres).
 * - Les pages dont l'adresse porte un jeton (carnet de liaison, invitation,
 *   cours particulier, adresse de l'élève, cahier, consentement parental) :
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
	'/(public)/auth/register/invitation/[token]',
	'/(public)/auth/confirm-email/[token]',
	// Ajoutées à la demande de David (2026-12-05, suite de L148). Pas `/l/[code]` :
	// le lien court d'un QR code mène à une page publique, son code n'est pas secret.
	'/(public)/cours/[token]',
	'/(public)/cours/[token]/fiche/[id]',
	'/(public)/cours/[token]/document/[id]',
	'/(public)/cours/[token]/serie/[id]',
	'/(public)/cahier/[token]',
	'/(public)/cahier/[token]/fiche/[id]',
	'/(public)/consent/[token]',
	'/(public)/agenda/[token]'
]);

/**
 * Valeur de l'en-tête Referrer-Policy pour une route.
 * `routeId` vaut `null` quand SvelteKit n'a trouvé aucune route (404).
 */
export function referrerPolicyFor(routeId: string | null): string {
	return routeId !== null && TOKEN_ROUTE_IDS.has(routeId) ? TOKEN_PAGE_POLICY : SITE_POLICY;
}
