/**
 * Les exercices Blocs cités par les travaux à faire (ADR 0053 ; mon-travail PR 4)
 * ================================================================================
 *
 * Une ligne du cahier qui cite un exercice Blocs (`[[blockly_exercise:…]]`) le met dans
 * « Mon travail » avec l'échéance de la ligne. Rien n'est retenu en base : une classe a au
 * plus une affectation par exercice, tout se lit dans le texte de la ligne.
 *
 * - **Ouvert** : l'exercice est donné à la classe de la ligne (« L'ouvrir à la classe »,
 *   Q19), ou à l'élève lui-même. Seul un exercice donné enregistre les essais : un exercice
 *   public cité sans affectation ne serait jamais « fait ».
 * - **Fait** : un essai réussi, acquis pour de bon (règle des exercices Blocs).
 *
 * Ce module dit à l'élève où mène chaque exercice cité et s'il l'a réussi, compte pour le prof
 * les élèves qui l'ont réussi, et ouvre un exercice à une classe (affectation sans date ni
 * nombre d'essais, Q21). Aucun pouvoir nouveau : tout passe sous la RLS de la personne.
 *
 * @module server/journal-homework-blockly
 */

import { resolve } from '$app/paths';
import { citedBlocklyExercises } from '#lib/journal/homework-citations.ts';
import { createServerLogger } from '#lib/utils/logger.ts';
import type { ClassBlocklyState } from '#lib/types/journal.ts';

// ============================================================================
// TYPES
// ============================================================================

type Sb = App.Locals['supabase'];

/** Ce que « Mon travail » de l'élève sait des exercices Blocs cités par une ligne. */
export interface StudentHomeworkBlocks {
	/** Où mène chaque exercice cité (id en minuscules) ; `null` : pas encore ouvert à l'élève. */
	links: Record<string, string | null>;
	/** Un exercice cité au moins n'est pas encore ouvert à l'élève (point 9). */
	notOpen: boolean;
	/** Exercices réussis / exercices cités. */
	solved: number;
	total: number;
	/** Tous réussis : date du dernier premier essai réussi ; sinon `null`. */
	doneAt: string | null;
}

/** Une ligne du cahier vue par l'élève, ce qu'il faut pour ses exercices Blocs. */
export interface StudentHomeworkLine {
	homeworkId: string;
	classId: string;
	content: string;
}

export type { ClassBlocklyState };

export type OpenBlocklyResult =
	{ ok: true; created: boolean } | { ok: false; status: 404 | 409 | 500; error: string };

// ============================================================================
// CONSTANTS
// ============================================================================

/** Taille d'une page de lecture des essais réussis (plafond de PostgREST). */
const ATTEMPTS_PAGE = 1000;

const OPEN_ERROR = 'L’exercice n’a pas pu être ouvert à la classe';

const logger = createServerLogger('server/journal-homework-blockly');

// ============================================================================
// FUNCTIONS
// ============================================================================

/** L'adresse d'un exercice Blocs (élève comme prof). */
function exercisePath(exerciseId: string): string {
	return resolve('/(public)/blocs/exercices/[id]', { id: exerciseId });
}

/**
 * Pour l'élève connecté : où mène chaque exercice Blocs cité par ces lignes, et s'il l'a réussi.
 *
 * Les lignes sans exercice Blocs cité sont absentes. Échec de lecture : journalisé, carte rendue
 * sans ces informations (« Mon travail » reste utilisable).
 */
export async function readStudentHomeworkBlocks(
	supabase: Sb,
	studentId: string,
	lines: readonly StudentHomeworkLine[]
): Promise<Map<string, StudentHomeworkBlocks>> {
	const out = new Map<string, StudentHomeworkBlocks>();
	const cited = lines.map((line) => ({ line, ids: citedBlocklyExercises(line.content) }));
	const allIds = [...new Set(cited.flatMap((c) => c.ids))];
	if (allIds.length === 0) return out;

	// Sous la RLS de l'élève : ses affectations à son nom et celles de ses classes actives
	// Le premier essai réussi de chaque exercice, un par lecture : les essais d'un élève ne
	// butent jamais sur le plafond de 1 000 lignes de PostgREST
	const [assignments, ...attempts] = await Promise.all([
		supabase
			.from('blockly_exercise_assignments')
			.select('exercise_id, class_id, student_id')
			.in('exercise_id', allIds),
		...allIds.map((id) =>
			supabase
				.from('blockly_exercise_attempts')
				.select('exercise_id, created_at')
				.eq('student_id', studentId)
				.eq('is_correct', true)
				.eq('exercise_id', id)
				.order('created_at', { ascending: true })
				.limit(1)
		)
	]);
	const failed = assignments.error ?? attempts.find((a) => a.error)?.error;
	if (failed) {
		logger.error('[blocs cités] Affectations ou essais illisibles :', failed.message);
		return out;
	}

	const firstSolved = new Map<string, string>();
	for (const row of attempts.flatMap((a) => a.data ?? [])) {
		firstSolved.set(row.exercise_id.toLowerCase(), row.created_at);
	}

	for (const { line, ids } of cited) {
		if (ids.length === 0) continue;
		const entry: StudentHomeworkBlocks = {
			links: {},
			notOpen: false,
			solved: 0,
			total: ids.length,
			doneAt: null
		};
		let lastSolved: string | null = null;
		for (const id of ids) {
			const open = (assignments.data ?? []).some(
				(a) =>
					a.exercise_id.toLowerCase() === id &&
					(a.student_id === studentId || a.class_id === line.classId)
			);
			entry.links[id] = open ? exercisePath(id) : null;
			if (!open) entry.notOpen = true;
			const solvedAt = firstSolved.get(id);
			if (solvedAt) {
				entry.solved += 1;
				if (lastSolved === null || solvedAt > lastSolved) lastSolved = solvedAt;
			}
		}
		// Réussi pour de bon : un exercice réussi avant la ligne compte (point 10)
		entry.doneAt = entry.solved === entry.total ? lastSolved : null;
		out.set(line.homeworkId, entry);
	}
	return out;
}

/**
 * Prof : les couples élève × exercice réussis (`"<élève>:<exercice>"`, exercice en minuscules),
 * pour ces élèves et ces exercices. Par pages : 1 000 lignes au plus par lecture.
 * Lecture en échec : exception (l'appelant garde le compte des coches).
 */
export async function readSolvedPairs(
	supabase: Sb,
	studentIds: readonly string[],
	exerciseIds: readonly string[]
): Promise<Set<string>> {
	const solved = new Set<string>();
	if (studentIds.length === 0 || exerciseIds.length === 0) return solved;
	for (let from = 0; ; from += ATTEMPTS_PAGE) {
		const { data, error } = await supabase
			.from('blockly_exercise_attempts')
			.select('student_id, exercise_id')
			.eq('is_correct', true)
			.in('student_id', [...studentIds])
			.in('exercise_id', [...exerciseIds])
			.order('id')
			.range(from, from + ATTEMPTS_PAGE - 1);
		if (error) throw new Error(error.message);
		for (const row of data ?? []) {
			solved.add(`${row.student_id}:${row.exercise_id.toLowerCase()}`);
		}
		if ((data ?? []).length < ATTEMPTS_PAGE) break;
	}
	return solved;
}

/**
 * Prof : l'état de chaque exercice cité pour la classe (éditeur du cahier, points 6 et 11).
 * `unknown` : exercice illisible (supprimé, ou privé d'un autre). Lecture en échec : exception.
 */
export async function readClassBlocklyStates(
	supabase: Sb,
	classId: string,
	exerciseIds: readonly string[]
): Promise<Record<string, ClassBlocklyState>> {
	const ids = [...new Set(exerciseIds.map((id) => id.toLowerCase()))];
	const out: Record<string, ClassBlocklyState> = {};
	if (ids.length === 0) return out;

	const [exercises, assignments] = await Promise.all([
		supabase.from('blockly_exercises').select('id, archived_at').in('id', ids),
		supabase
			.from('blockly_exercise_assignments')
			.select('exercise_id')
			.eq('class_id', classId)
			.in('exercise_id', ids)
	]);
	if (exercises.error || assignments.error) {
		throw new Error((exercises.error ?? assignments.error)?.message);
	}

	const openIds = new Set((assignments.data ?? []).map((a) => a.exercise_id.toLowerCase()));
	const archivedById = new Map(
		(exercises.data ?? []).map((e) => [e.id.toLowerCase(), e.archived_at !== null])
	);
	for (const id of ids) {
		// Ouvert d'abord : un exercice archivé déjà donné continue (règle d'« Archiver »)
		if (openIds.has(id)) out[id] = 'open';
		else if (!archivedById.has(id)) out[id] = 'unknown';
		else out[id] = archivedById.get(id) ? 'archived' : 'closed';
	}
	return out;
}

/**
 * « L'ouvrir à la classe » : donne l'exercice à la classe, sans date limite ni nombre d'essais
 * (Q19, Q21). Idempotent : déjà donné à la classe → `created: false`.
 *
 * L'exercice doit être au prof ou public, et non archivé ; la classe, active et à lui (RLS).
 */
export async function openBlocklyToClass(
	supabase: Sb,
	teacherId: string,
	classId: string,
	exerciseId: string
): Promise<OpenBlocklyResult> {
	const [{ data: exercise, error: exerciseError }, { data: classe, error: classError }] =
		await Promise.all([
			supabase
				.from('blockly_exercises')
				.select('id, author_id, is_public, archived_at')
				.eq('id', exerciseId)
				.maybeSingle(),
			supabase.from('classes').select('id').eq('id', classId).eq('is_active', true).maybeSingle()
		]);
	if (exerciseError || classError) {
		logger.error(
			'[blocs cités] Exercice ou classe illisible :',
			(exerciseError ?? classError)?.message
		);
		return { ok: false, status: 500, error: OPEN_ERROR };
	}
	if (!classe) return { ok: false, status: 404, error: 'Classe introuvable' };
	if (!exercise || (exercise.author_id !== teacherId && !exercise.is_public)) {
		return { ok: false, status: 404, error: 'Exercice introuvable' };
	}

	const { data: existing, error: existingError } = await supabase
		.from('blockly_exercise_assignments')
		.select('id')
		.eq('exercise_id', exerciseId)
		.eq('class_id', classId)
		.maybeSingle();
	if (existingError) {
		logger.error('[blocs cités] Affectation illisible :', existingError.message);
		return { ok: false, status: 500, error: OPEN_ERROR };
	}
	if (existing) return { ok: true, created: false };

	if (exercise.archived_at !== null) {
		return {
			ok: false,
			status: 409,
			error: 'Cet exercice est archivé : il ne s’ouvre plus à une classe.'
		};
	}

	const { error } = await supabase.from('blockly_exercise_assignments').insert({
		exercise_id: exerciseId,
		class_id: classId,
		student_id: null,
		assigned_by: teacherId,
		due_date: null,
		max_attempts: null
	});
	if (error) {
		// Ouvert entre-temps par un autre onglet : c'est fait
		if (error.code === '23505') return { ok: true, created: false };
		logger.error('[blocs cités] Affectation à la classe impossible :', error.message);
		return { ok: false, status: 500, error: OPEN_ERROR };
	}
	return { ok: true, created: true };
}
