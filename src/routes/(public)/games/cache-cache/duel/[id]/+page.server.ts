/**
 * Le Polonais masqué, page d'un duel (lot 3c, docs/archive/wip/qui-est-ce-progress.md).
 *
 * Visiteur → connexion (`redirectTo` ; la connexion par identifiant ne le suit pas
 * encore : écart V332). Un compte qui n'est pas élève, ou pas approuvé, lit
 * « Seuls les élèves jouent en duel. ». Un élève reçoit ce que rend le serveur
 * du duel (lot 3b) : sa partie, ou l'invitation d'un camarade de son école ;
 * sinon le refus du serveur (même message pour une partie inconnue et pour une
 * autre école : rien ne fuit).
 */
import { redirect } from '@sveltejs/kit';
import type { PageServerLoad } from './$types';
import { rateLimit } from '#lib/server/middleware/rateLimit.ts';
import { DUEL_NOT_FOUND, DuelError, readDuel } from '#lib/server/polonais-masque/duel.ts';
import { duelActors, duelIdOf } from '#lib/server/polonais-masque/http.ts';
import { hasValidConsent } from '#lib/utils/consent.ts';

export const load: PageServerLoad = async ({ locals, params, url }) => {
	const { user, profile } = locals;
	if (!user || !profile) {
		throw redirect(303, `/auth/login?redirectTo=${encodeURIComponent(url.pathname)}`);
	}
	// Compte non approuvé : l'API lui répond 403 (accountStatusHandle) ; la page, hors du
	// groupe (protected), le refuse elle-même, sans lire la partie
	if (profile.role !== 'student' || profile.status !== 'approved') {
		return { failure: { message: 'Seuls les élèves jouent en duel.', canRetry: false } };
	}
	const id = duelIdOf(params);
	if (!id) return { failure: { message: DUEL_NOT_FOUND, canRetry: false } };

	// Même compteur que la relecture par l'API
	await rateLimit(`polonais-read:${user.id}`, 120, 60_000);
	const canPlay = hasValidConsent(profile);
	try {
		const state = await readDuel(duelActors(user.id), id);
		return { state, canPlay, userId: user.id };
	} catch (e) {
		if (e instanceof DuelError) {
			return { failure: { message: e.message, canRetry: e.status === 410 && canPlay } };
		}
		throw e;
	}
};
