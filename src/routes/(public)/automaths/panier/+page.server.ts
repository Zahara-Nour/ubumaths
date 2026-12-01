import type { PageServerLoad } from './$types';
import { createServerLogger } from '#lib/utils/logger.ts';
import { loadActiveNodes } from '#lib/server/classification-nodes.ts';
import { listPlacementNames, type PlacementNames } from '#lib/server/series.ts';
import type { TreeNode } from '#lib/questions/classification-tree.ts';

const logger = createServerLogger('(public)/automaths/panier/+page.server');

/**
 * Panier : rôle du visiteur seulement (enregistrer une série = prof ou admin).
 * Les modèles viennent du cache de l'onglet (`questionTemplatesCache`).
 */
export const load: PageServerLoad = async ({ locals }) => {
	const { supabase } = locals;

	// Get user role if authenticated
	const { user } = await locals.safeGetSession();
	let userRole: string | null = null;

	if (user) {
		const { data: profile, error: profileError } = await supabase
			.from('profiles')
			.select('role')
			.eq('id', user.id)
			.single();

		// Élément de contexte : le repli d'affichage existe déjà, mais son absence ne
		// doit pas se confondre avec une donnée réellement vide.
		if (profileError && profileError.code !== 'PGRST116') {
			logger.error('Contexte illisible :', profileError);
		}

		userRole = profile?.role || null;
	}

	// Arbre des notions : pour ranger la série enregistrée (prof et admin seulement).
	// Illisible, la fenêtre s'ouvre sans ces deux choix plutôt que de bloquer la page.
	// Noms de groupe et de partie déjà écrits par le prof : proposés à la saisie.
	let nodes: TreeNode[] = [];
	let placementNames: PlacementNames = { groupNames: [], partNames: [] };
	if (user && (userRole === 'teacher' || userRole === 'admin')) {
		const [loadedNodes, names] = await Promise.all([
			loadActiveNodes(supabase).catch((e: unknown) => {
				logger.error('Arbre des notions illisible :', e);
				return [];
			}),
			listPlacementNames(supabase, user.id)
		]);
		nodes = loadedNodes;
		placementNames = names;
	}

	return {
		userRole,
		nodes,
		placementNames
	};
};
