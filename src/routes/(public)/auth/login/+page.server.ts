/**
 * Server-side Login Actions
 *
 * WHY SERVER-SIDE LOGIN?
 * ----------------------
 * The Supabase client in the browser uses localStorage for session storage,
 * while the server uses cookies. If we login on the client:
 * - Browser: Session saved to localStorage ✅
 * - Server: Cookies NOT updated ❌
 * - Result: Server still sees user as logged out
 * - UI doesn't update until page refresh
 *
 * By handling login on the SERVER:
 * - Server: Sets auth cookies ✅
 * - Browser: Detects auth change via onAuthStateChange ✅
 * - Browser: Calls invalidate() to refresh data ✅
 * - Result: UI updates instantly
 *
 * AUTHENTICATION METHODS:
 * 1. Google OAuth - Initiates OAuth flow with Google provider
 * 2. Email (or child login id, see #lib/utils/child-account)/Password. A child account may also
 *    use its confirmed personal address (`student_emails`): resolved to the account address.
 *
 * FLOW (Email/Password):
 * 1. User submits form (POST to /login?/login)
 * 2. Server action receives email/password
 * 3. Server calls signInWithPassword() → sets cookies
 * 4. Server redirects to the requested page (`redirectTo`, hidden field) or the dashboard
 * 5. Browser's onAuthStateChange fires (SIGNED_IN event)
 * 6. Browser calls invalidate('supabase:auth')
 * 7. Layout re-runs → server verifies session → UI updates
 *
 * FLOW (Google OAuth):
 * 1. User submits form (POST to /login?/googleSignIn)
 * 2. Server action initiates OAuth flow with redirectTo URL
 * 3. User is redirected to Google consent screen
 * 4. Google redirects back to /auth/callback
 * 5. Callback handler validates and creates session
 * 6. User is redirected to dashboard (or original page if specified)
 */
import { redirect, fail } from '@sveltejs/kit';
import { z } from 'zod';
import { dev } from '$app/env';
import { PUBLIC_SUPABASE_URL } from '$app/env/public';
import type { Actions, PageServerLoad } from './$types';
import { createServerLogger } from '#lib/utils/logger.ts';
import {
	checkLoginRateLimitByIP,
	checkLoginRateLimitByEmail,
	checkOAuthRateLimitByIP,
	clearLoginRateLimitByEmail
} from '#lib/server/rateLimiter.ts';
import { skipsLoginRateLimit } from '#lib/server/local-login-rate-limit.ts';
import { validateFormData, loginFormSchema } from '#lib/server/validation/index.ts';
import { GOOGLE_LOGIN_ENABLED } from '#lib/config/google-login.ts';
import { validateRedirectUrl } from '#lib/server/validateRedirectUrl.ts';
import { createServiceRoleClient } from '#lib/server/serviceRoleClient.ts';
import { resolveLoginEmail } from '#lib/server/student-email.ts';

const logger = createServerLogger('login/+page.server.ts');

const DEFAULT_DESTINATION = '/dashboard';
const redirectToSchema = z.string().min(1).max(2048);

/**
 * Page où renvoyer l'utilisateur connecté : `redirectTo` si c'est un chemin du site,
 * sinon le tableau de bord (absent, trop long, adresse absolue, autre site → jamais d'erreur).
 */
function destinationAfterLogin(rawRedirectTo: unknown, origin: string): string {
	const parsed = redirectToSchema.safeParse(rawRedirectTo);
	if (!parsed.success) return DEFAULT_DESTINATION;
	const validated = validateRedirectUrl(parsed.data, origin, DEFAULT_DESTINATION);
	// Chemins seulement : les liens du site n'envoient que des chemins, et le chemin tiré
	// d'une adresse absolue « du même site » peut redevenir `//autre-site`.
	return validated.startsWith('/') ? validated : DEFAULT_DESTINATION;
}

/**
 * Utilisateur déjà connecté : page demandée (`redirectTo`) ou tableau de bord.
 */
export const load: PageServerLoad = async ({ url, locals: { safeGetSession } }) => {
	const { user } = await safeGetSession();
	if (user) {
		throw redirect(303, destinationAfterLogin(url.searchParams.get('redirectTo'), url.origin));
	}
};

export const actions = {
	/**
	 * Google OAuth Sign In action
	 *
	 * Initiates the OAuth flow with Google provider.
	 * Redirects user to Google for authentication, then back to our callback handler.
	 *
	 * SECURITY: Rate limited to prevent OAuth abuse
	 */
	googleSignIn: async ({ locals: { supabase }, url, getClientAddress }) => {
		// SECURITY (finding H5): Google login is disabled. The UI hides the button,
		// but this action is reachable directly — enforce the flag server-side too.
		if (!GOOGLE_LOGIN_ENABLED) {
			return fail(403, { message: 'La connexion Google est désactivée.' });
		}

		// Check OAuth rate limit (with HMR-safe globalThis singleton)
		const ip = getClientAddress();
		const oauthLimit = await checkOAuthRateLimitByIP(ip);
		if (!oauthLimit.allowed) {
			return fail(429, {
				error: oauthLimit.message
			});
		}

		// Get the redirect destination - default to dashboard
		const redirectTo = url.searchParams.get('redirectTo') || '/dashboard';

		// Use the current origin to build the callback URL
		// This automatically works in dev (localhost:5173) and production (vercel domain)
		const callbackUrl = `${url.origin}/auth/callback`;

		// Initiate OAuth flow with Google
		const { data, error } = await supabase.auth.signInWithOAuth({
			provider: 'google',
			options: {
				redirectTo: `${callbackUrl}?next=${encodeURIComponent(redirectTo)}`
			}
		});

		if (error) {
			logger.error('Google OAuth initiation failed:', error);
			return fail(400, {
				error: 'La connexion Google n’a pas pu démarrer. Merci de réessayer.'
			});
		}

		// Redirect to Google's OAuth consent screen
		// SvelteKit 3 refuse une redirection vers une autre origine sans `external` :
		// on n'autorise que l'origine du projet Supabase (son `/auth/v1/authorize`).
		if (data.url) {
			throw redirect(303, data.url, { external: [new URL(PUBLIC_SUPABASE_URL).origin] });
		}

		// Shouldn't reach here, but handle gracefully
		return fail(400, {
			error: 'La connexion Google n’a pas pu démarrer. Merci de réessayer.'
		});
	},

	/**
	 * Email/Password Login action
	 *
	 * Authenticates user with email and password, sets server-side cookies
	 *
	 * SECURITY: Rate limited by both IP and email to prevent brute force attacks
	 */
	login: async ({ request, url, locals: { supabase }, getClientAddress }) => {
		// Extract and validate form data
		const formData = await request.formData();
		// Saisie brute (adresse ou identifiant) renvoyée au formulaire : jamais l'adresse
		// fictive qu'en tire le schéma.
		const typedIdentifier = String(formData.get('email') ?? '').slice(0, 254);

		const validation = validateFormData(loginFormSchema, formData);
		if (!validation.success) {
			// La page n'affiche que `error` : sans lui, un refus passerait sans un mot.
			return fail(400, {
				errors: validation.errors,
				error: Object.values(validation.errors).flat()[0] ?? 'Données invalides',
				email: typedIdentifier
			});
		}

		const { password } = validation.data;

		// Limiteurs de débit (singleton globalThis, résistant au HMR).
		// Levés seulement sous `pnpm dev` depuis la boucle locale (cf. local-login-rate-limit.ts).
		// La limite par adresse compte ce qui est TAPÉ, jamais le compte trouvé : un compteur
		// commun à l'identifiant et à l'adresse personnelle dirait, par son blocage, que les deux
		// désignent le même élève.
		const typedEmail = validation.data.email;
		const ip = getClientAddress();
		if (!skipsLoginRateLimit(dev, ip)) {
			const ipLimit = await checkLoginRateLimitByIP(ip);
			if (!ipLimit.allowed) {
				return fail(429, { error: ipLimit.message, email: typedIdentifier });
			}

			const emailLimit = await checkLoginRateLimitByEmail(typedEmail);
			if (!emailLimit.allowed) {
				return fail(429, { error: emailLimit.message, email: typedIdentifier });
			}
		}

		// Adresse personnelle confirmée d'un compte à identifiant → adresse du compte.
		const email = await resolveLoginEmail(createServiceRoleClient, typedEmail);

		// Sign in on the server - this is the key!
		// The server Supabase client will set cookies via the cookie handlers
		// defined in src/lib/server/supabase.ts
		const { error } = await supabase.auth.signInWithPassword({
			email,
			password
		});

		if (error) {
			logger.error('Email/password login failed:', error.message);
			// SECURITY (finding M24): never surface the raw GoTrue message. It returns
			// "Email not confirmed" only when the account EXISTS but is unverified,
			// disclosing registered emails (enumeration). Return a fixed generic string.
			// Le rappel du lien vaut pour TOUT échec (même texte, aucune énumération) : en classe,
			// des élèves venaient se connecter avant d'avoir cliqué le lien de confirmation.
			return fail(400, {
				error:
					"Identifiants invalides. Tu viens de t'inscrire ? Clique d'abord le lien reçu par mail.",
				email: typedIdentifier // Preserve what was typed for convenience
			});
		}

		logger.info('Email/password login successful for:', email);

		// Seuls les échecs consécutifs comptent pour la limite par adresse.
		await clearLoginRateLimitByEmail(typedEmail);

		// Cookies posés. Retour à la page demandée : le formulaire porte `redirectTo` dans un
		// champ caché (l'action `?/login` efface la query de la page).
		throw redirect(303, destinationAfterLogin(formData.get('redirectTo'), url.origin));
	}
} satisfies Actions;
