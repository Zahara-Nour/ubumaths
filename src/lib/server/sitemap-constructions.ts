/**
 * Constructions listées dans `sitemap.xml` : les publiées (décision de David du
 * 2026-12-09, chantier constructions-publiques : indexées).
 *
 * La lecture passe par un client ANONYME et la fonction `get_public_constructions`
 * (SECURITY DEFINER, publiées seulement) : le plan ne contient que ce qu'un
 * visiteur non connecté peut lire. Une panne rend une liste vide — le plan se sert
 * alors sans elles, jamais en 500.
 *
 * @module lib/server/sitemap-constructions
 */
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('server/sitemap-constructions');

// Types

export interface ConstructionSitemapEntry {
	/** Chemin de la page publique : `/constructions/<id>`. */
	path: string;
	/** Date de dernière modification, AAAA-MM-JJ (UTC) ; absente si la base n'en a pas. */
	lastmod?: string;
}

// Functions

export async function fetchPublicConstructionPages(
	supabase: SupabaseClient<Database>
): Promise<ConstructionSitemapEntry[]> {
	try {
		const { data, error } = await supabase.rpc('get_public_constructions');
		if (error) {
			logger.error('[sitemap] Constructions illisibles, plan servi sans elles :', error);
			return [];
		}
		return (data ?? []).map((row) => {
			const date = row.updated_at ?? row.created_at;
			return {
				path: `/constructions/${encodeURIComponent(row.id)}`,
				...(date ? { lastmod: date.slice(0, 10) } : {})
			};
		});
	} catch (e) {
		logger.error('[sitemap] Lecture des constructions impossible, plan servi sans elles :', e);
		return [];
	}
}
