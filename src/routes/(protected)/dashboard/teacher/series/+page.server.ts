/**
 * Page « Séries » (C17, Q27) : les séries du professeur, leur verrou, et les
 * actions Dupliquer / Supprimer. Prof et admin.
 */

import { error, fail } from '@sveltejs/kit';
import type { Actions, PageServerLoad } from './$types';
import { requireRoles } from '#lib/server/middleware/auth.ts';
import { uuidSchema } from '#lib/server/validation/common.ts';
import {
	deleteSeries,
	duplicateSeries,
	getTeacherSeries,
	SeriesError
} from '#lib/server/series.ts';
import { getTeacherClassesWithCounts } from '#lib/server/students.ts';
import type { LaunchClass } from '#lib/grand-prix/display.ts';

export const load: PageServerLoad = async ({ locals }) => {
	const { user, profile } = await requireRoles(locals, ['teacher', 'admin']);
	try {
		const [series, grandPrixClasses] = await Promise.all([
			getTeacherSeries(locals.supabase, user.id),
			// Grand Prix : lancé par le prof, pour une de ses classes (ADR 0051) ; pas l'admin
			profile.role === 'teacher' ? loadGrandPrixClasses(locals, user.id) : null
		]);
		return { series, grandPrixClasses };
	} catch (e) {
		if (e instanceof SeriesError) throw error(e.status, e.message);
		throw e;
	}
};

/** Classes du prof pour le Grand Prix : nom et élèves ; en échec, la carte disparaît */
async function loadGrandPrixClasses(
	locals: App.Locals,
	userId: string
): Promise<LaunchClass[] | null> {
	try {
		const classes = await getTeacherClassesWithCounts(userId, locals.supabase);
		return classes
			.filter((c) => c.is_active)
			.map((c) => ({ id: c.id, name: c.name, studentCount: c.student_count }));
	} catch {
		return null;
	}
}

/** Identifiant de série lu dans le formulaire */
function readSeriesId(formData: FormData): string | null {
	const parsed = uuidSchema.safeParse(formData.get('id'));
	return parsed.success ? parsed.data : null;
}

export const actions: Actions = {
	/** Dupliquer (B12) : « Copie de <titre> », jamais verrouillée */
	duplicate: async ({ request, locals }) => {
		const { user } = await requireRoles(locals, ['teacher', 'admin']);
		const id = readSeriesId(await request.formData());
		if (!id) return fail(400, { message: 'Série invalide' });

		try {
			const copy = await duplicateSeries(locals.supabase, id, user.id);
			return { success: true, seriesId: copy.id };
		} catch (e) {
			if (e instanceof SeriesError) return fail(e.status, { message: e.message });
			throw e;
		}
	},

	/** Supprimer (Q31) : refusé, avec un message clair, si une évaluation l'utilise */
	delete: async ({ request, locals }) => {
		await requireRoles(locals, ['teacher', 'admin']);
		const id = readSeriesId(await request.formData());
		if (!id) return fail(400, { message: 'Série invalide' });

		try {
			await deleteSeries(locals.supabase, id);
			return { success: true };
		} catch (e) {
			if (e instanceof SeriesError) return fail(e.status, { message: e.message });
			throw e;
		}
	}
};
