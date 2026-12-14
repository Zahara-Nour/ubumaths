/**
 * « Ajouter au cahier de texte » depuis la page d'un exercice Python (mon-travail PR 9, point 4)
 * ==============================================================================================
 *
 * Même geste que pour un exercice (`journal-add-exercise.ts`) : séance du jour (à défaut le
 * dernier cours passé), créée si absente ; échéance au prochain cours ; ligne ajoutée À LA FIN
 * des travaux de la séance, les autres gardent leur id (coches).
 *
 * Pas d'« ouvrir à la classe » (Q40) : un exercice public est ouvert à tous ; un exercice privé
 * cité reste du texte pour l'élève, ce que le dialogue dit au prof. Tout ou rien : la liste
 * échoue → séance créée effacée.
 *
 * Aucun pouvoir nouveau : le prof écrit dans le cahier de sa classe, chemin qui existe déjà.
 *
 * @module server/journal-add-python
 */

import { pythonExerciseLineContent } from '#lib/journal/worksheet-line.ts';
import { getClassSessionCalendar, toSessionOptions } from '#lib/server/class-sessions.ts';
import type { ClassSessionCalendar } from '#lib/server/class-sessions.ts';
import { reconcileCoverage } from '#lib/server/curriculum-coverage.ts';
import {
	defaultEntryDate,
	findOrCreateEntry,
	nextSession,
	undoEntry,
	writeList
} from '#lib/server/journal-add-worksheet.ts';
import {
	getHomeworkForEntry,
	resolveHomeworkItems,
	type HomeworkItemInput
} from '#lib/server/journal-homework.ts';
import { MAX_HOMEWORK_ITEMS } from '#lib/server/validation/journal.ts';
import { computeSessionDates } from '#lib/utils/class-sessions.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

// ============================================================================
// TYPES
// ============================================================================

type Sb = App.Locals['supabase'];

/** Ce que le dialogue affiche pour une classe et une séance. */
export interface AddPythonExerciseForm {
	/** Séance proposée (ou celle demandée). */
	entryDate: string;
	hasSchedule: boolean;
	/** Jours de cours après la séance (menu des échéances) ; vide sans emploi du temps. */
	dueDates: string[];
	/** Le prochain cours ; `null` sans emploi du temps (échéance obligatoire). */
	defaultDueDate: string | null;
	/** L'exercice est ouvert à la classe (public, ou donné à la classe). */
	open: boolean;
	/** Lignes de la classe qui citent déjà l'exercice, échéance non passée. */
	alreadyCited: { entryDate: string; dueDate: string | null }[];
}

export interface AddPythonExerciseInput {
	classId: string;
	exerciseId: string;
	entryDate: string;
	/** `null` : le prochain cours. */
	dueDate: string | null;
	extraText: string;
}

export type AddPythonExerciseResult =
	| { ok: true; entryId: string; entryDate: string; dueDate: string | null; warning?: string }
	| { ok: false; status: 400 | 404 | 500; error: string };

// ============================================================================
// CONSTANTS
// ============================================================================

const NOT_ADDED = 'La ligne n’a pas été ajoutée';

const logger = createServerLogger('server/journal-add-python');

// ============================================================================
// FUNCTIONS
// ============================================================================

/**
 * Ce que le dialogue propose pour cette classe (séance, échéances, ouvert ou non, lignes qui
 * citent déjà l'exercice). Exercice illisible (inexistant, ou privé d'un autre) : `null`, comme
 * le refus de l'écriture (revue PR 9). Lecture en échec : exception.
 */
export async function readAddPythonExerciseForm(
	supabase: Sb,
	params: { classId: string; exerciseId: string; today: string; entryDate?: string }
): Promise<AddPythonExerciseForm | null> {
	const { classId, exerciseId, today } = params;
	const todayCalendar = await getClassSessionCalendar(supabase, classId, today);
	const entryDate = params.entryDate ?? defaultEntryDate(todayCalendar, today);
	const calendar =
		entryDate === today
			? todayCalendar
			: await getClassSessionCalendar(supabase, classId, entryDate);

	const [open, alreadyCited] = await Promise.all([
		isOpenToClass(supabase, classId, exerciseId),
		readAlreadyCited(supabase, classId, exerciseId, today)
	]);
	if (open === null) return null;

	return {
		entryDate,
		hasSchedule: calendar.hasSchedule,
		dueDates: calendar.hasSchedule
			? computeSessionDates(toSessionOptions(calendar, entryDate))
			: [],
		defaultDueDate: nextSession(calendar, entryDate),
		open,
		alreadyCited
	};
}

/**
 * Public, ou donné à la classe (une affectation de la classe) ; `null` : exercice illisible.
 * Lecture en échec : exception.
 */
async function isOpenToClass(
	supabase: Sb,
	classId: string,
	exerciseId: string
): Promise<boolean | null> {
	const [exercise, assignment] = await Promise.all([
		supabase.from('python_exercises').select('is_public').eq('id', exerciseId).maybeSingle(),
		supabase
			.from('python_exercise_assignments')
			.select('id')
			.eq('exercise_id', exerciseId)
			.eq('class_id', classId)
			.limit(1)
	]);
	if (exercise.error || assignment.error) {
		throw new Error((exercise.error ?? assignment.error)?.message);
	}
	if (!exercise.data) return null;
	return Boolean(exercise.data.is_public) || (assignment.data ?? []).length > 0;
}

/** Lignes de la classe qui citent l'exercice, échéance non passée (ou sans échéance). */
async function readAlreadyCited(
	supabase: Sb,
	classId: string,
	exerciseId: string,
	today: string
): Promise<{ entryDate: string; dueDate: string | null }[]> {
	const { data, error } = await supabase
		.from('journal_entry_homework')
		.select('due_date, class_journal_entries!inner(class_id, entry_date)')
		.eq('class_journal_entries.class_id', classId)
		.ilike('content', `%[[python_exercise:${exerciseId.toLowerCase()}%`);
	if (error) {
		logger.error('[raccourci python] Lignes qui citent l’exercice illisibles :', error.message);
		throw new Error(error.message);
	}
	return (data ?? [])
		.filter((row) => row.due_date === null || row.due_date >= today)
		.map((row) => ({ entryDate: row.class_journal_entries.entry_date, dueDate: row.due_date }))
		.sort((a, b) => (a.dueDate ?? '9999').localeCompare(b.dueDate ?? '9999'));
}

/** Ajoute la ligne qui cite l'exercice Python au cahier de la classe, tout ou rien. */
export async function addPythonExerciseToJournal(
	supabase: Sb,
	teacherId: string,
	input: AddPythonExerciseInput
): Promise<AddPythonExerciseResult> {
	const { classId, exerciseId, entryDate } = input;

	const [{ data: classe, error: classError }, { data: exercise, error: exerciseError }] =
		await Promise.all([
			supabase.from('classes').select('id').eq('id', classId).eq('is_active', true).maybeSingle(),
			supabase
				.from('python_exercises')
				.select('id, title, author_id, is_public')
				.eq('id', exerciseId)
				.maybeSingle()
		]);
	if (classError || exerciseError) {
		logger.error(
			'[raccourci python] Classe ou exercice illisible :',
			(classError ?? exerciseError)?.message
		);
		return { ok: false, status: 500, error: NOT_ADDED };
	}
	if (!classe) return { ok: false, status: 404, error: 'Classe introuvable' };
	// Le prof ne cite par ce chemin que le sien, ou un public
	if (!exercise || (exercise.author_id !== teacherId && !exercise.is_public)) {
		return { ok: false, status: 404, error: 'Exercice introuvable' };
	}

	const content = pythonExerciseLineContent(exerciseId, exercise.title, input.extraText);
	let calendar: ClassSessionCalendar;
	try {
		calendar = await getClassSessionCalendar(supabase, classId, entryDate);
	} catch {
		return { ok: false, status: 500, error: NOT_ADDED };
	}
	const resolved = resolveHomeworkItems([{ content, dueDate: input.dueDate }], {
		entryDate,
		calendar
	});
	if (resolved.rejected.length > 0) {
		return {
			ok: false,
			status: 400,
			error: `L'échéance du ${resolved.rejected[0]} ne tombe pas un jour où la classe a cours.`
		};
	}
	const dueDate = resolved.items[0]?.dueDate ?? null;
	if (dueDate === null) {
		return {
			ok: false,
			status: 400,
			error: calendar.hasSchedule
				? 'Aucun cours après cette séance : choisissez une échéance.'
				: 'Cette classe n’a pas d’emploi du temps : choisissez une échéance.'
		};
	}
	if (dueDate < entryDate) {
		return { ok: false, status: 400, error: 'L’échéance précède la séance.' };
	}

	const entry = await findOrCreateEntry(supabase, teacherId, classId, entryDate);
	if (!entry) return { ok: false, status: 500, error: NOT_ADDED };

	let before: HomeworkItemInput[];
	try {
		before = (await getHomeworkForEntry(supabase, entry.id)).map((line) => ({
			id: line.id,
			content: line.content,
			dueDate: line.dueDate,
			choices: line.worksheetChoices
		}));
	} catch {
		await undoEntry(supabase, entry);
		return { ok: false, status: 500, error: NOT_ADDED };
	}
	if (before.length >= MAX_HOMEWORK_ITEMS) {
		await undoEntry(supabase, entry);
		return {
			ok: false,
			status: 400,
			error: `Cette séance a déjà ${MAX_HOMEWORK_ITEMS} travaux à faire.`
		};
	}

	const written = await writeList(supabase, classId, entry.id, [...before, { content, dueDate }]);
	if (!written.ok) {
		await undoEntry(supabase, entry);
		return { ok: false, status: 500, error: NOT_ADDED };
	}

	let warning: string | undefined;
	try {
		await reconcileCoverage(supabase, entry.id);
	} catch (e) {
		logger.error(
			'[raccourci python] Couverture non mise à jour :',
			e instanceof Error ? e.message : String(e)
		);
		warning = 'Ligne ajoutée, mais le bilan du programme n’a pas pu être mis à jour.';
	}

	return { ok: true, entryId: entry.id, entryDate, dueDate, warning };
}
