/**
 * Les exercices cités par les travaux à faire (ADR 0053 ; mon-travail PR 8)
 * ==========================================================================
 *
 * Une ligne du cahier qui cite un exercice (`[[exercise:…]]`) le met dans « Mon travail » avec
 * l'échéance de la ligne. Rien n'est retenu en base : une classe a au plus une affectation par
 * exercice (index unique), tout se lit dans le texte de la ligne.
 *
 * - **Ouvert** : ce que dit `student_has_exercise_access(exercice, élève)` : exercice public, ou
 *   affectation active posée par l'auteur, à l'élève ou à une de ses classes actives. Le lien
 *   de la carte ne mène donc jamais à « Accès refusé ».
 * - **Fait** : l'élève a marqué l'exercice « complété » (`exercise_completions.completed_at`,
 *   Q34). Il peut le défaire : la ligne redevient « à faire ».
 *
 * Ce module dit à l'élève où mène chaque exercice cité et s'il l'a fait, compte pour le prof les
 * élèves qui l'ont fait, et ouvre un exercice à une classe (affectation sans date, Q35). Aucun
 * pouvoir nouveau : tout passe sous la RLS de la personne.
 *
 * @module server/journal-homework-exercises
 */

import { resolve } from '$app/paths';
import { citedExercises } from '#lib/journal/homework-citations.ts';
import { readStudentExerciseAccess } from '#lib/server/exercise-assignments.ts';
import { createServerLogger } from '#lib/utils/logger.ts';
import type { ClassExerciseState } from '#lib/types/journal.ts';

// ============================================================================
// TYPES
// ============================================================================

type Sb = App.Locals['supabase'];

/** Ce que « Mon travail » de l'élève sait des exercices cités par une ligne. */
export interface StudentHomeworkExercises {
	/** Où mène chaque exercice cité (id en minuscules) ; `null` : pas encore ouvert à l'élève. */
	links: Record<string, string | null>;
	/** Un exercice cité au moins n'est pas encore ouvert à l'élève. */
	notOpen: boolean;
	/** Exercices complétés / exercices cités. */
	done: number;
	total: number;
	/** Tous complétés : date du dernier « complété » ; sinon `null`. */
	doneAt: string | null;
}

/** Une ligne du cahier vue par l'élève, ce qu'il faut pour ses exercices. */
export interface StudentHomeworkLine {
	homeworkId: string;
	content: string;
}

export type { ClassExerciseState };

export type OpenExerciseResult =
	{ ok: true; created: boolean } | { ok: false; status: 404 | 500; error: string };

// ============================================================================
// CONSTANTS
// ============================================================================

/** Taille d'une page de lecture des « complété » (plafond de PostgREST). */
const COMPLETIONS_PAGE = 1000;

const OPEN_ERROR = 'L’exercice n’a pas pu être ouvert à la classe';

const logger = createServerLogger('server/journal-homework-exercises');

// ============================================================================
// FUNCTIONS
// ============================================================================

/** L'adresse d'un exercice pour l'élève. */
function exercisePath(exerciseId: string): string {
	return resolve('/(protected)/dashboard/student/exercises/[id]', { id: exerciseId });
}

/**
 * Pour l'élève connecté : où mène chaque exercice cité par ces lignes, et s'il l'a complété.
 *
 * Les lignes sans exercice cité sont absentes. Échec de lecture : journalisé, carte rendue sans
 * ces informations (« Mon travail » reste utilisable).
 */
export async function readStudentHomeworkExercises(
	supabase: Sb,
	studentId: string,
	lines: readonly StudentHomeworkLine[]
): Promise<Map<string, StudentHomeworkExercises>> {
	const out = new Map<string, StudentHomeworkExercises>();
	const cited = lines.map((line) => ({ line, ids: citedExercises(line.content) }));
	const allIds = [...new Set(cited.flatMap((c) => c.ids))];
	if (allIds.length === 0) return out;

	let access: boolean[];
	let completions: { exercise_id: string; completed_at: string | null }[];
	try {
		const [accessRows, completionsRes] = await Promise.all([
			Promise.all(allIds.map((id) => readStudentExerciseAccess(supabase, id, studentId))),
			supabase
				.from('exercise_completions')
				.select('exercise_id, completed_at')
				.eq('student_id', studentId)
				.in('exercise_id', allIds)
		]);
		if (completionsRes.error) throw new Error(completionsRes.error.message);
		access = accessRows;
		completions = completionsRes.data ?? [];
	} catch (cause) {
		logger.error('[exercices cités] Accès ou « complété » illisibles :', cause);
		return out;
	}

	const openIds = new Set(allIds.filter((_, i) => access[i]));
	const completedAt = new Map<string, string>();
	for (const row of completions) {
		if (row.completed_at) completedAt.set(row.exercise_id.toLowerCase(), row.completed_at);
	}

	for (const { line, ids } of cited) {
		if (ids.length === 0) continue;
		const entry: StudentHomeworkExercises = {
			links: {},
			notOpen: false,
			done: 0,
			total: ids.length,
			doneAt: null
		};
		let last: string | null = null;
		for (const id of ids) {
			const open = openIds.has(id);
			entry.links[id] = open ? exercisePath(id) : null;
			if (!open) entry.notOpen = true;
			const at = completedAt.get(id);
			if (at) {
				entry.done += 1;
				if (last === null || at > last) last = at;
			}
		}
		entry.doneAt = entry.done === entry.total ? last : null;
		out.set(line.homeworkId, entry);
	}
	return out;
}

/**
 * Prof : les couples élève × exercice complétés (`"<élève>:<exercice>"`, exercice en
 * minuscules), pour ces élèves et ces exercices. Par pages : 1 000 lignes au plus par lecture.
 * Lecture en échec : exception (l'appelant garde le compte des coches).
 */
export async function readCompletedExercisePairs(
	supabase: Sb,
	studentIds: readonly string[],
	exerciseIds: readonly string[]
): Promise<Set<string>> {
	const done = new Set<string>();
	if (studentIds.length === 0 || exerciseIds.length === 0) return done;
	for (let from = 0; ; from += COMPLETIONS_PAGE) {
		const { data, error } = await supabase
			.from('exercise_completions')
			.select('student_id, exercise_id')
			.not('completed_at', 'is', null)
			.in('student_id', [...studentIds])
			.in('exercise_id', [...exerciseIds])
			.order('id')
			.range(from, from + COMPLETIONS_PAGE - 1);
		if (error) throw new Error(error.message);
		for (const row of data ?? []) {
			done.add(`${row.student_id}:${row.exercise_id.toLowerCase()}`);
		}
		if ((data ?? []).length < COMPLETIONS_PAGE) break;
	}
	return done;
}

/**
 * Prof : l'état de chaque exercice cité pour la classe (éditeur du cahier).
 *
 * - `open` : son exercice, donné à la classe (affectation active) ;
 * - `closed` : son exercice, pas encore donné à la classe (même public, Q35) ;
 * - `public` : exercice public d'un autre, ouvert à tous, rien à faire ;
 * - `unknown` : exercice illisible (supprimé, ou privé d'un autre).
 *
 * Lecture en échec : exception.
 */
export async function readClassExerciseStates(
	supabase: Sb,
	teacherId: string,
	classId: string,
	exerciseIds: readonly string[]
): Promise<Record<string, ClassExerciseState>> {
	const ids = [...new Set(exerciseIds.map((id) => id.toLowerCase()))];
	const out: Record<string, ClassExerciseState> = {};
	if (ids.length === 0) return out;

	const [exercises, assignments] = await Promise.all([
		supabase.from('exercises').select('id, created_by, is_public').in('id', ids),
		supabase
			.from('exercise_assignments')
			.select('exercise_id')
			.eq('assigned_to_type', 'class')
			.eq('class_id', classId)
			.eq('is_active', true)
			.in('exercise_id', ids)
	]);
	if (exercises.error || assignments.error) {
		throw new Error((exercises.error ?? assignments.error)?.message);
	}

	const openIds = new Set((assignments.data ?? []).map((a) => a.exercise_id.toLowerCase()));
	const byId = new Map((exercises.data ?? []).map((e) => [e.id.toLowerCase(), e]));
	for (const id of ids) {
		const exercise = byId.get(id);
		if (!exercise) out[id] = 'unknown';
		else if (exercise.created_by === teacherId) out[id] = openIds.has(id) ? 'open' : 'closed';
		else out[id] = exercise.is_public ? 'public' : 'unknown';
	}
	return out;
}

/**
 * « L'ouvrir à la classe » : donne l'exercice à la classe, sans date limite (Q35). Idempotent :
 * déjà donné → `created: false` ; affectation de la classe désactivée → réactivée.
 *
 * Exercice public d'un autre : déjà ouvert à tous, rien à écrire (`created: false`). Exercice
 * privé d'un autre, ou illisible : 404. La classe doit être active et au prof (RLS).
 */
export async function openExerciseToClass(
	supabase: Sb,
	teacherId: string,
	classId: string,
	exerciseId: string
): Promise<OpenExerciseResult> {
	const [{ data: exercise, error: exerciseError }, { data: classe, error: classError }] =
		await Promise.all([
			supabase
				.from('exercises')
				.select('id, created_by, is_public')
				.eq('id', exerciseId)
				.maybeSingle(),
			supabase.from('classes').select('id').eq('id', classId).eq('is_active', true).maybeSingle()
		]);
	if (exerciseError || classError) {
		logger.error(
			'[exercices cités] Exercice ou classe illisible :',
			(exerciseError ?? classError)?.message
		);
		return { ok: false, status: 500, error: OPEN_ERROR };
	}
	if (!classe) return { ok: false, status: 404, error: 'Classe introuvable' };
	if (!exercise) return { ok: false, status: 404, error: 'Exercice introuvable' };
	if (exercise.created_by !== teacherId) {
		// L'affectation d'un autre que l'auteur n'ouvre rien : public, il l'est déjà pour tous
		return exercise.is_public
			? { ok: true, created: false }
			: { ok: false, status: 404, error: 'Exercice introuvable' };
	}

	const { data: existing, error: existingError } = await supabase
		.from('exercise_assignments')
		.select('id, is_active')
		.eq('exercise_id', exerciseId)
		.eq('assigned_to_type', 'class')
		.eq('class_id', classId)
		.maybeSingle();
	if (existingError) {
		logger.error('[exercices cités] Affectation illisible :', existingError.message);
		return { ok: false, status: 500, error: OPEN_ERROR };
	}
	if (existing?.is_active) return { ok: true, created: false };

	if (existing) {
		// Retirée un jour : on la rouvre (une seule affectation par classe, index unique), sans sa
		// vieille date ni ses notes : ouvrir à la classe, c'est sans date (Q35, revue PR 8)
		const { data: updated, error } = await supabase
			.from('exercise_assignments')
			.update({ is_active: true, optional_deadline: null, notes: null })
			.eq('id', existing.id)
			.select('id');
		if (error || (updated ?? []).length === 0) {
			logger.error('[exercices cités] Réouverture impossible :', error?.message ?? '0 ligne');
			return { ok: false, status: 500, error: OPEN_ERROR };
		}
		return { ok: true, created: true };
	}

	const { error } = await supabase.from('exercise_assignments').insert({
		exercise_id: exerciseId,
		assigned_to_type: 'class',
		class_id: classId,
		student_id: null,
		assigned_by: teacherId,
		optional_deadline: null
	});
	if (error) {
		if (error.code === '23505') {
			// Ouvert entre-temps par un autre onglet : c'est fait. Mais une affectation posée par un
			// autre compte (admin) est invisible au prof et n'ouvre rien (elle ne compte que posée par
			// l'auteur) : ne pas répondre « ouvert » à tort (audit PR 8).
			const { data: again, error: againError } = await supabase
				.from('exercise_assignments')
				.select('id')
				.eq('exercise_id', exerciseId)
				.eq('assigned_to_type', 'class')
				.eq('class_id', classId)
				.eq('is_active', true)
				.maybeSingle();
			if (againError) {
				logger.error('[exercices cités] Affectation illisible :', againError.message);
				return { ok: false, status: 500, error: OPEN_ERROR };
			}
			if (again) return { ok: true, created: false };
			logger.error('[exercices cités] Affectation de la classe posée par un autre compte');
			return { ok: false, status: 500, error: OPEN_ERROR };
		}
		logger.error('[exercices cités] Affectation à la classe impossible :', error.message);
		return { ok: false, status: 500, error: OPEN_ERROR };
	}
	return { ok: true, created: true };
}
