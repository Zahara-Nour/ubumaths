/**
 * Chargement de l'utilisateur et de son profil
 * ============================================
 *
 * Place `locals.user` et `locals.profile` pour toute la requête (layouts, pages, API).
 *
 * Trois issues, à ne jamais confondre :
 * - profil trouvé → la requête continue ;
 * - profil ABSENT (la base a répondu, aucune ligne) → déconnexion et page de connexion ;
 * - base ou serveur d'authentification INDISPONIBLE (délai, réseau, 5xx) → 503
 *   « réessaie », SANS déconnexion.
 *
 * Pourquoi (2026-12-11) : pendant un Grand Prix, la base a mis plus de 10 s à répondre ;
 * le délai dépassé comptait comme « profil absent », et le hook déconnectait les élèves
 * et le prof en pleine course (401 sur toutes leurs requêtes ensuite).
 *
 * Doc : docs/systeme/auth.md
 */
import { json, redirect } from '@sveltejs/kit';
import type { RequestEvent } from '@sveltejs/kit';
import type { Handle } from '@sveltejs/kit/hooks';
import { loadUserProfile } from '#lib/server/auth.ts';
import { logError } from '#lib/server/errorMonitoring.ts';
import { pendingAuthCookieHeaders } from '#lib/server/supabase.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

// Constantes
/** Message du 503 : la base est lente, la session reste valide */
export const SERVICE_SLOW_MESSAGE = 'Le serveur est lent, réessaie dans un instant';
const RETRY_AFTER_SECONDS = '3';

const logger = createServerLogger('server/userProfileHandle.ts');

// Functions
async function logProfileIssue(
	event: RequestEvent,
	userId: string,
	message: string
): Promise<void> {
	try {
		await logError(event.locals.supabase, {
			error_type: 'server_load',
			severity: 'error',
			message,
			url: event.url.pathname,
			user_agent: event.request.headers.get('user-agent') ?? undefined,
			user_id: userId,
			context: { request_id: event.locals.requestId || 'unknown' }
		});
	} catch (logErr) {
		logger.error('[userProfileHandle] Failed to log error:', logErr);
	}
}

/** Page rendue à une navigation pendant une panne : sans script (aucune CSP à satisfaire) */
const SERVICE_SLOW_PAGE = `<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Serveur lent</title>
<style>
body{font-family:system-ui,sans-serif;display:grid;place-items:center;min-height:100vh;margin:0;padding:1rem;text-align:center}
a{display:inline-block;margin-top:1rem;padding:.6rem 1.2rem;border-radius:.5rem;background:#2563eb;color:#fff;text-decoration:none}
</style>
</head>
<body>
<main>
<p>${SERVICE_SLOW_MESSAGE}.</p>
<p>Tu es toujours connecté.</p>
<a href="">Réessayer</a>
</main>
</body>
</html>`;

/**
 * Envoi d'un formulaire (form action) que SvelteKit traite en JSON : `use:enhance`,
 * `submitAction`, ou `fetch` avec `x-sveltekit-action` (sans `accept`, SvelteKit choisit
 * aussi le JSON). Un formulaire envoyé sans JavaScript accepte `text/html` : page HTML.
 */
function isFormActionJsonRequest(event: RequestEvent): boolean {
	const { method, headers } = event.request;
	if (method !== 'POST') return false;
	if (headers.get('x-sveltekit-action') === 'true') return true;
	// Comme `is_action_json_request` de SvelteKit : sans `accept`, ou `*/*`, ou JSON demandé
	const accept = headers.get('accept') ?? '*/*';
	if (accept.includes('text/html')) return false;
	return accept.includes('application/json') || accept.includes('*/*');
}

/**
 * Échec d'action (`ActionFailure`) tel que SvelteKit l'écrit : `data` est sérialisé par
 * devalue (`[racine, valeurs…]`, les valeurs désignées par leur indice). Un échec, pas une
 * erreur : la page reste, affiche le message (`form.error` ou `form.message`) et garde la
 * saisie ; une erreur afficherait la page d'erreur et perdrait tout.
 */
const FORM_ACTION_SLOW_BODY = JSON.stringify({
	type: 'failure',
	status: 503,
	data: JSON.stringify([{ error: 1, message: 1 }, SERVICE_SLOW_MESSAGE])
});

/**
 * 503 sans déconnexion, rendu ici (sans `resolve`) :
 * - API et `__data.json` : JSON (`error` lu par les pages, `message` par SvelteKit) ;
 * - formulaire envoyé par JavaScript : échec d'action avec le message, saisie gardée ;
 * - navigation (et formulaire sans JavaScript) : page « Réessayer ».
 * Les cookies de session rafraîchis pendant la requête sont recopiés : SvelteKit ne les
 * ajoute qu'aux réponses de `resolve`, et les perdre révoquerait la session.
 */
function serviceUnavailable(event: RequestEvent): Response {
	const headers = new Headers({
		'Retry-After': RETRY_AFTER_SECONDS,
		// Part avant securityHeadersHandle : jamais en cache (CDN compris)
		'Cache-Control': 'no-store',
		// securityHeadersHandle ne passe pas sur cette réponse
		'X-Frame-Options': 'SAMEORIGIN',
		'X-Content-Type-Options': 'nosniff'
	});
	for (const cookie of pendingAuthCookieHeaders(event)) headers.append('Set-Cookie', cookie);

	if (event.url.pathname.startsWith('/api/') || event.isDataRequest) {
		return json(
			{ error: SERVICE_SLOW_MESSAGE, message: SERVICE_SLOW_MESSAGE },
			{ status: 503, headers }
		);
	}
	if (isFormActionJsonRequest(event)) {
		headers.set('Content-Type', 'application/json');
		return new Response(FORM_ACTION_SLOW_BODY, { status: 503, headers });
	}
	headers.set('Content-Type', 'text/html; charset=utf-8');
	return new Response(SERVICE_SLOW_PAGE, { status: 503, headers });
}

export const userProfileHandle: Handle = async ({ event, resolve }) => {
	const { user, unavailable } = await event.locals.safeGetSession();
	event.locals.user = user;
	event.locals.profile = null;

	// Serveur d'authentification injoignable : la session n'est pas jugée
	if (unavailable) return serviceUnavailable(event);

	if (user) {
		const lookup = await loadUserProfile(event.locals.supabase, user.id);

		if (lookup.status === 'unavailable') {
			// La base n'a pas répondu : on ne sait rien du profil, on ne déconnecte pas
			logger.error('[userProfileHandle] Profile unavailable for user:', user.id, lookup.reason);
			// Sans attendre : une écriture en base pendant une panne de la base l'aggraverait
			void logProfileIssue(
				event,
				user.id,
				`[profile_unavailable] Profile fetch failed: ${lookup.reason}`
			);
			return serviceUnavailable(event);
		}

		if (lookup.status === 'missing') {
			// Compte sans profil : déconnexion et page de connexion (évite les « Unexpected
			// token '<' » des navigations client qui recevraient une redirection HTML plus loin)
			logger.error('[userProfileHandle] Profile not found for authenticated user:', user.id);
			await logProfileIssue(
				event,
				user.id,
				'[profile_not_found] Profile not found for authenticated user'
			);
			await event.locals.supabase.auth.signOut();
			redirect(303, '/auth/login?error=' + encodeURIComponent('Profil non trouvé'));
		}

		event.locals.profile = lookup.profile;
	}

	return resolve(event);
};
