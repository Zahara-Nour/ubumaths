/**
 * Donner une série à des élèves choisis (chantier `donner-serie`)
 * ===============================================================
 *
 * Migration `20261225104653_series_donnees_a_des_eleves.sql` :
 *   - `series_assignments` : le prof donne SA série à un élève (jamais à une classe : ADR 0053,
 *     le travail de la classe passe par le cahier de texte) ;
 *   - `series_assignment_runs` : un passage terminé (toutes les questions répondues), écrit par le
 *     serveur seul. C'est lui qui fait la série, même avec des erreurs.
 *
 * Le navigateur corrige (ADR 0001) : le résultat est une indication, jamais une note.
 */

import type { SupabaseClient } from '@supabase/supabase-js';
import { z } from 'zod';
import { schoolDay } from '#lib/server/course-card-attempts.ts';
import { getAssignableClasses } from '#lib/server/evaluations.ts';
import { readAllRows } from '#lib/server/read-all-rows.ts';
import { getSeries, SERIES_NOT_FOUND_MESSAGE, SeriesError } from '#lib/server/series.ts';
import { getTeacherClassesWithCounts } from '#lib/server/students.ts';
import { getTeacherTestMode } from '#lib/server/test-mode.ts';
import { fetchInChunks } from '#lib/server/utils/chunked-in.ts';
import { uuidSchema } from '#lib/server/validation/common.ts';
import type { Database } from '#lib/types/database.ts';
import type {
	SeriesAssignmentsOverview,
	SeriesAssignmentView,
	SeriesRunResult
} from '#lib/types/series-assignment.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

// ============================================================================
// TYPES
// ============================================================================

type Client = SupabaseClient<Database>;

type RunRow = Pick<
	Database['public']['Tables']['series_assignment_runs']['Row'],
	'assignment_id' | 'total_questions' | 'correct_answers' | 'missed_template_ids' | 'created_at'
>;

export interface RunsSummary {
	runs: number;
	first: SeriesRunResult | null;
	best: SeriesRunResult | null;
	doneAt: string | null;
	/** Modèles ratés au dernier passage */
	missedTemplateIds: string[];
}

// ============================================================================
// CONSTANTES
// ============================================================================

const logger = createServerLogger('server/series-assignments');

const NOTE_MAX = 500;
const MAX_STUDENTS = 200;
const MAX_QUESTIONS = 500;

/** Au-delà, un passage n'est plus gardé : la série est faite depuis longtemps. */
export const MAX_RUNS_PER_ASSIGNMENT = 100;

export const giveSeriesSchema = z.object({
	studentIds: z.array(uuidSchema).min(1, 'Coche au moins un élève').max(MAX_STUDENTS),
	dueDate: z.iso.date('Échéance invalide').nullable(),
	note: z
		.string()
		.trim()
		.max(NOTE_MAX, `La consigne est trop longue (${NOTE_MAX} caractères au plus)`)
		.nullable()
});

export const seriesRunSchema = z
	.object({
		/** Tiré par le navigateur : le renvoi d'un même passage ne compte pas deux fois. */
		runId: uuidSchema,
		total: z.number().int().min(0).max(MAX_QUESTIONS),
		correct: z.number().int().min(0).max(MAX_QUESTIONS),
		missedTemplateIds: z.array(uuidSchema).max(MAX_QUESTIONS)
	})
	.refine((run) => run.correct <= run.total, { message: 'Résultat impossible' });

// ============================================================================
// FONCTIONS PURES
// ============================================================================

function toResult(row: RunRow): SeriesRunResult {
	return { correct: row.correct_answers, total: row.total_questions };
}

/** Part de réussite ; une série de cartes de cours seules (0 question corrigée) vaut 0. */
function ratio(result: SeriesRunResult): number {
	return result.total === 0 ? 0 : result.correct / result.total;
}

/** Premier et meilleur résultat. `rows` : passages d'UNE série donnée, du plus ancien au plus récent. */
export function summarizeRuns(rows: readonly RunRow[]): RunsSummary {
	if (rows.length === 0) {
		return { runs: 0, first: null, best: null, doneAt: null, missedTemplateIds: [] };
	}
	const results = rows.map(toResult);
	return {
		runs: rows.length,
		first: results[0],
		best: results.reduce((best, result) => (ratio(result) > ratio(best) ? result : best)),
		doneAt: rows[0].created_at,
		missedTemplateIds: rows[rows.length - 1].missed_template_ids
	};
}

export function groupRuns(rows: readonly RunRow[]): Map<string, RunRow[]> {
	const byAssignment = new Map<string, RunRow[]>();
	for (const row of rows) {
		const list = byAssignment.get(row.assignment_id) ?? [];
		list.push(row);
		byAssignment.set(row.assignment_id, list);
	}
	return byAssignment;
}

function fullName(person: { firstname: string | null; lastname: string | null } | null): string {
	return `${person?.firstname ?? ''} ${person?.lastname ?? ''}`.trim() || 'Élève sans nom';
}

// ============================================================================
// LECTURE
// ============================================================================

/** La série du prof ; celle d'un autre est « introuvable ». */
async function requireOwnSeries(supabase: Client, teacherId: string, seriesId: string) {
	const series = await getSeries(supabase, seriesId);
	if (!series || series.created_by !== teacherId) {
		throw new SeriesError(404, SERIES_NOT_FOUND_MESSAGE);
	}
	return series;
}

async function readAssignableClasses(supabase: Client, teacherId: string) {
	const [classes, isTestMode] = await Promise.all([
		getTeacherClassesWithCounts(teacherId, supabase),
		getTeacherTestMode(teacherId, supabase)
	]);
	return getAssignableClasses(supabase, classes, isTestMode);
}

async function readTemplateTitles(
	supabase: Client,
	templateIds: string[]
): Promise<Map<string, string>> {
	if (templateIds.length === 0) return new Map();
	const { data, error } = await fetchInChunks(templateIds, (batch) =>
		supabase.from('question_templates').select('id, title').in('id', batch)
	);
	// Les titres ratés sont un complément : le résultat s'affiche sans eux
	if (error) logger.error('Titres des modèles ratés illisibles :', error);
	return new Map((data ?? []).map((row) => [row.id, row.title]));
}

/** Ce que montre la fenêtre « Donner » : les élèves proposés, et ceux qui ont déjà la série. */
export async function getSeriesAssignments(
	supabase: Client,
	teacherId: string,
	seriesId: string
): Promise<SeriesAssignmentsOverview> {
	await requireOwnSeries(supabase, teacherId, seriesId);
	const [classes, rows, runRows] = await Promise.all([
		readAssignableClasses(supabase, teacherId),
		readAllRows(
			(from, to) =>
				supabase
					.from('series_assignments')
					.select(
						'id, student_id, due_date, note, profiles!series_assignments_student_id_fkey(firstname, lastname)'
					)
					.eq('series_id', seriesId)
					.order('created_at')
					.order('id')
					.range(from, to),
			'des séries données'
		),
		readAllRows(
			(from, to) =>
				supabase
					.from('series_assignment_runs')
					.select(
						'assignment_id, total_questions, correct_answers, missed_template_ids, created_at, series_assignments!inner(series_id)'
					)
					.eq('series_assignments.series_id', seriesId)
					.order('created_at')
					.order('id')
					.range(from, to),
			'des passages de série'
		)
	]);

	const runs = groupRuns(runRows);
	const summaries = rows.map((row) => ({ row, summary: summarizeRuns(runs.get(row.id) ?? []) }));
	const titles = await readTemplateTitles(supabase, [
		...new Set(summaries.flatMap(({ summary }) => summary.missedTemplateIds))
	]);

	return {
		classes: classes
			.filter((c) => c.students.length > 0)
			.map((c) => ({
				id: c.id,
				name: c.name,
				students: c.students.map((s) => ({ id: s.id, name: fullName(s) }))
			})),
		assignments: summaries.map(({ row, summary }): SeriesAssignmentView => ({
			id: row.id,
			studentId: row.student_id,
			studentName: fullName(row.profiles),
			dueDate: row.due_date,
			note: row.note,
			runs: summary.runs,
			first: summary.first,
			best: summary.best,
			doneAt: summary.doneAt,
			missedTitles: summary.missedTemplateIds.flatMap((id) => titles.get(id) ?? [])
		}))
	};
}

// ============================================================================
// ÉCRITURE
// ============================================================================

/** Donne la série ; les élèves qui l'ont déjà sont écartés, et comptés. */
export async function giveSeries(
	supabase: Client,
	teacherId: string,
	seriesId: string,
	input: z.infer<typeof giveSeriesSchema>
): Promise<{ title: string; givenTo: string[]; alreadyGiven: number }> {
	const series = await requireOwnSeries(supabase, teacherId, seriesId);
	if (series.items.length === 0) {
		throw new SeriesError(400, 'Cette série ne contient aucune question lisible');
	}
	if (input.dueDate !== null && input.dueDate < schoolDay(new Date())) {
		throw new SeriesError(400, 'Cette échéance est déjà passée');
	}
	const studentIds = [...new Set(input.studentIds)];
	const classes = await readAssignableClasses(supabase, teacherId);
	const known = new Set(classes.flatMap((c) => c.students.map((s) => s.id)));
	if (studentIds.some((id) => !known.has(id))) {
		throw new SeriesError(400, "Un des élèves cochés n'est dans aucune de tes classes");
	}

	// Déjà donnée → aucune ligne rendue : deux onglets ne doublent rien
	const { data, error } = await supabase
		.from('series_assignments')
		.upsert(
			studentIds.map((studentId) => ({
				series_id: seriesId,
				student_id: studentId,
				assigned_by: teacherId,
				due_date: input.dueDate,
				note: input.note || null
			})),
			{ onConflict: 'series_id,student_id', ignoreDuplicates: true }
		)
		.select('student_id');
	if (error) {
		logger.error('Série non donnée :', error);
		throw new SeriesError(500, "La série n'a pas pu être donnée");
	}
	const givenTo = data.map((row) => row.student_id);
	return { title: series.title, givenTo, alreadyGiven: studentIds.length - givenTo.length };
}

/** Retire une série donnée, et ses passages ; les réponses de l'élève restent. */
export async function withdrawSeries(
	supabase: Client,
	seriesId: string,
	assignmentId: string
): Promise<void> {
	const { data, error } = await supabase
		.from('series_assignments')
		.delete()
		.eq('id', assignmentId)
		.eq('series_id', seriesId)
		.select('id');
	if (error) {
		logger.error('Série non retirée :', error);
		throw new SeriesError(500, "La série n'a pas pu être retirée");
	}
	// Refus RLS = zéro ligne, sans erreur
	if (data.length === 0) throw new SeriesError(404, 'Cette série a déjà été retirée');
}

/**
 * Enregistre un passage terminé. `supabase` : client de l'élève, qui prouve que la série lui est
 * donnée ; `service` : seul à pouvoir écrire un passage.
 */
export async function recordSeriesRun(
	supabase: Client,
	service: Client,
	studentId: string,
	assignmentId: string,
	run: z.infer<typeof seriesRunSchema>
): Promise<void> {
	const { data: assignment, error: readError } = await supabase
		.from('series_assignments')
		.select('id')
		.eq('id', assignmentId)
		.eq('student_id', studentId)
		.maybeSingle();
	if (readError) {
		logger.error('Série donnée illisible :', readError);
		throw new SeriesError(500, 'Enregistrement impossible, réessaie dans un instant');
	}
	if (!assignment) throw new SeriesError(404, "Cette série ne t'est plus donnée");

	const { count, error: countError } = await supabase
		.from('series_assignment_runs')
		.select('id', { count: 'exact', head: true })
		.eq('assignment_id', assignmentId);
	if (countError) {
		logger.error('Passages illisibles :', countError);
		throw new SeriesError(500, 'Enregistrement impossible, réessaie dans un instant');
	}
	if ((count ?? 0) >= MAX_RUNS_PER_ASSIGNMENT) return;

	const { error } = await service.from('series_assignment_runs').upsert(
		{
			id: run.runId,
			assignment_id: assignmentId,
			student_id: studentId,
			total_questions: run.total,
			correct_answers: run.correct,
			missed_template_ids: [...new Set(run.missedTemplateIds)]
		},
		{ onConflict: 'id', ignoreDuplicates: true }
	);
	if (error) {
		logger.error('Passage non enregistré :', error);
		throw new SeriesError(500, 'Enregistrement impossible, réessaie dans un instant');
	}
}
