/**
 * Cours particuliers du professeur, au format iCalendar (S5)
 *
 * Lu SANS COMPTE par Calendrier d'Apple : le jeton de l'adresse est le seul secret. Jeton faux,
 * mal formé ou remplacé : le même 404. Une panne rend 500, jamais un agenda vide (l'abonnement
 * effacerait alors tous les cours).
 */

import { error } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { calendarTokenSchema, readCalendarByToken } from '#lib/server/lesson-calendar.ts';
import { rateLimit } from '#lib/server/middleware/rateLimit.ts';
import { rateLimitSubject } from '#lib/server/rate-limit-subject.ts';
import { lessonCalendar } from '#lib/utils/lesson-calendar.ts';

const MAX_PER_MINUTE = 30;
const NOT_FOUND = 'Page introuvable';

export const GET: RequestHandler = async ({ params, getClientAddress }) => {
	const token = calendarTokenSchema.safeParse(params.token);
	if (!token.success) throw error(404, NOT_FOUND);
	await rateLimit(`agenda:${rateLimitSubject(getClientAddress())}`, MAX_PER_MINUTE, 60_000);

	const lessons = await readCalendarByToken(token.data);
	if (lessons === null) throw error(404, NOT_FOUND);

	return new Response(lessonCalendar(lessons), {
		headers: {
			'Content-Type': 'text/calendar; charset=utf-8',
			'Content-Disposition': 'inline; filename="cours.ics"',
			'Cache-Control': 'private, no-store',
			'X-Robots-Tag': 'noindex, nofollow'
		}
	});
};
