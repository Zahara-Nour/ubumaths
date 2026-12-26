/**
 * Class Journal Validation Schemas
 * =================================
 *
 * Zod schemas for validating journal entry requests.
 * All schemas include helpful error messages in French.
 *
 * @module server/validation/journal
 */

import { z } from 'zod';
import { uuidSchema, paginationSchema } from './common';
import { MAX_EXTRA_TEXT } from '#lib/journal/worksheet-line.ts';

// ============================================================================
// CONSTANTS
// ============================================================================

/**
 * Maximum length for lesson/homework content (50,000 characters)
 * Allows for comprehensive lesson notes while preventing abuse
 */
export const MAX_CONTENT_LENGTH = 50000;

// ============================================================================
// DATE VALIDATION
// ============================================================================

/**
 * Date schema (YYYY-MM-DD format)
 * Validates that the date is in the correct format and is a valid date
 */
export const dateSchema = z
	.string()
	.regex(/^\d{4}-\d{2}-\d{2}$/, 'Format de date invalide (YYYY-MM-DD attendu)')
	.refine(
		(date) => {
			const parsed = new Date(date);
			if (isNaN(parsed.getTime())) return false;
			// Verify the date wasn't auto-corrected (e.g., 2024-02-30 -> 2024-03-01)
			return parsed.toISOString().startsWith(date);
		},
		{ message: 'Date invalide' }
	);

/**
 * Date schema that must not be in the past
 */
export const futureDateSchema = dateSchema.refine(
	(date) => {
		// Comparaison de dates CIVILES, en chaînes, et non de deux instants.
		//
		// `new Date('2026-09-13')` est interprété à minuit UTC, alors que
		// `setHours(0, 0, 0, 0)` donne minuit LOCAL. Mélanger les deux faisait
		// refuser « aujourd'hui » pendant toute la fenêtre entre minuit local et
		// minuit UTC — trois heures par jour au Qatar (UTC+3), deux en France
		// l'été. Le test « should accept today » rougissait dans cette fenêtre et
		// nulle part ailleurs, la CI tournant en UTC.
		//
		// Sur des chaînes `YYYY-MM-DD`, l'ordre lexical est l'ordre
		// chronologique, et l'ambiguïté de fuseau n'existe plus. La date de
		// référence est la date civile LOCALE, celle que le sélecteur de date
		// montre à l'utilisateur.
		const maintenant = new Date();
		const aujourdHui = [
			maintenant.getFullYear(),
			String(maintenant.getMonth() + 1).padStart(2, '0'),
			String(maintenant.getDate()).padStart(2, '0')
		].join('-');
		return date >= aujourdHui;
	},
	{ message: 'La date ne peut pas etre dans le passe' }
);

/**
 * Optional date schema (nullable)
 */
export const optionalDateSchema = dateSchema.nullable().optional();

// ============================================================================
// CREATE SCHEMAS
// ============================================================================

/**
 * Schema for creating a journal entry
 */
export const createJournalEntrySchema = z.object({
	classId: uuidSchema.describe('ID de la classe'),
	entryDate: dateSchema.describe('Date de la seance'),
	lessonContent: z
		.string()
		.trim()
		.max(
			MAX_CONTENT_LENGTH,
			`Le contenu du cours est trop long (max ${MAX_CONTENT_LENGTH} caracteres)`
		)
		.optional()
		.nullable(),
	isPublished: z.boolean().default(false)
});

export type CreateJournalEntryInput = z.infer<typeof createJournalEntrySchema>;

// ============================================================================
// UPDATE SCHEMAS
// ============================================================================

/**
 * Schema for updating a journal entry
 */
export const updateJournalEntrySchema = z
	.object({
		entryDate: dateSchema.optional(),
		lessonContent: z
			.string()
			.trim()
			.max(
				MAX_CONTENT_LENGTH,
				`Le contenu du cours est trop long (max ${MAX_CONTENT_LENGTH} caracteres)`
			)
			.optional()
			.nullable(),
		isPublished: z.boolean().optional()
	})
	.refine((data) => Object.keys(data).length > 0, {
		message: 'Au moins un champ doit etre fourni pour la mise a jour'
	});

export type UpdateJournalEntryInput = z.infer<typeof updateJournalEntrySchema>;

// ============================================================================
// QUERY SCHEMAS
// ============================================================================

/**
 * Schema for listing journal entries
 */
export const listJournalEntriesQuerySchema = paginationSchema.extend({
	classId: uuidSchema.describe('ID de la classe').optional(),
	teacherId: uuidSchema.describe("ID de l'enseignant").optional(),
	startDate: dateSchema.optional(),
	endDate: dateSchema.optional(),
	publishedOnly: z
		.string()
		.optional()
		.transform((val) => val === 'true')
});

export type ListJournalEntriesQuery = z.infer<typeof listJournalEntriesQuerySchema>;

/**
 * Schema for getting entries for a specific week
 */
export const weekViewQuerySchema = z.object({
	classId: uuidSchema.describe('ID de la classe'),
	weekStart: dateSchema.describe('Debut de la semaine (lundi)'),
	weekEnd: dateSchema.describe('Fin de la semaine (dimanche)').optional()
});

export type WeekViewQuery = z.infer<typeof weekViewQuerySchema>;

/**
 * Schema for getting upcoming homework
 */
export const upcomingHomeworkQuerySchema = z.object({
	studentId: uuidSchema.describe("ID de l'eleve"),
	daysAhead: z
		.number()
		.int('Le nombre de jours doit etre un entier')
		.min(1, 'Le nombre de jours doit etre au moins 1')
		.max(90, 'Le nombre de jours ne peut pas depasser 90')
		.default(14)
});

export type UpcomingHomeworkQuery = z.infer<typeof upcomingHomeworkQuerySchema>;

// ============================================================================
// VALIDATION HELPER FUNCTIONS
// ============================================================================

/**
 * Validate create journal entry request
 */
export function validateCreateJournalEntry(data: unknown) {
	return createJournalEntrySchema.safeParse(data);
}

/**
 * Validate update journal entry request
 */
export function validateUpdateJournalEntry(data: unknown) {
	return updateJournalEntrySchema.safeParse(data);
}

/**
 * Validate list journal entries query
 */
export function validateListJournalEntriesQuery(params: URLSearchParams) {
	return listJournalEntriesQuerySchema.safeParse(Object.fromEntries(params));
}

/**
 * Validate week view query
 */
export function validateWeekViewQuery(params: URLSearchParams) {
	return weekViewQuerySchema.safeParse(Object.fromEntries(params));
}

/**
 * Validate upcoming homework query
 */
export function validateUpcomingHomeworkQuery(data: unknown) {
	return upcomingHomeworkQuerySchema.safeParse(data);
}

// ============================================================================
// RESPONSE SCHEMAS
// ============================================================================

/**
 * Journal entry response schema
 */
export const journalEntryResponseSchema = z.object({
	id: uuidSchema,
	classId: uuidSchema,
	teacherId: uuidSchema,
	entryDate: dateSchema,
	lessonContent: z.string().nullable(),
	isPublished: z.boolean(),
	createdAt: z.string(),
	updatedAt: z.string()
});

/**
 * Journal entry list response schema
 */
export const journalEntryListResponseSchema = z.object({
	entries: z.array(journalEntryResponseSchema),
	total: z.number().int().nonnegative()
});

/**
 * Upcoming homework response schema
 */
export const upcomingHomeworkResponseSchema = z.object({
	id: uuidSchema,
	classId: uuidSchema,
	className: z.string(),
	classGrade: z.string().nullable(),
	entryDate: dateSchema,
	homeworkContent: z.string(),
	homeworkDueDate: dateSchema,
	daysUntilDue: z.number().int()
});

// ============================================================================
// HOMEWORK ITEMS
// ============================================================================

/**
 * Nombre maximum de travaux pour une même séance.
 *
 * Même borne que la fonction SQL `set_journal_entry_homework`, qui refuse
 * au-delà : les deux doivent bouger ensemble.
 */
export const MAX_HOMEWORK_ITEMS = 50;

/**
 * Taille maximale du champ sérialisé, en caractères.
 *
 * Un peu au-dessus du produit des deux bornes du schéma (50 × 50 000) pour
 * laisser passer la ponctuation JSON, et bien en dessous de la limite de corps
 * de la plateforme.
 */
const MAX_HOMEWORK_PAYLOAD = 3_000_000;

/**
 * Échéance d'un travail, telle que le formulaire l'envoie.
 *
 * La chaîne vide est acceptée et vaut absence : un `<input type="date">` vidé
 * renvoie `''`, pas `null`. La refuser ferait échouer l'enregistrement sur le
 * geste le plus naturel de l'interface — effacer une date.
 */
const homeworkDueDateSchema = z
	.union([dateSchema, z.literal('')])
	.nullable()
	.optional()
	.transform((value) => value || null);

/** Fiches citées par une ligne : borne de `set_journal_entry_homework`. */
const MAX_CITED_WORKSHEETS = 20;

/**
 * Un travail à faire. Le contenu n'est PAS `.trim()`é ni jugé vide ici : c'est
 * de l'HTML d'éditeur riche, et `<p></p>` n'est pas une chaîne blanche.
 * `resolveHomeworkItems` s'en charge, avec la connaissance du format.
 */
export const homeworkItemSchema = z.object({
	/**
	 * Identifiant de la ligne déjà enregistrée ; absent pour une ligne neuve.
	 * La base met à jour la ligne au lieu de la recréer : les coches « Fait »
	 * des élèves restent (ADR 0053).
	 */
	id: uuidSchema.nullable().optional(),
	content: z
		.string()
		.max(
			MAX_CONTENT_LENGTH,
			`Le contenu d'un travail est trop long (max ${MAX_CONTENT_LENGTH} caracteres)`
		),
	dueDate: homeworkDueDateSchema,
	/**
	 * Distribution choisie pour chaque fiche citée (id de fiche → id de
	 * distribution). Le serveur la vérifie : seule une distribution active de la
	 * fiche à la classe est retenue, et la base le revérifie (ADR 0053).
	 */
	choices: z
		.record(uuidSchema, uuidSchema)
		.refine((r) => Object.keys(r).length <= MAX_CITED_WORKSHEETS, {
			message: `Trop de fiches citees dans un travail (max ${MAX_CITED_WORKSHEETS})`
		})
		.optional()
});

export const homeworkItemsSchema = z
	.array(homeworkItemSchema)
	.max(MAX_HOMEWORK_ITEMS, `Trop de travaux pour une seance (maximum ${MAX_HOMEWORK_ITEMS})`);

export type HomeworkItemsInput = z.infer<typeof homeworkItemsSchema>;

/**
 * Relit le champ caché `homeworkItems` du formulaire.
 *
 * Contrairement aux activités en attente, une saisie malformée n'est PAS
 * ignorée en silence : ce champ porte le texte que le professeur vient
 * d'écrire. L'avaler sans rien dire enregistrerait une séance sans son travail,
 * et il ne l'apprendrait qu'en relisant sa page.
 */
export function parseHomeworkItems(
	raw: unknown
): { success: true; data: HomeworkItemsInput } | { success: false; message: string } {
	if (raw === null || raw === undefined || raw === '') return { success: true, data: [] };
	if (typeof raw !== 'string') return { success: false, message: 'Travaux à faire illisibles' };

	// Bornée AVANT le parse : les `.max()` du schéma ne s'appliquent qu'une fois
	// la chaîne devenue un objet, donc le vrai plafond serait la limite de corps
	// de la plateforme, pas les 2,5 Mo que le schéma laisse croire.
	if (raw.length > MAX_HOMEWORK_PAYLOAD) {
		return { success: false, message: 'Travaux à faire trop volumineux' };
	}

	let parsed: unknown;
	try {
		parsed = JSON.parse(raw);
	} catch {
		return { success: false, message: 'Travaux à faire illisibles' };
	}

	const validation = homeworkItemsSchema.safeParse(parsed);
	if (!validation.success) {
		return { success: false, message: validation.error.issues[0].message };
	}

	return { success: true, data: validation.data };
}

// ============================================================================
// COCHE « FAIT » D'UN TRAVAIL (élève)
// ============================================================================

/** Corps de `POST /api/student/journal-homework/done`. */
export const homeworkDoneSchema = z
	.object({
		homeworkId: uuidSchema,
		done: z.boolean()
	})
	.strict();

export type HomeworkDoneInput = z.infer<typeof homeworkDoneSchema>;

// ============================================================================
// FICHES CITÉES PAR UN TRAVAIL À FAIRE (prof, ADR 0053)
// ============================================================================

/** Distributions à la classe des fiches citées dans l'éditeur du cahier. */
export const citedWorksheetsSchema = z.object({
	classId: uuidSchema,
	worksheetIds: z.array(uuidSchema).min(1).max(50)
});

/** « L'ouvrir à la classe » : distribuer une fiche citée à la classe de la séance. */
export const openWorksheetSchema = z.object({
	classId: uuidSchema,
	worksheetId: uuidSchema
});

/** État pour la classe des exercices Blocs cités par les travaux à faire (mon-travail PR 4). */
export const citedBlocksSchema = z.object({
	classId: uuidSchema,
	exerciseIds: z.array(uuidSchema).min(1).max(50)
});

/** « L'ouvrir à la classe » : donner un exercice Blocs cité à la classe de la séance. */
export const openBlocklySchema = z.object({
	classId: uuidSchema,
	exerciseId: uuidSchema
});

/** État pour la classe des contrôles cités par les travaux à faire (mon-travail PR 6). */
export const citedAssessmentsSchema = z.object({
	classId: uuidSchema,
	assessmentIds: z.array(uuidSchema).min(1).max(50)
});

/** « Le donner à la classe » : donner un contrôle cité à la classe de la séance. */
export const giveAssessmentSchema = z.object({
	classId: uuidSchema,
	assessmentId: uuidSchema
});

/** État pour la classe des exercices cités par les travaux à faire (mon-travail PR 8). */
export const citedExercisesSchema = z.object({
	classId: uuidSchema,
	exerciseIds: z.array(uuidSchema).min(1).max(50)
});

/** « L'ouvrir à la classe » : donner un exercice cité à la classe de la séance. */
export const openExerciseSchema = z.object({
	classId: uuidSchema,
	exerciseId: uuidSchema
});

/**
 * « Ajouter au cahier de texte » depuis la page d'une fiche (ADR 0053, Q5) : ce que le
 * dialogue demande pour une classe (`entryDate` absent : la séance par défaut).
 */
export const addWorksheetFormSchema = z.object({
	classId: uuidSchema,
	worksheetId: uuidSchema,
	today: dateSchema,
	entryDate: dateSchema.optional()
});

/** « Ajouter au cahier de texte » depuis un exercice Blocs (mon-travail PR 4) : le formulaire. */
export const addBlocklyFormSchema = z.object({
	classId: uuidSchema,
	exerciseId: uuidSchema,
	today: dateSchema,
	entryDate: dateSchema.optional()
});

/** « Ajouter au cahier de texte » depuis un contrôle (mon-travail PR 6) : le formulaire. */
export const addAssessmentFormSchema = z.object({
	classId: uuidSchema,
	assessmentId: uuidSchema,
	today: dateSchema,
	entryDate: dateSchema.optional()
});

/** « Ajouter au cahier de texte » depuis un contrôle : la ligne à écrire. */
export const addAssessmentSchema = z.object({
	classId: uuidSchema,
	assessmentId: uuidSchema,
	entryDate: dateSchema,
	dueDate: homeworkDueDateSchema,
	extraText: z
		.string()
		.max(MAX_EXTRA_TEXT, `Texte trop long (max ${MAX_EXTRA_TEXT} caracteres)`)
		.default(''),
	giveToClass: z.boolean().default(false)
});

/** « Ajouter au cahier de texte » depuis un exercice (mon-travail PR 8) : le formulaire. */
export const addExerciseFormSchema = z.object({
	classId: uuidSchema,
	exerciseId: uuidSchema,
	today: dateSchema,
	entryDate: dateSchema.optional()
});

/** « Ajouter au cahier de texte » depuis un exercice : la ligne à écrire. */
export const addExerciseSchema = z.object({
	classId: uuidSchema,
	exerciseId: uuidSchema,
	entryDate: dateSchema,
	dueDate: homeworkDueDateSchema,
	extraText: z
		.string()
		.max(MAX_EXTRA_TEXT, `Texte trop long (max ${MAX_EXTRA_TEXT} caracteres)`)
		.default(''),
	openToClass: z.boolean().default(false)
});

/** « Ajouter au cahier de texte » depuis un exercice Python : ce que le dialogue lit. */
export const addPythonExerciseFormSchema = addExerciseFormSchema;

/**
 * « Ajouter au cahier de texte » depuis un exercice Python : la ligne à écrire. Pas
 * d'« ouvrir à la classe » (mon-travail PR 9, Q40) : un exercice privé cité reste du texte.
 */
export const addPythonExerciseSchema = z.object({
	classId: uuidSchema,
	exerciseId: uuidSchema,
	entryDate: dateSchema,
	dueDate: homeworkDueDateSchema,
	extraText: z
		.string()
		.max(MAX_EXTRA_TEXT, `Texte trop long (max ${MAX_EXTRA_TEXT} caracteres)`)
		.default('')
});

/** « Ajouter au cahier de texte » depuis une série (mon-travail PR 10) : ce que le dialogue lit. */
export const addSeriesFormSchema = z.object({
	classId: uuidSchema,
	seriesId: uuidSchema,
	today: dateSchema,
	entryDate: dateSchema.optional()
});

/** « Ajouter au cahier de texte » depuis une série : la ligne à écrire (rien à ouvrir). */
export const addSeriesSchema = z.object({
	classId: uuidSchema,
	seriesId: uuidSchema,
	entryDate: dateSchema,
	dueDate: homeworkDueDateSchema,
	extraText: z
		.string()
		.max(MAX_EXTRA_TEXT, `Texte trop long (max ${MAX_EXTRA_TEXT} caracteres)`)
		.default('')
});

/** « Ajouter au cahier de texte » depuis une construction (mon-travail PR 11) : ce que le dialogue lit. */
export const addConstructionFormSchema = z.object({
	classId: uuidSchema,
	constructionId: uuidSchema,
	today: dateSchema,
	entryDate: dateSchema.optional()
});

/** « Ajouter au cahier de texte » depuis une construction : la ligne à écrire (rien à ouvrir). */
export const addConstructionSchema = z.object({
	classId: uuidSchema,
	constructionId: uuidSchema,
	entryDate: dateSchema,
	dueDate: homeworkDueDateSchema,
	extraText: z
		.string()
		.max(MAX_EXTRA_TEXT, `Texte trop long (max ${MAX_EXTRA_TEXT} caracteres)`)
		.default('')
});

/** « Ajouter au cahier de texte » depuis un exercice Blocs : la ligne à écrire. */
export const addBlocklySchema = z.object({
	classId: uuidSchema,
	exerciseId: uuidSchema,
	entryDate: dateSchema,
	dueDate: homeworkDueDateSchema,
	extraText: z
		.string()
		.max(MAX_EXTRA_TEXT, `Texte trop long (max ${MAX_EXTRA_TEXT} caracteres)`)
		.default(''),
	openToClass: z.boolean().default(false)
});

/** « Ajouter au cahier de texte » : la ligne à écrire. */
export const addWorksheetSchema = z.object({
	classId: uuidSchema,
	worksheetId: uuidSchema,
	entryDate: dateSchema,
	dueDate: homeworkDueDateSchema,
	extraText: z
		.string()
		.max(MAX_EXTRA_TEXT, `Texte trop long (max ${MAX_EXTRA_TEXT} caracteres)`)
		.default(''),
	assignmentId: uuidSchema.nullable().default(null),
	openToClass: z.boolean().default(false)
});
