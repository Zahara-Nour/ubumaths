/**
 * Lien d'une série : `/automaths/serie/<id>`
 *
 * Toute série se lance par son lien, d'où qu'elle vienne (décision 17 du
 * chantier `cahier-de-texte`) : élève, visiteur du lien public du cahier, sans
 * compte. La série est relue en base au clic, puis l'entraînement démarre en
 * Saisie (`/automaths/test?modeles=…&mode=typing`).
 *
 * Identifiant mal formé, série inconnue ou supprimée : le MÊME 404, sans
 * appeler la base pour un identifiant mal formé. Série sans question : la page
 * le dit. Base injoignable : 503 (panne passagère, pas « série supprimée »).
 */

import { error, redirect } from '@sveltejs/kit';
import { z } from 'zod';
import { resolveSeriesLaunch } from '#lib/server/series-launch.ts';
import type { PageServerLoad } from './$types';

const MESSAGE_INTROUVABLE = 'Cette série n’existe pas ou a été supprimée';

export const load: PageServerLoad = async ({ params, locals, setHeaders }) => {
	setHeaders({ 'X-Robots-Tag': 'noindex, nofollow' });

	const id = z.string().uuid().safeParse(params.id);
	if (!id.success) throw error(404, MESSAGE_INTROUVABLE);

	const launch = await resolveSeriesLaunch(locals.supabase, id.data);
	if (launch.status === 'introuvable') throw error(404, MESSAGE_INTROUVABLE);
	if (launch.status === 'panne') {
		throw error(503, 'La série ne peut pas être lue pour l’instant : réessaie dans un moment');
	}
	if (launch.status === 'pret') redirect(303, launch.href);

	return {};
};
