/**
 * Lancer une série par son lien (`/automaths/serie/<id>`)
 * =======================================================
 *
 * Décision 17 du chantier `cahier-de-texte` (David, 2026-12-08) : toute série
 * se lance par son lien, d'où qu'elle vienne. La composition est relue EN BASE
 * au clic — version à jour — par `get_series_items_for_launch`, qui ne rend
 * qu'elle (ni titre, ni description, ni auteur) ; l'entraînement démarre en
 * Saisie, nombres au hasard, comme le bouton d'une série de Mon cours.
 *
 * @module server/series-launch
 */

import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import { buildSeriesLink } from '#lib/validation/series.ts';
import { parseStoredSeries } from '#lib/server/series-lines.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

// Types
export type SeriesLaunch =
	/** Série inconnue ou supprimée */
	| { status: 'introuvable' }
	/** Base injoignable : panne passagère, pas une série absente */
	| { status: 'panne' }
	/** La série existe mais n'a plus de question lisible */
	| { status: 'vide' }
	/** Adresse relative de l'entraînement en Saisie */
	| { status: 'pret'; href: string };

// Constantes
const logger = createServerLogger('server/series-launch');

/**
 * Où mène le lien d'une série. `seriesId` doit déjà être un uuid validé.
 */
export async function resolveSeriesLaunch(
	supabase: SupabaseClient<Database>,
	seriesId: string
): Promise<SeriesLaunch> {
	const { data, error } = await supabase.rpc('get_series_items_for_launch', {
		p_series_id: seriesId
	});
	if (error) {
		logger.error('[series-launch] composition illisible :', error.message);
		return { status: 'panne' };
	}
	if (data === null || data === undefined) return { status: 'introuvable' };

	// Composition vide, ancienne forme ou abîmée : rien à lancer.
	const items = Array.isArray(data) && data.length === 0 ? null : parseStoredSeries(seriesId, data);
	if (!items) return { status: 'vide' };

	return { status: 'pret', href: buildSeriesLink('', items, { mode: 'typing' }) };
}
