/**
 * GET /api/questions/templates/series?ids=a,b,… — les modèles publiés d'une série
 * ===============================================================================
 *
 * La page de test ouverte par un lien (sans passer par le catalogue ni le
 * panier) lisait TOUS les modèles publiés (`/all`, 15 Mo, 2 à 5 s avant le
 * premier octet, mesuré en prod le 2026-12-09). Elle ne lit plus que ceux de
 * sa série : au plus 50 (`MAX_SERIES_ITEMS`).
 *
 * Mêmes règles que `/all` : modèles publiés seulement, colonnes de
 * `TEMPLATE_COLUMNS` (sans les cas de test), lecture par un client ANONYME
 * (la réponse gardée par Vercel est servie à tous), échec en 500 sans en-tête
 * de cache. Un identifiant inconnu ou non publié est absent de la réponse,
 * sans erreur : la ligne de la série est sautée, comme avec la liste complète.
 *
 * Le navigateur trie les identifiants (`questionTemplatesCache`) : une même
 * série donne la même adresse, donc la même entrée du cache de Vercel.
 */

import { error } from '@sveltejs/kit';
import { z } from 'zod';
import type { RequestHandler } from './$types';
import { createServerLogger } from '#lib/utils/logger.ts';
import { createAnonymousSupabase } from '#lib/server/anonymous-supabase.ts';
import { TEMPLATE_COLUMNS } from '#lib/server/question-template-columns.ts';
import { PUBLIC_TEMPLATES_CACHE_HEADERS } from '#lib/server/templates-cache-headers.ts';
import { MAX_SERIES_ITEMS } from '#lib/validation/series.ts';

const logger = createServerLogger('api/questions/templates/series/+server');

/** Longueur d'un UUID : borne la chaîne avant de la découper */
const UUID_LENGTH = 36;

/** `ids` : 1 à 50 UUID séparés par des virgules (doublons retirés) */
const idsSchema = z
	.string()
	.min(1)
	.max(MAX_SERIES_ITEMS * (UUID_LENGTH + 1))
	.transform((value) => value.split(','))
	.pipe(z.array(z.string().uuid()).min(1).max(MAX_SERIES_ITEMS))
	.transform((ids) => [...new Set(ids)]);

export const GET: RequestHandler = async ({ url, setHeaders }) => {
	const parsed = idsSchema.safeParse(url.searchParams.get('ids') ?? '');
	if (!parsed.success) {
		throw error(400, 'Liste de modèles invalide');
	}

	const { data: templates, error: readError } = await createAnonymousSupabase()
		.from('question_templates')
		.select(TEMPLATE_COLUMNS)
		.eq('status', 'published')
		.in('id', parsed.data);

	if (readError || !templates) {
		logger.error('[GET /api/questions/templates/series] Error fetching templates:', readError);
		throw error(500, 'Impossible de charger les modèles');
	}

	setHeaders({ ...PUBLIC_TEMPLATES_CACHE_HEADERS });
	return Response.json({ templates });
};
