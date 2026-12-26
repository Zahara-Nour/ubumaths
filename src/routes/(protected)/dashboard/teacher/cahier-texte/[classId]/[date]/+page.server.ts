/**
 * Teacher Class Journal Entry Editor Page Server
 * ===============================================
 *
 * Handles CRUD operations for a specific journal entry.
 * Supports create, update, delete, and publish toggle actions.
 */

import { logServerError } from '#lib/server/utils/error-handler.ts';
import type { PageServerLoad, Actions } from './$types';
import { error, fail, redirect } from '@sveltejs/kit';
import { loadJournalResourceSuggestions } from '#lib/server/journal-resource-suggestions.ts';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { createJournalEntry, updateJournalEntry, deleteJournalEntry } from '#lib/server/journal.ts';
import {
	parseHomeworkItems,
	validateCreateJournalEntry,
	validateUpdateJournalEntry
} from '#lib/server/validation/journal.ts';
import { getAutomatismesTreeKeeping, getProgrammeTreeKeeping } from '#lib/server/programme-tree.ts';
import type { ProgrammeBranch } from '#lib/utils/programme-tree.ts';
import {
	chapterCurriculumPoints,
	computeEntryCoverage,
	reconcileCoverage,
	type CoverageOrigin,
	type ReconcileReport
} from '#lib/server/curriculum-coverage.ts';
import { extractPointIds } from '#lib/resources/references.ts';
import { TooManyAssessmentWorksheetsError } from '#lib/resources/assessment-subjects.ts';
import {
	getHomeworkCompletionCounts,
	getHomeworkForEntry,
	prepareHomeworkForEntry,
	setHomeworkForEntry,
	type HomeworkItemInput
} from '#lib/server/journal-homework.ts';
import {
	buildHomeworkWorksheets,
	countAutoDoneStudents,
	readClassDistributions
} from '#lib/server/journal-homework-worksheets.ts';
import {
	citedAssessments,
	citedBlocklyExercises,
	citedExercises,
	citedWorksheets
} from '#lib/journal/homework-citations.ts';
import { readClassBlocklyStates } from '#lib/server/journal-homework-blockly.ts';
import { readClassAssessmentStates } from '#lib/server/journal-homework-assessments.ts';
import { readClassExerciseStates } from '#lib/server/journal-homework-exercises.ts';
import type {
	ClassAssessmentState,
	ClassBlocklyState,
	ClassDistribution,
	ClassExerciseState
} from '#lib/types/journal.ts';
import { getUpcomingSessionDates } from '#lib/server/class-sessions.ts';
import { z } from 'zod';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger(
	'(protected)/dashboard/teacher/cahier-texte/[classId]/[date]/+page.server'
);

// UUID validation schema
const uuidSchema = z.string().uuid('ID invalide');

// Date validation schema (YYYY-MM-DD)
const dateParamSchema = z
	.string()
	.regex(/^\d{4}-\d{2}-\d{2}$/, 'Format de date invalide')
	.refine(
		(date) => {
			const parsed = new Date(date);
			return !isNaN(parsed.getTime()) && parsed.toISOString().startsWith(date);
		},
		{ message: 'Date invalide' }
	);

export const load: PageServerLoad = async ({ locals, params }) => {
	// Only teachers can view this page
	const { user } = await requireRole(locals, 'teacher');

	const { classId, date } = params;

	// Validate URL parameters
	const classIdResult = uuidSchema.safeParse(classId);
	if (!classIdResult.success) {
		throw error(400, 'ID de classe invalide');
	}

	const dateResult = dateParamSchema.safeParse(date);
	if (!dateResult.success) {
		throw error(400, 'Format de date invalide');
	}

	// Verify the class exists (mono-teacher: RLS scopes access to teacher/admin)
	const { data: classData, error: classError } = await locals.supabase
		.from('classes')
		.select('id, name, grade')
		.eq('id', classId)
		.single();

	if (classError || !classData) {
		throw error(404, 'Classe introuvable');
	}

	// Try to load existing entry for this class and date
	const { data: existingEntry, error: entryError } = await locals.supabase
		.from('class_journal_entries')
		.select('*')
		.eq('class_id', classId)
		.eq('entry_date', date)
		.single();

	// PGRST116 = no rows returned, which is fine (creating new entry)
	if (entryError && entryError.code !== 'PGRST116') {
		logger.error('[Journal Entry] Error fetching entry:', entryError);
	}

	// Convert database format to application format if entry exists
	const entry = existingEntry
		? {
				id: existingEntry.id,
				classId: existingEntry.class_id,
				entryDate: existingEntry.entry_date,
				lessonContent: existingEntry.lesson_content,
				isPublished: existingEntry.is_published,
				createdAt: existingEntry.created_at,
				updatedAt: existingEntry.updated_at
			}
		: null;

	// Bilan « Programme travaillé » : chaque point avec son origine, recalculé
	// depuis le texte (décision 3). Illisible → la page s'ouvre quand même, le
	// bilan le dit : le prof doit pouvoir écrire sa séance.
	let coverage: { pointId: string; origins: CoverageOrigin[] }[] = [];
	let coverageFailed = false;
	// Points de chaque référence citée : pastilles automatiques de l'éditeur (PR 4).
	let pointsByReference: Record<string, string[]> | null = null;
	if (entry) {
		try {
			const computed = await computeEntryCoverage(locals.supabase, entry.id);
			coverage = [...computed.origins.entries()].map(([pointId, list]) => ({
				pointId,
				origins: list
			}));
			pointsByReference = Object.fromEntries(computed.pointsByReference);
		} catch (e) {
			logger.error('Couverture illisible :', e);
			coverageFailed = true;
		}
	}

	const homework = entry ? await getHomeworkForEntry(locals.supabase, entry.id) : [];
	// « 18 / 27 » à côté de chaque ligne enregistrée : un nombre, jamais un nom
	// (ADR 0053). Illisible → la page s'ouvre sans les comptes.
	const checkCounts = entry ? await getHomeworkCompletionCounts(locals.supabase, entry.id) : {};
	// Ligne qui ne fait que citer (fiches, exercices Blocs) : le compte est celui
	// des élèves dont tout est fait, pas des coches (point 6 ; PR 4, point 5).
	const autoCounts = entry
		? await countAutoDoneStudents(
				locals.supabase,
				{ classId, entryDate: entry.entryDate },
				homework
			)
		: {};
	// Distributions à la classe des fiches citées : l'éditeur montre sous chaque
	// ligne si la fiche est ouverte, et laquelle la ligne retient (ADR 0053).
	let citedDistributions: Record<string, ClassDistribution[]> = {};
	try {
		citedDistributions = Object.fromEntries(
			await readClassDistributions(
				locals.supabase,
				classId,
				homework.flatMap((h) => citedWorksheets(h.content).map((c) => c.worksheetId))
			)
		);
	} catch (e) {
		logger.error('Distributions des fiches citées illisibles :', e);
	}
	// Exercices Blocs cités : ouverts à la classe ou non (mon-travail PR 4)
	let citedBlocklyStates: Record<string, ClassBlocklyState> = {};
	try {
		citedBlocklyStates = await readClassBlocklyStates(
			locals.supabase,
			classId,
			homework.flatMap((h) => citedBlocklyExercises(h.content))
		);
	} catch (e) {
		logger.error('État des exercices Blocs cités illisible :', e);
	}
	// Exercices cités : ouverts à la classe ou non (mon-travail PR 8)
	let citedExerciseStates: Record<string, ClassExerciseState> = {};
	try {
		citedExerciseStates = await readClassExerciseStates(
			locals.supabase,
			user.id,
			classId,
			homework.flatMap((h) => citedExercises(h.content))
		);
	} catch (e) {
		logger.error('État des exercices cités illisible :', e);
	}
	// Contrôles cités : donnés à la classe ou non (mon-travail PR 6)
	let citedAssessmentStates: Record<string, ClassAssessmentState> = {};
	try {
		citedAssessmentStates = await readClassAssessmentStates(
			locals.supabase,
			classId,
			homework.flatMap((h) => citedAssessments(h.content))
		);
	} catch (e) {
		logger.error('État des contrôles cités illisible :', e);
	}

	const homeworkCounts = Object.fromEntries(
		Object.entries(checkCounts).map(([id, count]) => [
			id,
			id in autoCounts ? { ...count, done: autoCounts[id], automatic: true } : count
		])
	);

	// Programme travaillé — arbre du niveau de la classe. Un point archivé cité
	// en pastille y reste : l'éditeur doit pouvoir nommer sa pastille (L2).
	const keptPointIds = [
		...coverage.map((c) => c.pointId),
		...extractPointIds(entry?.lessonContent, ...homework.map((h) => h.content))
	];
	const curriculumTree = classData.grade
		? await getProgrammeTreeKeeping(locals.supabase, classData.grade, keptPointIds)
		: [];

	// Automatismes du niveau (outil 108) : la liste du programme de la classe,
	// points d'autres niveaux compris. Illisible → la page s'ouvre sans elle :
	// le prof doit pouvoir noter sa séance (David, 2026-11-30).
	let automatismesTree: ProgrammeBranch[] = [];
	if (classData.grade) {
		try {
			automatismesTree = await getAutomatismesTreeKeeping(
				locals.supabase,
				classData.grade,
				keptPointIds
			);
		} catch (e) {
			logger.error('Automatismes illisibles :', e);
		}
	}

	// Travaux à faire de la séance, et les dates qu'on pourra leur donner.
	//
	// `hasSchedule` distingue « plus aucune séance cette année » (liste close)
	// de « emploi du temps jamais renseigné » (rien pour en construire une). Le
	// second cas concerne trois des quatre classes actives : la page y bascule
	// sur un champ date libre au lieu d'un menu vide qui bloquerait la saisie.
	const { dates: sessionDates, hasSchedule } = await getUpcomingSessionDates(
		locals.supabase,
		classId,
		date
	);

	// Ce que le sélecteur `[[` propose avant toute frappe. Un confort : une
	// lecture en échec laisse une liste vide, jamais une page fermée.
	const resourceSuggestions = await loadJournalResourceSuggestions(locals.supabase, classId, date);

	// Points de chaque chapitre de la classe : `[[point:` propose d'abord ceux des
	// chapitres cités. Un confort, comme les suggestions.
	let chapterPoints: Record<string, string[]> = {};
	try {
		chapterPoints = await chapterCurriculumPoints(
			locals.supabase,
			classData.grade ?? null,
			resourceSuggestions.chapters
		);
	} catch (e) {
		logger.error('Points des chapitres illisibles :', e);
	}

	return {
		classData,
		entry,
		entryDate: date,
		homework,
		homeworkCounts,
		citedDistributions,
		citedBlocklyStates,
		citedAssessmentStates,
		citedExerciseStates,
		sessionDates,
		hasSchedule,
		curriculumTree,
		automatismesTree,
		coverage,
		coverageFailed,
		pointsByReference,
		chapterPoints,
		resourceSuggestions
	};
};

/**
 * Relit et valide les travaux à faire AVANT toute écriture.
 *
 * Séparé de l'écriture à dessein : une échéance invalide doit faire échouer
 * l'enregistrement sans que rien n'ait été touché. Valider après avoir créé la
 * séance laisserait le professeur avec une séance à moitié enregistrée.
 *
 * `null` veut dire « le formulaire ne porte pas ce champ » — et alors on n'y
 * touche pas du tout : `set_journal_entry_homework` remplace la liste entière,
 * donc l'appeler par précaution effacerait tous les homeworkItems.
 *
 * `entryId` : séance déjà enregistrée, dont les échéances en base inchangées ne
 * sont pas rejugées (E105) ; celles qui ne tombent plus un jour de cours
 * reviennent en `warning`, sans bloquer.
 */
async function prepareHomework(
	locals: App.Locals,
	formData: FormData,
	classId: string,
	entryDate: string,
	entryId?: string
): Promise<{ items: HomeworkItemInput[]; warning?: string } | { error: string } | null> {
	const brut = formData.get('homeworkItems');
	if (brut === null) return null;

	const parsed = parseHomeworkItems(brut);
	if (!parsed.success) return { error: parsed.message };

	const { items, rejected, keptOffSchedule } = await prepareHomeworkForEntry(
		locals.supabase,
		classId,
		entryDate,
		parsed.data,
		entryId
	);

	// Le menu ne propose que des jours de cours, mais une requête forgée porte ce
	// qu'elle veut : la règle se rejoue ici, côté serveur.
	if (rejected.length > 0) {
		const liste = rejected.join(', ');
		return {
			error:
				rejected.length === 1
					? `L'échéance du ${liste} ne tombe pas un jour où la classe a cours.`
					: `Ces échéances ne tombent pas un jour où la classe a cours : ${liste}.`
		};
	}

	// Fiches citées : distribution retenue et exercices désignés (ADR 0053). Une
	// lecture impossible fait échouer l'enregistrement plutôt que de retenir au
	// hasard.
	try {
		const worksheets = await buildHomeworkWorksheets(locals.supabase, classId, items);
		return {
			items: items.map((item, i) => ({ ...item, worksheets: worksheets[i] })),
			warning: decrireEcheancesHorsCours(keptOffSchedule)
		};
	} catch (e) {
		logger.error('Fiches citées illisibles :', e);
		return { error: 'Les fiches citées n’ont pas pu être lues. Réessayez.' };
	}
}

/**
 * Échéances gardées alors qu'elles ne tombent plus un jour de cours (E105) :
 * l'enregistrement passe, le prof l'apprend pour la corriger s'il le veut.
 */
function decrireEcheancesHorsCours(dates: string[]): string | undefined {
	const uniques = [...new Set(dates)].sort();
	if (uniques.length === 0) return undefined;
	const liste = uniques.map(dateEnClair).join(', ');
	return uniques.length === 1
		? `L’échéance du ${liste} ne tombe plus un jour où la classe a cours : elle a été gardée.`
		: `Ces échéances ne tombent plus un jour où la classe a cours : ${liste}. Elles ont été gardées.`;
}

/** `2026-09-23` → « mercredi 23 septembre », comme le menu des échéances. */
function dateEnClair(iso: string): string {
	return new Date(`${iso}T00:00:00Z`).toLocaleDateString('fr-FR', {
		weekday: 'long',
		day: 'numeric',
		month: 'long',
		timeZone: 'UTC'
	});
}

/** Plusieurs avertissements en un seul message (un toast). */
function joindreAvertissements(...messages: (string | undefined)[]): string | undefined {
	const presents = messages.filter((m): m is string => Boolean(m));
	return presents.length > 0 ? presents.join(' ') : undefined;
}

/**
 * Séance enregistrée, couverture en échec : le dire plutôt que l'avaler, sinon
 * le bilan « Programme travaillé » montre l'ancien état sans que rien ne l'annonce.
 */
const COUVERTURE_NON_MISE_A_JOUR =
	'Séance enregistrée, mais le bilan du programme n’a pas pu être mis à jour. Réenregistrez dans un instant.';

/**
 * Message d'alerte quand une référence cite un exercice qui n'existe pas.
 *
 * `#7` sur une fiche de six exercices ne casse rien — les autres numéros sont
 * pris en compte — mais c'est une faute de frappe, et le professeur doit
 * l'apprendre en enregistrant plutôt qu'en constatant plus tard qu'un point
 * manque à sa couverture.
 */
function decrireNumerosIntrouvables(rapport: ReconcileReport): string | undefined {
	const numeros = rapport.numerosIntrouvables.flatMap((entree) => entree.numeros);
	if (numeros.length === 0) return undefined;

	const liste = numeros.join(', ');
	return numeros.length === 1
		? `L'exercice n° ${liste} n'existe pas dans la fiche citée : il a été ignoré.`
		: `Les exercices n° ${liste} n'existent pas dans les fiches citées : ils ont été ignorés.`;
}

export const actions: Actions = {
	/**
	 * Create a new journal entry
	 */
	create: async ({ request, locals, params }) => {
		const { user } = await requireRole(locals, 'teacher');
		const { classId, date } = params;

		// Validate URL parameters
		const classIdResult = uuidSchema.safeParse(classId);
		if (!classIdResult.success) {
			return fail(400, { error: 'ID de classe invalide', action: 'create' });
		}

		const dateResult = dateParamSchema.safeParse(date);
		if (!dateResult.success) {
			return fail(400, { error: 'Format de date invalide', action: 'create' });
		}

		const formData = await request.formData();

		// Build input data
		const inputData = {
			classId,
			entryDate: date,
			lessonContent: (formData.get('lessonContent') as string) || null,
			isPublished: formData.get('isPublished') === 'true'
		};

		// Validate input
		const validation = validateCreateJournalEntry(inputData);
		if (!validation.success) {
			return fail(400, {
				error: validation.error.issues[0].message,
				action: 'create'
			});
		}

		// Travaux validés AVANT la création : une échéance impossible doit refuser
		// l'enregistrement sans laisser derrière elle une séance à moitié écrite.
		const homeworkItems = await prepareHomework(locals, formData, classId, date);
		if (homeworkItems && 'error' in homeworkItems) {
			return fail(400, { error: homeworkItems.error, action: 'create' });
		}

		// Create the entry
		const { data: entry, error: createError } = await createJournalEntry(
			locals.supabase,
			user.id,
			validation.data
		);

		if (createError instanceof TooManyAssessmentWorksheetsError) {
			return fail(400, { error: createError.message, action: 'create' });
		}
		if (createError) {
			logServerError('cahier-texte/create', createError);
			return fail(500, { error: 'Impossible d’enregistrer la séance', action: 'create' });
		}

		// Travaux à faire, écrits une fois la séance créée — ils la référencent.
		if (entry?.id && homeworkItems) {
			const { error: hwError } = await setHomeworkForEntry(
				locals.supabase,
				entry.id,
				homeworkItems.items
			);
			if (hwError) {
				return {
					success: true,
					action: 'create',
					entryId: entry.id,
					warning: 'Séance créée, mais les travaux à faire n’ont pas pu être enregistrés.'
				};
			}
		}

		// La couverture vient des pastilles et des ressources citées dans le texte
		// de la séance et de ses travaux à faire.
		let avertissement: string | undefined;
		if (entry?.id) {
			try {
				const rapport = await reconcileCoverage(locals.supabase, entry.id);
				avertissement = decrireNumerosIntrouvables(rapport);
			} catch (e) {
				logger.error('[Create Journal Entry] reconcile failed:', e);
				avertissement = COUVERTURE_NON_MISE_A_JOUR;
			}
		}

		return { success: true, action: 'create', entryId: entry?.id, warning: avertissement };
	},

	/**
	 * Update an existing journal entry
	 */
	update: async ({ request, locals, params }) => {
		const { user } = await requireRole(locals, 'teacher');
		const { classId, date } = params;

		const formData = await request.formData();
		const entryId = formData.get('entryId') as string;

		// Validate entry ID
		const entryIdResult = uuidSchema.safeParse(entryId);
		if (!entryIdResult.success) {
			return fail(400, { error: 'Séance invalide', action: 'update' });
		}

		// Build update data
		const updateData: Record<string, unknown> = {};

		const lessonContent = formData.get('lessonContent');
		if (lessonContent !== null) {
			updateData.lessonContent = lessonContent || null;
		}

		const isPublished = formData.get('isPublished');
		if (isPublished !== null) {
			updateData.isPublished = isPublished === 'true';
		}

		// Validate input
		const validation = validateUpdateJournalEntry(updateData);
		if (!validation.success) {
			return fail(400, {
				error: validation.error.issues[0].message,
				action: 'update'
			});
		}

		// L'`entryId` vient du FORMULAIRE, la classe et la date de l'URL : rien ne
		// garantit qu'ils désignent la même séance. Sans ce contrôle, une requête
		// forgée ferait juger les échéances sur le calendrier d'une classe et les
		// écrire sur une autre. Le professeur a le droit d'écrire partout — ce
		// n'est donc pas une frontière franchie, mais une garde qui ne garderait
		// rien.
		const { data: seance, error: seanceError } = await locals.supabase
			.from('class_journal_entries')
			.select('class_id, entry_date')
			.eq('id', entryId)
			.single();

		if (seanceError || !seance) {
			return fail(404, { error: 'Séance introuvable', action: 'update' });
		}
		if (seance.class_id !== classId || seance.entry_date !== date) {
			return fail(400, { error: 'Séance incohérente avec l’adresse', action: 'update' });
		}

		// Comme à la création : les échéances sont jugées avant toute écriture.
		const homeworkItems = await prepareHomework(locals, formData, classId, date, entryId);
		if (homeworkItems && 'error' in homeworkItems) {
			return fail(400, { error: homeworkItems.error, action: 'update' });
		}

		// Update the entry
		const { error: updateError } = await updateJournalEntry(
			locals.supabase,
			entryId,
			user.id,
			validation.data
		);

		if (updateError instanceof TooManyAssessmentWorksheetsError) {
			return fail(400, { error: updateError.message, action: 'update' });
		}
		if (updateError) {
			logServerError('cahier-texte/update', updateError);
			return fail(500, { error: 'Impossible de modifier la séance', action: 'update' });
		}

		if (homeworkItems) {
			const { error: hwError } = await setHomeworkForEntry(
				locals.supabase,
				entryId,
				homeworkItems.items
			);
			if (hwError) {
				return fail(500, {
					error: 'Les travaux à faire n’ont pas pu être enregistrés.',
					action: 'update'
				});
			}
		}

		// La couverture suit le texte : elle est recalculée à chaque enregistrement.
		// Retirer un `[[exercice]]` du texte retire son point, ce que seule une
		// réconciliation complète peut faire.
		let avertissement: string | undefined;
		try {
			const rapport = await reconcileCoverage(locals.supabase, entryId);
			avertissement = decrireNumerosIntrouvables(rapport);
		} catch (e) {
			logger.error('[Update Journal Entry] reconcile failed:', e);
			avertissement = COUVERTURE_NON_MISE_A_JOUR;
		}

		return {
			success: true,
			action: 'update',
			warning: joindreAvertissements(homeworkItems?.warning, avertissement)
		};
	},

	/**
	 * Delete a journal entry
	 */
	delete: async ({ request, locals, params }) => {
		const { user } = await requireRole(locals, 'teacher');
		const { classId } = params;

		const formData = await request.formData();
		const entryId = formData.get('entryId') as string;

		// Validate entry ID
		const entryIdResult = uuidSchema.safeParse(entryId);
		if (!entryIdResult.success) {
			return fail(400, { error: 'Séance invalide', action: 'delete' });
		}

		// Delete the entry
		const { error: deleteError } = await deleteJournalEntry(locals.supabase, entryId, user.id);

		if (deleteError) {
			logServerError('cahier-texte/delete', deleteError);
			return fail(500, { error: 'Impossible de supprimer la séance', action: 'delete' });
		}

		// Redirect back to main view
		throw redirect(303, `/dashboard/teacher/cahier-texte?class=${classId}`);
	},

	/**
	 * Toggle publication status
	 */
	publish: async ({ request, locals }) => {
		const { user } = await requireRole(locals, 'teacher');

		const formData = await request.formData();
		const entryId = formData.get('entryId') as string;
		const isPublished = formData.get('isPublished') === 'true';

		// Validate entry ID
		const entryIdResult = uuidSchema.safeParse(entryId);
		if (!entryIdResult.success) {
			return fail(400, { error: 'Séance invalide', action: 'publish' });
		}

		// Update publication status
		const { error: updateError } = await updateJournalEntry(locals.supabase, entryId, user.id, {
			isPublished
		});

		if (updateError) {
			logServerError('cahier-texte/publish', updateError);
			return fail(500, {
				error: 'Impossible de modifier la publication de la séance',
				action: 'publish'
			});
		}

		return { success: true, action: 'publish', isPublished };
	}
};
