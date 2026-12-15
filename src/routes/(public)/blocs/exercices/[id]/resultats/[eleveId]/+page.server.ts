/**
 * /blocs/exercices/[id]/resultats/[eleveId] — les essais d'un élève sur un exercice Blocs
 * (journal `blockly-playground`, PR 3b) : programme de chaque essai en lecture seule, verdict
 * reçu. Lu par l'API, sous la RLS du prof.
 */
import { error } from '@sveltejs/kit';

import type { EssaiLu, LigneResultat } from '#lib/server/blockly-exercise-assignments.ts';
import { estDeLAuteur, exigerProf, lireExercice } from '#lib/server/blockly-exercises-pages.ts';
import { configurationPublique } from '#lib/server/blockly-exercises.ts';
import { validateUuidParam } from '#lib/server/validation/params.ts';

import type { PageServerLoad } from './$types';

export const load: PageServerLoad = async ({ fetch, params, locals, url }) => {
	await exigerProf(locals, url);
	const eleveId = validateUuidParam(params.eleveId, 'eleveId');
	const exercice = await lireExercice(fetch, params.id);
	const base = `/api/blockly-exercises/${encodeURIComponent(exercice.id)}`;

	const [reponseEssais, reponseResultats] = await Promise.all([
		fetch(`${base}/essais?eleve=${eleveId}`),
		fetch(`${base}/resultats`)
	]);
	if (!reponseEssais.ok || !reponseResultats.ok) {
		throw error(500, 'Impossible de charger les essais');
	}
	const { essais } = (await reponseEssais.json()) as { essais: EssaiLu[] };
	const { eleves } = (await reponseResultats.json()) as { eleves: LigneResultat[] };
	const ligne = eleves.find((eleve) => eleve.eleveId === eleveId);
	// Ni au tableau ni d'essai : pas un élève de cet exercice
	if (!ligne && essais.length === 0) throw error(404, 'Élève introuvable');

	const configuration = estDeLAuteur(exercice)
		? configurationPublique(exercice.configuration)
		: exercice.configuration;
	return {
		exercice: { id: exercice.id, title: exercice.title, updated_at: exercice.updated_at },
		valeursDeDepart: configuration.casVisibles[0]?.valeurs ?? {},
		eleve: {
			id: eleveId,
			nom: ligne ? `${ligne.prenom} ${ligne.nom}`.trim() || 'Élève sans nom' : 'Élève',
			essais: ligne?.essais ?? essais.length
		},
		essais
	};
};
