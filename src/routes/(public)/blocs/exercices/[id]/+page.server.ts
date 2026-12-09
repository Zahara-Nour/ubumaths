/**
 * /blocs/exercices/[id] — un exercice Blocs, côté élève (journal `blockly-playground`, PR 2c).
 * Ouvert sans compte si l'exercice est public ; sinon à son auteur seul (404 pour les autres,
 * comme l'API). L'auteur reçoit la même page, avec « Modifier ».
 */
import { estDeLAuteur, lireExercice } from '#lib/server/blockly-exercises-pages.ts';
import { configurationPublique } from '#lib/server/blockly-exercises.ts';

import type { PageServerLoad } from './$types';

export const load: PageServerLoad = async ({ fetch, params }) => {
	const exercice = await lireExercice(fetch, params.id);
	if (estDeLAuteur(exercice)) {
		// La page de l'élève, même pour l'auteur : rien de la solution n'est envoyé au navigateur
		const { solution: _solution, author_id: _auteur, configuration, ...reste } = exercice;
		return {
			exercice: { ...reste, configuration: configurationPublique(configuration) },
			auteur: true
		};
	}
	return { exercice, auteur: false };
};
