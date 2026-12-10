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
		homeworkItems
	] = await Promise.all([
		fetchAssessmentItems(supabase, userId, classIds),
		fetchExerciseItems(supabase, userId, classIds),
		fetchWorksheetItems(supabase, userId, classIds),
		fetchPythonItems(supabase, userId, classIds),
		fetchPythonNotebookItems(supabase, userId, classIds),
		fetchPythonFileItems(supabase, userId, classIds),
		fetchBlocklyItems(supabase, userId, classIds),
		fetchHomeworkItems(supabase)
	]);

	const all = [
		...assessmentItems,
		...exerciseItems,
		...worksheetItems,
		...pythonItems,
		...pythonNotebookItems,
		...pythonFileItems,
		...blocklyItems,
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

async function fetchExerciseItems(
	supabase: TypedSupabaseClient,
	userId: string,
	classIds: string[]
): Promise<WorkItem[]> {
	// Pas d'affectation « public » : elle n'ouvre l'exercice à personne (décision
	// du 2026-11-26), la carte mènerait à un refus.
	const orClauses = [`student_id.eq.${userId}`];
	if (classIds.length > 0) {
		orClauses.push(`class_id.in.(${classIds.join(',')})`);
	}

	const { data: assignmentsRaw, error: assignmentsErr } = await supabase
		.from('exercise_assignments')
		.select('*')
		.eq('is_active', true)
		.or(orClauses.join(','));
	logError('exercise.assignments', assignmentsErr);

	const assignments = ((assignmentsRaw ?? []) as ExerciseAssignmentRow[]).filter(
		(assignment) => assignment.assigned_to_type !== 'public'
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
	userId: string,
	classIds: string[]
): Promise<WorkItem[]> {
	// `now` évalué par Postgres, pas l'heure de Node : la RLS compare
	// `available_from <= now()` avec l'horloge de la base. Une heure de Node en
	// retard cachait une fiche que l'élève avait déjà le droit de lire — celle
	// tout juste distribuée, dont `available_from` vaut le `now()` de la base.
	const availabilityClause = 'available_from.is.null,available_from.lte.now';

	// Les affectations visant l'une des classes de l'élève, lues dans la JONCTION.
	//
	// `worksheet_assignments.class_id` ne porte que la PREMIÈRE classe : filtrer
	// dessus faisait disparaître de « Mon travail » toute fiche distribuée à
	// l'élève par une seconde classe. Il y avait accès, mais elle n'apparaissait
	// nulle part — donc il ne la faisait pas.
	const { data: classLinkRaw, error: classLinkErr } =
		classIds.length > 0
			? await supabase
					.from('worksheet_assignment_classes')
					.select('assignment_id, class_id')
					.in('class_id', classIds)
			: { data: [] as { assignment_id: string; class_id: string }[], error: null };
	logError('worksheet.classLinks', classLinkErr);

	const classAssignmentIds = [...new Set((classLinkRaw ?? []).map((row) => row.assignment_id))];

	// La classe affichée vient désormais de la JONCTION, et c'est celle de
	// l'élève : `classLinkRaw` est déjà restreint à ses propres classes. La
	// colonne `worksheet_assignments.class_id` nommait la PREMIÈRE classe de
	// l'affectation, dont il pouvait n'être pas membre.
	const classByAssignment = new Map<string, string>();
	for (const row of classLinkRaw ?? []) {
		if (!classByAssignment.has(row.assignment_id)) {
			classByAssignment.set(row.assignment_id, row.class_id);
		}
	}

	const classAssignmentsRes =
		classAssignmentIds.length > 0
			? await supabase
					.from('worksheet_assignments')
					.select('*')
					.eq('status', 'active')
					.or(availabilityClause)
					.in('id', classAssignmentIds)
			: { data: [] as WorksheetAssignmentRow[], error: null };

	const { data: directLinkRaw, error: directLinkErr } = await supabase
		.from('worksheet_assignment_students')
		.select('assignment_id')
		.eq('student_id', userId);
	logError('worksheet.directLinks', directLinkErr);

	const directAssignmentIds = (directLinkRaw ?? []).map((row) => row.assignment_id);

	const directAssignmentsRes =
		directAssignmentIds.length > 0
			? await supabase
					.from('worksheet_assignments')
					.select('*')
					.eq('status', 'active')
					.or(availabilityClause)
					.in('id', directAssignmentIds)
			: { data: [] as WorksheetAssignmentRow[], error: null };

	logError('worksheet.classAssignments', classAssignmentsRes.error);
	logError('worksheet.directAssignments', directAssignmentsRes.error);

	const classAssignments = classAssignmentsRes.data ?? [];
	const directAssignments = directAssignmentsRes.data ?? [];

	const assignments: WorksheetAssignmentRow[] = [...classAssignments, ...directAssignments];
	if (assignments.length === 0) return [];

	const worksheetIds = Array.from(new Set(assignments.map((a) => a.worksheet_id)));
	// Chaque affectation désigne une version de sa fiche (ADR 0050) : ce sont SES exercices
	const versionIds = Array.from(new Set(assignments.map((a) => a.worksheet_version_id)));
	const referencedClassIds = Array.from(new Set(classByAssignment.values()));

	const [worksheetsRes, classNames, exercisesRes] = await Promise.all([
		supabase.from('worksheets').select('id, title').in('id', worksheetIds),
		fetchClassNames(supabase, referencedClassIds),
		supabase
			.from('worksheet_exercises')
			.select('worksheet_version_id, exercise_id')
			.in('worksheet_version_id', versionIds)
	]);
	logError('worksheet.worksheets', worksheetsRes.error);
	logError('worksheet.exercises', exercisesRes.error);

	// Complétion d'une fiche : les fiches sont en consultation seule (pas de rendu,
	// pas d'échéance), donc le seul signal disponible est l'auto-évaluation que
	// l'élève pose exercice par exercice dans la vue fiche. Une fiche est « faite »
	// quand il a positionné TOUS ses exercices (maîtrisé / à retravailler / non
	// travaillé). Avant ce correctif, une fiche assignée restait indéfiniment
	// « à faire ».
	const exerciseIdsByVersion = new Map<string, Set<string>>();
	for (const row of exercisesRes.data ?? []) {
		const set = exerciseIdsByVersion.get(row.worksheet_version_id) ?? new Set<string>();
		set.add(row.exercise_id);
		exerciseIdsByVersion.set(row.worksheet_version_id, set);
	}

	const allExerciseIds = Array.from(
		new Set([...exerciseIdsByVersion.values()].flatMap((set) => [...set]))
	);

	const masteryByExercise = new Map<string, string>();
	if (allExerciseIds.length > 0) {
		const { data: masteryRows, error: masteryErr } = await supabase
			.from('student_exercise_mastery')
			.select('exercise_id, updated_at')
			.eq('student_id', userId)
			.in('exercise_id', allExerciseIds);
		logError('worksheet.mastery', masteryErr);
		for (const row of masteryRows ?? []) masteryByExercise.set(row.exercise_id, row.updated_at);
	}

	/** Dernière auto-évaluation si la fiche est entièrement positionnée, sinon null. */
	function worksheetDoneAt(versionId: string): string | null {
		const exerciseIds = exerciseIdsByVersion.get(versionId);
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

	function toItem(assignment: WorksheetAssignmentRow, viaClass: boolean): WorkItem {
		const worksheet = worksheetById.get(assignment.worksheet_id);
		const doneAt = worksheetDoneAt(assignment.worksheet_version_id);
		// La classe sert à AFFICHER, `via` à départager. Une affectation atteinte à
		// la fois par la classe et nominalement produit deux items : le direct
		// gagne, et il garde sa puce de classe, puisque l'affectation vise bien la
		// classe de l'élève. Confondre les deux — faire porter le départage à
		// `classId` — effaçait cette puce, et cassait en silence le jour où l'on
		// voudrait afficher une classe sur un item direct.
		const classId = classByAssignment.get(assignment.id) ?? null;
		return {
			source: 'worksheet' satisfies WorkSource,
			itemId: assignment.worksheet_id,
			assignmentId: assignment.id,
			title: assignment.title ?? worksheet?.title ?? '',
			classId,
			className: classId ? (classNames.get(classId) ?? null) : null,
			via: viaClass ? 'class' : 'direct',
			dueAt: assignment.closes_at,
			status: doneAt ? 'done' : 'todo',
			viewed: masteryByExercise.size > 0,
			doneAt,
			href: `/dashboard/student/worksheets/${assignment.id}`,
			assignedAt: assignment.assigned_at
		};
	}

	return [
		...classAssignments.map((a) => toItem(a, true)),
		...directAssignments.map((a) => toItem(a, false))
	];
}

// ============================================================================
// PYTHON EXERCISES
// ============================================================================

type PythonAssignmentRow = Tables<'python_exercise_assignments'>;

/**
 * Note (A3): `python_exercise_assignments` has no `is_active` column or
 * equivalent soft-delete. A teacher revokes by deleting the row. So no
 * status filter is applied here, and that's the canonical behaviour for
 * the python system today. If a soft-delete is ever added, mirror the
 * exercise fetcher's `.eq('is_active', true)`.
 */
async function fetchPythonItems(
	supabase: TypedSupabaseClient,
	userId: string,
	classIds: string[]
): Promise<WorkItem[]> {
	let query = supabase.from('python_exercise_assignments').select('*');
	if (classIds.length > 0) {
		query = query.or(`student_id.eq.${userId},class_id.in.(${classIds.join(',')})`);
	} else {
		query = query.eq('student_id', userId);
	}

	const { data: assignmentsRaw, error: assignmentsErr } = await query;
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
	const latestSubmissionByExercise = new Map<string, string>();
	for (const row of submissionsRes.data ?? []) {
		const current = latestSubmissionByExercise.get(row.exercise_id);
		if (!current || row.created_at > current) {
			latestSubmissionByExercise.set(row.exercise_id, row.created_at);
		}
	}

	return assignments.map<WorkItem>((assignment) => {
		const exercise = exerciseById.get(assignment.exercise_id);
		const doneAt = latestSubmissionByExercise.get(assignment.exercise_id) ?? null;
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
 * Exercices Blocs donnés (journal `blockly-playground`, PR 3b) : à la classe active ou à son
 * nom. « Fait » = un essai réussi, acquis pour de bon (§ 11, Q4) ; `doneAt` = le premier.
 * Donné à son nom ET à sa classe : la carte à son nom l'emporte (`dedupItems`), comme sur la
 * page de l'exercice. Une affectation retirée disparaît ; les essais, eux, restent.
 */
async function fetchBlocklyItems(
	supabase: TypedSupabaseClient,
	userId: string,
	classIds: string[]
): Promise<WorkItem[]> {
	let query = supabase
		.from('blockly_exercise_assignments')
		.select('id, exercise_id, class_id, student_id, due_date, created_at');
	if (classIds.length > 0) {
		query = query.or(`student_id.eq.${userId},class_id.in.(${classIds.join(',')})`);
	} else {
		query = query.eq('student_id', userId);
	}
	const { data: affectationsLues, error: affectationsErr } = await query;
	logError('blockly.assignments', affectationsErr);
	// Une carte par exercice, celle que « Vérifier » compte (`trouverAffectation`) : à son nom
	// d'abord, sinon la plus ancienne de ses classes. `dedupItems` garderait la plus récente.
	const retenue = new Map<string, NonNullable<typeof affectationsLues>[number]>();
	for (const affectation of affectationsLues ?? []) {
		const actuelle = retenue.get(affectation.exercise_id);
		const rang = (a: typeof affectation) => (a.student_id === userId ? 0 : 1);
		if (
			!actuelle ||
			rang(affectation) < rang(actuelle) ||
			(rang(affectation) === rang(actuelle) &&
				(affectation.created_at < actuelle.created_at ||
					(affectation.created_at === actuelle.created_at && affectation.id < actuelle.id)))
		) {
			retenue.set(affectation.exercise_id, affectation);
		}
	}
	const affectations = [...retenue.values()];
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
 * Les travaux à faire du cahier de texte, visibles de l'élève connecté
 * (séances du jour ou passées de ses classes actives, publiées ou non), avec
 * sa coche « Fait ».
 *
 * Texte : sujets d'évaluation cachés retirés par la base, puis par le masque
 * du serveur, et pastilles de programme retirées ; une ligne faite seulement
 * de pastilles n'a rien à montrer et n'apparaît pas.
 */
async function fetchHomeworkItems(supabase: TypedSupabaseClient): Promise<WorkItem[]> {
	const since = new Date(Date.now() - HOMEWORK_LOOKBACK_DAYS * DAY_MS).toISOString().slice(0, 10);
	const { data: rows, error } = await getStudentJournalHomework(supabase, since);
	if (error) {
		logError('homework', error);
		return [];
	}
	if (rows.length === 0) return [];

	const hide = await assessmentMaskFor(
		supabase,
		rows.map((row) => row.content)
	);

	return rows.flatMap((row) => {
		const content = contentForReader(row.content, hide);
		if (content === null) return [];
		return [
			{
				source: 'homework' satisfies WorkSource,
				itemId: row.homeworkId,
				assignmentId: row.homeworkId,
				title: journalContentPreview(content, 120) || 'Travail à faire',
				content,
				classId: row.classId,
				className: row.className,
				via: 'class',
				dueAt: homeworkDueAt(row.dueDate),
				status: row.doneAt ? 'done' : 'todo',
				viewed: false,
				doneAt: row.doneAt,
				href: '',
				assignedAt: `${row.entryDate}T00:00:00.000Z`
			}
		];
	});
}
