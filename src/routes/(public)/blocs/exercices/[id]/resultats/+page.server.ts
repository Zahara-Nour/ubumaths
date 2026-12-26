/**
 * /blocs/exercices/[id]/resultats — tableau des élèves d'un exercice Blocs donné (journal
 * `blockly-playground`, PR 3b) : Réussi / Pas encore / Pas commencé, essais, dernier essai.
 * Lu par l'API, sous la RLS du prof.
 */
import { error } from '@sveltejs/kit';

import type { LigneResultat } from '#lib/server/blockly-exercise-assignments.ts';
import { exigerProf, lireExercice } from '#lib/server/blockly-exercises-pages.ts';

import type { PageServerLoad } from './$types';

export const load: PageServerLoad = async ({ fetch, params, locals, url }) => {
	await exigerProf(locals, url);
	const exercice = await lireExercice(fetch, params.id);
	const reponse = await fetch(
		`/api/blockly-exercises/${encodeURIComponent(exercice.id)}/resultats`
	);
	if (!reponse.ok) throw error(500, 'Impossible de charger les résultats');
	const { eleves } = (await reponse.json()) as { eleves: LigneResultat[] };
	return {
		exercice: { id: exercice.id, title: exercice.title, auteur: 'solution' in exercice },
		eleves
	};
};
