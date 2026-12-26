/**
 * /blocs/exercices/[id] — un exercice Blocs, côté élève (journal `blockly-playground`, PR 2c).
 * Ouvert sans compte si l'exercice est public ; sinon à son auteur, ou à l'élève à qui il est
 * donné (404 pour les autres, comme l'API). L'auteur reçoit la même page, avec « Modifier » ;
 * tout prof, « Donner » et « Résultats ».
 *
 * Élève connecté à qui l'exercice est donné (PR 3b) : ses essais et UNE affectation, celle à
 * son nom d'abord, sinon la plus ancienne de ses classes (comme « Vérifier » côté serveur).
 */
import {
	ESSAIS_LUS_MAX,
	plafondEssais,
	type EssaiLu
} from '#lib/server/blockly-exercise-assignments.ts';
import {
	estDeLAuteur,
	estProf,
	lireExercice,
	type ExerciceDeLEleve
} from '#lib/server/blockly-exercises-pages.ts';
import { configurationPublique } from '#lib/server/blockly-exercises.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

import type { PageServerLoad } from './$types';

const logger = createServerLogger('(public)/blocs/exercices/[id]/+page.server');

// ============================================================================
// TYPES
// ============================================================================

interface AffectationDeLEleve {
	id: string;
	aSonNom: boolean;
	dueDate: string | null;
	maxAttempts: number | null;
	essaisFaits: number;
}

interface ReponseEssais {
	essais: EssaiLu[];
	reussi: boolean;
	affectations: AffectationDeLEleve[];
}

// ============================================================================
// FUNCTIONS
// ============================================================================

/** Les essais de l'élève connecté ; null : rien à montrer (pas donné, ou pas élève). */
async function lireTravail(
	fetch: typeof globalThis.fetch,
	exerciceId: string
): Promise<{
	affectation: AffectationDeLEleve;
	/** Essais permis : le nombre du prof, sinon le plafond caché. */
	plafond: number;
	essais: EssaiLu[];
	/** Les essais relus sont bornés (`ESSAIS_LUS_MAX`) : d'autres, plus anciens, existent. */
	historiqueCoupe: boolean;
	reussi: boolean;
} | null> {
	const reponse = await fetch(`/api/blockly-exercises/${encodeURIComponent(exerciceId)}/essais`);
	if (!reponse.ok) {
		// La page reste utilisable sans l'historique ; « Vérifier » compte quand même l'essai
		logger.error('Essais illisibles :', reponse.status);
		return null;
	}
	const lu = (await reponse.json()) as ReponseEssais;
	const affectation =
		lu.affectations.find((candidate) => candidate.aSonNom) ?? lu.affectations[0] ?? null;
	if (!affectation) return null;
	return {
		affectation,
		plafond: plafondEssais({ max_attempts: affectation.maxAttempts }),
		essais: lu.essais,
		historiqueCoupe: lu.essais.length >= ESSAIS_LUS_MAX,
		reussi: lu.reussi
	};
}

// ============================================================================
// LOAD
// ============================================================================

export const load: PageServerLoad = async ({ fetch, params, locals }) => {
	const lu = await lireExercice(fetch, params.id);
	let exercice: ExerciceDeLEleve;
	let auteur = false;
	if (estDeLAuteur(lu)) {
		// La page de l'élève, même pour l'auteur : rien de la solution n'est envoyé au navigateur
		const { solution: _solution, author_id: _auteur, configuration, ...reste } = lu;
		exercice = { ...reste, configuration: configurationPublique(configuration) };
		auteur = true;
	} else {
		exercice = lu;
	}

	const prof = await estProf(locals);
	const travail = locals.user && !prof ? await lireTravail(fetch, exercice.id) : null;
	return { exercice, auteur, prof, travail };
};
