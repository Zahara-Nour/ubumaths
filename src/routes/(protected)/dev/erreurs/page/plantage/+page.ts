import { dev } from '$app/env';
import { error } from '@sveltejs/kit';
import type { PageLoad } from './$types';

/**
 * Exception inattendue (pas un `error()`), pour voir « Détails techniques »,
 * ou coupure réseau simulée (`?coupure`), pour voir « Connexion perdue ».
 * En dev seulement : en prod, elle polluerait le journal des erreurs.
 */
export const load: PageLoad = ({ url }) => {
	if (!dev) error(404, 'Page introuvable');
	// `?coupure` : l'erreur que lève `fetch` sans réponse (Chrome), pour voir
	// « Connexion perdue » (`#lib/utils/connexion-perdue.ts`)
	if (url.searchParams.has('coupure')) throw new TypeError('Failed to fetch');
	throw new Error('Plantage de démonstration : cette exception est voulue');
};
