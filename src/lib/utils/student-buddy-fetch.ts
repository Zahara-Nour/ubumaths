/**
 * Lecture du Palotin de l'élève (`GET /api/student/buddy`), partagée par le
 * gain de fin de séance (`buddy-gain.ts`) et la relecture à l'échéance du cache
 * élève (écart L141).
 */
import { z } from 'zod';
import { toBuddyState, type BuddyState } from '#lib/types/buddy.ts';

/** `GET /api/student/buddy` : `{ buddy }` (ligne `student_buddies` ou `null`). */
const buddyRowSchema = z.object({
	buddy: z
		.object({
			student_id: z.string(),
			palotin_type: z.string(),
			xp: z.number(),
			level: z.number(),
			current_streak: z.number(),
			longest_streak: z.number(),
			last_activity_date: z.string().nullable(),
			xp_earned_today: z.number(),
			last_xp_date: z.string().nullable(),
			themes_explored: z.array(z.string()),
			change_count: z.number(),
			equipped_skin_id: z.string().nullable(),
			constance_week_start: z.iso.date().nullable(),
			constance_days_this_week: z.number().int().min(0).max(7),
			chosen_at: z.string().nullable(),
			choice_reminder_dismissed_at: z.string().nullable()
		})
		.nullable()
});

/**
 * Palotin de l'élève depuis le serveur : son état, `null` s'il n'en a pas
 * choisi, `undefined` si la lecture échoue (réseau, statut, réponse mal formée).
 */
export async function fetchStudentBuddy(): Promise<BuddyState | null | undefined> {
	try {
		const response = await fetch('/api/student/buddy');
		if (!response.ok) return undefined;
		const body: unknown = await response.json();
		const parsed = buddyRowSchema.safeParse(body);
		if (!parsed.success) return undefined;
		return parsed.data.buddy ? toBuddyState(parsed.data.buddy) : null;
	} catch {
		return undefined;
	}
}
