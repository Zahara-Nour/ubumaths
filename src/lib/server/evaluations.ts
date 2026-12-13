/**
 * Évaluations (chantier 4) : une série passée sous une forme, ses réglages, ses
 * destinataires, les tentatives des élèves et les résultats.
 *
 * Les séances (`test_sessions`) se rattachent à l'ÉVALUATION (`evaluation_id`),
 * plus à l'assignation : les tentatives d'un élève se comptent par évaluation.
 * Les identifiants d'assignation reprennent ceux des anciennes
 * `assessment_assignments` : les liens `/automaths/test?assignment=<id>` déjà
 * envoyés restent valides.
 */

import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database, Tables } from '#lib/types/database.ts';
import type {
	AssignableClass,
	AssignableStudent,
	AssignmentWithDetails,
	AttemptSummary,
	DbEvaluation,
	DbEvaluationAssignment,
	EvaluationResult,
	EvaluationStatistics,
	EvaluationStatus,
	EvaluationWithSeries
} from '#lib/types/evaluation.ts';
import { getStudentStatus, isEvaluationForm } from '#lib/types/evaluation.ts';
import { SeriesError, toDbSeriesMany } from '#lib/server/series.ts';
import { savedSeriesItemsSchema } from '#lib/validation/series.ts';
import { parseStoredSeries } from '#lib/server/series-lines.ts';
import type { EvaluationSettings } from '#lib/server/validation/evaluations.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('server/evaluations');

type TypedSupabaseClient = SupabaseClient<Database>;

/** Évaluation et sa série, en une requête */
const EVALUATION_WITH_SERIES = '*, series:series(*)';

/** Violation d'une contrainte CHECK (forme / temps limite incohérents) */
const CHECK_VIOLATION = '23514';

/** Échec d'une opération sur une évaluation, avec le code HTTP à rendre */
export class EvaluationError extends Error {
	constructor(
		public readonly status: number,
		message: string
	) {
		super(message);
		this.name = 'EvaluationError';
	}
}

type EvaluationRowWithSeries = Tables<'evaluations'> & { series: Tables<'series'> | null };

function toStatus(value: string): EvaluationStatus {
	return value === 'published' || value === 'archived' ? value : 'draft';
}

export function toDbEvaluation(row: Tables<'evaluations'>): DbEvaluation {
	return {
		id: row.id,
		series_id: row.series_id,
		// La contrainte `evaluations_form_check` n'admet que ces deux valeurs
		form: isEvaluationForm(row.form) ? row.form : 'interactive',
		time_limit: row.time_limit,
		max_attempts: row.max_attempts,
		deadline: row.deadline,
		shuffle_questions: row.shuffle_questions,
		academic_period_id: row.academic_period_id,
		status: toStatus(row.status),
		created_by: row.created_by,
		created_at: row.created_at,
		updated_at: row.updated_at
	};
}

/**
 * Lignes jointes → évaluations avec leur série (composition relue dans la
 * nouvelle forme, en une lecture) ; `null` à la place d'une série illisible.
 */
export async function toEvaluationsWithSeries(
	supabase: TypedSupabaseClient,
	rows: readonly EvaluationRowWithSeries[]
): Promise<Array<EvaluationWithSeries | null>> {
	const seriesRows = rows.flatMap((row) => (row.series ? [row.series] : []));
	let dbSeriesList;
	try {
		dbSeriesList = await toDbSeriesMany(supabase, seriesRows);
	} catch (readError) {
		if (!(readError instanceof SeriesError)) throw readError;
		throw new EvaluationError(500, 'Impossible de charger les contrôles');
	}
	const series = new Map(dbSeriesList.map((dbSeries) => [dbSeries.id, dbSeries]));
	return rows.map((row) => {
		const dbSeries = row.series ? series.get(row.series.id) : undefined;
		if (!dbSeries) return null;
		const { series: _joined, ...evaluation } = row;
		return { ...toDbEvaluation(evaluation), series: dbSeries };
	});
}

/** Ligne jointe → évaluation avec sa série ; null si la série est illisible */
export async function toEvaluationWithSeries(
	supabase: TypedSupabaseClient,
	row: EvaluationRowWithSeries
): Promise<EvaluationWithSeries | null> {
	const [evaluation] = await toEvaluationsWithSeries(supabase, [row]);
	return evaluation;
}

function toDbAssignment(row: Tables<'evaluation_assignments'>): DbEvaluationAssignment {
	return {
		id: row.id,
		evaluation_id: row.evaluation_id,
		class_id: row.class_id,
		student_id: row.student_id,
		assigned_by: row.assigned_by,
		assigned_at: row.assigned_at
	};
}

function mapEvaluationWriteError(error: { code?: string; message?: string }): EvaluationError {
	if (error.code === CHECK_VIOLATION) {
		return new EvaluationError(400, 'Réglages incohérents avec la forme choisie');
	}
	return new EvaluationError(500, 'Enregistrement impossible, réessayer dans un instant');
}

// ===========================================================================
// CRUD
// ===========================================================================

/** Créer une évaluation depuis une série (B13) */
export async function createEvaluation(
	supabase: TypedSupabaseClient,
	input: { series_id: string; settings: EvaluationSettings; status: 'draft' | 'published' },
	userId: string
): Promise<DbEvaluation> {
	// Bornes de la série (durée, 500 questions) : une série enregistrée avant
	// qu'elles existent ne devient pas une évaluation impossible à passer
	const { data: series, error: seriesError } = await supabase
		.from('series')
		.select('items')
		.eq('id', input.series_id)
		.maybeSingle();
	if (seriesError) {
		logger.error('[createEvaluation] Série illisible :', seriesError);
		throw new EvaluationError(500, 'Impossible de vérifier la série');
	}
	if (!series) throw new EvaluationError(404, 'Série introuvable');
	const items = savedSeriesItemsSchema.safeParse(
		parseStoredSeries(input.series_id, series.items) ?? []
	);
	if (!items.success) {
		throw new EvaluationError(400, items.error.issues[0].message);
	}

	const { data, error } = await supabase
		.from('evaluations')
		.insert({
			series_id: input.series_id,
			form: input.settings.form,
			time_limit: input.settings.time_limit,
			max_attempts: input.settings.max_attempts,
			deadline: input.settings.deadline,
			shuffle_questions: input.settings.shuffle_questions,
			status: input.status,
			created_by: userId
		})
		.select()
		.single();

	if (error || !data) {
		logger.error('[createEvaluation] Insertion impossible :', error);
		throw error ? mapEvaluationWriteError(error) : new EvaluationError(500, 'Création impossible');
	}
	return toDbEvaluation(data);
}

/**
 * Une évaluation et sa série. Un identifiant introuvable est retenté comme
 * `legacy_assessment_id` : les anciens liens prof (`/assessments/<id>`) et la
 * vue `resources`, tant qu'elle lit `assessments`, portent l'id d'origine.
 */
export async function getEvaluation(
	supabase: TypedSupabaseClient,
	evaluationId: string
): Promise<EvaluationWithSeries | null> {
	for (const column of ['id', 'legacy_assessment_id'] as const) {
		const { data, error } = await supabase
			.from('evaluations')
			.select(EVALUATION_WITH_SERIES)
			.eq(column, evaluationId)
			.maybeSingle();

		if (error) {
			logger.error('[getEvaluation] Lecture impossible :', error);
			throw new EvaluationError(500, 'Impossible de charger le contrôle');
		}
		if (data) return toEvaluationWithSeries(supabase, data as EvaluationRowWithSeries);
	}
	return null;
}

/** Évaluations d'un professeur, avec leur série et leur nombre d'assignations */
export async function getTeacherEvaluations(
	supabase: TypedSupabaseClient,
	teacherId: string
): Promise<Array<EvaluationWithSeries & { assignments_count: number }>> {
	const { data, error } = await supabase
		.from('evaluations')
		.select(`${EVALUATION_WITH_SERIES}, evaluation_assignments(id)`)
		.eq('created_by', teacherId)
		.order('created_at', { ascending: false });

	if (error) {
		logger.error('[getTeacherEvaluations] Lecture impossible :', error);
		throw new EvaluationError(500, 'Impossible de charger les contrôles');
	}

	const rows = (data ?? []) as Array<
		EvaluationRowWithSeries & { evaluation_assignments: { id: string }[] | null }
	>;
	const evaluations = await toEvaluationsWithSeries(
		supabase,
		rows.map(({ evaluation_assignments: _assignments, ...row }) => row)
	);
	const result: Array<EvaluationWithSeries & { assignments_count: number }> = [];
	rows.forEach((row, index) => {
		const evaluation = evaluations[index];
		if (!evaluation) return;
		result.push({ ...evaluation, assignments_count: row.evaluation_assignments?.length ?? 0 });
	});
	return result;
}

/** Modifier les réglages (et éventuellement le statut) d'une évaluation */
export async function updateEvaluation(
	supabase: TypedSupabaseClient,
	evaluationId: string,
	settings: EvaluationSettings,
	status?: 'draft' | 'published'
): Promise<DbEvaluation> {
	const { data, error } = await supabase
		.from('evaluations')
		.update({
			form: settings.form,
			time_limit: settings.time_limit,
			max_attempts: settings.max_attempts,
			deadline: settings.deadline,
			shuffle_questions: settings.shuffle_questions,
			...(status ? { status } : {})
		})
		.eq('id', evaluationId)
		.select();

	if (error) {
		logger.error('[updateEvaluation] Écriture impossible :', error);
		throw mapEvaluationWriteError(error);
	}
	if (!data || data.length === 0) {
		throw new EvaluationError(404, 'Contrôle introuvable');
	}
	return toDbEvaluation(data[0]);
}

/**
 * Changer le statut d'une évaluation (publier, archiver, désarchiver).
 * `from` : le statut attendu avant le changement (publier = un brouillon,
 * archiver = un publié, D22). Ligne invisible → 404 ; statut déjà changé ailleurs
 * (deux onglets) → rien à faire s'il vaut déjà `status`, sinon 409.
 */
export async function setEvaluationStatus(
	supabase: TypedSupabaseClient,
	evaluationId: string,
	status: EvaluationStatus,
	from?: EvaluationStatus
): Promise<void> {
	let query = supabase.from('evaluations').update({ status }).eq('id', evaluationId);
	if (from) query = query.eq('status', from);
	const { data, error } = await query.select('id');

	if (error) {
		logger.error('[setEvaluationStatus] Écriture impossible :', error);
		throw new EvaluationError(500, 'Enregistrement impossible, réessayer dans un instant');
	}
	if (data && data.length > 0) return;
	if (!from) throw new EvaluationError(404, 'Contrôle introuvable');

	// Aucune ligne touchée : invisible, ou statut changé entre-temps (autre onglet)
	const { data: current, error: readError } = await supabase
		.from('evaluations')
		.select('status')
		.eq('id', evaluationId)
		.maybeSingle();
	if (readError) {
		logger.error('[setEvaluationStatus] Relecture impossible :', readError);
		throw new EvaluationError(500, 'Enregistrement impossible, réessayer dans un instant');
	}
	if (!current) throw new EvaluationError(404, 'Contrôle introuvable');
	if (current.status === status) return;
	throw new EvaluationError(
		409,
		'Ce contrôle a changé entre-temps (dans un autre onglet ?) : recharge la page'
	);
}

// ===========================================================================
// ASSIGNATIONS
// ===========================================================================

/**
 * Assigner une évaluation publiée. Le propriétaire ou un admin (comme la RLS :
 * `evaluation_assignments_admin_all`) ; `assigned_by` = celui qui assigne.
 */
export async function assignEvaluation(
	supabase: TypedSupabaseClient,
	evaluationId: string,
	targets: { class_ids?: string[]; student_ids?: string[] },
	actor: { id: string; isAdmin: boolean }
): Promise<DbEvaluationAssignment[]> {
	const teacherId = actor.id;
	const evaluation = await getEvaluation(supabase, evaluationId);
	if (!evaluation) {
		throw new EvaluationError(404, 'Contrôle introuvable');
	}
	if (evaluation.created_by !== teacherId && !actor.isAdmin) {
		throw new EvaluationError(403, 'Ce contrôle appartient à un autre professeur');
	}
	if (evaluation.status !== 'published') {
		throw new EvaluationError(400, "Publie le contrôle avant de l'assigner");
	}

	const rows = [
		...(targets.class_ids ?? []).map((classId) => ({
			evaluation_id: evaluation.id,
			class_id: classId,
			student_id: null,
			assigned_by: teacherId
		})),
		...(targets.student_ids ?? []).map((studentId) => ({
			evaluation_id: evaluation.id,
			class_id: null,
			student_id: studentId,
			assigned_by: teacherId
		}))
	];
	if (rows.length === 0) {
		throw new EvaluationError(400, 'Choisir au moins une classe ou un élève');
	}

	const { data, error } = await supabase.from('evaluation_assignments').insert(rows).select();

	// Index uniques (`20261213203607`) : déjà donné à cette classe ou à cet élève
	// Un seul INSERT : rien n'est écrit, même pour les autres cibles (le message le dit)
	if (error?.code === '23505') {
		logger.warn('[assignEvaluation] Doublon refusé par la base :', evaluation.id);
		throw new EvaluationError(
			409,
			'Ce contrôle est déjà donné à une de ces classes ou à un de ces élèves : rien n’a été enregistré. Recharge la page.'
		);
	}
	if (error) {
		logger.error('[assignEvaluation] Insertion impossible :', error);
		throw new EvaluationError(500, "L'assignation n'a pas pu être enregistrée");
	}
	if (!data || data.length !== rows.length) {
		throw new EvaluationError(403, "L'assignation a été refusée");
	}
	return data.map(toDbAssignment);
}

export async function getEvaluationAssignments(
	supabase: TypedSupabaseClient,
	evaluationId: string
) {
	const { data, error } = await supabase
		.from('evaluation_assignments')
		.select('*, class:classes(id, name), student:profiles!student_id(id, firstname, lastname)')
		.eq('evaluation_id', evaluationId);

	if (error) {
		logger.error('[getEvaluationAssignments] Lecture impossible :', error);
		throw new EvaluationError(500, 'Impossible de charger les assignations');
	}
	return data ?? [];
}

/**
 * Membres ACTIFS des classes données, par classe, dans le mode du prof (élèves
 * de test ou vrais élèves, comme les effectifs de la page). Un ancien membre
 * (archivé) n'apparaît pas : la classe ne lui donnerait plus le contrôle.
 */
export async function getAssignableClasses(
	supabase: TypedSupabaseClient,
	classes: ReadonlyArray<{ id: string; name: string }>,
	isTestMode: boolean
): Promise<AssignableClass[]> {
	if (classes.length === 0) return [];
	const { data, error } = await supabase
		.from('class_members')
		.select('class_id, profiles!class_members_student_id_fkey(id, firstname, lastname, is_test)')
		.in(
			'class_id',
			classes.map((c) => c.id)
		)
		.eq('status', 'active');

	if (error) {
		logger.error('[getAssignableClasses] Élèves illisibles :', error);
		throw new EvaluationError(500, 'Impossible de charger les élèves');
	}

	const byClass = new Map<string, AssignableStudent[]>();
	for (const row of data ?? []) {
		const profile = row.profiles;
		if (!profile || profile.is_test !== isTestMode) continue;
		const list = byClass.get(row.class_id) ?? [];
		list.push({ id: profile.id, firstname: profile.firstname ?? '', lastname: profile.lastname });
		byClass.set(row.class_id, list);
	}
	return classes.map((c) => ({
		id: c.id,
		name: c.name,
		students: (byClass.get(c.id) ?? []).sort(
			(a, b) =>
				a.firstname.localeCompare(b.firstname, 'fr') ||
				(a.lastname ?? '').localeCompare(b.lastname ?? '', 'fr')
		)
	}));
}

/**
 * Élèves à nommer réellement sur le contrôle (D23). Un élève qui l'a déjà, par
 * une classe déjà destinataire, par une classe cochée en même temps ou par une
 * assignation nominative, n'est pas ajouté une seconde fois : il est rendu dans
 * `alreadyCovered`, pour que l'écran le dise.
 */
export function planStudentAssignments(input: {
	studentIds: readonly string[];
	selectedClassIds: readonly string[];
	existing: ReadonlyArray<Pick<DbEvaluationAssignment, 'class_id' | 'student_id'>>;
	classes: ReadonlyArray<Pick<AssignableClass, 'id' | 'students'>>;
}): { toAssign: string[]; alreadyCovered: string[] } {
	const coveringClassIds = new Set([
		...input.selectedClassIds,
		...input.existing.flatMap((a) => (a.class_id ? [a.class_id] : []))
	]);
	const named = new Set(input.existing.flatMap((a) => (a.student_id ? [a.student_id] : [])));
	const coveredByClass = new Set(
		input.classes
			.filter((c) => coveringClassIds.has(c.id))
			.flatMap((c) => c.students.map((s) => s.id))
	);

	const toAssign: string[] = [];
	const alreadyCovered: string[] = [];
	for (const id of new Set(input.studentIds)) {
		if (named.has(id) || coveredByClass.has(id)) alreadyCovered.push(id);
		else toAssign.push(id);
	}
	return { toAssign, alreadyCovered };
}

/** Retirer une assignation (RLS : seul le propriétaire de l'évaluation) */
export async function removeAssignment(
	supabase: TypedSupabaseClient,
	assignmentId: string,
	evaluationId: string
): Promise<void> {
	const { data, error } = await supabase
		.from('evaluation_assignments')
		.delete()
		.eq('id', assignmentId)
		.eq('evaluation_id', evaluationId)
		.select('id');

	if (error) {
		logger.error('[removeAssignment] Suppression impossible :', error);
		throw new EvaluationError(500, 'Échec de la suppression');
	}
	if (!data || data.length === 0) {
		throw new EvaluationError(404, 'Assignation introuvable');
	}
}

// ===========================================================================
// CÔTÉ ÉLÈVE
// ===========================================================================

type AssignmentRowWithEvaluation = Tables<'evaluation_assignments'> & {
	evaluation: EvaluationRowWithSeries | null;
};

/** Une assignation et son évaluation (avec sa série), telles que la RLS les montre */
export async function getAssignmentWithEvaluation(
	supabase: TypedSupabaseClient,
	assignmentId: string
): Promise<{ assignment: DbEvaluationAssignment; evaluation: EvaluationWithSeries } | null> {
	const { data, error } = await supabase
		.from('evaluation_assignments')
		.select(`*, evaluation:evaluations(${EVALUATION_WITH_SERIES})`)
		.eq('id', assignmentId)
		.maybeSingle();

	if (error) {
		logger.error('[getAssignmentWithEvaluation] Lecture impossible :', error);
		throw new EvaluationError(500, "Impossible de vérifier l'assignation");
	}
	if (!data) return null;

	const row = data as unknown as AssignmentRowWithEvaluation;
	const evaluation = row.evaluation ? await toEvaluationWithSeries(supabase, row.evaluation) : null;
	if (!evaluation) return null;

	const { evaluation: _joined, ...assignment } = row;
	return { assignment: toDbAssignment(assignment), evaluation };
}

/**
 * L'utilisateur est-il DESTINATAIRE de l'assignation (nommément, ou membre
 * actif de la classe) ? Le propriétaire qui regarde son évaluation ne l'est pas.
 */
export async function isAssignmentRecipient(
	supabase: TypedSupabaseClient,
	assignment: Pick<DbEvaluationAssignment, 'class_id' | 'student_id'>,
	userId: string
): Promise<boolean> {
	if (assignment.student_id === userId) return true;
	if (!assignment.class_id) return false;

	const { data, error } = await supabase
		.from('class_members')
		.select('id')
		.eq('class_id', assignment.class_id)
		.eq('student_id', userId)
		.eq('status', 'active')
		.maybeSingle();

	if (error) {
		logger.error('[isAssignmentRecipient] Adhésion illisible :', error);
		throw new EvaluationError(500, 'Impossible de vérifier l’accès');
	}
	return !!data;
}

/** Nombre de séances d'un élève rattachées à une évaluation (B14) */
export async function countAttempts(
	supabase: TypedSupabaseClient,
	evaluationId: string,
	userId: string
): Promise<number> {
	const { count, error } = await supabase
		.from('test_sessions')
		.select('id', { count: 'exact', head: true })
		.eq('evaluation_id', evaluationId)
		.eq('user_id', userId);

	if (error) {
		logger.error('[countAttempts] Tentatives illisibles :', error);
		throw new EvaluationError(500, 'Impossible de vérifier les tentatives précédentes');
	}
	return count ?? 0;
}

/**
 * Évaluations assignées à un élève (nommément ou via une classe active), avec
 * ses tentatives.
 */
export async function getStudentAssignments(
	supabase: TypedSupabaseClient,
	studentId: string
): Promise<AssignmentWithDetails[]> {
	const { data: memberships, error: membershipsError } = await supabase
		.from('class_members')
		.select('class_id')
		.eq('student_id', studentId)
		.eq('status', 'active');

	// Sans cette garde, une panne réduisait la liste des classes à zéro : les
	// évaluations affectées À LA CLASSE disparaissaient de l'écran de l'élève.
	if (membershipsError) {
		logger.error('[getStudentAssignments] Classes illisibles :', membershipsError);
		throw new EvaluationError(500, 'Impossible de charger les contrôles');
	}
	const classIds = (memberships ?? []).map((m) => m.class_id);

	let query = supabase
		.from('evaluation_assignments')
		.select(`*, evaluation:evaluations(${EVALUATION_WITH_SERIES})`);
	query =
		classIds.length > 0
			? query.or(`student_id.eq.${studentId},class_id.in.(${classIds.join(',')})`)
			: query.eq('student_id', studentId);

	const { data, error } = await query;
	if (error) {
		logger.error('[getStudentAssignments] Assignations illisibles :', error);
		throw new EvaluationError(500, 'Impossible de charger les contrôles');
	}

	const assignments: Array<{
		assignment: DbEvaluationAssignment;
		evaluation: EvaluationWithSeries;
	}> = [];
	const rawRows = (data ?? []) as unknown as AssignmentRowWithEvaluation[];
	const joined = await toEvaluationsWithSeries(
		supabase,
		rawRows.flatMap((raw) => (raw.evaluation ? [raw.evaluation] : []))
	);
	const byEvaluationId = new Map(
		joined.flatMap((evaluation) => (evaluation ? [[evaluation.id, evaluation] as const] : []))
	);
	for (const raw of rawRows) {
		const evaluation = raw.evaluation ? byEvaluationId.get(raw.evaluation.id) : undefined;
		// Archivé (D22) : l'élève garde le contrôle et sa note ; un brouillon, jamais
		if (!evaluation || evaluation.status === 'draft') continue;
		const { evaluation: _joined, ...assignment } = raw;
		assignments.push({ assignment: toDbAssignment(assignment), evaluation });
	}
	if (assignments.length === 0) return [];

	const evaluationIds = [...new Set(assignments.map((a) => a.evaluation.id))];
	const { data: sessions, error: sessionsError } = await supabase
		.from('test_sessions')
		.select('evaluation_id, grade, completed_at')
		.in('evaluation_id', evaluationIds)
		.eq('user_id', studentId)
		.order('completed_at', { ascending: true });

	// Le nombre de tentatives décide de ce que l'élève peut encore faire : une
	// panne ne doit pas le ramener à zéro.
	if (sessionsError) {
		logger.error('[getStudentAssignments] Tentatives illisibles :', sessionsError);
		throw new EvaluationError(500, 'Impossible de charger les contrôles');
	}

	const attemptsByEvaluation = new Map<
		string,
		Array<{ grade: number | null; completed_at: string | null }>
	>();
	for (const session of sessions ?? []) {
		if (!session.evaluation_id) continue;
		const list = attemptsByEvaluation.get(session.evaluation_id) ?? [];
		list.push({ grade: session.grade, completed_at: session.completed_at });
		attemptsByEvaluation.set(session.evaluation_id, list);
	}

	return assignments.map(({ assignment, evaluation }) => {
		const attempts = attemptsByEvaluation.get(evaluation.id) ?? [];
		const lastAttemptAt = latestCompletion(attempts);
		const archived = evaluation.status === 'archived';
		return {
			...assignment,
			evaluation,
			attempts_count: attempts.length,
			best_grade: bestGrade(attempts),
			has_open_attempt: !archived && attempts.some((a) => a.completed_at === null),
			last_attempt_at: lastAttemptAt,
			// Archivé : plus rien à commencer ni à reprendre ; composé = terminé
			status: archived
				? lastAttemptAt
					? 'completed'
					: 'expired'
				: getStudentStatus(attempts.length, lastAttemptAt, evaluation.deadline)
		};
	});
}

// ===========================================================================
// RÉSULTATS (professeur)
// ===========================================================================

/**
 * Dernière tentative TERMINÉE (null s'il n'y en a aucune). Une tentative
 * ouverte puis abandonnée après une tentative terminée ne rend pas l'élève
 * « en cours » à jamais : il a composé, sa meilleure note compte. (Avant : on
 * lisait la dernière ligne, et `completed_at` DESC range les NULL en tête.)
 */
export function latestCompletion(
	attempts: ReadonlyArray<{ completed_at: string | null }>
): string | null {
	let latest: string | null = null;
	for (const attempt of attempts) {
		if (attempt.completed_at && (!latest || attempt.completed_at > latest)) {
			latest = attempt.completed_at;
		}
	}
	return latest;
}

/**
 * Meilleure note sur 20 (Q36) parmi les tentatives NOTÉES ; null s'il n'y en a
 * aucune. Une note de 0 est une note (pas « aucune »).
 */
export function bestGrade(attempts: ReadonlyArray<{ grade: number | null }>): number | null {
	const grades = attempts.flatMap((a) => (a.grade === null ? [] : [Number(a.grade)]));
	return grades.length > 0 ? Math.max(...grades) : null;
}

/**
 * Résultats d'une évaluation : un élève par ligne (une assignation de classe et
 * une assignation nominative ne le comptent pas deux fois), ses séances lues par
 * `evaluation_id`.
 *
 * @param isTestMode - true : élèves de test seulement ; false : vrais élèves
 */
export async function getEvaluationResults(
	supabase: TypedSupabaseClient,
	evaluation: Pick<EvaluationWithSeries, 'id' | 'series' | 'deadline'>,
	isTestMode: boolean = false
): Promise<EvaluationResult[]> {
	const { data: assignments, error: assignError } = await supabase
		.from('evaluation_assignments')
		.select('id, class_id, student_id')
		.eq('evaluation_id', evaluation.id);

	if (assignError) {
		logger.error('[getEvaluationResults] Assignations illisibles :', assignError);
		throw new EvaluationError(500, 'Impossible de charger les résultats');
	}
	if (!assignments || assignments.length === 0) return [];

	const classIds = [...new Set(assignments.flatMap((a) => (a.class_id ? [a.class_id] : [])))];

	const membersByClass = new Map<string, string[]>();
	if (classIds.length > 0) {
		const { data: members, error: membersError } = await supabase
			.from('class_members')
			.select('student_id, class_id')
			.in('class_id', classIds)
			.eq('status', 'active');

		// Ces membres décident QUELS élèves figurent au tableau : une panne les
		// faisait tous disparaître (« personne n'a composé »).
		if (membersError) {
			logger.error('[getEvaluationResults] Membres illisibles :', membersError);
			throw new EvaluationError(500, 'Impossible de charger les résultats');
		}
		for (const member of members ?? []) {
			const list = membersByClass.get(member.class_id) ?? [];
			list.push(member.student_id);
			membersByClass.set(member.class_id, list);
		}
	}

	// Élève → (assignation, classe) : la première assignation de classe l'emporte
	const targets = new Map<string, { assignmentId: string; classId: string | null }>();
	for (const assignment of assignments) {
		if (assignment.class_id) {
			for (const studentId of membersByClass.get(assignment.class_id) ?? []) {
				if (!targets.has(studentId)) {
					targets.set(studentId, { assignmentId: assignment.id, classId: assignment.class_id });
				}
			}
		}
	}
	for (const assignment of assignments) {
		if (assignment.student_id && !targets.has(assignment.student_id)) {
			targets.set(assignment.student_id, { assignmentId: assignment.id, classId: null });
		}
	}
	if (targets.size === 0) return [];

	const studentIds = [...targets.keys()];
	const [studentsRes, classesRes, sessionsRes] = await Promise.all([
		supabase
			.from('profiles')
			.select('id, firstname, lastname, is_test')
			.in('id', studentIds)
			.eq('is_test', isTestMode),
		classIds.length > 0
			? supabase.from('classes').select('id, name').in('id', classIds)
			: Promise.resolve({ data: [] as { id: string; name: string }[], error: null }),
		supabase
			.from('test_sessions')
			.select('user_id, grade, points_earned, created_at, completed_at, total_questions')
			.eq('evaluation_id', evaluation.id)
			.in('user_id', studentIds)
			.order('completed_at', { ascending: false })
	]);

	if (studentsRes.error) {
		logger.error('[getEvaluationResults] Profils illisibles :', studentsRes.error);
		throw new EvaluationError(500, 'Impossible de charger les résultats');
	}
	// Ce sont les copies : sans elles, tout le monde paraîtrait « non composé »
	if (sessionsRes.error) {
		logger.error('[getEvaluationResults] Copies illisibles :', sessionsRes.error);
		throw new EvaluationError(500, 'Impossible de charger les résultats');
	}
	// Le nom de classe n'est qu'une étiquette : son absence se journalise
	if (classesRes.error) {
		logger.error('[getEvaluationResults] Noms de classes illisibles :', classesRes.error);
	}

	const classNames = new Map((classesRes.data ?? []).map((c) => [c.id, c.name]));
	const attemptsByStudent = new Map<string, AttemptSummary[]>();
	for (const session of sessionsRes.data ?? []) {
		if (!session.user_id) continue;
		const list = attemptsByStudent.get(session.user_id) ?? [];
		list.push({
			grade: session.grade === null ? null : Number(session.grade),
			points_earned: session.points_earned === null ? null : Number(session.points_earned),
			total_questions: session.total_questions,
			created_at: session.created_at,
			completed_at: session.completed_at
		});
		attemptsByStudent.set(session.user_id, list);
	}

	const results: EvaluationResult[] = [];
	for (const student of studentsRes.data ?? []) {
		const target = targets.get(student.id);
		if (!target) continue;
		const attempts = attemptsByStudent.get(student.id) ?? [];
		const lastAttempt = attempts[0];
		const lastAttemptAt = latestCompletion(attempts);
		results.push({
			assignment_id: target.assignmentId,
			evaluation_id: evaluation.id,
			title: evaluation.series.title,
			grade: evaluation.series.grade,
			class_id: target.classId,
			class_name: target.classId ? (classNames.get(target.classId) ?? null) : null,
			student_id: student.id,
			student_firstname: student.firstname,
			student_lastname: student.lastname,
			best_grade: bestGrade(attempts),
			attempts_count: attempts.length,
			attempts,
			last_attempt_at: lastAttemptAt,
			status: getStudentStatus(attempts.length, lastAttemptAt, evaluation.deadline),
			total_questions: lastAttempt?.total_questions || null
		});
	}
	return results;
}

export function computeEvaluationStatistics(
	evaluationId: string,
	results: EvaluationResult[]
): EvaluationStatistics {
	const total = results.length;
	const completed = results.filter((r) => r.status === 'completed').length;
	const grades = results.flatMap((r) => (r.best_grade === null ? [] : [r.best_grade]));

	return {
		evaluation_id: evaluationId,
		total_assigned: total,
		not_started: results.filter((r) => r.status === 'not_started').length,
		in_progress: results.filter((r) => r.status === 'in_progress').length,
		completed,
		expired: results.filter((r) => r.status === 'expired').length,
		average_grade: grades.length > 0 ? grades.reduce((s, v) => s + v, 0) / grades.length : null,
		min_grade: grades.length > 0 ? Math.min(...grades) : null,
		max_grade: grades.length > 0 ? Math.max(...grades) : null,
		completion_rate: total > 0 ? (completed / total) * 100 : 0
	};
}
