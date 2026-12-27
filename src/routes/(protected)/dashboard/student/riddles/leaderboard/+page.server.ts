import type { PageServerLoad } from './$types';
import { error, redirect } from '@sveltejs/kit';
import { hasValidConsent } from '#lib/utils/consent.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('(protected)/dashboard/student/riddles/leaderboard/+page.server');

/**
 * Classement des énigmes de l'école de l'élève.
 *
 * Lu par `riddle_school_leaderboard` (SECURITY DEFINER, bornée à l'école, comptes de
 * test exclus) : prénom et score seulement — décision de David (2026-10-11). L'ancienne
 * lecture de la vue `riddle_progress` avec les droits de l'élève mettait tous ses
 * camarades à 0 (la RLS ne lui montre que ses propres tentatives).
 *
 * Sans consentement parental valide, rien n'est lu : la page le dit à la place du classement
 * (décision de David, 2026-12-27 ; la fonction refuse aussi).
 */
export const load: PageServerLoad = async ({ locals: { supabase, safeGetSession, profile } }) => {
	const { user } = await safeGetSession();
	if (!user) {
		throw redirect(303, '/auth/login');
	}

	if (!profile || !hasValidConsent(profile)) {
		return { consentRequired: true, leaderboard: [], currentUserRank: null };
	}

	const { data, error: leaderboardError } = await supabase.rpc('riddle_school_leaderboard', {
		p_limit: 50
	});

	if (leaderboardError) {
		logger.error('Lecture impossible :', leaderboardError);
		throw error(500, 'Impossible de charger le classement');
	}

	// Prénom et score seulement : l'identifiant des camarades ne part pas au navigateur.
	const leaderboard = (data ?? []).map(
		({ rank, firstname, riddles_gidouilles, riddles_completed, is_me }) => ({
			rank,
			firstname,
			riddles_gidouilles,
			riddles_completed,
			is_me
		})
	);
	const currentUserRank = leaderboard.find((entry) => entry.is_me)?.rank ?? null;

	return { consentRequired: false, leaderboard, currentUserRank };
};
