/**
 * « Ajouter au cahier de texte » depuis la page d'un exercice Blocs (mon-travail PR 4, point 7)
 * ===========================================================================================
 *
 * Même geste que pour une fiche (`journal-add-worksheet.ts`, ADR 0053 Q5 et Q5 bis) : séance du
 * jour (à défaut le dernier cours passé), créée si absente ; échéance au prochain cours ; ligne
 * ajoutée À LA FIN des travaux de la séance, les autres gardent leur id (coches).
 *
 * « L'ouvrir à la classe » : affectation à la classe, sans date ni nombre d'essais (Q19, Q21).
 * Tout ou rien : l'affectation vient EN DERNIER ; si elle échoue, la liste d'avant est remise et
 * la séance créée effacée.
 *
 * Aucun pouvoir nouveau : le prof écrit dans le cahier de sa classe et donne un exercice (le sien
 * ou un public, non archivé) à sa classe, deux chemins qui existent déjà (RLS inchangée).
 *
 * @module server/journal-add-blockly
 */

import { blocklyLineContent } from '#lib/journal/worksheet-line.ts';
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
import { openBlocklyToClass } from '#lib/server/journal-homework-blockly.ts';
import { MAX_HOMEWORK_ITEMS } from '#lib/server/validation/journal.ts';
import { computeSessionDates } from '#lib/utils/class-sessions.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

// ============================================================================
// TYPES
// ============================================================================

type Sb = App.Locals['supabase'];

/** Ce que le dialogue affiche pour une classe et une séance. */
export interface AddBlocklyForm {
	/** Séance proposée (ou celle demandée). */
	entryDate: string;
	hasSchedule: boolean;
	/** Jours de cours après la séance (menu des échéances) ; vide sans emploi du temps. */
	dueDates: string[];
	/** Le prochain cours ; `null` sans emploi du temps (échéance obligatoire). */
	defaultDueDate: string | null;
	/** L'exercice est déjà donné à la classe. */
	open: boolean;
	/** Lignes de la classe qui citent déjà l'exercice, échéance non passée. */
	alreadyCited: { entryDate: string; dueDate: string | null }[];
}

export interface AddBlocklyInput {
	classId: string;
	exerciseId: string;
	entryDate: string;
	/** `null` : le prochain cours. */
	dueDate: string | null;
	extraText: string;
	/** « L'ouvrir à la classe » (sans effet si l'exercice l'est déjà). */
	openToClass: boolean;
}

export type AddBlocklyResult =
	| {
			ok: true;
			entryId: string;
			entryDate: string;
			dueDate: string | null;
			/** L'exercice vient d'être ouvert à la classe. */
			opened: boolean;
			warning?: string;
	  }
	| { ok: false; status: 400 | 404 | 409 | 500; error: string };

// ============================================================================
// CONSTANTS
// ============================================================================

const NOT_ADDED = 'La ligne n’a pas été ajoutée';

const logger = createServerLogger('server/journal-add-blockly');

// ============================================================================
// FUNCTIONS
// ============================================================================

/**
 * Ce que le dialogue propose pour cette classe (séance, échéances, ouvert ou non, lignes qui
 * citent déjà l'exercice). Lecture en échec : exception.
 */
export async function readAddBlocklyForm(
	supabase: Sb,
	params: { classId: string; exerciseId: string; today: string; entryDate?: string }
): Promise<AddBlocklyForm> {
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

/** L'exercice est-il donné à la classe ? Lecture en échec : exception. */
async function isOpenToClass(supabase: Sb, classId: string, exerciseId: string): Promise<boolean> {
	const { data, error } = await supabase
		.from('blockly_exercise_assignments')
		.select('id')
		.eq('class_id', classId)
		.eq('exercise_id', exerciseId)
		.maybeSingle();
	if (error) throw new Error(error.message);
	return data !== null;
}

/**
 * Lignes de la classe qui citent l'exercice, échéance non passée (ou sans échéance). Rien n'est
 * retenu en base pour un exercice Blocs : la citation se lit dans le texte de la ligne.
 */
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
		.ilike('content', `%[[blockly_exercise:${exerciseId.toLowerCase()}%`);
	if (error) {
		logger.error('[raccourci Blocs] Lignes qui citent l’exercice illisibles :', error.message);
		throw new Error(error.message);
	}
	return (data ?? [])
		.filter((row) => row.due_date === null || row.due_date >= today)
		.map((row) => ({ entryDate: row.class_journal_entries.entry_date, dueDate: row.due_date }))
		.sort((a, b) => (a.dueDate ?? '9999').localeCompare(b.dueDate ?? '9999'));
}

/** Ajoute la ligne qui cite l'exercice au cahier de la classe, tout ou rien. */
export async function addBlocklyToJournal(
	supabase: Sb,
	teacherId: string,
	input: AddBlocklyInput
): Promise<AddBlocklyResult> {
	const { classId, exerciseId, entryDate } = input;

	const [{ data: classe, error: classError }, { data: exercise, error: exerciseError }] =
		await Promise.all([
			supabase.from('classes').select('id').eq('id', classId).eq('is_active', true).maybeSingle(),
			supabase
				.from('blockly_exercises')
				.select('id, title, author_id, is_public, archived_at')
				.eq('id', exerciseId)
				.maybeSingle()
		]);
	if (classError || exerciseError) {
		logger.error(
			'[raccourci Blocs] Classe ou exercice illisible :',
			(classError ?? exerciseError)?.message
		);
		return { ok: false, status: 500, error: NOT_ADDED };
	}
	if (!classe) return { ok: false, status: 404, error: 'Classe introuvable' };
	// Le prof ne cite par ce chemin que ce qu'il peut donner : le sien, ou un public (point 13)
	if (!exercise || (exercise.author_id !== teacherId && !exercise.is_public)) {
		return { ok: false, status: 404, error: 'Exercice introuvable' };
	}

	const content = blocklyLineContent(exerciseId, exercise.title, input.extraText);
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

	let open: boolean;
	try {
		open = await isOpenToClass(supabase, classId, exerciseId);
	} catch {
		return { ok: false, status: 500, error: NOT_ADDED };
	}
	const mustOpen = input.openToClass && !open;
	if (mustOpen && exercise.archived_at !== null) {
		return {
			ok: false,
			status: 409,
			error: 'Cet exercice est archivé : il ne s’ouvre plus à une classe.'
		};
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

	if (mustOpen) {
		const opened = await openBlocklyToClass(supabase, teacherId, classId, exerciseId);
		if (!opened.ok) {
			const restored = await writeList(
				supabase,
				classId,
				entry.id,
				before,
				written.payloads.slice(0, before.length)
			);
			if (!restored.ok) {
				logger.error('[raccourci Blocs] Liste de la séance non remise après échec :', entry.id);
				return {
					ok: false,
					status: 500,
					error: `La ligne a été écrite dans la séance du ${entryDate}, mais l’exercice n’a pas pu être ouvert à la classe : vérifiez la séance.`
				};
			}
			await undoEntry(supabase, entry);
			// Archivé ou retiré entre-temps : le refus d'origine (409, 404) dit vrai
			return {
				ok: false,
				status: opened.status,
				error: opened.status === 500 ? `${NOT_ADDED} : ${opened.error}` : opened.error
			};
		}
	}

	let warning: string | undefined;
	try {
		await reconcileCoverage(supabase, entry.id);
	} catch (e) {
		logger.error(
			'[raccourci Blocs] Couverture non mise à jour :',
			e instanceof Error ? e.message : String(e)
		);
		warning = 'Ligne ajoutée, mais le bilan du programme n’a pas pu être mis à jour.';
	}

	return { ok: true, entryId: entry.id, entryDate, dueDate, opened: mustOpen, warning };
}
