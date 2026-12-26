/**
 * /blocs/exercices/nouveau — créer un exercice Blocs (journal `blockly-playground`, PR 2c).
 * `?copie=<id>` part d'un exercice du prof (copie : jamais public d'office) ; l'exercice d'un
 * autre, dont la solution n'est pas lisible, est refusé.
 */
import { error } from '@sveltejs/kit';
import { z } from 'zod';

import {
	estDeLAuteur,
	exigerProf,
	lireExercice,
	type ExerciceDeLAuteur
} from '#lib/server/blockly-exercises-pages.ts';

import type { PageServerLoad } from './$types';

const parametresSchema = z.object({ copie: z.uuid().optional() });

export const load: PageServerLoad = async ({ fetch, locals, url }) => {
	await exigerProf(locals, url);
	const parametres = parametresSchema.safeParse({
		copie: url.searchParams.get('copie') ?? undefined
	});
	if (!parametres.success) throw error(400, 'Exercice à copier invalide');
	const { copie } = parametres.data;
	if (!copie) return { copie: null as ExerciceDeLAuteur | null };

	const exercice = await lireExercice(fetch, copie);
	if (!estDeLAuteur(exercice)) throw error(403, 'Tu ne peux copier que tes propres exercices');
	return { copie: exercice };
};
