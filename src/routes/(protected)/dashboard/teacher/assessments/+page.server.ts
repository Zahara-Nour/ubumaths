/**
 * Page « Évaluations » (Q27) : les évaluations du professeur, chacune avec sa
 * série et sa forme. Les séries se gèrent dans « Séries ». Publier, archiver,
 * désarchiver (D22).
 */

import { error, fail } from '@sveltejs/kit';
import type { Actions, PageServerLoad } from './$types';
import { requireRoles } from '#lib/server/middleware/auth.ts';
import { uuidSchema } from '#lib/server/validation/common.ts';
import type { EvaluationStatus } from '#lib/types/evaluation.ts';
import {
	EvaluationError,
	getTeacherEvaluations,
	setEvaluationStatus
} from '#lib/server/evaluations.ts';

export const load: PageServerLoad = async ({ locals }) => {
	const { user } = await requireRoles(locals, ['teacher', 'admin']);
	try {
		return { evaluations: await getTeacherEvaluations(locals.supabase, user.id) };
	} catch (e) {
		if (e instanceof EvaluationError) throw error(e.status, e.message);
		throw e;
	}
};

/**
 * Changer le statut du contrôle dont l'id est dans le formulaire. `from` : le
 * statut attendu (publier = un brouillon ; archiver = un publié ; désarchiver
 * = un archivé).
 */
async function changeStatus(
	request: Request,
	locals: App.Locals,
	status: EvaluationStatus,
	from?: EvaluationStatus
) {
	await requireRoles(locals, ['teacher', 'admin']);
	const id = uuidSchema.safeParse((await request.formData()).get('id'));
	if (!id.success) return fail(400, { message: 'Contrôle invalide' });

	try {
		await setEvaluationStatus(locals.supabase, id.data, status, from);
		return { success: true };
	} catch (e) {
		if (e instanceof EvaluationError) return fail(e.status, { message: e.message });
		throw e;
	}
}

export const actions: Actions = {
	/** Publier un brouillon (seulement un brouillon : un archivé se désarchive) */
	publish: ({ request, locals }) => changeStatus(request, locals, 'published', 'draft'),
	/** Archiver un contrôle publié (D22) : l'élève garde sa note, ne compose plus */
	archive: ({ request, locals }) => changeStatus(request, locals, 'archived', 'published'),
	/** Remettre un contrôle archivé parmi les publiés */
	unarchive: ({ request, locals }) => changeStatus(request, locals, 'published', 'archived')
};
