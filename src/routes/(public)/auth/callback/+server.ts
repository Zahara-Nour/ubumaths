/**
 * OAuth Callback Handler
 *
 * This handles the OAuth redirect from Google after the user authenticates.
 * It exchanges the authorization code for a session and enforces email domain restrictions.
 *
 * FLOW:
 * 1. Google redirects here with a code parameter
 * 2. Exchange code for session using Supabase
 * 3. Validate user email domain (@voltairedoha.com only)
 * 4. Check if profile exists, create if not
 * 5. Redirect to original page (or dashboard)
 *
 * SECURITY:
 * - Email domain validation prevents unauthorized access
 * - Server-side session handling via cookies
 * - Automatic profile creation for new valid users
 *
 * ERROR HANDLING:
 * All errors result in explicit user feedback via redirect to /auth/login?error=...
 * This includes:
 * - Missing authorization code
 * - Failed code exchange
 * - Invalid email domain
 * - Profile creation failure (user is signed out and shown error message)
 * - Rejected user status
 *
 * IMPORTANT: Profile creation failures must NOT be silent. If the profile INSERT
 * fails, the user must be signed out and shown an error. Otherwise, they would be
 * redirected to /auth/pending-approval without a profile in the database, causing
 * userProfileHandle (in hooks.server.ts) to silently sign them out on the next
 * page load - a confusing UX where login appears to work then immediately fails.
 */

import { redirect, error } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { createServerLogger } from '#lib/utils/logger.ts';
import { notifyAdminsOfPendingUser } from '#lib/server/notifications.ts';
import { createServiceRoleClient } from '#lib/server/serviceRoleClient.ts';
import { validateRedirectUrl } from '#lib/server/validateRedirectUrl.ts';
import { googlePhotoUrl } from '#lib/server/google-photo.ts';
import { GOOGLE_LOGIN_ENABLED } from '#lib/config/google-login.ts';

const logger = createServerLogger('auth/callback');

// Allowed email domain for Google OAuth
const ALLOWED_DOMAIN = '@voltairedoha.com';

export const GET: RequestHandler = async ({ url, locals: { supabase } }) => {
	// SECURITY (finding H5): Google login is disabled. This callback grants a full
	// session on an existing `approved` profile if the Google provider is still on
	// in the Supabase dashboard, so hard-fail it server-side (the UI flag is not a
	// control). Remove/flip GOOGLE_LOGIN_ENABLED to re-enable.
	if (!GOOGLE_LOGIN_ENABLED) {
		throw error(403, 'La connexion Google est désactivée.');
	}

	// Extract OAuth code and next URL from query parameters
	const code = url.searchParams.get('code');
	// Validate `next` to prevent open redirect (e.g. ?next=//evil.com).
	const next = validateRedirectUrl(
		url.searchParams.get('next') ?? '/dashboard',
		url.origin,
		'/dashboard'
	);

	if (!code) {
		logger.error('No code provided in OAuth callback');
		throw error(400, 'Missing authorization code');
	}

	try {
		// Exchange the authorization code for a session
		const { data, error: exchangeError } = await supabase.auth.exchangeCodeForSession(code);

		if (exchangeError) {
			logger.error('Code exchange failed:', exchangeError);
			// Redirect to login with error message
			throw redirect(
				303,
				`/auth/login?error=${encodeURIComponent('Authentication failed. Please try again.')}`
			);
		}

		const { session, user } = data;

		if (!session || !user) {
			logger.error('No session or user after code exchange');
			throw redirect(
				303,
				`/auth/login?error=${encodeURIComponent('Authentication failed. Please try again.')}`
			);
		}

		// Validate email domain
		const email = user.email;
		if (!email || !email.endsWith(ALLOWED_DOMAIN)) {
			logger.warn('Unauthorized email domain:', email);

			// Sign out the user immediately
			await supabase.auth.signOut();

			// Redirect to login with domain error
			throw redirect(
				303,
				`/auth/login?error=${encodeURIComponent('Only @voltairedoha.com email accounts are allowed to sign in.')}`
			);
		}

		// Check if profile exists
		const { data: existingProfile, error: profileError } = await supabase
			.from('profiles')
			.select('*')
			.eq('id', user.id)
			.single();

		if (profileError && profileError.code !== 'PGRST116') {
			// PGRST116 is "not found" error, which is expected for new users
			logger.error('Error checking for existing profile:', profileError);
		}

		// Create profile if it doesn't exist
		if (!existingProfile) {
			// Photo Google seulement (googlePhotoUrl) ; la base la garde aussi dans
			// google_avatar_url (trigger keep_google_avatar_url_trg, boutique d'avatars).
			// Créé par le client service : la base ne laisse plus un compte connecté créer
			// lui-même son profil (il aurait pu choisir son statut ou son école). Les
			// valeurs sensibles sont donc imposées ici, côté serveur.
			const { error: insertError } = await createServiceRoleClient()
				.from('profiles')
				.insert({
					id: user.id,
					email: user.email!,
					full_name: user.user_metadata?.full_name || null,
					avatar_url: googlePhotoUrl(user.user_metadata),
					role: 'student', // Default role for new users
					school_id: null,
					status: 'pending' // New users must be approved by admin
				});

			if (insertError) {
				// code et message seulement : sur une violation de contrainte, `details` recopie
				// la ligne insérée, nom de l'élève compris, que le masquage ne reconnaît pas
				logger.error('Failed to create profile:', {
					code: insertError.code,
					message: insertError.message
				});
				// CRITICAL: Sign out the user since we couldn't create their profile.
				// Without this, they would have a valid Supabase auth session but no profile
				// in the database. The userProfileHandle hook would then silently sign them
				// out on the next page load, causing a confusing "login works then fails" UX.
				await supabase.auth.signOut();
				// Redirect to login with explicit error message so user knows what happened
				throw redirect(
					303,
					`/auth/login?error=${encodeURIComponent("Impossible de créer le compte. Réessayer ; si le problème persiste, voir avec l'administrateur.")}`
				);
			}

			// Notify admins of the new pending user
			const fullName = user.user_metadata?.full_name || null;
			await notifyAdminsOfPendingUser(user.id, user.email!, fullName);
			logger.info('New user pending approval:', user.email);

			// Redirect new users to pending approval page
			throw redirect(303, '/auth/pending-approval');
		}

		// Handle existing users based on their status
		if (existingProfile.status === 'pending') {
			logger.info('User pending approval, redirecting:', user.email);
			throw redirect(303, '/auth/pending-approval');
		}

		if (existingProfile.status === 'rejected') {
			logger.warn('Rejected user attempted login:', user.email);
			// Sign out the rejected user
			await supabase.auth.signOut();
			// Build error message with rejection reason if available
			const errorMessage = existingProfile.rejection_reason
				? `Accès refusé : ${existingProfile.rejection_reason}`
				: "Accès refusé. Voir avec un administrateur pour plus d'informations.";
			throw redirect(303, `/auth/login?error=${encodeURIComponent(errorMessage)}`);
		}

		// User is approved - sync avatar from Google only if the profile has none yet.
		// Un avatar porté de la boutique remplit avatar_url : il n'est donc jamais écrasé.
		// Client service : la base refuse toute écriture de l'avatar par le compte
		// connecté (garde guard_profile_avatar_fields). La photo écrite ici est aussi
		// gardée dans google_avatar_url par la base (trigger keep_google_avatar_url_trg).
		const googleAvatar = googlePhotoUrl(user.user_metadata);
		if (googleAvatar && !existingProfile.avatar_url) {
			const { data: updated, error: updateError } = await createServiceRoleClient()
				.from('profiles')
				.update({ avatar_url: googleAvatar })
				.eq('id', user.id)
				.or('avatar_url.is.null,avatar_url.eq.')
				.select('id');

			if (updateError) {
				logger.error('Failed to update avatar:', {
					code: updateError.code,
					message: updateError.message
				});
			} else if (!updated?.length) {
				// Avatar posé entre-temps (port d'un avatar) : rien à faire
				logger.info('Avatar already set, Google photo not applied:', user.id);
			}
		}

		// Success! Session cookies are set by the server client.
		// Redirect to the original page or home
		logger.info('Authentication successful:', user.email);
		throw redirect(303, next);
	} catch (err) {
		// If it's already a redirect, re-throw it
		if (err && typeof err === 'object' && 'status' in err && err.status === 303) {
			throw err;
		}

		// Otherwise, log and redirect to login with error
		logger.error('Unexpected error in OAuth callback:', err);
		throw redirect(
			303,
			`/auth/login?error=${encodeURIComponent('An unexpected error occurred. Please try again.')}`
		);
	}
};
