/**
 * /blocs/exercices/[id]/modifier — modifier un exercice Blocs (journal `blockly-playground`,
 * PR 2c). Réservé à l'auteur : l'API ne rend la solution qu'à lui.
 */
import { error } from '@sveltejs/kit';

import { estDeLAuteur, exigerProf, lireExercice } from '#lib/server/blockly-exercises-pages.ts';

import type { PageServerLoad } from './$types';

export const load: PageServerLoad = async ({ fetch, locals, params, url }) => {
	await exigerProf(locals, url);
	const exercice = await lireExercice(fetch, params.id);
	if (!estDeLAuteur(exercice)) throw error(403, 'Seul l’auteur peut modifier cet exercice');
	return { exercice };
};
