/**
 * Liste des constructions, ouverte à tous (chantier constructions-publiques, 2026-12-09).
 *
 * Le prof voit tout (publiées et brouillons) en lisant la table ; tous les autres,
 * visiteur sans compte compris, les publiées seules par la fonction
 * `get_public_constructions` (SECURITY DEFINER, colonnes sûres seulement).
 */

import type { PageServerLoad } from './$types';
import { error } from '@sveltejs/kit';
import { createServerLogger } from '#lib/utils/logger.ts';
import { canAuthorConstructionsFrom } from '#lib/server/constructions-access.ts';

const logger = createServerLogger('(public)/constructions/+page.server');

/**
 * Une ligne de la liste des constructions.
 *
 * Les nullabilités reflètent le schéma : `is_public` et les horodatages ont
 * une valeur par défaut en base mais restent nullables. `format` n'est lu que
 * pour le prof (null pour les autres). Le nom de l'auteur n'est pas lu : la
 * page ne l'affiche pas (décision de David, 2026-10-24).
 */
export interface ConstructionListItem {
	id: string;
	title: string;
	description: string | null;
	format: string | null;
	is_public: boolean | null;
	/** Rangement dans la bibliothèque (chantier constructions-bibliotheque). */
	grade: string | null;
	group_label: string | null;
	rank: number | null;
	created_at: string | null;
	updated_at: string | null;
}

export const load: PageServerLoad = async ({ locals: { supabase, profile } }) => {
	const canAuthor = canAuthorConstructionsFrom(profile);

	if (!canAuthor) {
		const { data, error: rpcError } = await supabase.rpc('get_public_constructions');
		if (rpcError) {
			logger.error('Error fetching public constructions:', rpcError);
			throw error(500, 'Erreur lors du chargement des constructions');
		}
		const constructions: ConstructionListItem[] = (data ?? []).map((c) => ({
			...c,
			format: null,
			is_public: true
		}));
		return { constructions, canAuthor };
	}

	const { data: constructions, error: constructionsError } = await supabase
		.from('constructions')
		.select(
			'id, title, description, format, is_public, grade, group_label, rank, created_at, updated_at'
		)
		// Même ordre que `get_public_constructions` : rang, puis titre.
		.order('rank', { ascending: true, nullsFirst: false })
		.order('title', { ascending: true })
		.order('id', { ascending: true });

	if (constructionsError) {
		logger.error('Error fetching constructions:', constructionsError);
		throw error(500, 'Erreur lors du chargement des constructions');
	}

	const items: ConstructionListItem[] = constructions ?? [];
	return { constructions: items, canAuthor };
};
