/**
 * /blocs/exercices/mes-exercices — les exercices Blocs du prof (journal `blockly-playground`,
 * PR 2c) : ouvrir, modifier, copier, supprimer.
 */
import { exigerProf, lireListe } from '#lib/server/blockly-exercises-pages.ts';

import type { PageServerLoad } from './$types';

export const load: PageServerLoad = async ({ fetch, locals, url }) => {
	await exigerProf(locals, url);
	return lireListe(fetch, new URLSearchParams({ mine: 'true', limit: '100' }));
};
