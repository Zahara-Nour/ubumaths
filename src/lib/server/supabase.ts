/**
 * Supabase Server Hook
 *
 * This hook runs on every server-side request and sets up:
 * 1. A Supabase client instance with cookie management
 * 2. A secure session verification method
 *
 * AUTHENTICATION FLOW:
 * - This is the entry point for all server-side authentication
 * - Creates a Supabase client that can read/write auth cookies
 * - Provides safeGetSession() which verifies user authenticity
 *
 * SECURITY CONSIDERATIONS:
 * - Cookies can be tampered with, so we never trust them blindly
 * - Always verify with Supabase's auth server using getUser()
 * - Only after verification do we use the session tokens
 */

import { createServerClient } from '@supabase/ssr';
import { isAuthApiError, isAuthError, isAuthRetryableFetchError } from '@supabase/supabase-js';
import { PUBLIC_SUPABASE_URL, PUBLIC_SUPABASE_ANON_KEY } from '$app/env/public';
import type { RequestEvent } from '@sveltejs/kit';
import type { Handle } from '@sveltejs/kit/hooks';
import { createServerLogger } from '#lib/utils/logger.ts';
import { capSessionCookieOptions } from '#lib/utils/session-cookies.ts';

const logger = createServerLogger('server/supabase.ts');

type AuthCookie = {
	name: string;
	value: string;
	options: Parameters<RequestEvent['cookies']['set']>[2];
};

/**
 * Cookies de session posés pendant la requête (jeton rafraîchi par `getUser()`), par nom.
 * SvelteKit ne les ajoute qu'aux réponses passées par `resolve` : une réponse rendue
 * directement par un hook (le 503 de `userProfileHandle`) doit les recopier, sinon le
 * navigateur garde un refresh token déjà consommé et la session est révoquée au prochain
 * rafraîchissement (« Already Used »).
 * Un rafraîchissement encore en cours à 15 s est attendu jusqu'à 25 s (chantier base-lente).
 * Limite : au-delà, il finit après la réponse ; son `setAll` est alors refusé par SvelteKit
 * (docs/systeme/auth.md).
 */
const authCookiesByEvent = new WeakMap<RequestEvent['locals'], Map<string, AuthCookie>>();

/** Délai de la vérification de session (serveur d'authentification) */
const SESSION_CHECK_TIMEOUT_MS = 15_000;
/** Délai de plus quand le jeton est en cours de renouvellement : 25 s en tout */
const TOKEN_REFRESH_EXTRA_MS = 10_000;
const TIMED_OUT = Symbol('timed-out');

/**
 * Appel de renouvellement du jeton (`POST /auth/v1/token?grant_type=refresh_token`).
 * Chemin et paramètre lus exactement : une requête PostgREST dont un filtre contiendrait ces
 * chaînes ne compte pas (revue de sécurité).
 */
function isTokenRefreshRequest(input: RequestInfo | URL): boolean {
	try {
		const url = new URL(input instanceof Request ? input.url : String(input));
		return (
			url.pathname === '/auth/v1/token' && url.searchParams.get('grant_type') === 'refresh_token'
		);
	} catch {
		return false;
	}
}

/** La promesse, ou `TIMED_OUT` si elle n'a pas répondu en `ms` millisecondes */
async function waitAtMost<T>(promise: Promise<T>, ms: number): Promise<T | typeof TIMED_OUT> {
	let timer: ReturnType<typeof setTimeout> | undefined;
	try {
		return await Promise.race([
			promise,
			new Promise<typeof TIMED_OUT>((resolve) => {
				timer = setTimeout(() => resolve(TIMED_OUT), ms);
			})
		]);
	} finally {
		clearTimeout(timer);
	}
}

/** En-têtes `Set-Cookie` des cookies de session posés pendant la requête */
export function pendingAuthCookieHeaders(event: RequestEvent): string[] {
	const cookies = authCookiesByEvent.get(event.locals);
	if (!cookies) return [];
	return [...cookies.values()].map(({ name, value, options }) =>
		event.cookies.serialize(name, value, options)
	);
}

/**
 * Erreur de `auth.getUser()` qui ne dit rien de la session :
 * - `AuthRetryableFetchError` : réseau coupé ou passerelle en échec ;
 * - `AuthUnknownError` : réponse illisible (page d'erreur d'un proxy) ;
 * - `AuthApiError` en 5xx : serveur d'authentification en panne.
 * Les autres (`AuthSessionMissingError`, `AuthInvalidJwtError`, 4xx, et
 * `AuthInvalidTokenResponseError` malgré son code 500) disent « pas de session valide ».
 */
export function isAuthServerUnavailable(error: unknown): boolean {
	if (isAuthRetryableFetchError(error)) return true;
	if (isAuthApiError(error)) return error.status >= 500;
	return isAuthError(error) && error.name === 'AuthUnknownError';
}

export const handle: Handle = async ({ event, resolve }) => {
	logger.trace('Creating server client for URL:', PUBLIC_SUPABASE_URL);

	/** Un renouvellement du jeton a commencé pendant cette requête */
	let tokenRefreshStarted = false;

	/**
	 * Create a Supabase client for this request
	 *
	 * The client is configured to:
	 * - Read auth cookies from the request
	 * - Write auth cookies to the response
	 * - Manage session state across requests
	 */
	event.locals.supabase = createServerClient(PUBLIC_SUPABASE_URL, PUBLIC_SUPABASE_ANON_KEY, {
		global: {
			// Seul moyen de savoir qu'un renouvellement est en cours : auth-js le fait sans
			// rien annoncer avant d'avoir fini (son cookie arrive par `setAll` à la fin)
			fetch: (input, init) => {
				if (isTokenRefreshRequest(input)) tokenRefreshStarted = true;
				return fetch(input, init);
			}
		},
		cookies: {
			// Read all cookies from the incoming request
			getAll: () => event.cookies.getAll(),
			// Write cookies to the response (e.g., after login/logout)
			setAll: (cookiesToSet) => {
				// SECURITY (finding H3) : durée de vie plafonnée à 30 jours (400 par
				// défaut dans @supabase/ssr), pour borner la fenêtre d'un jeton volé.
				// Même plafond côté navigateur (src/routes/+layout.ts).
				let pending = authCookiesByEvent.get(event.locals);
				if (!pending) {
					pending = new Map();
					authCookiesByEvent.set(event.locals, pending);
				}
				for (const { name, value, options } of cookiesToSet) {
					const cookieOptions = { ...capSessionCookieOptions(options), path: '/' };
					event.cookies.set(name, value, cookieOptions);
					pending.set(name, { name, value, options: cookieOptions });
				}
			}
		}
	});

	/**
	 * safeGetSession - Securely retrieve and verify the user
	 *
	 * SECURITY PATTERN (recommended by Supabase):
	 * - Call getUser() to verify the user with Supabase's auth server
	 * - This makes a network request to validate the session
	 * - Prevents using tampered/fake sessions from cookies
	 * - Returns only the verified user object
	 *
	 * WHY WE DON'T CALL getSession():
	 * - getSession() reads directly from cookies and shows security warnings
	 * - The session tokens are managed automatically by the Supabase client via cookies
	 * - We only need the verified user object for authorization checks
	 * - The client-side Supabase client handles session management automatically
	 *
	 * DÉLAI ET PANNES (2026-12-11) :
	 * - 15 s au plus pour le serveur d'authentification ; 25 s en tout si le jeton est en
	 *   cours de renouvellement (2026-12-12) : répondre avant perdrait son nouveau cookie, et
	 *   l'ancien refresh token, déjà consommé, ferait perdre la session à la requête suivante ;
	 * - délai dépassé, erreur réseau ou erreur 5xx → `{ user: null, unavailable: true }` :
	 *   la session n'est PAS jugée invalide, le hook répond 503 (réessayer) sans déconnecter ;
	 * - jeton refusé (4xx) ou absent → `{ user: null }` : visiteur non connecté.
	 *
	 * UNE SEULE VÉRIFICATION PAR REQUÊTE (2026-12-12, chantier base-lente) :
	 * - la première réponse (celle du hook `userProfileHandle`) sert à tous les appels
	 *   suivants de la même requête : pages, layouts, `requireAuth`, journal des erreurs ;
	 * - avant, chaque appel redemandait au serveur d'authentification ; un second appel
	 *   pendant une lenteur rendait « pas connecté » et la page renvoyait vers la connexion ;
	 * - la réponse est gardée dans la closure de CETTE requête : jamais partagée entre deux
	 *   requêtes.
	 *
	 * @returns {Object} { user, unavailable? }
	 */
	const verifySession = async (): Promise<Awaited<ReturnType<App.Locals['safeGetSession']>>> => {
		logger.trace('Verifying user with Supabase auth server...');

		try {
			// Verify the user with Supabase's auth server (with 15s timeout)
			// This is the ONLY security check needed - never skip this!
			const check = event.locals.supabase.auth.getUser();
			let outcome = await waitAtMost(check, SESSION_CHECK_TIMEOUT_MS);
			if (outcome === TIMED_OUT && tokenRefreshInProgress()) {
				// Répondre maintenant perdrait le nouveau cookie : on attend la fin du renouvellement
				logger.warn('Token refresh still running after 15 s: waiting for it');
				outcome = await waitAtMost(check, TOKEN_REFRESH_EXTRA_MS);
			}
			if (outcome === TIMED_OUT) throw new Error('Supabase timeout');

			const {
				data: { user },
				error
			} = outcome;

			if (error && isAuthServerUnavailable(error)) {
				logger.error('Auth server unavailable in safeGetSession:', error.message);
				return { user: null, unavailable: true };
			}
			// Jeton refusé ou absent : visiteur non connecté (cas normal, pas de journal)
			if (error || !user) return { user: null };

			return { user };
		} catch (error) {
			// Délai dépassé ou exception : on ne sait pas si la session est valide
			logger.error('Error in safeGetSession:', error);
			return { user: null, unavailable: true };
		}
	};

	/** Renouvellement commencé dont le cookie n'est pas encore posé (`setAll` vient à la fin) */
	function tokenRefreshInProgress(): boolean {
		return tokenRefreshStarted && !authCookiesByEvent.get(event.locals)?.size;
	}

	let sessionCheck: ReturnType<App.Locals['safeGetSession']> | undefined;
	event.locals.safeGetSession = () => {
		sessionCheck ??= verifySession();
		return sessionCheck;
	};

	// Continue with the request, ensuring Supabase headers are preserved
	return resolve(event, {
		filterSerializedResponseHeaders(name) {
			// These headers are needed for Supabase to work correctly
			return name === 'content-range' || name === 'x-supabase-api-version';
		}
	});
};
