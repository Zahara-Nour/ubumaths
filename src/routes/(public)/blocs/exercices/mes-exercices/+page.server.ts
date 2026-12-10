/**
 * /blocs/exercices/mes-exercices — les exercices Blocs du prof (journal `blockly-playground`,
 * PR 2c) : ouvrir, modifier, copier, supprimer. Deux onglets (journal `blockly-suites` § 2,
 * Q6 A) : « En cours » et « Archivés » (`?onglet=archives`).
 */
import { exigerProf, lireListe } from '#lib/server/blockly-exercises-pages.ts';

import type { PageServerLoad } from './$types';

export const load: PageServerLoad = async ({ fetch, locals, url }) => {
	await exigerProf(locals, url);
	// Toute autre valeur : l'onglet « En cours »
	const archives = url.searchParams.get('onglet') === 'archives';
	const parametres = new URLSearchParams({ mine: 'true', limit: '100' });
	if (archives) parametres.set('archived', 'true');
	return { ...(await lireListe(fetch, parametres)), archives };
};
