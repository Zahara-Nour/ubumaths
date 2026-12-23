/**
 * Les Épures d'Achras — chargement de la page
 * ===========================================
 *
 * Page publique : les 20 épures, tirées des modèles publiés (lus au client anonyme), les mêmes
 * pour tous. Une épure dont le modèle n'est plus publié manque dans la liste : la page la dit
 * indisponible.
 */

import type { PageServerLoad } from './$types';
import { createAnonymousSupabase } from '#lib/server/anonymous-supabase.ts';
import { lireEpures } from '#lib/server/games/epures-modeles.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('(public)/games/epures/+page.server');

export const load: PageServerLoad = async () => {
	try {
		return { epures: await lireEpures(createAnonymousSupabase()) };
	} catch (e) {
		logger.error('Épures illisibles :', e);
		return { epures: null };
	}
};
