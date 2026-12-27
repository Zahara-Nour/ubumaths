/**
 * Les Péages d'Empoche-les-Bains — chargement de la page
 * ======================================================
 *
 * La page est publique : campagnes et grilles du jour se jouent sans compte. Pour un élève
 * connecté, on lit en plus sa journée (Péage ou Écluse déjà réussi ?) et le classement de son
 * école (fonction bornée à l'école, `peages_school_leaderboard`). La date est celle de Paris, lue
 * ici pour que la page et le serveur parlent du même jour.
 */

import type { PageServerLoad } from './$types';
import { dateDuJour } from '#lib/games/comptes/comptes.ts';
import { hasValidConsent } from '#lib/utils/consent.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

// ============================================================================
// TYPES
// ============================================================================

export interface LigneClassementPeages {
	rank: number;
	firstname: string | null;
	wins: number;
	is_me: boolean;
}

// ============================================================================
// CONSTANTES
// ============================================================================

const logger = createServerLogger('(public)/games/peages/+page.server');

const TAILLE_CLASSEMENT = 30;

// ============================================================================
// LOAD
// ============================================================================

export const load: PageServerLoad = async ({ locals }) => {
	const date = dateDuJour();
	const { user, profile, supabase } = locals;

	// Sans consentement parental, ni gain ni classement : rien n'est lu, pas seulement masqué
	if (!user || !profile || profile.role !== 'student' || !hasValidConsent(profile)) {
		return { date, jourReussi: false, classement: [] as LigneClassementPeages[] };
	}

	const [reussi, classement] = await Promise.all([
		supabase
			.from('peages_daily_wins')
			.select('played_on')
			.eq('student_id', user.id)
			.eq('played_on', date)
			.maybeSingle(),
		supabase.rpc('peages_school_leaderboard', { p_limit: TAILLE_CLASSEMENT })
	]);

	if (reussi.error) logger.error('Grille du jour illisible :', reussi.error);
	if (classement.error) logger.error('Classement des Péages illisible :', classement.error);

	return {
		date,
		jourReussi: reussi.data !== null,
		// null : le classement n'a pas pu être lu (la page le dit, au lieu d'une liste vide)
		classement: classement.error ? null : (classement.data satisfies LigneClassementPeages[])
	};
};
