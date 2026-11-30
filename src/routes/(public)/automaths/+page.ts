import { redirect } from '@sveltejs/kit';
import type { PageLoad } from './$types';

/**
 * Chantier `travail-libre`, PR 1 : le catalogue du prof vit désormais à
 * `/automaths/catalogue`. En attendant la page de travail libre de l'élève,
 * `/automaths` y renvoie (redirection temporaire : l'adresse servira bientôt à
 * autre chose), réglages de l'adresse compris, pour que les anciens liens
 * (`?niveau=6&notion=…`) ouvrent le même catalogue.
 */
export const load: PageLoad = ({ url }) => {
	redirect(307, `/automaths/catalogue${url.search}`);
};
