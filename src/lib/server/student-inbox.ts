/**
 * Student Work Inbox — Aggregator
 * ================================
 *
 * Single entry point: `getStudentWorkInbox(supabase, userId)`.
 *
 * Fans out across the four assignment systems (assessments, exercises a l'unite,
 * worksheets, python) and the exercices Blocs in parallel, dedups items
 * reachable by multiple paths (direct + class), and buckets the result into the 5 sections the UI renders.
 *
 * The caller-supplied Supabase client is assumed to already be RLS-scoped to
 * the logged-in user; we don't re-implement access control here.
 */

import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database, Tables } from '#lib/types/database.ts';
import type { StudentWorkInbox, WorkItem, WorkSource } from '#lib/types/student-inbox.ts';
import { formLabel } from '#lib/types/evaluation.ts';
import { createServerLogger } from '#lib/utils/logger.ts';
import { getStudentJournalHomework } from '#lib/server/journal-homework.ts';
import { assessmentMaskFor } from '#lib/server/journal-assessments.ts';
import { contentForReader } from '#lib/resources/references.ts';
import { journalContentPreview } from '#lib/journal/content.ts';
import {
	citedAssessments,
	citedBlocklyExercises,
	citedExercises,
	citedPythonExercises,
	citedSeries,
	citedWorksheets,
	isCitationOnly
} from '#lib/journal/homework-citations.ts';
import {
	fetchStudentCopies,
	readStudentHomeworkWorksheets
} from '#lib/server/journal-homework-worksheets.ts';
import { readStudentHomeworkBlocks } from '#lib/server/journal-homework-blockly.ts';
import { readStudentHomeworkAssessments } from '#lib/server/journal-homework-assessments.ts';
import { readStudentHomeworkExercises } from '#lib/server/journal-homework-exercises.ts';
import { readStudentHomeworkConstructions } from '#lib/server/journal-homework-constructions.ts';
import { readStudentHomeworkPython } from '#lib/server/journal-homework-python.ts';
import { readStudentHomeworkSeries } from '#lib/server/journal-homework-series.ts';

import { readAllRows } from '#lib/server/read-all-rows.ts';
import { groupRuns, summarizeRuns } from '#lib/server/series-assignments.ts';

const logger = createServerLogger('server/student-inbox');

type TypedSupabaseClient = SupabaseClient<Database>;

const DAY_MS = 24 * 60 * 60 * 1000;
const WEEK_MS = 7 * DAY_MS;
const LATE_ARCHIVE_MS = 30 * DAY_MS;

/**
 * Travail du cahier de texte non coché : « en retard » 7 jours après son
 * échéance, puis il disparaît (30 pour les affectations) — décision de David,
 * ADR 0053, 2026-12-10.
 */
export const HOMEWORK_LATE_ARCHIVE_MS = 7 * DAY_MS;

/**
 * Travail du cahier SANS échéance (classe sans emploi du temps) non coché :
 * gardé dans « Mon travail » ce nombre de jours après la date de sa séance.
 *
 * Décision de David (2026-12-10) : sans borne, une ligne sans échéance
 * s'accumulerait dans « Sans échéance » (3 classes sur 4 n'ont pas d'emploi du
 * temps) ; « jusqu'à la séance suivante » est impossible sans emploi du temps.
 */
export const NO_DEADLINE_KEEP_DAYS = 14;

/**
 * Fenêtre lue en base pour les travaux du cahier : de quoi couvrir le retard
 * (7 j), la ligne sans échéance (14 j) et le « fait » gardé 7 j après la coche
 * d'une ligne déjà en retard. Au-delà, plus rien ne s'affiche.
 */
const HOMEWORK_LOOKBACK_DAYS = 30;

/**
 * Log Supabase errors without aborting the inbox build. A transient failure on
 * one source returns an empty subset for that source — visible to the user as
 * "missing items", surfaced to us via console for diagnostics. We don't throw,
 * because a single failing source shouldn't blank out the whole inbox.
 */
function logError(label: string, error: { message?: string } | null | undefined): void {
	if (error) logger.error(`[student-inbox] ${label}:`, error);
}

// ============================================================================
// PUBLIC ENTRY POINT
// ============================================================================

export async function getStudentWorkInbox(
	supabase: TypedSupabaseClient,
	userId: string
): Promise<StudentWorkInbox> {
	const classIds = await fetchActiveClassIds(supabase, userId);

	const [
		assessmentItems,
		exerciseItems,
		worksheetItems,
		pythonItems,
		pythonNotebookItems,
		pythonFileItems,
		blocklyItems,
		seriesItems,
		homeworkItems
	] = await Promise.all([
		fetchAssessmentItems(supabase, userId, classIds),
		fetchExerciseItems(supabase, userId),
		fetchWorksheetItems(supabase, userId),
		fetchPythonItems(supabase, userId),
		fetchPythonNotebookItems(supabase, userId, classIds),
		fetchPythonFileItems(supabase, userId, classIds),
		fetchBlocklyItems(supabase, userId),
		fetchSeriesItems(supabase, userId, classIds),
		fetchHomeworkItems(supabase, userId)
	]);

	const all = [
		...assessmentItems,
		...exerciseItems,
		...worksheetItems,
		...pythonItems,
		...pythonNotebookItems,
		...pythonFileItems,
		...blocklyItems,
		...seriesItems,
		...homeworkItems
	];
	const deduped = dedupItems(all);
	const now = new Date();
	return bucketize(deduped, now);
}

// ============================================================================
// SHARED HELPERS
// ============================================================================

async function fetchActiveClassIds(
	supabase: TypedSupabaseClient,
	userId: string
): Promise<string[]> {
	const { data, error } = await supabase
		.from('class_members')
		.select('class_id')
		.eq('student_id', userId)
		.eq('status', 'active');

	logError('classMembers', error);
	return (data ?? []).map((row) => row.class_id);
}

/**
 * Dedup precedence: when the same `(source, itemId)` is reached both directly
 * and via class, prefer the direct one (lower friction / authoritative).
 * When both candidates are direct or both are class-based, the latest
 * `assignedAt` wins.
 */
function dedupItems(items: WorkItem[]): WorkItem[] {
	const map = new Map<string, WorkItem>();
	for (const item of items) {
		const key = `${item.source}:${item.itemId}`;
		const existing = map.get(key);
		if (!existing) {
			map.set(key, item);
			continue;
		}
		if (existing.via === 'class' && item.via === 'direct') {
			map.set(key, item);
		} else if (existing.via === item.via && item.assignedAt > existing.assignedAt) {
			map.set(key, item);
		}
	}
	return Array.from(map.values());
}

function bucketize(items: WorkItem[], now: Date): StudentWorkInbox {
	const inbox: StudentWorkInbox = {
		late: [],
		thisWeek: [],
		later: [],
		noDeadline: [],
		doneRecently: []
	};
	const nowMs = now.getTime();

	for (const item of items) {
		if (item.status === 'done') {
			if (!item.doneAt) continue;
			const doneMs = Date.parse(item.doneAt);
			if (Number.isNaN(doneMs)) continue;
			if (nowMs - doneMs > WEEK_MS) continue;
			inbox.doneRecently.push(item);
			continue;
		}

		if (item.dueAt === null) {
			if (isStaleNoDeadlineHomework(item, nowMs)) continue;
			inbox.noDeadline.push(item);
			continue;
		}

		const dueMs = Date.parse(item.dueAt);
		if (Number.isNaN(dueMs)) {
			inbox.noDeadline.push(item);
			continue;
		}

		if (dueMs < nowMs) {
			if (nowMs - dueMs > lateArchiveMs(item)) continue;
			inbox.late.push(item);
		} else if (dueMs <= nowMs + WEEK_MS) {
			inbox.thisWeek.push(item);
		} else {
			inbox.later.push(item);
		}
	}

	const sorter = makeBucketSorter();
	inbox.late.sort(sorter);
	inbox.thisWeek.sort(sorter);
	inbox.later.sort(sorter);
	inbox.noDeadline.sort(sorter);
	inbox.doneRecently.sort(sorter);
	return inbox;
}

/** Durée pendant laquelle un travail non fait reste « en retard ». */
function lateArchiveMs(item: WorkItem): number {
	return item.source === 'homework' ? HOMEWORK_LATE_ARCHIVE_MS : LATE_ARCHIVE_MS;
}

/**
 * Travail du cahier sans échéance, non coché, dont la séance date de plus de
 * {@link NO_DEADLINE_KEEP_DAYS} jours : il quitte « Mon travail ».
 */
function isStaleNoDeadlineHomework(item: WorkItem, nowMs: number): boolean {
	if (item.source !== 'homework') return false;
	const assignedMs = Date.parse(item.assignedAt);
	if (Number.isNaN(assignedMs)) return false;
	return nowMs - assignedMs > NO_DEADLINE_KEEP_DAYS * DAY_MS;
}

function makeBucketSorter() {
	return (a: WorkItem, b: WorkItem) => {
		const aDue = a.dueAt ? Date.parse(a.dueAt) : Number.POSITIVE_INFINITY;
		const bDue = b.dueAt ? Date.parse(b.dueAt) : Number.POSITIVE_INFINITY;
		if (aDue !== bDue) return aDue - bDue;
		const aAssigned = Date.parse(a.assignedAt);
		const bAssigned = Date.parse(b.assignedAt);
		return bAssigned - aAssigned;
	};
}

/**
 * Build a `Map<classId, className>` for the given ids. Returns an empty map
 * when no ids are provided (avoids a `.in('id', [])` round-trip).
 */
async function fetchClassNames(
	supabase: TypedSupabaseClient,
	classIds: string[]
): Promise<Map<string, string>> {
	if (classIds.length === 0) return new Map();
	const { data, error } = await supabase.from('classes').select('id, name').in('id', classIds);
	logError('classNames', error);
	return new Map((data ?? []).map((row) => [row.id, row.name]));
}

// ============================================================================
// ÉVALUATIONS
// ============================================================================

type EvaluationAssignmentJoined = Tables<'evaluation_assignments'> & {
	evaluation:
		| (Pick<Tables<'evaluations'>, 'id' | 'form' | 'deadline' | 'status'> & {
				series: Pick<Tables<'series'>, 'title'> | null;
		  })
		| null;
};

async function fetchAssessmentItems(
	supabase: TypedSupabaseClient,
	userId: string,
	classIds: string[]
): Promise<WorkItem[]> {
	// La RLS ne montre à l'élève que les évaluations PUBLIÉES qui lui sont
	// assignées ; le filtre sur le statut est redit ici par prudence.
	let query = supabase
		.from('evaluation_assignments')
		.select('*, evaluation:evaluations(id, form, deadline, status, series:series(title))');

	if (classIds.length > 0) {
		query = query.or(`student_id.eq.${userId},class_id.in.(${classIds.join(',')})`);
	} else {
		query = query.eq('student_id', userId);
	}

	const { data: assignmentsRaw, error: assignmentsErr } = await query;
	logError('evaluation.assignments', assignmentsErr);
	const assignments = (assignmentsRaw ?? []) as unknown as EvaluationAssignmentJoined[];
	const valid = assignments.filter(
		(a) => a.evaluation !== null && a.evaluation.status === 'published' && a.evaluation.series
	);
	if (valid.length === 0) return [];

	// Tentatives : rattachées à l'ÉVALUATION (test_sessions.evaluation_id)
	const evaluationIds = [...new Set(valid.map((a) => a.evaluation_id))];
	const { data: sessionsRaw, error: sessionsErr } = await supabase
		.from('test_sessions')
		.select('evaluation_id, completed_at, grade')
		.in('evaluation_id', evaluationIds)
		.eq('user_id', userId);
	logError('evaluation.testSessions', sessionsErr);

	const latestCompletionByEvaluation = new Map<string, string>();
	// C13 : la MEILLEURE note (Q36), pas la dernière
	const bestGradeByEvaluation = new Map<string, number>();
	// Tentative ouverte (commencée, pas envoyée) : elle doit rester joignable
	const openEvaluations = new Set<string>();
	for (const session of sessionsRaw ?? []) {
		if (!session.evaluation_id) continue;
		if (!session.completed_at) {
			openEvaluations.add(session.evaluation_id);
			continue;
		}
		if (session.grade !== null && session.grade !== undefined) {
			const grade = Number(session.grade);
			const best = bestGradeByEvaluation.get(session.evaluation_id);
			if (best === undefined || grade > best)
				bestGradeByEvaluation.set(session.evaluation_id, grade);
		}
		const current = latestCompletionByEvaluation.get(session.evaluation_id);
		if (!current || session.completed_at > current) {
			latestCompletionByEvaluation.set(session.evaluation_id, session.completed_at);
		}
	}

	const referencedClassIds = Array.from(
		new Set(valid.map((a) => a.class_id).filter((id): id is string => id !== null))
	);
	const classNames = await fetchClassNames(supabase, referencedClassIds);

	return valid.map<WorkItem>((assignment) => {
		const evaluation = assignment.evaluation!;
		const doneAt = latestCompletionByEvaluation.get(evaluation.id) ?? null;
		const resumable = openEvaluations.has(evaluation.id);
		return {
			source: 'assessment' satisfies WorkSource,
			itemId: evaluation.id,
			assignmentId: assignment.id,
			title: evaluation.series?.title ?? 'Contrôle',
			formLabel: formLabel(evaluation.form),
			bestGrade: bestGradeByEvaluation.get(evaluation.id) ?? null,
			resumable,
			classId: assignment.class_id,
			className: assignment.class_id ? (classNames.get(assignment.class_id) ?? null) : null,
			via: assignment.class_id ? 'class' : 'direct',
			dueAt: evaluation.deadline,
			status: doneAt ? 'done' : 'todo',
			viewed: false,
			doneAt,
			// Point d'entrée : l'identifiant de l'ASSIGNATION. La forme vient de
			// l'évaluation (B15), d'où l'absence de `mode` dans le lien.
			href:
				doneAt && !resumable
					? `/dashboard/student/assessments/${assignment.id}/results`
					: `/automaths/test?assignment=${assignment.id}`,
			assignedAt: assignment.assigned_at
		};
	});
}

// ============================================================================
// EXERCISES A L'UNITE
// ============================================================================

type ExerciseAssignmentRow = Tables<'exercise_assignments'>;
type ExerciseCompletionRow = Tables<'exercise_completions'>;
type ExerciseRow = Tables<'exercises'>;

/**
 * Exercices donnés à l'élève, à SON NOM (mon-travail PR 8, Q36).
 *
 * L'affectation à une CLASSE ouvre l'exercice sans le mettre dans « Mon travail » (ADR 0053),
 * comme les fiches et les exercices Blocs : c'est un travail à faire du cahier qui l'y met, avec
 * son échéance. Pas d'affectation « public » non plus : elle n'ouvre l'exercice à personne
 * (décision du 2026-11-26).
 */
async function fetchExerciseItems(
	supabase: TypedSupabaseClient,
	userId: string
): Promise<WorkItem[]> {
	const { data: assignmentsRaw, error: assignmentsErr } = await supabase
		.from('exercise_assignments')
		.select('*')
		.eq('is_active', true)
		.eq('assigned_to_type', 'student')
		.eq('student_id', userId);
	logError('exercise.assignments', assignmentsErr);

	// Le filtre de la requête, redit : une affectation à une classe ou « public » ne fait pas de carte
	const assignments = ((assignmentsRaw ?? []) as ExerciseAssignmentRow[]).filter(
		(assignment) => assignment.assigned_to_type === 'student' && assignment.student_id === userId
	);
	if (assignments.length === 0) return [];

	const exerciseIds = Array.from(new Set(assignments.map((a) => a.exercise_id)));
	const referencedClassIds = Array.from(
		new Set(assignments.map((a) => a.class_id).filter((id): id is string => id !== null))
	);

	const [exercisesRes, completionsRes, classNames] = await Promise.all([
		supabase.from('exercises').select('id, title').in('id', exerciseIds),
		supabase
			.from('exercise_completions')
			.select('exercise_id, completed_at, last_viewed_at')
			.eq('student_id', userId)
			.in('exercise_id', exerciseIds),
		fetchClassNames(supabase, referencedClassIds)
	]);
	logError('exercise.exercises', exercisesRes.error);
	logError('exercise.completions', completionsRes.error);

	const exerciseById = new Map(
		((exercisesRes.data ?? []) as Pick<ExerciseRow, 'id' | 'title'>[]).map((row) => [row.id, row])
	);
	const completionByExercise = new Map(
		(
			(completionsRes.data ?? []) as Pick<
				ExerciseCompletionRow,
				'exercise_id' | 'completed_at' | 'last_viewed_at'
			>[]
		).map((row) => [row.exercise_id, row])
	);

	return assignments.map<WorkItem>((assignment) => {
		const exercise = exerciseById.get(assignment.exercise_id);
		const completion = completionByExercise.get(assignment.exercise_id);
		const doneAt = completion?.completed_at ?? null;
		return {
			source: 'exercise' satisfies WorkSource,
			itemId: assignment.exercise_id,
			assignmentId: assignment.id,
			title: exercise?.title ?? '',
			classId: assignment.class_id,
			className: assignment.class_id ? (classNames.get(assignment.class_id) ?? null) : null,
			via: assignment.class_id ? 'class' : 'direct',
			dueAt: assignment.optional_deadline,
			status: doneAt ? 'done' : 'todo',
			viewed: completion?.last_viewed_at != null,
			doneAt,
			href: `/dashboard/student/exercises/${assignment.exercise_id}`,
			assignedAt: assignment.assigned_at
		};
	});
}

// ============================================================================
// WORKSHEETS
// ============================================================================

type WorksheetAssignmentRow = Tables<'worksheet_assignments'>;

/**
 * Worksheets are view-only by design (migration `20251212125938_simplify_worksheet_assignments.sql`
 * dropped `submitted_at`, `accessed_at` and `due_at`). No submission, no
 * self-declared completion: each worksheet surfaces as `todo` with `closes_at`
 * as its deadline, and stays in the inbox until the class deadline passes or
 * the teacher revokes the assignment.
 */
async function fetchWorksheetItems(
	supabase: TypedSupabaseClient,
	userId: string
): Promise<WorkItem[]> {
	// `now` évalué par Postgres, pas l'heure de Node : la RLS compare
	// `available_from <= now()` avec l'horloge de la base. Une heure de Node en
	// retard cachait une fiche que l'élève avait déjà le droit de lire — celle
	// tout juste distribuée, dont `available_from` vaut le `now()` de la base.
	const availabilityClause = 'available_from.is.null,available_from.lte.now';

	// Seules les fiches données à l'élève LUI-MÊME (« Donner » à des élèves
	// choisis) entrent dans « Mon travail ». Une distribution à une CLASSE ouvre
	// la fiche sans l'y mettre : le travail de la classe passe par le cahier de
	// texte (ADR 0053, révisée le 2026-12-11 ; Q13 de la PR 2).
	const { data: directLinkRaw, error: directLinkErr } = await supabase
		.from('worksheet_assignment_students')
		.select('assignment_id')
		.eq('student_id', userId);
	logError('worksheet.directLinks', directLinkErr);

	const directAssignmentIds = (directLinkRaw ?? []).map((row) => row.assignment_id);
	if (directAssignmentIds.length === 0) return [];

	const { data: assignmentsRaw, error: assignmentsErr } = await supabase
		.from('worksheet_assignments')
		.select('*')
		.eq('status', 'active')
		.or(availabilityClause)
		.in('id', directAssignmentIds);
	logError('worksheet.directAssignments', assignmentsErr);

	const assignments: WorksheetAssignmentRow[] = assignmentsRaw ?? [];
	if (assignments.length === 0) return [];

	const worksheetIds = Array.from(new Set(assignments.map((a) => a.worksheet_id)));

	// « Fait » : tous les exercices de SA copie positionnés — la version que la
	// base lui fait lire et la déclinaison de son groupe (ADR 0050, 0054), jamais
	// `worksheet_assignments.worksheet_version_id` lu directement. Les fiches
	// sont en consultation seule : l'auto-évaluation est le seul signal.
	let copyOf = new Map<string, Set<string>>();
	try {
		copyOf = await fetchStudentCopies(
			supabase,
			assignments.map((a) => a.id)
		);
	} catch (cause) {
		logger.error('[student-inbox] copies illisibles :', cause);
	}

	const allExerciseIds = Array.from(new Set([...copyOf.values()].flatMap((set) => [...set])));

	const [worksheetsRes, masteryRes] = await Promise.all([
		supabase.from('worksheets').select('id, title').in('id', worksheetIds),
		allExerciseIds.length > 0
			? supabase
					.from('student_exercise_mastery')
					.select('exercise_id, updated_at')
					.eq('student_id', userId)
					.in('exercise_id', allExerciseIds)
			: Promise.resolve({ data: [] as { exercise_id: string; updated_at: string }[], error: null })
	]);
	logError('worksheet.worksheets', worksheetsRes.error);
	logError('worksheet.mastery', masteryRes.error);

	const masteryByExercise = new Map<string, string>();
	for (const row of masteryRes.data ?? []) masteryByExercise.set(row.exercise_id, row.updated_at);

	/** Dernière auto-évaluation si la copie est entièrement positionnée, sinon null. */
	function worksheetDoneAt(assignmentId: string): string | null {
		const exerciseIds = copyOf.get(assignmentId);
		if (!exerciseIds || exerciseIds.size === 0) return null;
		let latest: string | null = null;
		for (const id of exerciseIds) {
			const at = masteryByExercise.get(id);
			if (!at) return null; // un exercice non positionné → fiche non terminée
			if (latest === null || at > latest) latest = at;
		}
		return latest;
	}

	const worksheetById = new Map((worksheetsRes.data ?? []).map((row) => [row.id, row]));

	return assignments.map((assignment) => {
		const worksheet = worksheetById.get(assignment.worksheet_id);
		const doneAt = worksheetDoneAt(assignment.id);
		return {
			source: 'worksheet' satisfies WorkSource,
			itemId: assignment.worksheet_id,
			assignmentId: assignment.id,
			title: assignment.title ?? worksheet?.title ?? '',
			classId: null,
			className: null,
			via: 'direct',
			dueAt: assignment.closes_at,
			status: doneAt ? 'done' : 'todo',
			viewed: masteryByExercise.size > 0,
			doneAt,
			href: `/dashboard/student/worksheets/${assignment.id}`,
			assignedAt: assignment.assigned_at
		};
	});
}

// ============================================================================
// PYTHON EXERCISES
// ============================================================================

type PythonAssignmentRow = Tables<'python_exercise_assignments'>;

/**
 * Exercices Python donnés à l'élève, à SON NOM (mon-travail PR 9). L'affectation à une CLASSE
 * ouvre l'exercice sans le mettre dans « Mon travail » (ADR 0053, comme Q36) : c'est un travail à
 * faire du cahier qui l'y met, avec son échéance.
 *
 * « Fait » = un essai réussi (Q39), acquis pour de bon ; `doneAt` = le premier.
 *
 * Note (A3): `python_exercise_assignments` has no `is_active` column or
 * equivalent soft-delete. A teacher revokes by deleting the row. So no
 * status filter is applied here.
 */
async function fetchPythonItems(
	supabase: TypedSupabaseClient,
	userId: string
): Promise<WorkItem[]> {
	const { data: assignmentsRaw, error: assignmentsErr } = await supabase
		.from('python_exercise_assignments')
		.select('*')
		.eq('student_id', userId);
	logError('python.assignments', assignmentsErr);
	const assignments = (assignmentsRaw ?? []) as PythonAssignmentRow[];
	if (assignments.length === 0) return [];

	const exerciseIds = Array.from(new Set(assignments.map((a) => a.exercise_id)));
	const referencedClassIds = Array.from(
		new Set(assignments.map((a) => a.class_id).filter((id): id is string => id !== null))
	);

	const [exercisesRes, submissionsRes, classNames] = await Promise.all([
		supabase.from('python_exercises').select('id, title').in('id', exerciseIds),
		supabase
			.from('python_exercise_submissions')
			.select('exercise_id, created_at')
			.eq('student_id', userId)
			.eq('is_correct', true)
			.in('exercise_id', exerciseIds),
		fetchClassNames(supabase, referencedClassIds)
	]);
	logError('python.exercises', exercisesRes.error);
	logError('python.submissions', submissionsRes.error);

	const exerciseById = new Map(
		((exercisesRes.data ?? []) as Pick<Tables<'python_exercises'>, 'id' | 'title'>[]).map((row) => [
			row.id,
			row
		])
	);
	const firstSuccessByExercise = new Map<string, string>();
	for (const row of submissionsRes.data ?? []) {
		const current = firstSuccessByExercise.get(row.exercise_id);
		if (!current || row.created_at < current) {
			firstSuccessByExercise.set(row.exercise_id, row.created_at);
		}
	}

	return assignments.map<WorkItem>((assignment) => {
		const exercise = exerciseById.get(assignment.exercise_id);
		const doneAt = firstSuccessByExercise.get(assignment.exercise_id) ?? null;
		return {
			source: 'python' satisfies WorkSource,
			itemId: assignment.exercise_id,
			assignmentId: assignment.id,
			title: exercise?.title ?? '',
			classId: assignment.class_id,
			className: assignment.class_id ? (classNames.get(assignment.class_id) ?? null) : null,
			via: assignment.class_id ? 'class' : 'direct',
			dueAt: assignment.due_date,
			status: doneAt ? 'done' : 'todo',
			viewed: false,
			doneAt,
			href: `/python-exercises/${assignment.exercise_id}`,
			assignedAt: assignment.created_at
		};
	});
}

// ============================================================================
// EXERCICES BLOCS
// ============================================================================

/**
 * Exercices Blocs donnés à l'élève, à SON NOM (journal `blockly-playground`, PR 3b ;
 * mon-travail PR 4, Q20). « Fait » = un essai réussi, acquis pour de bon (§ 11, Q4) ;
 * `doneAt` = le premier. Une affectation retirée disparaît ; les essais, eux, restent.
 *
 * L'affectation à une CLASSE ouvre l'exercice sans le mettre dans « Mon travail » (ADR 0053) :
 * c'est un travail à faire du cahier qui l'y met, avec son échéance.
 */
async function fetchBlocklyItems(
	supabase: TypedSupabaseClient,
	userId: string
): Promise<WorkItem[]> {
	const { data: affectationsLues, error: affectationsErr } = await supabase
		.from('blockly_exercise_assignments')
		.select('id, exercise_id, class_id, student_id, due_date, created_at')
		.eq('student_id', userId);
	logError('blockly.assignments', affectationsErr);
	// Une affectation par élève et par exercice (contrainte d'unicité) : une carte chacune
	const affectations = affectationsLues ?? [];
	if (affectations.length === 0) return [];

	const exerciseIds = Array.from(new Set(affectations.map((a) => a.exercise_id)));
	const referencedClassIds = Array.from(
		new Set(affectations.map((a) => a.class_id).filter((id): id is string => id !== null))
	);

	const [exercicesRes, reussisRes, classNames] = await Promise.all([
		supabase.from('blockly_exercises').select('id, title').in('id', exerciseIds),
		supabase
			.from('blockly_exercise_attempts')
			.select('exercise_id, created_at')
			.eq('student_id', userId)
			.eq('is_correct', true)
			.in('exercise_id', exerciseIds),
		fetchClassNames(supabase, referencedClassIds)
	]);
	logError('blockly.exercises', exercicesRes.error);
	logError('blockly.attempts', reussisRes.error);

	const titreParExercice = new Map((exercicesRes.data ?? []).map((row) => [row.id, row.title]));
	const premierReussi = new Map<string, string>();
	for (const row of reussisRes.data ?? []) {
		const actuel = premierReussi.get(row.exercise_id);
		if (!actuel || row.created_at < actuel) premierReussi.set(row.exercise_id, row.created_at);
	}

	return affectations.map<WorkItem>((affectation) => {
		const doneAt = premierReussi.get(affectation.exercise_id) ?? null;
		return {
			source: 'blockly' satisfies WorkSource,
			itemId: affectation.exercise_id,
			assignmentId: affectation.id,
			title: titreParExercice.get(affectation.exercise_id) ?? '',
			classId: affectation.class_id,
			className: affectation.class_id ? (classNames.get(affectation.class_id) ?? null) : null,
			via: affectation.student_id === userId ? 'direct' : 'class',
			dueAt: affectation.due_date,
			status: doneAt ? 'done' : 'todo',
			viewed: false,
			doneAt,
			href: `/blocs/exercices/${affectation.exercise_id}`,
			assignedAt: affectation.created_at
		};
	});
}

// ============================================================================
// SÉRIES DONNÉES
// ============================================================================

/**
 * Séries données à cet élève (chantier `donner-serie`). « Fait » = un passage terminé, même avec
 * des erreurs ; le titre vient d'une fonction qui ne regarde que l'élève connecté.
 *
 * Élève d'une seule classe (cours particulier) : la série suit son emploi du temps, elle est
 * urgente dès qu'elle est due au prochain cours (« Aujourd'hui »).
 *
 * Passages illisibles : aucune carte, plutôt qu'une série faite remontrée « à faire ».
 */
async function fetchSeriesItems(
	supabase: TypedSupabaseClient,
	userId: string,
	classIds: string[]
): Promise<WorkItem[]> {
	const [given, runs] = await Promise.all([
		supabase.rpc('get_my_series_assignments'),
		readAllRows(
			(from, to) =>
				supabase
					.from('series_assignment_runs')
					.select(
						'assignment_id, total_questions, correct_answers, missed_template_ids, created_at'
					)
					.eq('student_id', userId)
					.order('created_at')
					.order('id')
					.range(from, to),
			'des passages de série'
		).catch((error: Error) => {
			logError('series.runs', error);
			return null;
		})
	]);
	logError('series.assignments', given.error);
	if (runs === null) return [];
	const byAssignment = groupRuns(runs);
	const classId = classIds.length === 1 ? classIds[0] : null;

	return (given.data ?? []).map<WorkItem>((row) => {
		const summary = summarizeRuns(byAssignment.get(row.id) ?? []);
		return {
			source: 'series' satisfies WorkSource,
			itemId: row.series_id,
			assignmentId: row.id,
			title: row.title,
			note: row.note,
			seriesResult: summary.best,
			classId,
			className: null,
			via: 'direct',
			dueAt: homeworkDueAt(row.due_date),
			status: summary.doneAt ? 'done' : 'todo',
			viewed: false,
			doneAt: summary.doneAt,
			href: `/dashboard/student/series/${row.id}`,
			assignedAt: row.created_at
		};
	});
}

// ============================================================================
// PYTHON NOTEBOOKS
// ============================================================================

type PythonNotebookAssignmentRow = Tables<'python_notebook_assignments'>;

/**
 * Python notebooks have no per-student assignment (`python_notebook_assignments`
 * is class-only) and no `due_date` column. They are open-ended working tools
 * rather than gated submissions, so V1 surfaces them as:
 *   - `status: 'todo'` always (no binary "done" state on a notebook)
 *   - `dueAt: null` (will land in the "Sans échéance" bucket)
 *
 * If we later compute "done" from `python_notebook_checkpoint_runs` (e.g.
 * all checkpoints passed = done), this is the place to wire it.
 */
async function fetchPythonNotebookItems(
	supabase: TypedSupabaseClient,
	userId: string,
	classIds: string[]
): Promise<WorkItem[]> {
	void userId; // Reserved for future per-student assignments / completion logic.
	if (classIds.length === 0) return [];

	const { data: assignmentsRaw, error: assignmentsErr } = await supabase
		.from('python_notebook_assignments')
		.select('*')
		.in('class_id', classIds);
	logError('python_notebook.assignments', assignmentsErr);

	const assignments = (assignmentsRaw ?? []) as PythonNotebookAssignmentRow[];
	if (assignments.length === 0) return [];

	const notebookIds = Array.from(new Set(assignments.map((a) => a.notebook_id)));
	const referencedClassIds = Array.from(
		new Set(assignments.map((a) => a.class_id).filter((id): id is string => id !== null))
	);

	const [notebooksRes, classNames] = await Promise.all([
		supabase.from('python_notebooks').select('id, title').in('id', notebookIds),
		fetchClassNames(supabase, referencedClassIds)
	]);
	logError('python_notebook.notebooks', notebooksRes.error);

	const notebookById = new Map(
		((notebooksRes.data ?? []) as Pick<Tables<'python_notebooks'>, 'id' | 'title'>[]).map((row) => [
			row.id,
			row
		])
	);

	return assignments.map<WorkItem>((assignment) => {
		const notebook = notebookById.get(assignment.notebook_id);
		return {
			source: 'python_notebook' satisfies WorkSource,
			itemId: assignment.notebook_id,
			assignmentId: assignment.id,
			title: notebook?.title ?? '',
			classId: assignment.class_id,
			className: assignment.class_id ? (classNames.get(assignment.class_id) ?? null) : null,
			via: assignment.class_id ? 'class' : 'direct',
			dueAt: null,
			status: 'todo',
			viewed: false,
			doneAt: null,
			href: `/python-notebook/${assignment.notebook_id}`,
			assignedAt: assignment.created_at
		};
	});
}

// ============================================================================
// PYTHON FILES
// ============================================================================

type PythonFileAssignmentRow = Tables<'python_file_assignments'>;

/**
 * Python files are view-only cloud scripts assigned to a class (`python_file_assignments`
 * is class-only, no per-student row, no submission). Like worksheets, each
 * surfaces as `todo` with the assignment's `due_date` as its deadline (nullable
 * → "Sans échéance") and stays in the inbox until that deadline passes or the
 * teacher deletes the assignment.
 *
 * The href deep-links the playground to the file (`/python?file=<id>`), which
 * fetches it (RLS-scoped) and loads it into the editor on mount.
 */
async function fetchPythonFileItems(
	supabase: TypedSupabaseClient,
	userId: string,
	classIds: string[]
): Promise<WorkItem[]> {
	void userId; // Class-only assignments; kept for signature symmetry.
	if (classIds.length === 0) return [];

	const { data: assignmentsRaw, error: assignmentsErr } = await supabase
		.from('python_file_assignments')
		.select('*')
		.in('class_id', classIds);
	logError('python_file.assignments', assignmentsErr);

	const assignments = (assignmentsRaw ?? []) as PythonFileAssignmentRow[];
	if (assignments.length === 0) return [];

	const fileIds = Array.from(new Set(assignments.map((a) => a.file_id)));
	const referencedClassIds = Array.from(
		new Set(assignments.map((a) => a.class_id).filter((id): id is string => id !== null))
	);

	const [filesRes, classNames] = await Promise.all([
		supabase.from('python_files').select('id, title').in('id', fileIds),
		fetchClassNames(supabase, referencedClassIds)
	]);
	logError('python_file.files', filesRes.error);

	const fileById = new Map(
		((filesRes.data ?? []) as Pick<Tables<'python_files'>, 'id' | 'title'>[]).map((row) => [
			row.id,
			row
		])
	);

	return assignments.map<WorkItem>((assignment) => {
		const file = fileById.get(assignment.file_id);
		return {
			source: 'python_file' satisfies WorkSource,
			itemId: assignment.file_id,
			assignmentId: assignment.id,
			title: file?.title ?? '',
			classId: assignment.class_id,
			className: assignment.class_id ? (classNames.get(assignment.class_id) ?? null) : null,
			via: assignment.class_id ? 'class' : 'direct',
			dueAt: assignment.due_date,
			status: 'todo',
			viewed: false,
			doneAt: null,
			href: `/python?file=${assignment.file_id}`,
			assignedAt: assignment.assigned_at
		};
	});
}

// ============================================================================
// CAHIER DE TEXTE — travaux à faire (ADR 0053)
// ============================================================================

/**
 * Instant d'échéance d'un travail du cahier : la FIN du jour d'échéance (UTC).
 *
 * L'échéance est une date de cours, sans heure : le jour même, le travail est
 * encore « à rendre », il ne passe « en retard » que le lendemain.
 */
export function homeworkDueAt(dueDate: string | null): string | null {
	return dueDate ? `${dueDate}T23:59:59.999Z` : null;
}

/**
 * « Fait » d'une ligne qui ne fait que citer : chaque partie citée (fiches, Blocs, contrôles,
 * exercices, exercices Python, séries) faite ; la
 * date est la plus récente. Une partie absente (rien de ce type cité) ne compte pas.
 */
function automaticDoneAt(parts: readonly ({ doneAt: string | null } | undefined)[]): string | null {
	let latest: string | null = null;
	for (const part of parts) {
		if (part === undefined) continue;
		if (part.doneAt === null) return null;
		if (latest === null || part.doneAt > latest) latest = part.doneAt;
	}
	return latest;
}

/**
 * Les travaux à faire du cahier de texte, visibles de l'élève connecté
 * (séances du jour ou passées de ses classes actives, publiées ou non), avec
 * sa coche « Fait ».
 *
 * Texte : sujets d'évaluation cachés retirés par la base, puis par le masque
 * du serveur, et pastilles de programme retirées ; une ligne faite seulement
 * de pastilles n'a rien à montrer et n'apparaît pas.
 */
async function fetchHomeworkItems(
	supabase: TypedSupabaseClient,
	userId: string
): Promise<WorkItem[]> {
	const since = new Date(Date.now() - HOMEWORK_LOOKBACK_DAYS * DAY_MS).toISOString().slice(0, 10);
	const { data: rows, error } = await getStudentJournalHomework(supabase, since);
	if (error) {
		logError('homework', error);
		return [];
	}
	if (rows.length === 0) return [];

	const [hide, cited, blocks, assessments, exercises, python, series, constructions] =
		await Promise.all([
			assessmentMaskFor(
				supabase,
				rows.map((row) => row.content)
			),
			// Fiches citées : où elles mènent, et leur avancement (ADR 0053, PR 2)
			readStudentHomeworkWorksheets(
				supabase,
				userId,
				rows.map((row) => row.homeworkId)
			),
			// Exercices Blocs cités : ouverts ou non, réussis ou non (mon-travail PR 4)
			readStudentHomeworkBlocks(supabase, userId, rows),
			// Contrôles cités : donnés ou non, faits ou non (mon-travail PR 6)
			readStudentHomeworkAssessments(supabase, userId, rows),
			// Exercices cités : ouverts ou non, complétés ou non (mon-travail PR 8)
			readStudentHomeworkExercises(supabase, userId, rows),
			// Exercices Python cités : ouverts ou non, réussis ou non (mon-travail PR 9)
			readStudentHomeworkPython(supabase, userId, rows),
			// Séries citées : modèles réussis depuis la séance (mon-travail PR 10)
			readStudentHomeworkSeries(supabase, userId, rows),
			// Constructions citées : publiées ou non, sans suivi, la coche reste (mon-travail PR 11)
			readStudentHomeworkConstructions(supabase, rows)
		]);

	return rows.flatMap((row) => {
		const content = contentForReader(row.content, hide);
		if (content === null) return [];
		const worksheets = cited.get(row.homeworkId);
		const blocklyExercises = blocks.get(row.homeworkId);
		const citedControls = assessments.get(row.homeworkId);
		const citedPlain = exercises.get(row.homeworkId);
		const citedPy = python.get(row.homeworkId);
		const seriesPart = series.get(row.homeworkId);
		const citedBuilds = constructions.get(row.homeworkId);
		// Ligne qui ne fait que citer des fiches et des exercices Blocs : « fait »
		// quand tous le sont, la coche de l'élève ne compte pas (point 4 ; PR 4,
		// point 2). Sinon, sa coche.
		// Le texte décide : une ligne qui ne fait que citer n'a jamais de case, même si une
		// lecture a échoué (elle reste alors « à faire », l'élève ne peut pas cocher à sa place)
		// Exception (PR 10, point 6) : une série citée introuvable ne sera jamais « faite » ; la
		// ligne rend sa case à l'élève pour qu'il s'en sorte (le prof compte alors les coches).
		const automatic = isCitationOnly(row.content) && !seriesPart?.missing;
		// Une seule carte (PR 6, Q29) : une ligne qui ne fait que citer des contrôles, tous donnés
		// et publiés, n'a pas de carte à part : la carte de chaque contrôle est déjà là, avec son
		// échéance. Une ligne qui cite aussi autre chose, ou du texte, garde la sienne.
		if (
			automatic &&
			citedControls?.cardsShown &&
			citedWorksheets(row.content).length === 0 &&
			citedBlocklyExercises(row.content).length === 0 &&
			citedExercises(row.content).length === 0 &&
			citedPythonExercises(row.content).length === 0 &&
			citedSeries(row.content).length === 0
		) {
			return [];
		}
		// Une partie citée mais illisible (lecture en échec) compte « à faire »
		const unread = { doneAt: null };
		const doneAt = automatic
			? automaticDoneAt([
					citedWorksheets(row.content).length > 0 ? (worksheets ?? unread) : undefined,
					citedBlocklyExercises(row.content).length > 0 ? (blocklyExercises ?? unread) : undefined,
					citedAssessments(row.content).length > 0 ? (citedControls ?? unread) : undefined,
					citedExercises(row.content).length > 0 ? (citedPlain ?? unread) : undefined,
					citedPythonExercises(row.content).length > 0 ? (citedPy ?? unread) : undefined,
					citedSeries(row.content).length > 0 ? (seriesPart ?? unread) : undefined
				])
			: row.doneAt;
		return [
			{
				...(worksheets
					? {
							citedWorksheets: {
								automatic,
								links: worksheets.links,
								notOpen: worksheets.notOpen,
								progress: worksheets.progress
							}
						}
					: {}),
				...(blocklyExercises
					? {
							citedBlocks: {
								automatic,
								links: blocklyExercises.links,
								notOpen: blocklyExercises.notOpen,
								solved: blocklyExercises.solved,
								total: blocklyExercises.total
							}
						}
					: {}),
				...(citedControls
					? {
							citedAssessments: {
								automatic,
								links: citedControls.links,
								notGiven: citedControls.notGiven,
								done: citedControls.done,
								total: citedControls.total
							}
						}
					: {}),
				...(citedPlain
					? {
							citedExercises: {
								automatic,
								links: citedPlain.links,
								notOpen: citedPlain.notOpen,
								done: citedPlain.done,
								total: citedPlain.total
							}
						}
					: {}),
				...(citedPy
					? {
							citedPython: {
								automatic,
								links: citedPy.links,
								notOpen: citedPy.notOpen,
								solved: citedPy.solved,
								total: citedPy.total
							}
						}
					: {}),
				...(seriesPart
					? {
							citedSeries: {
								automatic,
								missing: seriesPart.missing,
								mastered: seriesPart.mastered,
								total: seriesPart.total
							}
						}
					: {}),
				...(citedBuilds
					? { citedConstructions: { links: citedBuilds.links, notOpen: citedBuilds.notOpen } }
					: {}),
				homeworkAutomatic: automatic,
				source: 'homework' satisfies WorkSource,
				itemId: row.homeworkId,
				assignmentId: row.homeworkId,
				title: journalContentPreview(content, 120) || 'Travail à faire',
				content,
				classId: row.classId,
				className: row.className,
				via: 'class',
				dueAt: homeworkDueAt(row.dueDate),
				status: doneAt ? 'done' : 'todo',
				viewed: false,
				doneAt,
				href: '',
				assignedAt: `${row.entryDate}T00:00:00.000Z`
			}
		];
	});
}
