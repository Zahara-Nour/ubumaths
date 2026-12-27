/**
 * Mon profil — données de la page
 *
 * « Changer mon mot de passe » n'est montré qu'aux comptes qui en ont un (fournisseur
 * `email`) : un compte Google seul resterait bloqué sur l'ancien mot de passe demandé.
 */
import type { PageServerLoad } from './$types';
import { hasPasswordLogin } from '#lib/server/child-password.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('(protected)/dashboard/profile/+page.server');

export const load: PageServerLoad = async ({ locals }) => {
	if (!locals.user) return { canChangePassword: false, personalEmail: null };

	// Adresse personnelle confirmée d'un compte à identifiant : l'élève voit la sienne (RLS).
	const { data, error } = await locals.supabase
		.from('student_emails')
		.select('email')
		.eq('student_id', locals.user.id)
		.maybeSingle();
	if (error) logger.error('Adresse personnelle illisible :', error.code);
	return { canChangePassword: hasPasswordLogin(locals.user), personalEmail: data?.email ?? null };
};
