/**
 * Les Épures d'Achras — une construction vérifiée, côté serveur
 * =============================================================
 *
 * Appelé par `POST /api/games/epures` (élève connecté, consentement vérifié). Le navigateur
 * envoie le numéro de l'épure (ou la date de l'épure du jour) et ce que l'élève a tracé ; le
 * serveur RETIRE l'épure de son modèle publié et rejuge la construction (`#lib/games/epures/epures.ts`).
 *
 * Toute construction est une réponse au modèle, enregistrée comme les autres : révision et
 * trace, lieu `recreation` (ADR 0060). Juste mais trop longue : réponse JUSTE, sans gain
 * (David, 2026-12-23). Un échec de cet enregistrement se journalise, sans toucher au gain.
 *
 * Gagnée seulement : la gidouille du jour (`record_game_reward`, type `epures`), et pour l'épure
 * du jour une ligne dans `epures_daily_wins` (classement de l'école). Celle d'hier rendue après
 * minuit ne gagne plus rien, mais la réponse compte (David, 2026-12-24).
 *
 * L'identité vient de la session (route), jamais du corps de la requête.
 *
 * @module server/games/epures
 */

import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import type { EpuresConstruction } from '#lib/server/validation/games.ts';
import { dateDuJour, veilleDe } from '#lib/games/comptes/comptes.ts';
import {
	VALEUR_EPURE_DU_JOUR,
	valeurEpure,
	type VerdictEpure
} from '#lib/games/epures/campagne.ts';
import { jugerEpure } from '#lib/games/epures/epures.ts';
import { lireEpure, lireEpureDuJour, rangDuJour } from '#lib/server/games/epures-modeles.ts';
import { recordStudentAttempt } from '#lib/server/skill-attempts/record-attempt.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

// ============================================================================
// TYPES
// ============================================================================

export type EpuresRefusCode =
	'epure_indisponible' | 'construction_illisible' | 'date_invalide' | 'epure_perimee';

export interface EpuresDeps {
	/** Client service : seul à écrire la récompense, la trace et les épures du jour gagnées */
	service: SupabaseClient<Database>;
	/** Client de l'élève : sa fiche de révision et son paquet Programme */
	eleve: SupabaseClient<Database>;
	/** Client anonyme : les modèles publiés, comme la page */
	modeles: SupabaseClient<Database>;
	/** L'élève de la session */
	studentId: string;
	/** Son école (fuseau du jour compté) ; sans école, aucune gidouille */
	schoolId: string | null;
	maintenant?: Date;
}

/** Comme pour les Comptes : `echec` = l'épure reste gagnée, renvoyer est sûr */
export type EpuresRecompense = 'versee' | 'deja_gagnee' | 'sans_ecole' | 'echec';

export interface EpuresResultat {
	verdict: VerdictEpure;
	/** null si l'épure n'est pas gagnée */
	recompense: EpuresRecompense | null;
}

// ============================================================================
// CONSTANTES
// ============================================================================

const logger = createServerLogger('server/games/epures');

// ============================================================================
// FONCTIONS
// ============================================================================

/** Un envoi refusé : 404 (indisponible), 409 (épure du jour périmée) ou 400 (forgé) */
export class EpuresRefus extends Error {
	constructor(readonly code: EpuresRefusCode) {
		super(code);
		this.name = 'EpuresRefus';
	}
}

/** Enregistre la réponse (révision et trace) ; un échec se journalise, sans jamais lever */
async function enregistrerReponse(
	deps: EpuresDeps,
	templateId: string,
	juste: boolean
): Promise<void> {
	try {
		const trace = await recordStudentAttempt(
			deps.eleve,
			{
				studentId: deps.studentId,
				templateId,
				success: juste,
				withHelp: false,
				place: 'recreation',
				// Jamais le tracé d'une figure (ADR 0038)
				answerParts: null,
				partVerdicts: null
			},
			deps.service
		);
		if (!trace.ok) logger.error(`Réponse des Épures non enregistrée (${trace.reason})`);
	} catch (e) {
		logger.error('Réponse des Épures non enregistrée :', e);
	}
}

/** Garde l'épure du jour gagnée, une fois par date ; lève si elle n'a pas pu s'écrire */
async function garderEpureDuJour(deps: EpuresDeps, date: string): Promise<void> {
	const { error } = await deps.service
		.from('epures_daily_wins')
		.upsert(
			{ student_id: deps.studentId, played_on: date },
			{ onConflict: 'student_id,played_on', ignoreDuplicates: true }
		);
	if (error) throw new Error(`Épure du jour non enregistrée : ${error.message}`);
}

async function verserGidouille(deps: EpuresDeps, valeur: number): Promise<EpuresRecompense> {
	if (deps.schoolId === null) return 'sans_ecole';
	const { data, error } = await deps.service.rpc('record_game_reward', {
		p_student_id: deps.studentId,
		p_game_type: 'epures',
		p_game_id: crypto.randomUUID(),
		p_theoretical_reward: valeur,
		p_school_id: deps.schoolId
	});
	if (error) {
		logger.error('Récompense des Épures non enregistrée :', error);
		return 'echec';
	}
	const versee = Array.isArray(data) ? data[0]?.actual_reward : undefined;
	return typeof versee === 'number' && versee > 0 ? 'versee' : 'deja_gagnee';
}

/** Reçoit une construction vérifiée par l'élève ; lève `EpuresRefus` si rien n'est jugeable */
export async function rendreEpure(
	deps: EpuresDeps,
	envoi: EpuresConstruction
): Promise<EpuresResultat> {
	const { construction, renvoi } = envoi;
	const date = 'date' in envoi ? envoi.date : null;
	const aujourdhui = dateDuJour(deps.maintenant);
	const perimee = date !== null && date < aujourdhui;
	if (date !== null) {
		if (rangDuJour(date) === null || date > aujourdhui) throw new EpuresRefus('date_invalide');
		if (perimee && date !== veilleDe(aujourdhui)) throw new EpuresRefus('epure_perimee');
	}

	let epure;
	if ('date' in envoi) {
		const duJour = await lireEpureDuJour(deps.modeles, envoi.date);
		// Figure changée depuis l'ouverture de la page : juger l'ancienne sur la nouvelle
		// compterait fausse une construction juste
		epure = duJour?.empreinte === envoi.empreinte ? duJour : null;
	} else {
		epure = await lireEpure(deps.modeles, envoi.numero);
	}
	if (epure === null) throw new EpuresRefus('epure_indisponible');
	const jugement = jugerEpure(epure, construction);
	if (jugement === null) throw new EpuresRefus('construction_illisible');
	const { verdict } = jugement;

	// Avant la réponse : si l'écriture échoue (500), l'élève renvoie tout, rien n'est compté deux fois
	if (date !== null && !perimee && verdict === 'gagnee') await garderEpureDuJour(deps, date);
	if (!renvoi) await enregistrerReponse(deps, epure.templateId, verdict !== 'fausse');
	if (perimee) throw new EpuresRefus('epure_perimee');

	const valeur = 'date' in envoi ? VALEUR_EPURE_DU_JOUR : valeurEpure(envoi.numero);
	return {
		verdict,
		recompense: verdict === 'gagnee' ? await verserGidouille(deps, valeur) : null
	};
}
