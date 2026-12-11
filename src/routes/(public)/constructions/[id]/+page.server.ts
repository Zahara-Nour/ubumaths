/**
 * Lecteur d'une construction, ouvert à tous (chantier constructions-publiques, 2026-12-09).
 *
 * Le prof lit la table (brouillons compris) ; tous les autres, visiteur sans compte
 * compris, passent par `get_public_construction` (SECURITY DEFINER) qui ne rend
 * qu'une construction publiée. Brouillon, inconnue ou identifiant mal formé : la
 * même 404, pour ne pas confirmer qu'un brouillon existe.
 */

import type { PageServerLoad } from './$types';
import { error } from '@sveltejs/kit';
import { z } from 'zod';
import { createServerLogger } from '#lib/utils/logger.ts';
import { canAuthorConstructionsFrom } from '#lib/server/constructions-access.ts';

const logger = createServerLogger('(public)/constructions/[id]/+page.server');

const NOT_FOUND = 'Construction introuvable';

const idSchema = z.uuid();

export interface ConstructionDetail {
	id: string;
	title: string;
	description: string | null;
	dsl_script: string | null;
	is_public: boolean;
	created_at: string | null;
	updated_at: string | null;
}

export const load: PageServerLoad = async ({ params, locals: { supabase, profile } }) => {
	const id = idSchema.safeParse(params.id);
	if (!id.success) throw error(404, NOT_FOUND);
	const canAuthor = canAuthorConstructionsFrom(profile);

	if (!canAuthor) {
		const { data, error: rpcError } = await supabase.rpc('get_public_construction', {
			p_id: id.data
		});
		if (rpcError) {
			logger.error('Error fetching public construction:', rpcError);
			throw error(500, 'Erreur lors du chargement de la construction');
		}
		const row = data?.[0];
		if (!row) throw error(404, NOT_FOUND);
		const construction: ConstructionDetail = { ...row, is_public: true };
		return { construction, canAuthor };
	}

	const { data: row, error: constructionError } = await supabase
		.from('constructions')
		.select('id, title, description, dsl_script, is_public, created_at, updated_at')
		.eq('id', id.data)
		.maybeSingle();

	if (constructionError) {
		logger.error('Error fetching construction:', constructionError);
		throw error(500, 'Erreur lors du chargement de la construction');
	}
	if (!row) throw error(404, NOT_FOUND);

	const construction: ConstructionDetail = { ...row, is_public: row.is_public === true };
	return { construction, canAuthor };
};
