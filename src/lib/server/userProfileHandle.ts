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
import { error, json, redirect } from '@sveltejs/kit';
import type { RequestEvent } from '@sveltejs/kit';
import type { Handle } from '@sveltejs/kit/hooks';
import { loadUserProfile } from '#lib/server/auth.ts';
import { logError } from '#lib/server/errorMonitoring.ts';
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

/**
 * 503 sans déconnexion. Une API reçoit du JSON (`error` lu par les pages, `message` par
 * SvelteKit) ; une page, la page d'erreur « réessaie ».
 */
function serviceUnavailable(event: RequestEvent): Response {
	if (event.url.pathname.startsWith('/api/')) {
		return json(
			{ error: SERVICE_SLOW_MESSAGE, message: SERVICE_SLOW_MESSAGE },
			{
				status: 503,
				// Part avant securityHeadersHandle : jamais en cache (CDN compris)
				headers: { 'Retry-After': RETRY_AFTER_SECONDS, 'Cache-Control': 'no-store' }
			}
		);
	}
	event.setHeaders({ 'Cache-Control': 'no-store' });
	error(503, SERVICE_SLOW_MESSAGE);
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
