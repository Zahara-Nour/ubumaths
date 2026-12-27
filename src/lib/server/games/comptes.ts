/**
 * Les Comptes de Mère Ubu — une grille validée, côté serveur
 * ==========================================================
 *
 * Appelé par `POST /api/games/comptes` (élève connecté, consentement vérifié). Le navigateur
 * dit quelle partie il a jouée (registre, graine du registre libre, date du Compte du jour)
 * et quelles cases il a rayées ; le serveur RETIRE la grille de la partie
 * (`#lib/games/comptes/comptes.ts`) et rejuge les cases.
 *
 * Juste ou fausse, la grille est une réponse au modèle de même sorte (`comptes-modele.ts`),
 * enregistrée comme les autres : révision et trace, lieu `recreation` (ADR 0060). Un échec de
 * cet enregistrement se journalise, sans toucher à la réussite ni à la gidouille.
 *
 * Juste seulement, il :
 *
 * - garde le Compte du jour réussi (`comptes_daily_wins`, une ligne par élève et par date) ;
 * - verse la gidouille du jour (`record_game_reward`, type `comptes`), avec la valeur de la
 *   partie pour le bonus de la semaine.
 *
 * Écritures au client service : la table, la fonction et le lieu `recreation` sont fermés aux
 * comptes connectés.
 * L'identité vient de la session (route), jamais du corps de la requête.
 *
 * @module server/games/comptes
 */

import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import type { ComptesGrille } from '#lib/server/validation/games.ts';
import {
	dateDuJour,
	grilleDe,
	jugerComptes,
	valeurDe,
	veilleDe,
	type GrilleComptes
} from '#lib/games/comptes/comptes.ts';
import { modeleDeGrille } from '#lib/server/games/comptes-modele.ts';
import { recordStudentAttempt } from '#lib/server/skill-attempts/record-attempt.ts';
import type { Case } from '#lib/ubumark/types/rayer.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

// ============================================================================
// TYPES
// ============================================================================

export type ComptesRefusCode = 'grille_inconnue' | 'cases_invalides' | 'compte_perime';

export interface ComptesDeps {
	/** Client service : seul à écrire les Comptes du jour, la récompense et la trace */
	service: SupabaseClient<Database>;
	/** Client de l'élève : sa fiche de révision et son paquet Programme */
	eleve: SupabaseClient<Database>;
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
	/** Le verdict du serveur */
	juste: boolean;
	/** null si la grille est fausse */
	recompense: ComptesRecompense | null;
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

/** Une grille refusée : la route en fait un 400 (inconnue, cases forgées) ou un 409 (Compte d'hier) */
export class ComptesRefus extends Error {
	constructor(readonly code: ComptesRefusCode) {
		super(code);
		this.name = 'ComptesRefus';
	}
}

/** Des cases de la grille, chacune une seule fois */
function casesValides(grille: GrilleComptes, rayees: readonly Case[]): boolean {
	const dedans = rayees.every((c) => grille.valeurs[c.ligne - 1]?.[c.col - 1] !== undefined);
	return dedans && new Set(rayees.map((c) => `${c.ligne},${c.col}`)).size === rayees.length;
}

/** Enregistre la réponse (révision et trace) ; un échec se journalise, sans jamais lever */
async function enregistrerReponse(
	deps: ComptesDeps,
	grille: GrilleComptes,
	juste: boolean
): Promise<void> {
	try {
		const trace = await recordStudentAttempt(
			deps.eleve,
			{
				studentId: deps.studentId,
				templateId: modeleDeGrille(grille),
				success: juste,
				withHelp: false,
				place: 'recreation',
				answerParts: null,
				partVerdicts: null
			},
			deps.service
		);
		if (!trace.ok) logger.error(`Réponse des Comptes non enregistrée (${trace.reason})`);
	} catch (e) {
		logger.error('Réponse des Comptes non enregistrée :', e);
	}
}

/** Reçoit une grille validée par l'élève ; lève `ComptesRefus` si elle est forgée ou périmée */
export async function rendreGrille(
	deps: ComptesDeps,
	{ partie, rayees, renvoi }: ComptesGrille
): Promise<ComptesResultat> {
	const grille = grilleDe(partie);
	if (grille === null) throw new ComptesRefus('grille_inconnue');
	if (!casesValides(grille, rayees)) throw new ComptesRefus('cases_invalides');
	const { juste } = jugerComptes(grille, rayees);

	if (partie.kind === 'jour') {
		const aujourdhui = dateDuJour(deps.maintenant);
		if (partie.date !== aujourdhui) {
			// Compte d'hier rendu après minuit : il ne gagne plus rien, la réponse compte
			// (sauf « Réessayer » la gidouille : elle est déjà enregistrée)
			if (partie.date === veilleDe(aujourdhui) && !renvoi)
				await enregistrerReponse(deps, grille, juste);
			throw new ComptesRefus('compte_perime');
		}
	}

	if (!juste) {
		await enregistrerReponse(deps, grille, false);
		return { juste: false, recompense: null, compte_du_jour_nouveau: null };
	}

	let compteDuJourNouveau: boolean | null = null;
	if (partie.kind === 'jour') {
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

	// Après le Compte du jour : s'il échoue (500), l'élève renvoie tout, rien n'est compté deux fois
	if (!renvoi) await enregistrerReponse(deps, grille, true);

	if (deps.schoolId === null) {
		return { juste: true, recompense: 'sans_ecole', compte_du_jour_nouveau: compteDuJourNouveau };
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
		return { juste: true, recompense: 'echec', compte_du_jour_nouveau: compteDuJourNouveau };
	}
	const versee = Array.isArray(recompense) ? recompense[0]?.actual_reward : undefined;
	return {
		juste: true,
		recompense: typeof versee === 'number' && versee > 0 ? 'versee' : 'deja_gagnee',
		compte_du_jour_nouveau: compteDuJourNouveau
	};
}
