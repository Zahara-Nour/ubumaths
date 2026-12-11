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
import { PUBLIC_SUPABASE_URL, PUBLIC_SUPABASE_ANON_KEY } from '$app/env/public';
import type { Handle } from '@sveltejs/kit/hooks';
import { createServerLogger } from '#lib/utils/logger.ts';
import { capSessionCookieOptions } from '#lib/utils/session-cookies.ts';

const logger = createServerLogger('server/supabase.ts');

/**
 * Erreur de `auth.getUser()` qui ne dit rien de la session :
 * - `AuthRetryableFetchError` : réseau coupé ou passerelle en échec ;
 * - `AuthUnknownError` : réponse illisible (page d'erreur d'un proxy) ;
 * - `AuthApiError` en 5xx : serveur d'authentification en panne.
 * Les autres (`AuthSessionMissingError`, `AuthInvalidJwtError`, 4xx, et
 * `AuthInvalidTokenResponseError` malgré son code 500) disent « pas de session valide ».
 */
export function isAuthServerUnavailable(error: { name?: string; status?: number }): boolean {
	if (error.name === 'AuthRetryableFetchError' || error.name === 'AuthUnknownError') return true;
	return error.name === 'AuthApiError' && (error.status ?? 0) >= 500;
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
				cookiesToSet.forEach(({ name, value, options }) => {
					event.cookies.set(name, value, { ...capSessionCookieOptions(options), path: '/' });
				});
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
	 * @returns {Object} { user, unavailable? }
	 */
	event.locals.safeGetSession = async () => {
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

	// Continue with the request, ensuring Supabase headers are preserved
	return resolve(event, {
		filterSerializedResponseHeaders(name) {
			// These headers are needed for Supabase to work correctly
			return name === 'content-range' || name === 'x-supabase-api-version';
		}
	});
};
