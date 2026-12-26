/**
 * API — Exercise ↔ curriculum point tagging.
 *
 * GET    /api/teacher/curriculum/exercise-tags?exercise_id=<uuid>  — points tagged on an exercise
 * POST   /api/teacher/curriculum/exercise-tags                     — tag (exercise_id, point_id)
 * DELETE /api/teacher/curriculum/exercise-tags?exercise_id=&point_id=  — untag
 *
 * Tagging an exercise drives auto coverage when the exercise is referenced
 * in a cahier de texte entry. Teacher/admin only.
 */

import { serverErrorResponse } from '#lib/server/utils/error-handler.ts';
import type { RequestHandler } from './$types';
import { requireRoles } from '#lib/server/middleware/auth.ts';
import {
	exerciseTagSchema,
	exerciseTagListQuerySchema
} from '#lib/server/validation/curriculum.ts';
import { curriculumDbError } from '#lib/server/curriculum.ts';
import { offProgrammeWriteRefusal } from '#lib/server/exercise-off-programme.ts';
import { readPointStatus } from '#lib/server/curriculum-point-status.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/teacher/curriculum/exercise-tags/+server');

export const GET: RequestHandler = async ({ url, locals }) => {
	await requireRoles(locals, ['teacher', 'admin']);

	const parsed = exerciseTagListQuerySchema.safeParse({
		exercise_id: url.searchParams.get('exercise_id')
	});
	if (!parsed.success) {
		return Response.json({ error: parsed.error.issues[0].message }, { status: 400 });
	}

	const { data, error: dbErr } = await locals.supabase
		.from('exercise_curriculum_points')
		.select('exercise_id, point_id, created_at')
		.eq('exercise_id', parsed.data.exercise_id);

	if (dbErr) {
		logger.error('[curriculum] exercise-tags GET failed:', dbErr);
		return Response.json({ error: 'Échec du chargement des tags' }, { status: 500 });
	}

	return Response.json({ tags: data ?? [] });
};

export const POST: RequestHandler = async ({ request, locals }) => {
	await requireRoles(locals, ['teacher', 'admin']);

	let body: unknown;
	try {
		body = await request.json();
	} catch {
		return Response.json({ error: 'Corps JSON invalide' }, { status: 400 });
	}

	const parsed = exerciseTagSchema.safeParse(body);
	if (!parsed.success) {
		return Response.json({ error: parsed.error.issues[0].message }, { status: 400 });
	}

	// B3 : un point archivé ne se tague pas (retirer le tag reste permis, par le DELETE).
	let status: Awaited<ReturnType<typeof readPointStatus>>;
	try {
		status = await readPointStatus(locals.supabase, parsed.data.point_id);
	} catch (e) {
		logger.error('[curriculum] exercise-tags POST point read failed:', e);
		return Response.json({ error: 'Erreur serveur' }, { status: 500 });
	}
	if (status === 'introuvable') {
		return Response.json({ error: 'Référence introuvable' }, { status: 400 });
	}
	if (status === 'archive') {
		return Response.json({ error: 'Point archivé' }, { status: 400 });
	}

	const { error: dbErr } = await locals.supabase
		.from('exercise_curriculum_points')
		.insert({ exercise_id: parsed.data.exercise_id, point_id: parsed.data.point_id });

	if (dbErr) {
		// 23505 = already tagged → idempotent success
		if (dbErr.code === '23505') {
			return Response.json({ success: true, alreadyTagged: true });
		}
		const offProgramme = offProgrammeWriteRefusal(dbErr);
		if (offProgramme) return Response.json({ error: offProgramme }, { status: 400 });
		const mapped = curriculumDbError(dbErr);
		if (mapped) return mapped;
		return serverErrorResponse(
			'api/teacher/curriculum/exercise-tags/POST',
			dbErr,
			'Impossible d’enregistrer l’étiquette'
		);
	}

	return Response.json({ success: true }, { status: 201 });
};

export const DELETE: RequestHandler = async ({ url, locals }) => {
	await requireRoles(locals, ['teacher', 'admin']);

	const parsed = exerciseTagSchema.safeParse({
		exercise_id: url.searchParams.get('exercise_id'),
		point_id: url.searchParams.get('point_id')
	});
	if (!parsed.success) {
		return Response.json({ error: 'exercise_id et point_id requis (UUID)' }, { status: 400 });
	}

	// `.select()` : un refus RLS rend zéro ligne sans erreur, il ne doit pas passer pour un succès.
	// En pratique, le 404 veut dire « déjà retiré » : la policy (`is_teacher_or_admin`, sur toutes
	// les lignes) laisse tout faire au professeur et à l'admin, seuls appelants admis par `requireRoles`.
	const { data: deleted, error: dbErr } = await locals.supabase
		.from('exercise_curriculum_points')
		.delete()
		.eq('exercise_id', parsed.data.exercise_id)
		.eq('point_id', parsed.data.point_id)
		.select('point_id');

	if (dbErr) {
		const mapped = curriculumDbError(dbErr);
		if (mapped) return mapped;
		logger.error('[curriculum] exercise-tags DELETE failed:', dbErr);
		return Response.json({ error: 'Erreur serveur' }, { status: 500 });
	}
	if (!deleted || deleted.length === 0) {
		return Response.json({ error: 'Tag introuvable ou non modifiable' }, { status: 404 });
	}

	return Response.json({ success: true });
};
