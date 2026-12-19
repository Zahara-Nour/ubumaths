/**
 * Les Comptes de Mère Ubu — une grille réussie, côté serveur
 * ==========================================================
 *
 * Appelé par `POST /api/games/comptes` (élève connecté, consentement vérifié). Le navigateur
 * dit quelle partie il a jouée (registre, graine du registre libre, date du Compte du jour)
 * et quelles cases il a rayées ; le serveur RETIRE la grille de la partie
 * (`#lib/games/comptes/comptes.ts`) et rejuge les cases. Juste seulement, il :
 *
 * - garde le Compte du jour réussi (`comptes_daily_wins`, une ligne par élève et par date) ;
 * - verse la gidouille du jour (`record_game_reward`, type `comptes`), avec la valeur de la
 *   partie pour le bonus de la semaine.
 *
 * Écritures au client service : la table et la fonction sont fermées aux comptes connectés.
 * L'identité vient de la session (route), jamais du corps de la requête.
 *
 * @module server/games/comptes
 */

import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import type { ComptesReussite } from '#lib/server/validation/games.ts';
import { dateDuJour, grilleDe, jugerComptes, valeurDe } from '#lib/games/comptes/comptes.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

// ============================================================================
// TYPES
// ============================================================================

export type ComptesRefusCode = 'grille_inconnue' | 'grille_fausse' | 'compte_perime';

export interface ComptesDeps {
	/** Client service : seul à écrire les Comptes du jour et la récompense */
	service: SupabaseClient<Database>;
	/** L'élève de la session */
	studentId: string;
	/** Son école (fuseau du jour compté) ; sans école, aucune gidouille */
	schoolId: string | null;
	maintenant?: Date;
}

/**
 * Ce qu'il est advenu de la gidouille du jour :
 * - `versee` : première grille réussie du jour, 1 gidouille ;
 * - `deja_gagnee` : la gidouille du jour des Comptes est déjà gagnée ;
 * - `sans_ecole` : élève sans école, pas de fuseau pour compter le jour, rien versé ;
 * - `echec` : la récompense n'a pas pu s'écrire (la grille reste réussie ; renvoyer est sûr)
 */
export type ComptesRecompense = 'versee' | 'deja_gagnee' | 'sans_ecole' | 'echec';

export interface ComptesResultat {
	recompense: ComptesRecompense;
	/** Compte du jour : réussi pour la première fois (true), déjà réussi (false) ; null hors Compte du jour */
	compte_du_jour_nouveau: boolean | null;
}

// ============================================================================
// CONSTANTES
// ============================================================================

const logger = createServerLogger('server/games/comptes');

// ============================================================================
// FONCTIONS
// ============================================================================

/** Une grille refusée : la route en fait un 400 (inconnue, fausse) ou un 409 (Compte d'hier) */
export class ComptesRefus extends Error {
	constructor(readonly code: ComptesRefusCode) {
		super(code);
		this.name = 'ComptesRefus';
	}
}

/** Enregistre une grille réussie ; lève `ComptesRefus` si elle ne l'est pas */
export async function enregistrerReussite(
	deps: ComptesDeps,
	{ partie, rayees }: ComptesReussite
): Promise<ComptesResultat> {
	const grille = grilleDe(partie);
	if (grille === null) throw new ComptesRefus('grille_inconnue');
	if (!jugerComptes(grille, rayees).juste) throw new ComptesRefus('grille_fausse');

	let compteDuJourNouveau: boolean | null = null;
	if (partie.kind === 'jour') {
		if (partie.date !== dateDuJour(deps.maintenant)) throw new ComptesRefus('compte_perime');
		const { data, error } = await deps.service
			.from('comptes_daily_wins')
			.upsert(
				{ student_id: deps.studentId, played_on: partie.date },
				{ onConflict: 'student_id,played_on', ignoreDuplicates: true }
			)
			.select('played_on');
		if (error) throw new Error(`Compte du jour non enregistré : ${error.message}`);
		// Doublon ignoré = aucune ligne rendue : déjà réussi aujourd'hui
		compteDuJourNouveau = (data ?? []).length === 1;
	}

	if (deps.schoolId === null) {
		return { recompense: 'sans_ecole', compte_du_jour_nouveau: compteDuJourNouveau };
	}

	const { data: recompense, error: erreurRecompense } = await deps.service.rpc(
		'record_game_reward',
		{
			p_student_id: deps.studentId,
			p_game_type: 'comptes',
			p_game_id: crypto.randomUUID(),
			p_theoretical_reward: valeurDe(partie),
			p_school_id: deps.schoolId
		}
	);
	if (erreurRecompense) {
		// La grille reste réussie ; la page dit « Gidouille non enregistrée » et propose de
		// renvoyer (le Compte du jour est déjà gardé, sans doublon possible)
		logger.error('Récompense des Comptes non enregistrée :', erreurRecompense);
		return { recompense: 'echec', compte_du_jour_nouveau: compteDuJourNouveau };
	}
	const versee = Array.isArray(recompense) ? recompense[0]?.actual_reward : undefined;
	return {
		recompense: typeof versee === 'number' && versee > 0 ? 'versee' : 'deja_gagnee',
		compte_du_jour_nouveau: compteDuJourNouveau
	};
}
