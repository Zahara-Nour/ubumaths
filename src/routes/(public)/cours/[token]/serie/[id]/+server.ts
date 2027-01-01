/**
 * Une série du cours, ouverte depuis le lien du cours (ADR 0025).
 *
 * Accessible SANS COMPTE. La page du cours ne porte qu'une adresse courte par
 * série ; ici, le serveur relit le cours (même fonction SQL que la page : jeton
 * valide, chapitre visible, série publiée) et renvoie vers l'entraînement avec
 * la composition DU MOMENT. Une composition écrite dans la page doublait son
 * poids (piste 6 de `docs/wip/amelioration-progress.md`).
 *
 * Jeton invalide, série inexistante, dépubliée, d'une autre classe,
 * composition illisible : le MÊME 404.
 */

import { error } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { z } from 'zod';
import {
	courseShareTokenSchema,
	findCourseSeriesLaunchHref,
	INVALID_COURSE_LINK,
	resolveCourseShareToken
} from '#lib/server/course-share-tokens.ts';

export const GET: RequestHandler = async ({ params, locals }) => {
	const token = courseShareTokenSchema.safeParse(params.token);
	const chapterSeriesId = z.string().uuid().safeParse(params.id);
	if (!token.success || !chapterSeriesId.success) {
		throw error(404, INVALID_COURSE_LINK);
	}

	const course = await resolveCourseShareToken(locals.supabase, token.data);
	const href = course ? findCourseSeriesLaunchHref(course, chapterSeriesId.data) : null;
	if (!href) {
		throw error(404, INVALID_COURSE_LINK);
	}

	// Ni indexée, ni mise en cache : la série peut changer, le lien être retiré
	return new Response(null, {
		status: 303,
		headers: {
			Location: href,
			'X-Robots-Tag': 'noindex, nofollow',
			'Cache-Control': 'no-store'
		}
	});
};
