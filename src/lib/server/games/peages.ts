/**
 * Les Péages d'Empoche-les-Bains — une grille vérifiée, côté serveur
 * ==================================================================
 *
 * Appelé par `POST /api/games/peages` (élève connecté, consentement vérifié). Le navigateur dit
 * quelle partie il a jouée (campagne, et numéro, graine ou date) et le chemin tracé ; le serveur
 * RETIRE la grille de la partie (`#lib/games/peages/peages.ts`) et refait le calcul.
 *
 * Juste ou fausse, la grille est une réponse au modèle de même sorte (`peages-modele.ts`),
 * enregistrée comme les autres : révision et trace, lieu `recreation` (ADR 0060). Un échec de
 * cet enregistrement se journalise, sans toucher à la réussite ni à la gidouille. Une grille
 * d'apprentissage est refusée : elle ne compte pas.
 *
 * Juste seulement, il :
 *
 * - garde le jour réussi (`peages_daily_wins`, une ligne par élève et par date : Péage ou Écluse,
 *   la journée compte pour un ; David, Q17) ;
 * - verse la gidouille du jour (`record_game_reward`, type `peages`), avec la valeur de la
 *   partie pour le bonus de la semaine.
 *
 * Écritures au client service : la table, la fonction et le lieu `recreation` sont fermés aux
 * comptes connectés. L'identité vient de la session (route), jamais du corps de la requête.
 *
 * @module server/games/peages
 */

import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import type { PeagesGrille } from '#lib/server/validation/games.ts';
import { dateDuJour, veilleDe } from '#lib/games/comptes/comptes.ts';
import {
	estApprentissage,
	grilleDe,
	jugerPeages,
	valeurDe,
	type GrillePeages
} from '#lib/games/peages/peages.ts';
import { MODELES_TRAVERSER } from '#lib/server/games/peages-modele.ts';
import { recordStudentAttempt } from '#lib/server/skill-attempts/record-attempt.ts';
import type { Case } from '#lib/ubumark/types/traverser.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

// ============================================================================
// TYPES
// ============================================================================

export type PeagesRefusCode =
	'grille_inconnue' | 'grille_apprentissage' | 'chemin_invalide' | 'grille_perimee';

export interface PeagesDeps {
	/** Client service : seul à écrire les jours réussis, la récompense et la trace */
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
 * - `deja_gagnee` : la gidouille du jour des Péages est déjà gagnée ;
 * - `sans_ecole` : élève sans école, pas de fuseau pour compter le jour, rien versé ;
 * - `echec` : la récompense n'a pas pu s'écrire (la grille reste réussie ; renvoyer est sûr)
 */
export type PeagesRecompense = 'versee' | 'deja_gagnee' | 'sans_ecole' | 'echec';

export interface PeagesResultat {
	/** Le verdict du serveur */
	juste: boolean;
	/** null si la grille est fausse */
	recompense: PeagesRecompense | null;
}

// ============================================================================
// CONSTANTES
// ============================================================================

const logger = createServerLogger('server/games/peages');

// ============================================================================
// FONCTIONS
// ============================================================================

/** Une grille refusée : la route en fait un 400, ou un 409 pour la grille d'hier */
export class PeagesRefus extends Error {
	constructor(readonly code: PeagesRefusCode) {
		super(code);
		this.name = 'PeagesRefus';
	}
}

/**
 * Un chemin que l'écran permet d'envoyer : de l'entrée à la sortie, de case voisine en case
 * voisine, chaque case une fois au plus.
 */
function cheminValide({ colonnes, lignes }: GrillePeages, chemin: readonly Case[]): boolean {
	const premiere = chemin[0];
	const derniere = chemin[chemin.length - 1];
	if (premiere?.ligne !== 1 || premiere.col !== 1) return false;
	if (derniere.ligne !== lignes || derniere.col !== colonnes) return false;
	if (new Set(chemin.map((c) => `${c.ligne},${c.col}`)).size !== chemin.length) return false;
	return chemin.every((c, i) => {
		if (c.ligne < 1 || c.ligne > lignes || c.col < 1 || c.col > colonnes) return false;
		if (i === 0) return true;
		const avant = chemin[i - 1];
		return Math.abs(avant.ligne - c.ligne) + Math.abs(avant.col - c.col) === 1;
	});
}

/** Enregistre la réponse (révision et trace) ; un échec se journalise, sans jamais lever */
async function enregistrerReponse(
	deps: PeagesDeps,
	grille: GrillePeages,
	juste: boolean
): Promise<void> {
	try {
		const trace = await recordStudentAttempt(
			deps.eleve,
			{
				studentId: deps.studentId,
				templateId: MODELES_TRAVERSER[grille.sorte],
				success: juste,
				withHelp: false,
				place: 'recreation',
				answerParts: null,
				partVerdicts: null
			},
			deps.service
		);
		if (!trace.ok) logger.error(`Réponse des Péages non enregistrée (${trace.reason})`);
	} catch (e) {
		logger.error('Réponse des Péages non enregistrée :', e);
	}
}

/** Garde le jour réussi ; un jour déjà réussi (l'autre grille, un renvoi) reste une seule ligne */
async function garderJour(deps: PeagesDeps, date: string): Promise<void> {
	const { error } = await deps.service
		.from('peages_daily_wins')
		.upsert(
			{ student_id: deps.studentId, played_on: date },
			{ onConflict: 'student_id,played_on', ignoreDuplicates: true }
		);
	if (error) throw new Error(`Grille du jour non enregistrée : ${error.message}`);
}

async function verserGidouille(deps: PeagesDeps, valeur: number): Promise<PeagesRecompense> {
	if (deps.schoolId === null) return 'sans_ecole';
	const { data, error } = await deps.service.rpc('record_game_reward', {
		p_student_id: deps.studentId,
		p_game_type: 'peages',
		p_game_id: crypto.randomUUID(),
		p_theoretical_reward: valeur,
		p_school_id: deps.schoolId
	});
	if (error) {
		// La grille reste réussie ; la page dit « Gidouille non enregistrée » et propose de renvoyer
		logger.error('Récompense des Péages non enregistrée :', error);
		return 'echec';
	}
	const versee = Array.isArray(data) ? data[0]?.actual_reward : undefined;
	return typeof versee === 'number' && versee > 0 ? 'versee' : 'deja_gagnee';
}

/** Reçoit une grille vérifiée par l'élève ; lève `PeagesRefus` si elle est forgée ou périmée */
export async function rendrePeage(
	deps: PeagesDeps,
	{ partie, chemin, renvoi }: PeagesGrille
): Promise<PeagesResultat> {
	if (estApprentissage(partie)) throw new PeagesRefus('grille_apprentissage');
	const grille = grilleDe(partie);
	if (grille === null) throw new PeagesRefus('grille_inconnue');
	if (!cheminValide(grille, chemin)) throw new PeagesRefus('chemin_invalide');
	const { juste } = jugerPeages(grille, chemin);

	if (partie.kind === 'jour') {
		const aujourdhui = dateDuJour(deps.maintenant);
		if (partie.date !== aujourdhui) {
			// Grille d'hier rendue après minuit : elle ne gagne plus rien, la réponse compte
			if (partie.date === veilleDe(aujourdhui) && !renvoi)
				await enregistrerReponse(deps, grille, juste);
			throw new PeagesRefus('grille_perimee');
		}
	}

	if (!juste) {
		await enregistrerReponse(deps, grille, false);
		return { juste: false, recompense: null };
	}

	// Avant la réponse : s'il échoue (500), l'élève renvoie tout, rien n'est compté deux fois
	if (partie.kind === 'jour') await garderJour(deps, partie.date);
	if (!renvoi) await enregistrerReponse(deps, grille, true);
	return { juste: true, recompense: await verserGidouille(deps, valeurDe(partie)) };
}
