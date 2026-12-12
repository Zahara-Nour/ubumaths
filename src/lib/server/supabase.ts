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
 * Limite : un rafraîchissement qui dépasse le délai de `safeGetSession` finit après la
 * réponse ; son `setAll` est alors refusé par SvelteKit (docs/systeme/auth.md).
 */
const authCookiesByEvent = new WeakMap<RequestEvent['locals'], Map<string, AuthCookie>>();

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

	/**
	 * Create a Supabase client for this request
	 *
	 * The client is configured to:
	 * - Read auth cookies from the request
	 * - Write auth cookies to the response
	 * - Manage session state across requests
	 */
	event.locals.supabase = createServerClient(PUBLIC_SUPABASE_URL, PUBLIC_SUPABASE_ANON_KEY, {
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
	 * - 15 s au plus pour le serveur d'authentification ;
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

		// Helper to add timeout to promises
		const withTimeout = <T>(promise: Promise<T>, timeoutMs: number): Promise<T> => {
			return Promise.race([
				promise,
				new Promise<T>((_, reject) =>
					setTimeout(() => reject(new Error('Supabase timeout')), timeoutMs)
				)
			]);
		};

		try {
			// Verify the user with Supabase's auth server (with 15s timeout)
			// This is the ONLY security check needed - never skip this!
			const {
				data: { user },
				error
			} = await withTimeout(event.locals.supabase.auth.getUser(), 15000);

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
