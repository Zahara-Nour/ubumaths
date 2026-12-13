/**
 * « Ajouter au cahier de texte » depuis la page d'un contrôle (mon-travail PR 6, Q32)
 * ===================================================================================
 *
 * Même geste que pour une fiche ou un exercice Blocs (`journal-add-worksheet.ts`,
 * `journal-add-blockly.ts`) : séance du jour (à défaut le dernier cours passé), créée si absente ;
 * échéance au prochain cours ; ligne ajoutée À LA FIN des travaux de la séance, les autres gardent
 * leur id (coches). La ligne cite le contrôle par l'id de l'ÉVALUATION.
 *
 * « Le donner à la classe » : assignation du contrôle à la classe (`assignEvaluation`). Tout ou
 * rien : l'assignation vient EN DERNIER ; si elle échoue, la liste d'avant est remise et la séance
 * créée effacée. Un brouillon ne se cite pas par ce chemin.
 *
 * Aucun pouvoir nouveau : le prof écrit dans le cahier de sa classe et assigne son contrôle publié
 * à sa classe, deux chemins qui existent déjà (RLS inchangée).
 *
 * @module server/journal-add-assessment
 */

import { assessmentLineContent } from '#lib/journal/worksheet-line.ts';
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
import {
	giveAssessmentToClass,
	type GiveAssessmentResult
} from '#lib/server/journal-homework-assessments.ts';
import { MAX_HOMEWORK_ITEMS } from '#lib/server/validation/journal.ts';
import { computeSessionDates } from '#lib/utils/class-sessions.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

// ============================================================================
// TYPES
// ============================================================================

type Sb = App.Locals['supabase'];

/** Ce que le dialogue affiche pour une classe et une séance. */
export interface AddAssessmentForm {
	/** Séance proposée (ou celle demandée). */
	entryDate: string;
	hasSchedule: boolean;
	/** Jours de cours après la séance (menu des échéances) ; vide sans emploi du temps. */
	dueDates: string[];
	/** Le prochain cours ; `null` sans emploi du temps (échéance obligatoire). */
	defaultDueDate: string | null;
	/** Le contrôle est déjà donné à la classe. */
	given: boolean;
	/** Lignes de la classe qui citent déjà le contrôle, échéance non passée. */
	alreadyCited: { entryDate: string; dueDate: string | null }[];
}

export interface AddAssessmentInput {
	classId: string;
	assessmentId: string;
	entryDate: string;
	/** `null` : le prochain cours. */
	dueDate: string | null;
	extraText: string;
	/** « Le donner à la classe » (sans effet si le contrôle l'est déjà). */
	giveToClass: boolean;
}

export type AddAssessmentResult =
	| {
			ok: true;
			entryId: string;
			entryDate: string;
			dueDate: string | null;
			/** Le contrôle vient d'être donné à la classe. */
			given: boolean;
			/** Titre du contrôle (pour la notification des élèves). */
			title: string;
			warning?: string;
	  }
	| { ok: false; status: 400 | 403 | 404 | 409 | 500; error: string };

// ============================================================================
// CONSTANTS
// ============================================================================

const NOT_ADDED = 'La ligne n’a pas été ajoutée';

const logger = createServerLogger('server/journal-add-assessment');

// ============================================================================
// FUNCTIONS
// ============================================================================

/**
 * Ce que le dialogue propose pour cette classe (séance, échéances, ouvert ou non, lignes qui
 * citent déjà le contrôle). Lecture en échec : exception.
 */
export async function readAddAssessmentForm(
	supabase: Sb,
	params: { classId: string; assessmentId: string; today: string; entryDate?: string }
): Promise<AddAssessmentForm> {
	const { classId, assessmentId, today } = params;
	const todayCalendar = await getClassSessionCalendar(supabase, classId, today);
	const entryDate = params.entryDate ?? defaultEntryDate(todayCalendar, today);
	const calendar =
		entryDate === today
			? todayCalendar
			: await getClassSessionCalendar(supabase, classId, entryDate);

	const [given, alreadyCited] = await Promise.all([
		isGivenToClass(supabase, classId, assessmentId),
		readAlreadyCited(supabase, classId, assessmentId, today)
	]);

	return {
		entryDate,
		hasSchedule: calendar.hasSchedule,
		dueDates: calendar.hasSchedule
			? computeSessionDates(toSessionOptions(calendar, entryDate))
			: [],
		defaultDueDate: nextSession(calendar, entryDate),
		given,
		alreadyCited
	};
}

/** Le contrôle est-il donné à la classe ? Lecture en échec : exception. */
async function isGivenToClass(
	supabase: Sb,
	classId: string,
	assessmentId: string
): Promise<boolean> {
	const { data, error } = await supabase
		.from('evaluation_assignments')
		.select('id')
		.eq('class_id', classId)
		.eq('evaluation_id', assessmentId)
		.limit(1);
	if (error) throw new Error(error.message);
	return (data ?? []).length > 0;
}

/**
 * Lignes de la classe qui citent le contrôle, échéance non passée (ou sans échéance). Rien n'est
 * retenu en base pour un contrôle cité : la citation se lit dans le texte de la ligne.
 */
async function readAlreadyCited(
	supabase: Sb,
	classId: string,
	assessmentId: string,
	today: string
): Promise<{ entryDate: string; dueDate: string | null }[]> {
	const { data, error } = await supabase
		.from('journal_entry_homework')
		.select('due_date, class_journal_entries!inner(class_id, entry_date)')
		.eq('class_journal_entries.class_id', classId)
		.ilike('content', `%[[assessment:${assessmentId.toLowerCase()}%`);
	if (error) {
		logger.error('[raccourci contrôle] Lignes qui citent le contrôle illisibles :', error.message);
		throw new Error(error.message);
	}
	return (data ?? [])
		.filter((row) => row.due_date === null || row.due_date >= today)
		.map((row) => ({ entryDate: row.class_journal_entries.entry_date, dueDate: row.due_date }))
		.sort((a, b) => (a.dueDate ?? '9999').localeCompare(b.dueDate ?? '9999'));
}

/** Ajoute la ligne qui cite le contrôle au cahier de la classe, tout ou rien. */
export async function addAssessmentToJournal(
	supabase: Sb,
	actor: { id: string; isAdmin: boolean },
	input: AddAssessmentInput
): Promise<AddAssessmentResult> {
	const { classId, assessmentId, entryDate } = input;

	const [{ data: classe, error: classError }, { data: evaluation, error: evaluationError }] =
		await Promise.all([
			supabase.from('classes').select('id').eq('id', classId).eq('is_active', true).maybeSingle(),
			supabase
				.from('evaluations')
				.select('id, created_by, status, series:series(title)')
				.eq('id', assessmentId)
				.maybeSingle()
		]);
	if (classError || evaluationError) {
		logger.error(
			'[raccourci contrôle] Classe ou contrôle illisible :',
			(classError ?? evaluationError)?.message
		);
		return { ok: false, status: 500, error: NOT_ADDED };
	}
	if (!classe) return { ok: false, status: 404, error: 'Classe introuvable' };
	if (!evaluation) return { ok: false, status: 404, error: 'Contrôle introuvable' };
	if (evaluation.created_by !== actor.id && !actor.isAdmin) {
		return { ok: false, status: 403, error: 'Ce contrôle appartient à un autre professeur' };
	}
	// Un brouillon ne se cite pas : l'élève ne pourrait ni le voir ni le passer
	if (evaluation.status === 'draft') {
		return { ok: false, status: 400, error: 'Publie le contrôle avant de l’ajouter au cahier' };
	}
	const title = evaluation.series?.title ?? 'Contrôle';

	const content = assessmentLineContent(assessmentId, title, input.extraText);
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

	let alreadyGiven: boolean;
	try {
		alreadyGiven = await isGivenToClass(supabase, classId, assessmentId);
	} catch {
		return { ok: false, status: 500, error: NOT_ADDED };
	}
	const mustGive = input.giveToClass && !alreadyGiven;
	if (mustGive && evaluation.status === 'archived') {
		return {
			ok: false,
			status: 409,
			error: 'Ce contrôle est archivé : il ne se donne plus à une classe.'
		};
	}

	const entry = await findOrCreateEntry(supabase, actor.id, classId, entryDate);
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

	if (mustGive) {
		// Une exception imprévue suit le même retour arrière qu'un refus : jamais de
		// ligne citant un contrôle non donné, ni de séance créée laissée derrière.
		let given: GiveAssessmentResult;
		try {
			given = await giveAssessmentToClass(supabase, actor, classId, assessmentId);
		} catch (e) {
			logger.error(
				'[raccourci contrôle] Assignation en exception :',
				e instanceof Error ? e.message : String(e)
			);
			given = { ok: false, status: 500, error: 'erreur inattendue' };
		}
		if (!given.ok) {
			const restored = await writeList(
				supabase,
				classId,
				entry.id,
				before,
				written.payloads.slice(0, before.length)
			);
			if (!restored.ok) {
				logger.error('[raccourci contrôle] Liste de la séance non remise après échec :', entry.id);
				return {
					ok: false,
					status: 500,
					error: `La ligne a été écrite dans la séance du ${entryDate}, mais le contrôle n’a pas pu être donné à la classe : vérifiez la séance.`
				};
			}
			await undoEntry(supabase, entry);
			// Archivé ou retiré entre-temps : le refus d'origine (409, 404) dit vrai
			return {
				ok: false,
				status: given.status,
				error: given.status === 500 ? `${NOT_ADDED} : ${given.error}` : given.error
			};
		}
	}

	let warning: string | undefined;
	try {
		await reconcileCoverage(supabase, entry.id);
	} catch (e) {
		logger.error(
			'[raccourci contrôle] Couverture non mise à jour :',
			e instanceof Error ? e.message : String(e)
		);
		warning = 'Ligne ajoutée, mais le bilan du programme n’a pas pu être mis à jour.';
	}

	return { ok: true, entryId: entry.id, entryDate, dueDate, given: mustGive, title, warning };
}
