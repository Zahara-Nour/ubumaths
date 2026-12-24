/**
 * Les Épures d'Achras — chargement de la page
 * ===========================================
 *
 * Page publique : les 20 épures, tirées des modèles publiés (lus au client anonyme), les mêmes
 * pour tous. Une épure dont le modèle n'est plus publié manque dans la liste : la page la dit
 * indisponible.
 *
 * Élève connecté, avec consentement : en plus, l'épure du jour (date de Paris, lue ici pour que
 * la page et le serveur parlent du même jour), déjà gagnée ou non, et le classement de son école
 * (fonction bornée à l'école, `epures_school_leaderboard`).
 */

import type { PageServerLoad } from './$types';
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import type { FigureEpure } from '#lib/games/epures/epures.ts';
import { dateDuJour } from '#lib/games/comptes/comptes.ts';
import { createAnonymousSupabase } from '#lib/server/anonymous-supabase.ts';
import { lireEpureDuJour, lireEpures } from '#lib/server/games/epures-modeles.ts';
import { hasValidConsent } from '#lib/utils/consent.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

// ============================================================================
// TYPES
// ============================================================================

export interface LigneClassementEpures {
	rank: number;
	firstname: string | null;
	wins: number;
	is_me: boolean;
}

type FigureDuJour = FigureEpure & { empreinte: string };

export interface JourEpures {
	date: string;
	/** null : aucune épure disponible aujourd'hui */
	epure: FigureDuJour | null;
	gagnee: boolean;
	/** null : le classement n'a pas pu être lu (la page le dit, au lieu d'une liste vide) */
	classement: LigneClassementEpures[] | null;
}

// ============================================================================
// CONSTANTES
// ============================================================================

const logger = createServerLogger('(public)/games/epures/+page.server');

const TAILLE_CLASSEMENT = 30;

// ============================================================================
// FONCTIONS
// ============================================================================

async function lireCampagne(modeles: SupabaseClient<Database>) {
	try {
		return await lireEpures(modeles);
	} catch (e) {
		logger.error('Épures illisibles :', e);
		return null;
	}
}

async function lireFigureDuJour(
	modeles: SupabaseClient<Database>,
	date: string
): Promise<FigureDuJour | null> {
	try {
		const epure = await lireEpureDuJour(modeles, date);
		if (epure === null) return null;
		const { templateId: _modele, ...figure } = epure;
		return figure;
	} catch (e) {
		logger.error('Épure du jour illisible :', e);
		return null;
	}
}

async function lireJour(
	modeles: SupabaseClient<Database>,
	eleve: SupabaseClient<Database>,
	studentId: string
): Promise<JourEpures> {
	const date = dateDuJour();
	const [epure, gagnee, classement] = await Promise.all([
		lireFigureDuJour(modeles, date),
		eleve
			.from('epures_daily_wins')
			.select('played_on')
			.eq('student_id', studentId)
			.eq('played_on', date)
			.maybeSingle(),
		eleve.rpc('epures_school_leaderboard', { p_limit: TAILLE_CLASSEMENT })
	]);
	if (gagnee.error) logger.error('Épure du jour gagnée illisible :', gagnee.error);
	if (classement.error) logger.error('Classement des Épures illisible :', classement.error);
	return {
		date,
		epure,
		gagnee: gagnee.data !== null,
		classement: classement.error ? null : classement.data
	};
}

// ============================================================================
// LOAD
// ============================================================================

export const load: PageServerLoad = async ({ locals }) => {
	const modeles = createAnonymousSupabase();
	const { user, profile, supabase } = locals;
	const joueLeJour = user && profile?.role === 'student' && hasValidConsent(profile);
	const [epures, jour] = await Promise.all([
		lireCampagne(modeles),
		joueLeJour ? lireJour(modeles, supabase, user.id) : null
	]);
	return { epures, jour };
};
