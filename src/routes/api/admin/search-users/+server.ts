import { error } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { searchUsersSchema } from '#lib/server/validation/admin.ts';
import { requireAdmin } from '#lib/server/middleware/auth.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/admin/search-users/+server');

/**
 * Adresse personnelle d'un élève à identifiant → l'adresse de son compte, la seule que cherche
 * la fonction SQL ; sinon, le texte tel quel. L'adresse entière : un morceau ne suffit pas.
 */
async function accountEmailOf(
	supabase: Awaited<ReturnType<typeof requireAdmin>>['supabase'],
	searchTerm: string
): Promise<string> {
	const email = searchTerm.trim().toLowerCase();
	if (!email.includes('@')) return searchTerm;
	const owner = await supabase
		.from('student_emails')
		.select('student_id')
		.eq('email', email)
		.maybeSingle();
	const account = owner.data
		? await supabase.from('profiles').select('email').eq('id', owner.data.student_id).maybeSingle()
		: null;
	const readError = owner.error ?? account?.error;
	if (readError) {
		logger.error('Student email lookup error:', readError.code);
		throw error(500, 'La recherche a échoué');
	}
	return account?.data?.email ?? searchTerm;
}

export const GET: RequestHandler = async ({ url, locals }) => {
	// ✅ SECURITY: admin elevation OR real admin login. Privileged search runs via the
	// returned admin-context client so RLS attributes it to the admin.
	const { supabase } = await requireAdmin(locals);

	// ✅ SECURITY: Validate query parameters with Zod
	const validation = searchUsersSchema.safeParse({
		query: url.searchParams.get('q') || '',
		role: url.searchParams.get('role') || undefined,
		limit: url.searchParams.get('limit') || undefined
	});

	if (!validation.success) {
		logger.error('Search validation error:', validation.error.issues);
		throw error(400, validation.error.issues[0].message);
	}

	const { query: searchTerm, limit } = validation.data;

	// Return empty array for short queries (less than 3 chars)
	if (searchTerm.length < 3) {
		return Response.json({ users: [] });
	}

	// Use RPC function for accent-insensitive search (e.g., "zoe" finds "Zoé")
	const { data: users, error: searchError } = await supabase.rpc('search_users_unaccent', {
		search_term: await accountEmailOf(supabase, searchTerm),
		result_limit: limit
	});

	// Une panne n'est pas « aucun résultat » : rendre 200 avec une liste vide
	// faisait conclure à l'admin que l'élève n'existait pas.
	if (searchError) {
		logger.error('Search error:', searchError);
		throw error(500, 'La recherche a échoué');
	}

	// `search_users_unaccent` ne rend ni le statut ni le nom complet ; la fiche en a besoin :
	// « Réinitialiser le mot de passe » n'apparaît que pour un élève approuvé (V320), et la
	// suppression définitive fait retaper le nom complet d'un élève sans prénom ou sans nom
	// (le serveur compare avec la même règle). Lus à part plutôt que de
	// changer le type de retour de la fonction SQL (une migration pour une colonne).
	const ids = (users ?? []).map((user: { id: string }) => user.id);
	const extraById = new Map<string, { status: string; full_name: string | null }>();
	if (ids.length > 0) {
		const { data: extras, error: extraError } = await supabase
			.from('profiles')
			.select('id, status, full_name')
			.in('id', ids);
		if (extraError) {
			logger.error('Profile lookup error:', extraError);
			throw error(500, 'La recherche a échoué');
		}
		for (const row of extras ?? []) extraById.set(row.id, row);
	}

	// Transform the result to match expected format
	// RPC returns school_name directly, map it to schools object for consistency
	const usersWithSchools = users?.map(
		(user: {
			id: string;
			email: string;
			firstname: string;
			lastname: string;
			role: string;
			school_id: string;
			grade: string;
			is_test: boolean;
			created_at: string;
			updated_at: string;
			school_name: string | null;
			class_ids: string[];
		}) => ({
			...user,
			status: extraById.get(user.id)?.status ?? null,
			full_name: extraById.get(user.id)?.full_name ?? null,
			schools: user.school_name ? { name: user.school_name } : null
		})
	);

	return Response.json({ users: usersWithSchools || [] });
};
