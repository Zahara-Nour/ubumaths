/**
 * « Ajouter au cahier de texte » depuis la page d'une construction (mon-travail PR 11, point 1)
 * =============================================================================================
 *
 * Même geste que pour un exercice Python (`journal-add-python.ts`) : séance du jour (à défaut le
 * dernier cours passé), créée si absente ; échéance au prochain cours ; ligne ajoutée À LA FIN
 * des travaux de la séance, les autres gardent leur id (coches). Tout ou rien.
 *
 * La construction est lue sous la RLS du prof, qui lit les brouillons (`constructions`) ;
 * illisible : 404. Un brouillon est permis : le dialogue prévient que les élèves ne le verront
 * qu'une fois publiée (`isPublic`). Une construction n'est pas suivie : la ligne garde la coche
 * de l'élève.
 *
 * Aucun pouvoir nouveau : le prof écrit dans le cahier de sa classe, chemin qui existe déjà.
 *
 * @module server/journal-add-construction
 */

import { constructionLineContent } from '#lib/journal/worksheet-line.ts';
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
export interface AddConstructionForm {
	/** Séance proposée (ou celle demandée). */
	entryDate: string;
	hasSchedule: boolean;
	/** Jours de cours après la séance (menu des échéances) ; vide sans emploi du temps. */
	dueDates: string[];
	/** Le prochain cours ; `null` sans emploi du temps (échéance obligatoire). */
	defaultDueDate: string | null;
	/** La construction est publiée ; sinon brouillon, que les élèves ne verront qu'une fois publiée. */
	isPublic: boolean;
	/** Lignes de la classe qui citent déjà la construction, échéance non passée. */
	alreadyCited: { entryDate: string; dueDate: string | null }[];
}

export interface AddConstructionInput {
	classId: string;
	constructionId: string;
	entryDate: string;
	/** `null` : le prochain cours. */
	dueDate: string | null;
	extraText: string;
}

export type AddConstructionResult =
	| { ok: true; entryId: string; entryDate: string; dueDate: string | null; warning?: string }
	| { ok: false; status: 400 | 404 | 500; error: string };

// ============================================================================
// CONSTANTS
// ============================================================================

const NOT_ADDED = 'La ligne n’a pas été ajoutée';

const logger = createServerLogger('server/journal-add-construction');

// ============================================================================
// FUNCTIONS
// ============================================================================

/**
 * Ce que le dialogue propose pour cette classe (séance, échéances, publiée ou brouillon, lignes
 * qui citent déjà la construction). Construction illisible : `null`, comme le refus de
 * l'écriture. Lecture en échec : exception.
 */
export async function readAddConstructionForm(
	supabase: Sb,
	params: { classId: string; constructionId: string; today: string; entryDate?: string }
): Promise<AddConstructionForm | null> {
	const { classId, constructionId, today } = params;
	const todayCalendar = await getClassSessionCalendar(supabase, classId, today);
	const entryDate = params.entryDate ?? defaultEntryDate(todayCalendar, today);
	const calendar =
		entryDate === today
			? todayCalendar
			: await getClassSessionCalendar(supabase, classId, entryDate);

	const [construction, alreadyCited] = await Promise.all([
		readConstruction(supabase, constructionId),
		readAlreadyCited(supabase, classId, constructionId, today)
	]);
	if (!construction) return null;

	return {
		entryDate,
		hasSchedule: calendar.hasSchedule,
		dueDates: calendar.hasSchedule
			? computeSessionDates(toSessionOptions(calendar, entryDate))
			: [],
		defaultDueDate: nextSession(calendar, entryDate),
		isPublic: construction.isPublic,
		alreadyCited
	};
}

/**
 * La construction (titre, publiée ou non) sous la RLS du prof, brouillons compris ; `null` :
 * illisible. Lecture en échec : exception.
 */
async function readConstruction(
	supabase: Sb,
	constructionId: string
): Promise<{ title: string; isPublic: boolean } | null> {
	const { data, error } = await supabase
		.from('constructions')
		.select('title, is_public')
		.eq('id', constructionId)
		.maybeSingle();
	if (error) throw new Error(error.message);
	if (!data) return null;
	return { title: data.title, isPublic: Boolean(data.is_public) };
}

/** Lignes de la classe qui citent la construction, échéance non passée (ou sans échéance). */
async function readAlreadyCited(
	supabase: Sb,
	classId: string,
	constructionId: string,
	today: string
): Promise<{ entryDate: string; dueDate: string | null }[]> {
	const { data, error } = await supabase
		.from('journal_entry_homework')
		.select('due_date, class_journal_entries!inner(class_id, entry_date)')
		.eq('class_journal_entries.class_id', classId)
		.ilike('content', `%[[construction:${constructionId.toLowerCase()}%`);
	if (error) {
		logger.error(
			'[raccourci construction] Lignes qui citent la construction illisibles :',
			error.message
		);
		throw new Error(error.message);
	}
	return (data ?? [])
		.filter((row) => row.due_date === null || row.due_date >= today)
		.map((row) => ({ entryDate: row.class_journal_entries.entry_date, dueDate: row.due_date }))
		.sort((a, b) => (a.dueDate ?? '9999').localeCompare(b.dueDate ?? '9999'));
}

/** Ajoute la ligne qui cite la construction au cahier de la classe, tout ou rien. */
export async function addConstructionToJournal(
	supabase: Sb,
	teacherId: string,
	input: AddConstructionInput
): Promise<AddConstructionResult> {
	const { classId, constructionId, entryDate } = input;

	const { data: classe, error: classError } = await supabase
		.from('classes')
		.select('id')
		.eq('id', classId)
		.eq('is_active', true)
		.maybeSingle();
	let construction: { title: string; isPublic: boolean } | null;
	try {
		if (classError) throw new Error(classError.message);
		construction = await readConstruction(supabase, constructionId);
	} catch (e) {
		logger.error(
			'[raccourci construction] Classe ou construction illisible :',
			e instanceof Error ? e.message : String(e)
		);
		return { ok: false, status: 500, error: NOT_ADDED };
	}
	if (!classe) return { ok: false, status: 404, error: 'Classe introuvable' };
	if (!construction) return { ok: false, status: 404, error: 'Construction introuvable' };

	const content = constructionLineContent(constructionId, construction.title, input.extraText);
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
			'[raccourci construction] Couverture non mise à jour :',
			e instanceof Error ? e.message : String(e)
		);
		warning = 'Ligne ajoutée, mais le bilan du programme n’a pas pu être mis à jour.';
	}

	return { ok: true, entryId: entry.id, entryDate, dueDate, warning };
}
