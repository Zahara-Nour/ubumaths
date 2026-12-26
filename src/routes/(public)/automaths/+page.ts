import { redirect } from '@sveltejs/kit';
import { isCatalogueLink } from '#lib/questions/free-practice.ts';
import type { PageLoad } from './$types';

/**
 * Chantier `travail-libre` : `/automaths` est la page de travail libre (PR 2) ;
 * le catalogue du prof vit à `/automaths/catalogue` (PR 1). Un ancien lien du
 * catalogue, qui porte ses réglages (`?niveau=6&notion=…`), y renvoie encore,
 * réglages gardés. Le « Vu en classe » lu par le serveur (PR 3) est transmis.
 */
export const load: PageLoad = ({ url, data }) => {
	if (isCatalogueLink(url.searchParams)) {
		redirect(307, '/automaths/catalogue' + url.search);
	}
	return { seenInClass: data?.seenInClass ?? [] };
};
