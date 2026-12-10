/**
 * /blocs/exercices/[id]/donner — donner un exercice Blocs (journal `blockly-playground`,
 * PR 3b) : à une classe ou à un élève, date limite et nombre d'essais facultatifs ; liste des
 * affectations, « Retirer ».
 *
 * Tout prof, sur son exercice ou un exercice public (l'API refuse le reste). Les affectations
 * sont lues par l'API ; les classes et les élèves, comme les autres pages « Assigner ».
 * Exercice archivé : pas de formulaire (il ne se donne plus), la liste et « Retirer » restent.
 */
import { error } from '@sveltejs/kit';

import {
	exigerProf,
	lireExercice,
	type AffectationLue
} from '#lib/server/blockly-exercises-pages.ts';
import { getAssignmentTargets, getUnassignedStudents } from '#lib/server/students.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

import type { PageServerLoad } from './$types';

const logger = createServerLogger('(public)/blocs/exercices/[id]/donner/+page.server');

// ============================================================================
// FUNCTIONS
// ============================================================================

function nomDeLEleve(eleve: {
	full_name: string | null;
	firstname: string | null;
	lastname: string | null;
}): string {
	const nom = `${eleve.firstname ?? ''} ${eleve.lastname ?? ''}`.trim();
	return nom || eleve.full_name || 'Élève sans nom';
}

// ============================================================================
// LOAD
// ============================================================================

export const load: PageServerLoad = async ({ fetch, params, locals, url }) => {
	await exigerProf(locals, url);
	const profId = locals.user?.id;
	if (!profId) throw error(401, 'Connexion requise');
	const exercice = await lireExercice(fetch, params.id);
	const auteur = 'solution' in exercice;
	if (!auteur && !exercice.is_public) throw error(404, 'Exercice introuvable');

	const [reponse, classes, horsClasse] = await Promise.all([
		fetch(`/api/blockly-exercises/${encodeURIComponent(exercice.id)}/affectations`),
		getAssignmentTargets(profId, locals.supabase),
		getUnassignedStudents(profId, locals.supabase)
	]);
	if (!reponse.ok) {
		logger.error('Affectations illisibles :', reponse.status);
		throw error(500, 'Impossible de charger les affectations');
	}
	const { affectations } = (await reponse.json()) as { affectations: AffectationLue[] };

	// Un élève peut être dans plusieurs classes : une seule fois dans la liste
	const eleves = new Map<string, { id: string; nom: string; classe: string | null }>();
	for (const classe of classes) {
		for (const eleve of classe.students) {
			if (!eleves.has(eleve.id)) {
				eleves.set(eleve.id, { id: eleve.id, nom: nomDeLEleve(eleve), classe: classe.name });
			}
		}
	}
	for (const eleve of horsClasse) {
		if (!eleves.has(eleve.id)) {
			eleves.set(eleve.id, { id: eleve.id, nom: nomDeLEleve(eleve), classe: null });
		}
	}

	return {
		exercice: {
			id: exercice.id,
			title: exercice.title,
			is_public: exercice.is_public,
			archive: exercice.archived_at !== null
		},
		auteur,
		affectations,
		classes: classes.map((classe) => ({
			id: classe.id,
			nom: classe.name,
			eleves: classe.students.length
		})),
		eleves: [...eleves.values()].sort((a, b) => a.nom.localeCompare(b.nom, 'fr'))
	};
};
