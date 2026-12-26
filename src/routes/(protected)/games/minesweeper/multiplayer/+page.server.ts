import { error } from '@sveltejs/kit';
import type { PageServerLoad } from './$types';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('(protected)/games/minesweeper/multiplayer/+page.server');

export const load: PageServerLoad = async ({ locals }) => {
	const authUser = locals.user;

	if (!authUser) {
		throw error(401, 'Non authentifié');
	}

	// Get full user profile from profiles table
	const { data: userProfile, error: profileError } = await locals.supabase
		.from('profiles')
		.select('*')
		.eq('id', authUser.id)
		.single();

	if (profileError || !userProfile) {
		logger.error('Failed to load user profile:', profileError);
		throw error(500, 'Impossible de charger le profil utilisateur');
	}

	return { player: userProfile };
};
