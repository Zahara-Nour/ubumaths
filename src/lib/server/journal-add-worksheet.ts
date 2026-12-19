/**
 * « Ajouter au cahier de texte » depuis la page d'une fiche (ADR 0053, Q5 et Q5 bis)
 * ==================================================================================
 *
 * Écrit, en un geste, la ligne « Pour jeudi : fiche 3 » dans le cahier de texte de la
 * classe (mon-travail PR 3, comportements 1 à 14) :
 *
 * - séance : celle du jour, à défaut le dernier cours passé (emploi du temps), créée si
 *   absente, non publiée et vide ; le prof peut en choisir une autre ;
 * - échéance : le prochain cours par défaut, un jour de cours seulement (règle du cahier) ;
 *   obligatoire sans emploi du temps ;
 * - la ligne s'ajoute À LA FIN des travaux de la séance, les autres gardent leur id (coches) ;
 * - « L'ouvrir à la classe » : distribution seule, réglages de la publication.
 *
 * Tout ou rien (Q18) : une distribution activée ne se supprime plus par l'API (policy
 * DELETE réservée aux brouillons). Elle vient donc EN DERNIER : si elle échoue, la liste
 * d'avant est remise et la séance créée effacée ; rien d'autre n'a été écrit.
 *
 * Aucun pouvoir nouveau : le prof écrit dans le cahier de sa classe et distribue à sa
 * classe, deux chemins qui existent déjà (RLS inchangée).
 *
 * @module server/journal-add-worksheet
 */

import { worksheetLineContent } from '#lib/journal/worksheet-line.ts';
import { distributeWorksheetToClass } from '#lib/server/chapters-publication.ts';
import {
	getClassSessionCalendar,
	toSessionOptions,
	type ClassSessionCalendar
} from '#lib/server/class-sessions.ts';
import { reconcileCoverage } from '#lib/server/curriculum-coverage.ts';
import { createJournalEntry } from '#lib/server/journal.ts';
import {
	isUnreleasedAssessmentWorksheet,
	UNRELEASED_ASSESSMENT_REFUSAL
} from '#lib/server/journal-assessments.ts';
import {
	getHomeworkForEntry,
	resolveHomeworkItems,
	setHomeworkForEntryChecked,
	type HomeworkItemInput
} from '#lib/server/journal-homework.ts';
import {
	buildHomeworkWorksheets,
	readClassDistributions
} from '#lib/server/journal-homework-worksheets.ts';
import { MAX_HOMEWORK_ITEMS } from '#lib/server/validation/journal.ts';
import type { ClassDistribution } from '#lib/types/journal.ts';
import { computeSessionDates, lastSessionOnOrBefore } from '#lib/utils/class-sessions.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('server/journal-add-worksheet');

type Sb = App.Locals['supabase'];

// ============================================================================
// TYPES
// ============================================================================

/** Ce que le dialogue affiche pour une classe et une séance. */
export interface AddWorksheetForm {
	/** Séance proposée (ou celle demandée). */
	entryDate: string;
	hasSchedule: boolean;
	/** Jours de cours après la séance (menu des échéances) ; vide sans emploi du temps. */
	dueDates: string[];
	/** Le prochain cours ; `null` sans emploi du temps (échéance obligatoire, point 11). */
	defaultDueDate: string | null;
	/** Distributions actives de la fiche à la classe, la plus récente d'abord (point 6). */
	distributions: ClassDistribution[];
	/** Lignes de la classe qui citent déjà la fiche, échéance non passée (point 9). */
	alreadyCited: { entryDate: string; dueDate: string | null }[];
}

export interface AddWorksheetInput {
	classId: string;
	worksheetId: string;
	entryDate: string;
	/** `null` : le prochain cours. */
	dueDate: string | null;
	extraText: string;
	/** Distribution choisie, parmi celles de la classe ; `null` : la plus récente. */
	assignmentId: string | null;
	/** « L'ouvrir à la classe » (sans effet si la fiche l'est déjà). */
	openToClass: boolean;
}

export type AddWorksheetResult =
	| {
			ok: true;
			entryId: string;
			entryDate: string;
			dueDate: string | null;
			/** La fiche vient d'être ouverte à la classe. */
			opened: boolean;
			warning?: string;
	  }
	| { ok: false; status: 400 | 404 | 500; error: string };

// ============================================================================
// CONSTANTS
// ============================================================================

/** Types de fiche qui ne se donnent pas en travail à faire (point 12). */
const ASSESSMENT_TYPES = new Set(['assessment', 'exam']);

const NOT_ADDED = 'La ligne n’a pas été ajoutée';

/** Refus d'un ajout à une séance déjà pleine. */
export const FULL_ENTRY = `Cette séance a déjà ${MAX_HOMEWORK_ITEMS} travaux à faire.`;

/** Essais d'une écriture vérifiée quand une autre écriture passe entre-temps (L192). */
const WRITE_ATTEMPTS = 3;

// ============================================================================
// FUNCTIONS — lecture (dialogue)
// ============================================================================

/** La séance du raccourci : ce jour s'il y a cours, sinon le dernier cours passé, sinon ce jour. */
export function defaultEntryDate(calendar: ClassSessionCalendar, today: string): string {
	return (
		lastSessionOnOrBefore(today, { weekdays: calendar.weekdays, holidays: calendar.holidays }) ??
		today
	);
}

/** Le prochain cours après la séance ; `null` sans emploi du temps ou au-delà de l'année. */
export function nextSession(calendar: ClassSessionCalendar, entryDate: string): string | null {
	if (!calendar.hasSchedule) return null;
	return computeSessionDates({ ...toSessionOptions(calendar, entryDate), limit: 1 })[0] ?? null;
}

/**
 * Ce que le dialogue propose pour cette classe (séance, échéances, distributions, lignes
 * qui citent déjà la fiche). `entryDate` absent : la séance par défaut.
 * Lecture en échec : exception (le dialogue le dit, rien n'est proposé au hasard).
 */
export async function readAddWorksheetForm(
	supabase: Sb,
	params: { classId: string; worksheetId: string; today: string; entryDate?: string }
): Promise<AddWorksheetForm> {
	const { classId, worksheetId, today } = params;
	const todayCalendar = await getClassSessionCalendar(supabase, classId, today);
	const entryDate = params.entryDate ?? defaultEntryDate(todayCalendar, today);
	const calendar =
		entryDate === today
			? todayCalendar
			: await getClassSessionCalendar(supabase, classId, entryDate);

	const [distributions, alreadyCited] = await Promise.all([
		readClassDistributions(supabase, classId, [worksheetId]),
		readAlreadyCited(supabase, classId, worksheetId, today)
	]);

	return {
		entryDate,
		hasSchedule: calendar.hasSchedule,
		dueDates: calendar.hasSchedule
			? computeSessionDates(toSessionOptions(calendar, entryDate))
			: [],
		defaultDueDate: nextSession(calendar, entryDate),
		distributions: distributions.get(worksheetId) ?? [],
		alreadyCited
	};
}

/** Lignes de la classe qui citent la fiche, échéance non passée (ou sans échéance). */
async function readAlreadyCited(
	supabase: Sb,
	classId: string,
	worksheetId: string,
	today: string
): Promise<{ entryDate: string; dueDate: string | null }[]> {
	const { data, error } = await supabase
		.from('journal_homework_worksheets')
		.select(
			'journal_entry_homework!inner(due_date, class_journal_entries!inner(class_id, entry_date))'
		)
		.eq('worksheet_id', worksheetId)
		.eq('journal_entry_homework.class_journal_entries.class_id', classId);

	if (error) {
		logger.error('[raccourci] Lignes qui citent la fiche illisibles :', error.message);
		throw new Error(error.message);
	}

	const out: { entryDate: string; dueDate: string | null }[] = [];
	for (const row of data ?? []) {
		const line = row.journal_entry_homework;
		const entry = line.class_journal_entries;
		if (line.due_date !== null && line.due_date < today) continue;
		out.push({ entryDate: entry.entry_date, dueDate: line.due_date });
	}
	return out.sort((a, b) => (a.dueDate ?? '9999').localeCompare(b.dueDate ?? '9999'));
}

// ============================================================================
// FUNCTIONS — écriture
// ============================================================================

/**
 * Ajoute la ligne qui cite la fiche au cahier de la classe, tout ou rien (Q18).
 */
export async function addWorksheetToJournal(
	supabase: Sb,
	teacherId: string,
	input: AddWorksheetInput
): Promise<AddWorksheetResult> {
	const { classId, worksheetId, entryDate } = input;

	// 1. Classe active et fiche donnable, relues sous RLS
	const [{ data: classe, error: classError }, { data: fiche, error: ficheError }] =
		await Promise.all([
			supabase.from('classes').select('id').eq('id', classId).eq('is_active', true).maybeSingle(),
			supabase
				.from('worksheets')
				.select('id, title, type, status')
				.eq('id', worksheetId)
				.maybeSingle()
		]);
	if (classError || ficheError) {
		logger.error('[raccourci] Classe ou fiche illisible :', (classError ?? ficheError)?.message);
		return { ok: false, status: 500, error: NOT_ADDED };
	}
	if (!classe) return { ok: false, status: 404, error: 'Classe introuvable' };
	if (!fiche) return { ok: false, status: 404, error: 'Fiche introuvable' };
	if (fiche.status !== 'published') {
		return { ok: false, status: 400, error: 'Seule une fiche publiée se donne' };
	}
	if (ASSESSMENT_TYPES.has(fiche.type)) {
		return {
			ok: false,
			status: 400,
			error: 'Un sujet d’évaluation ne se donne pas en travail à faire'
		};
	}
	// Fiche ordinaire désignée comme sujet par un encadré Évaluation encore à
	// venir (n'importe quelle classe) : refusée comme un sujet (L188).
	try {
		if (await isUnreleasedAssessmentWorksheet(supabase, worksheetId)) {
			return { ok: false, status: 400, error: UNRELEASED_ASSESSMENT_REFUSAL };
		}
	} catch {
		return { ok: false, status: 500, error: NOT_ADDED };
	}

	// 2. Échéance de la seule ligne neuve, sur le calendrier de la séance (points 3, 11, 14).
	// Les lignes déjà écrites ne sont pas rejugées : un emploi du temps changé depuis ne doit
	// pas empêcher l'ajout.
	const content = worksheetLineContent(worksheetId, fiche.title, input.extraText);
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

	// 3. Distributions de la classe : le choix doit en être une (point 6)
	let distributions: ClassDistribution[];
	try {
		distributions =
			(await readClassDistributions(supabase, classId, [worksheetId])).get(worksheetId) ?? [];
	} catch {
		return { ok: false, status: 500, error: NOT_ADDED };
	}
	if (input.assignmentId && !distributions.some((d) => d.id === input.assignmentId)) {
		return { ok: false, status: 400, error: 'Distribution inconnue pour cette classe' };
	}
	const mustOpen = input.openToClass && distributions.length === 0;

	// 4. Séance : celle de cette date, créée si absente (non publiée, vide)
	const entry = await findOrCreateEntry(supabase, teacherId, classId, entryDate);
	if (!entry) return { ok: false, status: 500, error: NOT_ADDED };

	// 5. Ligne neuve à la fin de la liste de la séance (écriture vérifiée, L192)
	const newLine: HomeworkItemInput = {
		content,
		dueDate,
		...(input.assignmentId ? { choices: { [worksheetId]: input.assignmentId } } : {})
	};
	const added = await appendLine(supabase, classId, entry.id, newLine);
	if (!added.ok) {
		await undoEntry(supabase, entry);
		return added.reason === 'full'
			? { ok: false, status: 400, error: FULL_ENTRY }
			: { ok: false, status: 500, error: NOT_ADDED };
	}

	// 6. « L'ouvrir à la classe » EN DERNIER (une distribution activée ne s'efface plus)
	if (mustOpen) {
		const { error: openError } = await distributeWorksheetToClass(
			worksheetId,
			classId,
			teacherId,
			supabase
		);
		if (openError) {
			// La ligne neuve retirée, les autres (même ajoutées entre-temps) gardées
			const removed = await removeLine(supabase, classId, entry.id, added.lineId);
			if (!removed) {
				// La ligne reste écrite : le dire, sinon le prof réessaie et la double
				logger.error('[raccourci] Liste de la séance non remise après échec :', entry.id);
				return {
					ok: false,
					status: 500,
					error: `La ligne a été écrite dans la séance du ${entryDate}, mais la fiche n’a pas pu être ouverte à la classe : vérifiez la séance.`
				};
			}
			await undoEntry(supabase, entry);
			return {
				ok: false,
				status: 500,
				error: `${NOT_ADDED} : la fiche n’a pas pu être ouverte à la classe`
			};
		}
		// La ligne retient la distribution neuve (« redistribuer plus tard ne change pas le
		// lien »). Échec : le repli de lecture la prend déjà, rien à annuler.
		const relinked = await relinkEntry(supabase, classId, entry.id);
		if (!relinked) logger.error('[raccourci] Distribution neuve non retenue :', entry.id);
	}

	// 7. Couverture du programme (comme l'enregistrement d'une séance)
	let warning: string | undefined;
	try {
		await reconcileCoverage(supabase, entry.id);
	} catch (e) {
		logger.error(
			'[raccourci] Couverture non mise à jour :',
			e instanceof Error ? e.message : String(e)
		);
		warning = 'Ligne ajoutée, mais le bilan du programme n’a pas pu être mis à jour.';
	}

	return { ok: true, entryId: entry.id, entryDate, dueDate, opened: mustOpen, warning };
}

/** La séance de la classe à cette date ; créée (non publiée, vide) si absente. */
export async function findOrCreateEntry(
	supabase: Sb,
	teacherId: string,
	classId: string,
	entryDate: string
): Promise<{ id: string; created: boolean } | null> {
	const { data, error } = await supabase
		.from('class_journal_entries')
		.select('id')
		.eq('class_id', classId)
		.eq('entry_date', entryDate)
		.maybeSingle();
	if (error) {
		logger.error('[raccourci] Séance illisible :', error.message);
		return null;
	}
	if (data) return { id: data.id, created: false };

	const { data: created, error: createError } = await createJournalEntry(supabase, teacherId, {
		classId,
		entryDate,
		lessonContent: null,
		isPublished: false
	});
	if (createError || !created) {
		// Créée entre-temps (« Une entree existe deja ») : la relire
		const { data: again, error: againError } = await supabase
			.from('class_journal_entries')
			.select('id')
			.eq('class_id', classId)
			.eq('entry_date', entryDate)
			.maybeSingle();
		if (again) return { id: again.id, created: false };
		logger.error('[raccourci] Séance non créée :', createError?.message, againError?.message ?? '');
		return null;
	}
	return { id: created.id, created: true };
}

/** Efface la séance si le raccourci l'a créée ; une séance existante n'est jamais touchée. */
export async function undoEntry(
	supabase: Sb,
	entry: { id: string; created: boolean }
): Promise<void> {
	if (!entry.created) return;
	// Un autre ajout a pu écrire dans la séance entre-temps (L192) : l'effacer
	// emporterait sa ligne. Une séance qui porte des travaux reste.
	const { count, error: countError } = await supabase
		.from('journal_entry_homework')
		.select('id', { count: 'exact', head: true })
		.eq('entry_id', entry.id);
	if (countError || (count ?? 0) > 0) {
		if (countError) logger.error('[raccourci] Séance créée non relue :', countError.message);
		return;
	}
	// `.select()` : un refus RLS rend zéro ligne, sans erreur
	const { data, error } = await supabase
		.from('class_journal_entries')
		.delete()
		.eq('id', entry.id)
		.select('id');
	if (error || (data ?? []).length !== 1) {
		logger.error('[raccourci] Séance créée non effacée :', entry.id, error?.message);
	}
}

/** Lignes de la séance, prêtes à réécrire : chacune garde son id et sa distribution. */
async function readList(supabase: Sb, entryId: string): Promise<HomeworkItemInput[]> {
	return (await getHomeworkForEntry(supabase, entryId)).map((line) => ({
		id: line.id,
		content: line.content,
		dueDate: line.dueDate,
		choices: line.worksheetChoices
	}));
}

function idsOf(items: HomeworkItemInput[]): string[] {
	return items.map((item) => item.id).filter((id): id is string => Boolean(id));
}

/**
 * Réécrit la liste de la séance, seulement si ses lignes sont encore `expectedIds`.
 * `conflict` : une autre écriture est passée depuis la lecture, rien n'est écrit.
 */
async function writeList(
	supabase: Sb,
	classId: string,
	entryId: string,
	items: HomeworkItemInput[],
	expectedIds: string[]
): Promise<{ ok: true; ids: string[] } | { ok: false; conflict: boolean }> {
	let worksheets: Awaited<ReturnType<typeof buildHomeworkWorksheets>>;
	try {
		worksheets = await buildHomeworkWorksheets(supabase, classId, items);
	} catch {
		return { ok: false, conflict: false };
	}
	return setHomeworkForEntryChecked(
		supabase,
		entryId,
		items.map((item, i) => ({ ...item, worksheets: worksheets[i] })),
		expectedIds
	);
}

/**
 * Relit la liste, la transforme, la réécrit ; recommence si une autre écriture est passée
 * entre la lecture et l'écriture (L192). `null` de `change` : rien à écrire.
 */
async function rewriteList(
	supabase: Sb,
	classId: string,
	entryId: string,
	change: (before: HomeworkItemInput[]) => HomeworkItemInput[] | null
): Promise<{ ok: true; ids: string[] } | { ok: false }> {
	for (let attempt = 0; attempt < WRITE_ATTEMPTS; attempt++) {
		let before: HomeworkItemInput[];
		try {
			before = await readList(supabase, entryId);
		} catch {
			return { ok: false };
		}
		const after = change(before);
		if (after === null) return { ok: true, ids: idsOf(before) };
		const written = await writeList(supabase, classId, entryId, after, idsOf(before));
		if (written.ok) return written;
		if (!written.conflict) return { ok: false };
	}
	logger.error('[raccourci] Liste de la séance changée à chaque essai :', entryId);
	return { ok: false };
}

/**
 * Ajoute une ligne À LA FIN des travaux de la séance ; les autres gardent leur id
 * (coches). Deux ajouts simultanés écrivent tous les deux leur ligne (L192).
 */
export async function appendLine(
	supabase: Sb,
	classId: string,
	entryId: string,
	line: HomeworkItemInput
): Promise<{ ok: true; lineId: string } | { ok: false; reason: 'full' | 'error' }> {
	let full = false;
	const written = await rewriteList(supabase, classId, entryId, (before) => {
		full = before.length >= MAX_HOMEWORK_ITEMS;
		return full ? null : [...before, line];
	});
	if (full) return { ok: false, reason: 'full' };
	if (!written.ok) return { ok: false, reason: 'error' };
	const lineId = written.ids.at(-1);
	return lineId ? { ok: true, lineId } : { ok: false, reason: 'error' };
}

/** Retire une ligne de la séance ; les autres, même écrites entre-temps, restent. */
export async function removeLine(
	supabase: Sb,
	classId: string,
	entryId: string,
	lineId: string
): Promise<boolean> {
	const written = await rewriteList(supabase, classId, entryId, (before) =>
		before.some((item) => item.id === lineId) ? before.filter((item) => item.id !== lineId) : null
	);
	return written.ok;
}

/** Relit la séance et la réécrit telle quelle : chaque ligne retient sa distribution. */
async function relinkEntry(supabase: Sb, classId: string, entryId: string): Promise<boolean> {
	const written = await rewriteList(supabase, classId, entryId, (before) => before);
	return written.ok;
}
