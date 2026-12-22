/**
 * Email Confirmation & Password Reset Handler
 *
 * WHAT IS THIS FOR?
 * -----------------
 * This handler processes two types of email verification links from Supabase:
 *
 * 1. EMAIL CONFIRMATION (signup):
 *    - When users sign up with email confirmation enabled
 *    - Exchanges the token for a session and logs them in
 *
 * 2. PASSWORD RESET (recovery):
 *    - When users request a password reset
 *    - Verifies the token and redirects to password update page
 *
 * WHY IS THIS NEEDED?
 * -------------------
 * Without this handler:
 * - Users click links in emails but nothing happens
 * - Tokens aren't exchanged for sessions
 * - The authentication flow is broken
 *
 * With this handler:
 * - Server-side token verification (secure)
 * - Sets auth cookies properly
 * - Redirects to appropriate pages
 *
 * FLOWS:
 * ------
 * Email Confirmation:
 * 1. User signs up → Supabase sends confirmation email
 * 2. User clicks link → lands at /auth/confirm?token_hash=...&type=signup
 * 3. This handler verifies token → creates session
 * 4. Server sets cookies → user is logged in
 * 5. Redirect to /dashboard?bienvenue=1 : le tableau de bord dit « adresse confirmée »
 *    (décision de David du 2026-12-08, chantier `confirmation-arrivee`), sauf `next` explicite
 *    (un `next` refusé mène aussi au tableau de bord)
 *
 * Password Reset:
 * 1. User requests reset → Supabase sends recovery email
 * 2. User clicks link → lands at /auth/confirm?token_hash=...&type=recovery
 * 3. This handler verifies token → creates temporary session
 * 4. Redirect to /auth/update-password where user sets new password
 *
 * URL PARAMETERS (automatically added by Supabase):
 * -------------------------------------------------
 * - token_hash: The verification token
 * - type: The type of verification ('signup', 'email', 'recovery', etc.)
 * - next: Optional redirect URL after confirmation
 *
 * SECURITY:
 * ---------
 * - This runs server-side only (no client access to sensitive data)
 * - The token is single-use and expires
 * - Les cookies de session (sb-*) ne sont PAS HttpOnly : @supabase/ssr les lit côté navigateur.
 *   Posés ici par le serveur : secure (défaut de SvelteKit) et sameSite=lax ; le navigateur,
 *   quand il rafraîchit la session, les réécrit de même en HTTPS (cf. session-cookies.ts).
 */
import { redirect } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { createServerLogger } from '#lib/utils/logger.ts';
import { validateRedirectUrl } from '#lib/server/validateRedirectUrl.ts';
import { WELCOME_PARAM } from '#lib/utils/welcome-param.ts';

const logger = createServerLogger('auth/confirm/+server.ts');

// Supabase OTP verification types accepted by this handler.
const VALID_OTP_TYPES = [
	'signup',
	'email',
	'recovery',
	'invite',
	'magiclink',
	'email_change'
] as const;
type OtpType = (typeof VALID_OTP_TYPES)[number];

/** Types qui confirment l'adresse d'un compte neuf (Supabase envoie `signup` ou `email`). */
const SIGNUP_TYPES: readonly string[] = ['signup', 'email'];

/** Arrivée après la confirmation d'un compte neuf : le tableau de bord lit `bienvenue`. */
const WELCOME_PATH = `/dashboard?${WELCOME_PARAM}=1`;

const EXPIRED_LINK_MESSAGE =
	'Ce lien a déjà servi ou a expiré. Si tu as déjà confirmé ton adresse, connecte-toi.';
const EXPIRED_RECOVERY_MESSAGE =
	'Ce lien a déjà servi ou a expiré. Redemande un lien par « Mot de passe oublié ».';
const FAILED_MESSAGE = 'La confirmation a échoué. Merci de réessayer.';

function loginWithError(message: string): string {
	return '/auth/login?error=' + encodeURIComponent(message);
}

export const GET: RequestHandler = async ({ url, locals: { supabase } }) => {
	// Extract token parameters from the URL
	const token_hash = url.searchParams.get('token_hash');
	const type = url.searchParams.get('type');
	const rawNext = url.searchParams.get('next');
	// Page refusée (autre site, caractère interdit) : tableau de bord, avec la bienvenue après
	// une inscription (décision de David du 2026-12-22, V350)
	const refusedNextPath = type && SIGNUP_TYPES.includes(type) ? WELCOME_PATH : '/dashboard';
	// Validate redirect URL to prevent open redirect attacks
	const next = validateRedirectUrl(rawNext ?? '/', url.origin, refusedNextPath);

	logger.info('Auth confirmation request:', { type, hasOtpHash: !!token_hash });

	// Validate that we have the required parameters and a known OTP type
	if (!token_hash || !type || !VALID_OTP_TYPES.includes(type as OtpType)) {
		logger.error('Missing or invalid token_hash/type in confirmation URL');
		// Redirect to login with error message
		throw redirect(
			303,
			'/auth/login?error=' + encodeURIComponent('Lien de confirmation invalide.')
		);
	}

	// Verify the OTP token and exchange it for a session
	// This is the key step - it validates the token and creates a session
	const { error } = await supabase.auth.verifyOtp({
		type: type as OtpType,
		token_hash
	});

	if (error) {
		logger.error('Auth confirmation failed:', error.message);
		// Lien déjà utilisé ou expiré : Supabase rend le même code pour les deux. Un élève qui
		// reclique le lendemain sur le courriel ne doit pas croire à une panne.
		if (error.code === 'otp_expired') {
			throw redirect(
				303,
				loginWithError(type === 'recovery' ? EXPIRED_RECOVERY_MESSAGE : EXPIRED_LINK_MESSAGE)
			);
		}
		throw redirect(303, loginWithError(FAILED_MESSAGE));
	}

	logger.info('Auth confirmation successful, type:', type);

	// Success! The server Supabase client has set the auth cookies

	// Handle different confirmation types
	if (type === 'recovery') {
		// Password reset - redirect to password update page
		logger.info('Password reset confirmed, redirecting to update-password');
		throw redirect(303, '/auth/update-password');
	} else if (rawNext === null && SIGNUP_TYPES.includes(type)) {
		// Compte neuf confirmé : déjà connecté, il arrive sur son tableau de bord, accueilli
		logger.info('Email confirmed, redirecting to the dashboard');
		throw redirect(303, WELCOME_PATH);
	} else {
		logger.info('Email confirmed, redirecting to:', next);
		throw redirect(303, next);
	}
};
