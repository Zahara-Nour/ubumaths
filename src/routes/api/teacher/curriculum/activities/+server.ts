/**
 * API — Journal entry activities (cahier de texte).
 *
 * GET  /api/teacher/curriculum/activities?entry_id=<uuid>   — list activities of an entry
 * POST /api/teacher/curriculum/activities                   — add an activity (6 kinds)
 *
 * Adding an activity that carries curriculum tags — an exercise, a question, an
 * evaluation or a series — reconciles the entry's AUTO coverage. Teacher/admin only.
 */

import { serverErrorResponse } from '#lib/server/utils/error-handler.ts';
import type { RequestHandler } from './$types';
import { requireRoles } from '#lib/server/middleware/auth.ts';
import {
	createActivitySchema,
	activityListQuerySchema
} from '#lib/server/validation/curriculum.ts';
import { curriculumDbError } from '#lib/server/curriculum.ts';
import { reconcileAutoCoverage, TAGGED_ACTIVITY_KINDS } from '#lib/server/curriculum-coverage.ts';
import type { JournalEntryActivity } from '#lib/types/database-helpers.ts';
import type { TablesInsert } from '#lib/types/database.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/teacher/curriculum/activities/+server');

const ACTIVITY_COLS =
	'id, entry_id, kind, exercise_id, question_template_id, evaluation_id, series_id, chapter_id, textbook_ref, label, display_order, created_at';

export const GET: RequestHandler = async ({ url, locals }) => {
	await requireRoles(locals, ['teacher', 'admin']);

	const parsed = activityListQuerySchema.safeParse({ entry_id: url.searchParams.get('entry_id') });
	if (!parsed.success) {
		return Response.json({ error: parsed.error.issues[0].message }, { status: 400 });
	}

	const { data, error: dbErr } = await locals.supabase
		.from('journal_entry_activities')
		.select(ACTIVITY_COLS)
		.eq('entry_id', parsed.data.entry_id)
		.order('display_order', { ascending: true })
		.order('created_at', { ascending: true });

	if (dbErr) {
		logger.error('[curriculum] activities GET failed:', dbErr);
		return Response.json({ error: 'Échec du chargement des activités' }, { status: 500 });
	}

	return Response.json({ activities: (data ?? []) as JournalEntryActivity[] });
};

export const POST: RequestHandler = async ({ request, locals }) => {
	await requireRoles(locals, ['teacher', 'admin']);

	let body: unknown;
	try {
		body = await request.json();
	} catch {
		return Response.json({ error: 'Corps JSON invalide' }, { status: 400 });
	}

	const parsed = createActivitySchema.safeParse(body);
	if (!parsed.success) {
		return Response.json({ error: parsed.error.issues[0].message }, { status: 400 });
	}
	const input = parsed.data;

	// Une série se note seulement si le prof peut la LIRE (RLS de `series`) : la
	// clé étrangère, elle, ignore la RLS, et accepterait la série d'un autre
	// (audit de sécurité, 2026-12-01). Zéro ligne = refus, comme une série inconnue.
	if (input.kind === 'series') {
		const { data: readable, error: seriesErr } = await locals.supabase
			.from('series')
			.select('id')
			.eq('id', input.series_id)
			.maybeSingle();
		if (seriesErr) {
			return serverErrorResponse(
				'api/teacher/curriculum/activities/POST',
				seriesErr,
				'Impossible de vérifier la série'
			);
		}
		if (!readable) return Response.json({ error: 'Série introuvable' }, { status: 400 });
	}

	// Build the insert row per kind (columns not relevant to the kind stay null).
	const row: TablesInsert<'journal_entry_activities'> = {
		entry_id: input.entry_id,
		kind: input.kind,
		display_order: input.display_order ?? 0
	};
	if (input.kind === 'exercise') {
		row.exercise_id = input.exercise_id;
	} else if (input.kind === 'question') {
		row.question_template_id = input.question_template_id;
	} else if (input.kind === 'assessment') {
		row.evaluation_id = input.evaluation_id;
	} else if (input.kind === 'series') {
		row.series_id = input.series_id;
	} else if (input.kind === 'course') {
		row.chapter_id = input.chapter_id ?? null;
		row.label = input.label ?? null;
	} else {
		row.textbook_ref = input.textbook_ref;
		row.label = input.textbook_ref.label;
	}

	const { data, error: dbErr } = await locals.supabase
		.from('journal_entry_activities')
		.insert(row as TablesInsert<'journal_entry_activities'>)
		.select(ACTIVITY_COLS)
		.single();

	if (dbErr) {
		const mapped = curriculumDbError(dbErr);
		if (mapped) return mapped;
		return serverErrorResponse(
			'api/teacher/curriculum/activities/POST',
			dbErr,
			'Impossible d’enregistrer l’activité'
		);
	}

	// Tagged activity → refresh auto coverage of the entry.
	if (TAGGED_ACTIVITY_KINDS.includes(input.kind)) {
		try {
			await reconcileAutoCoverage(locals.supabase, input.entry_id);
		} catch (e) {
			logger.error('[curriculum] reconcile after activity POST failed:', e);
			// activity is created; coverage will re-reconcile on next change.
		}
	}

	return Response.json({ activity: data as JournalEntryActivity }, { status: 201 });
};
