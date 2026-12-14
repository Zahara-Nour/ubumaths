/**
 * Les exercices Python cités par les travaux à faire (ADR 0053 ; mon-travail PR 9)
 * ================================================================================
 *
 * Une ligne du cahier qui cite un exercice Python (`[[python_exercise:…]]`) le met dans
 * « Mon travail » avec l'échéance de la ligne. Rien n'est retenu en base : tout se lit dans le
 * texte de la ligne.
 *
 * - **Ouvert** : l'élève lit l'exercice sous sa propre session (RLS : exercice public, ou donné
 *   à lui ou à une de ses classes actives). Le lien de la carte ne mène donc jamais à une page
 *   refusée. Un exercice privé non donné reste du texte (Q40) : pas de bouton pour l'ouvrir.
 * - **Fait** : un essai réussi (`python_exercise_submissions.is_correct`, Q39), acquis pour de
 *   bon ; `doneAt` = le premier. Un élève rend un essai sur un exercice public sans affectation :
 *   le « fait » marche sans rien ouvrir.
 *
 * Aucun pouvoir nouveau : tout passe sous la RLS de la personne (le prof lit déjà les essais de
 * ses élèves, `python_exercise_submissions_select_teacher`).
 *
 * @module server/journal-homework-python
 */

import { resolve } from '$app/paths';
import { citedPythonExercises } from '#lib/journal/homework-citations.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

// ============================================================================
// TYPES
// ============================================================================

type Sb = App.Locals['supabase'];

/** Ce que « Mon travail » de l'élève sait des exercices Python cités par une ligne. */
export interface StudentHomeworkPython {
	/** Où mène chaque exercice cité (id en minuscules) ; `null` : pas ouvert à l'élève. */
	links: Record<string, string | null>;
	/** Un exercice cité au moins n'est pas ouvert à l'élève. */
	notOpen: boolean;
	/** Exercices réussis / exercices cités. */
	solved: number;
	total: number;
	/** Tous réussis : date de la plus récente des premières réussites ; sinon `null`. */
	doneAt: string | null;
}

/** Une ligne du cahier vue par l'élève, ce qu'il faut pour ses exercices Python. */
export interface StudentHomeworkLine {
	homeworkId: string;
	content: string;
}

// ============================================================================
// CONSTANTS
// ============================================================================

/** Taille d'une page de lecture des essais réussis (plafond de PostgREST). */
const SUBMISSIONS_PAGE = 1000;

const logger = createServerLogger('server/journal-homework-python');

// ============================================================================
// FUNCTIONS
// ============================================================================

/** L'adresse d'un exercice Python (la même pour tous les rôles). */
function pythonExercisePath(exerciseId: string): string {
	return resolve('/(public)/python-exercises/[id]', { id: exerciseId });
}

/**
 * Pour l'élève connecté : où mène chaque exercice Python cité par ces lignes, et s'il l'a réussi.
 *
 * Les lignes sans exercice Python cité sont absentes. Échec de lecture : journalisé, carte rendue
 * sans ces informations (« Mon travail » reste utilisable).
 */
export async function readStudentHomeworkPython(
	supabase: Sb,
	studentId: string,
	lines: readonly StudentHomeworkLine[]
): Promise<Map<string, StudentHomeworkPython>> {
	const out = new Map<string, StudentHomeworkPython>();
	const cited = lines.map((line) => ({ line, ids: citedPythonExercises(line.content) }));
	const allIds = [...new Set(cited.flatMap((c) => c.ids))];
	if (allIds.length === 0) return out;

	const [readable, successes] = await Promise.all([
		// Sous la RLS de l'élève : seuls les exercices qu'il peut ouvrir reviennent
		supabase.from('python_exercises').select('id').in('id', allIds),
		supabase
			.from('python_exercise_submissions')
			.select('exercise_id, created_at')
			.eq('student_id', studentId)
			.eq('is_correct', true)
			.in('exercise_id', allIds)
	]);
	if (readable.error || successes.error) {
		logger.error(
			'[python cité] Exercices ou essais illisibles :',
			(readable.error ?? successes.error)?.message
		);
		return out;
	}

	const openIds = new Set((readable.data ?? []).map((row) => row.id.toLowerCase()));
	const firstSuccess = new Map<string, string>();
	for (const row of successes.data ?? []) {
		const id = row.exercise_id.toLowerCase();
		const known = firstSuccess.get(id);
		if (!known || row.created_at < known) firstSuccess.set(id, row.created_at);
	}

	for (const { line, ids } of cited) {
		if (ids.length === 0) continue;
		const entry: StudentHomeworkPython = {
			links: {},
			notOpen: false,
			solved: 0,
			total: ids.length,
			doneAt: null
		};
		let last: string | null = null;
		for (const id of ids) {
			const open = openIds.has(id);
			entry.links[id] = open ? pythonExercisePath(id) : null;
			if (!open) entry.notOpen = true;
			const at = firstSuccess.get(id);
			if (at) {
				entry.solved += 1;
				if (last === null || at > last) last = at;
			}
		}
		entry.doneAt = entry.solved === entry.total ? last : null;
		out.set(line.homeworkId, entry);
	}
	return out;
}

/**
 * Prof : les couples élève × exercice Python réussis (`"<élève>:<exercice>"`, exercice en
 * minuscules), pour ces élèves et ces exercices. Par pages : 1 000 lignes au plus par lecture.
 * Lecture en échec : exception (l'appelant garde le compte des coches).
 */
export async function readSolvedPythonPairs(
	supabase: Sb,
	studentIds: readonly string[],
	exerciseIds: readonly string[]
): Promise<Set<string>> {
	const solved = new Set<string>();
	if (studentIds.length === 0 || exerciseIds.length === 0) return solved;
	for (let from = 0; ; from += SUBMISSIONS_PAGE) {
		const { data, error } = await supabase
			.from('python_exercise_submissions')
			.select('student_id, exercise_id')
			.eq('is_correct', true)
			.in('student_id', [...studentIds])
			.in('exercise_id', [...exerciseIds])
			.order('id')
			.range(from, from + SUBMISSIONS_PAGE - 1);
		if (error) throw new Error(error.message);
		for (const row of data ?? []) {
			solved.add(`${row.student_id}:${row.exercise_id.toLowerCase()}`);
		}
		if ((data ?? []).length < SUBMISSIONS_PAGE) break;
	}
	return solved;
}
