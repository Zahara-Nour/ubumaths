/**
 * Grand Prix : classes du prof proposées au lancement (« Mes séries », panier)
 */
import { getTeacherClassesWithCounts } from '#lib/server/students.ts';
import type { LaunchClass } from '#lib/grand-prix/display.ts';

/** Classes actives du prof : nom et élèves ; en échec, `null` (la carte disparaît) */
export async function loadGrandPrixClasses(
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
