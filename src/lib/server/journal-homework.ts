/**
 * Journal Homework — several pieces of work per session
 * =====================================================
 *
 * A cahier de texte session carries a list of things to do, each with its own
 * deadline. This module holds the rule that makes those deadlines meaningful:
 * a deadline is a day the class actually meets.
 *
 * The picker only ever offers valid dates, but a forged request can carry any
 * date at all — so the rule is enforced HERE, on the way in, not only in the
 * interface that displays it.
 *
 * @module server/journal-homework
 */

import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import type { JournalHomeworkItem } from '#lib/types/journal.ts';
import { computeSessionDates, isSessionDate } from '#lib/utils/class-sessions.ts';
import {
	getClassSessionCalendar,
	toSessionOptions,
	type ClassSessionCalendar
} from './class-sessions';
import { createServerLogger } from '#lib/utils/logger.ts';
import {
	readStoredHomeworkWorksheets,
	type HomeworkWorksheetPayload
} from './journal-homework-worksheets.ts';

const logger = createServerLogger('server/journal-homework');

// ============================================================================
// TYPES
// ============================================================================

/** One piece of work as the page sends it, before any resolution. */
export interface HomeworkItemInput {
	/**
	 * Identifiant de la ligne quand elle existe déjà : la base la met à jour au
	 * lieu de la recréer, et les coches « Fait » des élèves restent (ADR 0053).
	 */
	id?: string | null;
	content: string;
	dueDate: string | null;
	/**
	 * Distribution choisie par le prof pour chaque fiche citée (id de fiche → id de
	 * distribution). Le serveur la vérifie et complète (`buildHomeworkWorksheets`).
	 */
	choices?: Record<string, string>;
	/** Fiches citées, prêtes pour la base : calculées par le serveur, jamais reçues. */
	worksheets?: HomeworkWorksheetPayload[];
}

/** Compte des coches d'une ligne, pour le prof : « 18 / 27 », sans noms. */
export interface HomeworkCompletionCount {
	done: number;
	students: number;
	/** Ligne qui ne fait que citer des fiches : `done` = élèves dont la fiche est faite. */
	automatic?: boolean;
}

/** Un travail à faire tel que « Mon travail » de l'élève le reçoit. */
export interface StudentJournalHomework {
	homeworkId: string;
	entryId: string;
	classId: string;
	className: string;
	classGrade: string | null;
	entryDate: string;
	/** Séance publiée : la carte peut mener à la séance ; sinon, pas de lien. */
	entryPublished: boolean;
	/** Texte brut (sujets cachés déjà retirés par la base, pastilles NON retirées). */
	content: string;
	dueDate: string | null;
	displayOrder: number;
	/** Date de la coche de l'élève, null s'il n'a pas coché. */
	doneAt: string | null;
}

export interface ResolvedHomework {
	/** What to write, in order, deadlines resolved. */
	items: HomeworkItemInput[];
	/**
	 * Deadlines refused because they fall on a day the class does not meet.
	 *
	 * A list rather than a first failure: the teacher fixes their whole entry in
	 * one go instead of discovering the mistakes one save at a time.
	 */
	rejected: string[];
	/**
	 * Échéances déjà enregistrées, inchangées, qui ne tombent plus un jour de
	 * cours (emploi du temps changé après coup) : gardées telles quelles, et
	 * signalées au prof sans bloquer l'enregistrement (E105, David, 2026-12-13).
	 */
	keptOffSchedule: string[];
}

// ============================================================================
// CONSTANTS
// ============================================================================

/** Une ligne qui n'est qu'une marque de bloc (puce, numéro, titre, citation, saut). */
const BLOC_SANS_CONTENU = /^[ \t]*(?:[-*+>]|\d+[.)]|#{1,6})?[ \t]*\\?[ \t]*$/gm;

// ============================================================================
// FUNCTIONS — pure
// ============================================================================

/**
 * Ce travail est-il vide ?
 *
 * Le cahier est écrit en ubumark (texte brut) depuis le chantier
 * cahier-ubumark : une formule (`$x^2$`), une image ou une citation de
 * ressource sont du texte. Est vide un texte fait de blancs et de marques de
 * bloc sans contenu : l'éditeur exporte une puce vide en `- `, un titre vide en
 * `## `, un saut de ligne seul en `\`. Sans ce tri, l'élève verrait une ligne
 * « - » avec une échéance et rien à faire.
 */
export function isContentEmpty(content: string | null | undefined): boolean {
	if (!content) return true;
	return content.replace(BLOC_SANS_CONTENU, '').trim() === '';
}

/**
 * Prepare a list of homework for writing: drop the empty ones, resolve missing
 * deadlines, refuse the impossible ones.
 *
 * An absent deadline means "next lesson" — the rule the teacher asked for — so
 * it is resolved to a real date here rather than stored as NULL and reinterpreted
 * at every read. A stored date keeps its meaning when the timetable later
 * changes; a NULL would silently move.
 *
 * A class with no timetable is the majority case today: nothing can be
 * resolved and nothing can be refused, so whatever date was typed is kept.
 *
 * `storedDueDates` (identifiant de ligne → échéance en base) : une échéance
 * déjà enregistrée et inchangée n'est pas rejugée — le cours a pu être déplacé
 * depuis, et la refuser empêcherait de corriger la moindre faute dans la
 * séance (E105). Seule une échéance neuve ou modifiée doit tomber un jour de
 * cours.
 */
export function resolveHomeworkItems(
	items: HomeworkItemInput[],
	options: {
		entryDate: string;
		calendar: ClassSessionCalendar;
		storedDueDates?: ReadonlyMap<string, string | null>;
	}
): ResolvedHomework {
	const { entryDate, calendar, storedDueDates } = options;

	// Computed once, not per item: the whole list shares one calendar.
	const sessionOptions = toSessionOptions(calendar, entryDate);
	const prochainCours = calendar.hasSchedule
		? (computeSessionDates({ ...sessionOptions, limit: 1 })[0] ?? null)
		: null;

	const resolus: HomeworkItemInput[] = [];
	const rejected: string[] = [];
	const keptOffSchedule: string[] = [];

	for (const item of items) {
		// Dropped BEFORE its deadline is checked: a piece of work we are throwing
		// away must not fail the save because of a date left in a field nobody
		// will keep.
		if (isContentEmpty(item.content)) continue;

		const demandee = item.dueDate?.trim() || null;

		// L'identifiant suit la ligne : c'est lui qui garde les coches ; les choix
		// de distribution la suivent aussi.
		const id = {
			...(item.id ? { id: item.id } : {}),
			...(item.choices ? { choices: item.choices } : {})
		};

		if (demandee === null) {
			resolus.push({ ...id, content: item.content, dueDate: prochainCours });
			continue;
		}

		if (!calendar.hasSchedule) {
			resolus.push({ ...id, content: item.content, dueDate: demandee });
			continue;
		}

		if (!isSessionDate(demandee, sessionOptions)) {
			const inchangee = item.id ? storedDueDates?.get(item.id) === demandee : false;
			if (!inchangee) {
				rejected.push(demandee);
				continue;
			}
			keptOffSchedule.push(demandee);
		}

		resolus.push({ ...id, content: item.content, dueDate: demandee });
	}

	// Nothing is written when a deadline is refused — the caller turns this into
	// a 400. Writing the acceptable ones and dropping the rest would leave the
	// teacher with a half-saved session and no way to tell.
	return { items: rejected.length > 0 ? [] : resolus, rejected, keptOffSchedule };
}

// ============================================================================
// FUNCTIONS — database
// ============================================================================

/**
 * The homework attached to a session, in display order.
 */
export async function getHomeworkForEntry(
	supabase: SupabaseClient<Database>,
	entryId: string
): Promise<JournalHomeworkItem[]> {
	const { data, error } = await supabase
		.from('journal_entry_homework')
		.select('id, content, due_date, display_order')
		.eq('entry_id', entryId)
		.order('display_order', { ascending: true })
		.order('created_at', { ascending: true });

	if (error) {
		// `error.message` et non l'objet entier : `details` / `hint` de PostgREST
		// transportent des valeurs de ligne, donc du contenu de séance, jusque dans
		// les journaux de la plateforme.
		logger.error('[journal-homework] Travaux illisibles :', error.message);
		throw new Error(error.message);
	}

	const stored = await readStoredHomeworkWorksheets(
		supabase,
		(data ?? []).map((row) => row.id)
	);

	return (data ?? []).map((row) => ({
		id: row.id,
		content: row.content,
		dueDate: row.due_date,
		worksheetChoices: Object.fromEntries(
			(stored[row.id] ?? [])
				.filter((w) => w.assignmentId !== null)
				.map((w) => [w.worksheetId, w.assignmentId as string])
		)
	}));
}

/** Les lignes telles que les fonctions d'écriture de la base les attendent. */
function toRpcItems(items: HomeworkItemInput[]) {
	return items.map((item) => ({
		...(item.id ? { id: item.id } : {}),
		content: item.content,
		due_date: item.dueDate ?? '',
		worksheets: item.worksheets ?? []
	}));
}

/**
 * Replace the whole list of homework for a session.
 *
 * Goes through `set_journal_entry_homework` rather than a delete followed by an
 * insert: the Supabase client has no transaction, and a network failure between
 * the two would erase the session's work without writing it back.
 */
export async function setHomeworkForEntry(
	supabase: SupabaseClient<Database>,
	entryId: string,
	items: HomeworkItemInput[]
): Promise<{ error: Error | null }> {
	const { error } = await supabase.rpc('set_journal_entry_homework', {
		p_entry_id: entryId,
		p_items: toRpcItems(items)
	});

	if (error) {
		logger.error('[journal-homework] Écriture des travaux impossible :', error.message);
		return { error: new Error(error.message) };
	}

	return { error: null };
}

/** Code SQL du refus « la liste a changé depuis sa lecture ». */
const LIST_CHANGED = '40001';

/**
 * Comme `setHomeworkForEntry`, mais seulement si les lignes de la séance sont encore
 * `expectedIds` (celles lues avant) : deux ajouts simultanés ne s'effacent plus (L192).
 *
 * `conflict` : la liste a changé entre-temps, rien n'est écrit ; relire et recommencer.
 * `ids` : identifiants des lignes écrites, dans l'ordre de la liste.
 */
export async function setHomeworkForEntryChecked(
	supabase: SupabaseClient<Database>,
	entryId: string,
	items: HomeworkItemInput[],
	expectedIds: string[]
): Promise<{ ok: true; ids: string[] } | { ok: false; conflict: boolean }> {
	const { data, error } = await supabase.rpc('set_journal_entry_homework_checked', {
		p_entry_id: entryId,
		p_items: toRpcItems(items),
		p_expected_ids: expectedIds
	});

	if (error) {
		if (error.code === LIST_CHANGED) return { ok: false, conflict: true };
		logger.error('[journal-homework] Écriture vérifiée des travaux impossible :', error.message);
		return { ok: false, conflict: false };
	}

	return { ok: true, ids: (data ?? []).map((row) => row.id) };
}

/**
 * Nombre de coches de chaque ligne d'une séance, pour le prof.
 *
 * Passe par `get_journal_homework_completion_counts` (réservée prof/admin) :
 * le prof n'a aucune lecture directe des coches, il n'en voit que le nombre.
 * Échec → table vide : le compte est une information d'appoint, la page de la
 * séance doit rester utilisable sans lui.
 */
export async function getHomeworkCompletionCounts(
	supabase: SupabaseClient<Database>,
	entryId: string
): Promise<Record<string, HomeworkCompletionCount>> {
	const { data, error } = await supabase.rpc('get_journal_homework_completion_counts', {
		p_entry_id: entryId
	});

	if (error) {
		logger.error('[journal-homework] Comptes des coches illisibles :', error.message);
		return {};
	}

	const counts: Record<string, HomeworkCompletionCount> = {};
	for (const row of data ?? []) {
		counts[row.homework_id] = { done: row.done_count, students: row.student_count };
	}
	return counts;
}

/**
 * Les travaux à faire visibles de l'élève connecté, avec sa coche.
 *
 * Passe par `get_my_journal_homework` (SECURITY DEFINER, `auth.uid()` seul) :
 * les séances non publiées sont illisibles à l'élève, une jointure sur elles
 * ferait disparaître leurs travaux en silence. Les sujets d'évaluation encore
 * cachés sont retirés du texte par la base ; les pastilles de programme, non
 * (`contentForReader` côté appelant).
 *
 * `since` : première échéance (à défaut, date de séance) qui intéresse
 * l'appelant, en `YYYY-MM-DD`.
 */
export async function getStudentJournalHomework(
	supabase: SupabaseClient<Database>,
	since: string
): Promise<{ data: StudentJournalHomework[]; error: Error | null }> {
	const { data, error } = await supabase.rpc('get_my_journal_homework', { p_since: since });

	if (error) {
		logger.error('[journal-homework] Travaux de l’élève illisibles :', error.message);
		return { data: [], error: new Error(error.message) };
	}

	// Les types générés d'un `returns table` ne disent pas ce qui peut être NULL :
	// niveau de classe, échéance et coche le peuvent (lus en `| null` ici).
	return {
		data: (data ?? []).map((row) => ({
			homeworkId: row.homework_id,
			entryId: row.entry_id,
			classId: row.class_id,
			className: row.class_name,
			classGrade: (row.class_grade as string | null) ?? null,
			entryDate: row.entry_date,
			entryPublished: row.entry_published,
			content: row.content,
			dueDate: (row.due_date as string | null) ?? null,
			displayOrder: row.display_order,
			doneAt: (row.done_at as string | null) ?? null
		})),
		error: null
	};
}

/**
 * Échéances en base des lignes d'une séance (identifiant → échéance).
 *
 * Lecture en échec → table vide : chaque échéance est alors jugée comme neuve,
 * la règle stricte d'avant E105 — jamais une échéance acceptée à tort.
 */
async function readStoredDueDates(
	supabase: SupabaseClient<Database>,
	entryId: string
): Promise<Map<string, string | null>> {
	const { data, error } = await supabase
		.from('journal_entry_homework')
		.select('id, due_date')
		.eq('entry_id', entryId);

	if (error) {
		logger.error('[journal-homework] Échéances enregistrées illisibles :', error.message);
		return new Map();
	}
	return new Map((data ?? []).map((row) => [row.id, row.due_date]));
}

/**
 * Read a class's calendar, then prepare a list for writing.
 *
 * The two steps live together because they are never useful apart: resolving a
 * deadline without the class's timetable is guesswork.
 *
 * `entryId` : séance déjà enregistrée — ses échéances en base ne sont pas
 * rejugées (E105). Absent à la création.
 */
export async function prepareHomeworkForEntry(
	supabase: SupabaseClient<Database>,
	classId: string,
	entryDate: string,
	items: HomeworkItemInput[],
	entryId?: string
): Promise<ResolvedHomework> {
	const [calendar, storedDueDates] = await Promise.all([
		getClassSessionCalendar(supabase, classId, entryDate),
		entryId ? readStoredDueDates(supabase, entryId) : Promise.resolve(undefined)
	]);
	return resolveHomeworkItems(items, { entryDate, calendar, storedDueDates });
}
