import { error } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { removeFromClassSchema } from '#lib/server/validation/admin.ts';
import { requireAdmin } from '#lib/server/middleware/auth.ts';
import { activeClassIds } from '#lib/server/admin-user-classes.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/admin/remove-from-class/+server');

export const POST: RequestHandler = async ({ request, locals }) => {
	// ✅ SECURITY: admin elevation OR real admin login. Privileged ops run via the
	// returned admin-context client so RLS attributes them to the admin.
	const { supabase } = await requireAdmin(locals);

	// ✅ SECURITY: Validate input with Zod
	const body = await request.json();
	const validation = removeFromClassSchema.safeParse(body);

	if (!validation.success) {
		throw error(400, validation.error.issues[0].message);
	}

	const { userId, classId } = validation.data;

	// ARCHIVER, et non supprimer. Décision de David du 2026-09-13 : « je veux
	// garder la trace du passage ».
	//
	// Un DELETE effaçait la ligne, et avec elle la jointure dont dépend la
	// relecture rétroactive : l'ancien élève perdait les énoncés de TOUT ce
	// qu'on lui avait donné. Il gardait ses résultats et perdait son classeur.
	//
	// Archiver conserve cette lecture pour la période où il était inscrit, et
	// le trigger `trg_class_members_left_at` horodate son départ — ce qui
	// l'empêche de recevoir ce qui sera distribué ensuite.
	//
	// ⚠️ `.select()` n'est pas décoratif : une mise à jour refusée par la RLS, ou
	// qui ne trouve aucune inscription, touche zéro ligne SANS erreur. L'écran
	// annonçait alors un retrait qui n'avait pas eu lieu.
	const { data: archivedMemberships, error: archiveError } = await supabase
		.from('class_members')
		.update({ status: 'archived' })
		.eq('student_id', userId)
		.eq('class_id', classId)
		.select('id');

	if (archiveError) {
		logger.error('Archive error:', archiveError);
		return Response.json({ error: archiveError.message }, { status: 400 });
	}

	if (!archivedMemberships || archivedMemberships.length === 0) {
		return Response.json(
			{ error: 'Inscription introuvable : élève non retiré de la classe' },
			{ status: 404 }
		);
	}

	// Fetch the updated profile with all classes
	const { data: updatedProfile, error: fetchError } = await supabase
		.from('profiles')
		.select('*, schools(name), class_members(class_id, status)')
		.eq('id', userId)
		.single();

	if (fetchError) {
		logger.error('Fetch error:', fetchError);
		return Response.json({ error: fetchError.message }, { status: 400 });
	}

	// Classes d'aujourd'hui : une classe quittée garde son inscription, archivée
	const profileWithClasses = {
		...updatedProfile,
		class_ids: activeClassIds(updatedProfile.class_members)
	};

	return Response.json({ success: true, profile: profileWithClasses });
};
