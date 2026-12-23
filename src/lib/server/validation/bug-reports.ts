/**
 * Bug Reports Validation Schemas
 *
 * Zod schemas for validating bug report API requests.
 */

import { z } from 'zod';
import { MAX_WORK_ANSWER_CHARS, MAX_WORK_ITEMS } from '#lib/types/bug-reports.ts';
import { redactSecretUrl } from '#lib/utils/analytics-redact.ts';

// =============================================================================
// Enum Schemas
// =============================================================================

export const bugReportCategorySchema = z.enum(['bug', 'content', 'ux', 'feature', 'other']);

export const bugReportSeveritySchema = z.enum(['low', 'medium', 'high', 'critical']);

export const bugReportStatusSchema = z.enum([
	'pending',
	'acknowledged',
	'in_progress',
	'resolved',
	'wont_fix',
	'duplicate'
]);

// =============================================================================
// Session Context Schemas
// =============================================================================

/** Adresse ou nom de contrôle relevé par le navigateur : jeton masqué, longueur coupée. */
const recordedTargetSchema = z
	.string()
	.max(5000)
	.transform((s) => redactSecretUrl(s).slice(0, 200));

const freezeEventSchema = z.object({
	id: z.string(),
	timestamp: z.string(),
	duration: z.number().positive(),
	type: z.enum(['long_task', 'unresponsive']),
	context: z
		.object({
			url: recordedTargetSchema.optional(),
			lastAction: z.string().max(200).optional()
		})
		.optional()
});

const userActionSchema = z.object({
	type: z.enum(['click', 'input', 'navigation', 'scroll']),
	target: recordedTargetSchema,
	timestamp: z.string()
});

const webVitalsSchema = z.object({
	LCP: z.number().optional(),
	FID: z.number().optional(),
	CLS: z.number().optional(),
	FCP: z.number().optional(),
	TTFB: z.number().optional(),
	INP: z.number().optional()
});

/** Texte de l'élève, sans ce que `jsonb` refuse : caractère nul, moitié d'emoji coupée. */
const storableText = (max: number) =>
	z
		.string()
		.max(max)
		.transform((s) => s.replaceAll('\0', '').replace(/\p{Surrogate}/gu, ''));

/** Cases d'une question au plus : large, un grand tableau en a des dizaines */
const MAX_WORK_CASES = 200;

const workVerdictSchema = z.enum(['correct', 'half', 'incorrect']);

const workCasesSchema = z
	.array(storableText(MAX_WORK_ANSWER_CHARS))
	.max(MAX_WORK_CASES)
	.refine((parts) => parts.join('').length <= MAX_WORK_ANSWER_CHARS);

const workCorrectionSchema = z.object({
	expected: workCasesSchema.optional().catch(undefined),
	verdict: workVerdictSchema.optional().catch(undefined),
	cases: z
		.array(z.union([workVerdictSchema, z.literal('ungraded')]))
		.max(MAX_WORK_CASES)
		.optional()
		.catch(undefined)
});

const questionSourceSchema = z.object({
	kind: z.enum(['assessment', 'grand-prix', 'czar']),
	id: z.string().uuid(),
	position: z.number().int().min(0).max(10_000)
});

/** Question ou exercice en cours : la réponse mal formée est écartée seule. */
const workSchema = z.object({
	kind: z.enum(['question', 'exercise', 'python']),
	id: z
		.string()
		.regex(/^[\w-]{1,100}$/)
		.optional(),
	statement: storableText(500).optional().catch(undefined),
	title: storableText(200).optional().catch(undefined),
	seed: z.number().int().optional().catch(undefined),
	variation: z.number().int().min(0).max(1000).optional().catch(undefined),
	answer: workCasesSchema.optional().catch(undefined),
	values: workCasesSchema.optional().catch(undefined),
	asChoice: z.literal(true).optional().catch(undefined),
	correction: workCorrectionSchema.optional().catch(undefined),
	source: questionSourceSchema.optional().catch(undefined)
});

/** Chaque entrée est jugée seule : une question illisible n'emporte pas les autres. */
export const workListSchema = z
	.array(z.unknown())
	.max(MAX_WORK_ITEMS)
	.transform((items) => {
		const kept = items.flatMap((item) => {
			const parsed = workSchema.safeParse(item);
			return parsed.success && (parsed.data.id || parsed.data.statement) ? [parsed.data] : [];
		});
		return kept.length > 0 ? kept : undefined;
	});

export const sessionContextSchema = z.object({
	capturedAt: z.string().optional(),
	// Pas de `recentErrors` ni de `slowRequests` : lus dans le journal par
	// l'admin à la lecture du signalement, jamais fournis par le client.
	// Chaque partie est écartée seule si elle est mal formée : une action illisible ne doit
	// pas faire perdre la version du site ni les gels
	freezeEvents: z.array(freezeEventSchema).max(50).optional().catch(undefined),
	recentActions: z.array(userActionSchema).max(30).optional().catch(undefined),
	webVitals: webVitalsSchema.optional().catch(undefined),
	appVersion: z.string().max(40).optional().catch(undefined),
	work: workListSchema.optional().catch(undefined),
	pageStatus: z.number().int().min(400).max(599).optional().catch(undefined),
	classId: z.string().uuid().optional(),
	assignmentId: z.string().uuid().optional()
});

// =============================================================================
// Create Bug Report Schema
// =============================================================================

export const createBugReportSchema = z.object({
	category: bugReportCategorySchema,
	severity: bugReportSeveritySchema.default('medium'),
	title: z
		.string()
		.min(5, 'Le titre doit contenir au moins 5 caractères')
		.max(200, 'Le titre ne peut pas dépasser 200 caractères')
		.transform((s) => s.trim())
		// Absent : la route le compose (choix de l'élève et titre de la page)
		.optional(),
	pageTitle: z.string().trim().max(500).optional(),
	description: z
		.string()
		.max(5000, 'La description ne peut pas dépasser 5000 caractères')
		.transform((s) => s.trim())
		.default(''),
	// Bornée large ici, masquée puis coupée par `reportPageUrl` : une adresse longue ne doit
	// pas faire refuser le signalement
	pageUrl: z.string().max(20_000).optional(),
	userAgent: z.string().max(500).optional(),
	viewportSize: z
		.string()
		.max(20)
		.regex(/^\d+x\d+$/, 'Format viewport invalide (ex: 1920x1080)')
		.optional(),
	// Un contexte mal formé est écarté : le signalement part sans lui
	sessionContext: sessionContextSchema.optional().catch(undefined),
	// NOTE: screenshots are NOT set at creation. They are uploaded afterwards via
	// POST /api/bug-reports/[reportId]/screenshot, which stores only screenshot_path
	// (private bucket). Never accept a client-supplied URL here — it would be stored
	// unsigned and displayed verbatim, bypassing the signed-URL model.
	autoGenerated: z.boolean().default(false)
});

export type CreateBugReportInput = z.infer<typeof createBugReportSchema>;

// =============================================================================
// Update Bug Report Schema (User - only pending reports)
// =============================================================================

export const updateBugReportUserSchema = z
	.object({
		title: z
			.string()
			.min(5, 'Le titre doit contenir au moins 5 caractères')
			.max(200, 'Le titre ne peut pas dépasser 200 caractères')
			.transform((s) => s.trim())
			.optional(),
		description: z
			.string()
			.max(5000, 'La description ne peut pas dépasser 5000 caractères')
			.transform((s) => s.trim())
			.optional()
	})
	.refine((data) => data.title !== undefined || data.description !== undefined, {
		message: 'Au moins un champ doit être modifié'
	});

export type UpdateBugReportUserInput = z.infer<typeof updateBugReportUserSchema>;

// =============================================================================
// Update Bug Report Schema (Admin)
// =============================================================================

export const updateBugReportAdminSchema = z
	.object({
		status: bugReportStatusSchema.optional(),
		resolutionNotes: z
			.string()
			.max(2000, 'Les notes ne peuvent pas dépasser 2000 caractères')
			.transform((s) => s.trim())
			.optional()
	})
	.refine((data) => data.status !== undefined || data.resolutionNotes !== undefined, {
		message: 'Au moins un champ doit être modifié'
	});

export type UpdateBugReportAdminInput = z.infer<typeof updateBugReportAdminSchema>;

// =============================================================================
// List Bug Reports Query Schema
// =============================================================================

export const listBugReportsQuerySchema = z.object({
	status: bugReportStatusSchema.optional(),
	category: bugReportCategorySchema.optional(),
	severity: bugReportSeveritySchema.optional(),
	limit: z.coerce.number().int().min(1).max(100).default(20),
	offset: z.coerce.number().int().min(0).default(0)
});

export type ListBugReportsQuery = z.infer<typeof listBugReportsQuerySchema>;

/** Filtres de la page admin des rapports de bug ; un paramètre absent ou vide ne filtre pas. */
export const adminBugReportsFiltersSchema = z.object({
	status: bugReportStatusSchema.optional(),
	category: bugReportCategorySchema.optional(),
	severity: bugReportSeveritySchema.optional()
});

// =============================================================================
// Bug Reports Config Schema
// =============================================================================

export const updateBugReportsConfigSchema = z
	.object({
		fabEnabled: z.boolean().optional(),
		freezeDetectionEnabled: z.boolean().optional(),
		freezePromptEnabled: z.boolean().optional(),
		autoReportEnabled: z.boolean().optional()
	})
	.refine((data) => Object.keys(data).length > 0, {
		message: 'Au moins un paramètre doit être modifié'
	});

export type UpdateBugReportsConfigInput = z.infer<typeof updateBugReportsConfigSchema>;

// =============================================================================
// Batch Operations Schemas
// =============================================================================

export const batchUpdateBugReportsSchema = z.object({
	reportIds: z
		.array(z.string().uuid('ID de rapport invalide'))
		.min(1, 'Au moins un rapport doit être sélectionné')
		.max(100, 'Maximum 100 rapports par opération'),
	status: bugReportStatusSchema
});

export type BatchUpdateBugReportsInput = z.infer<typeof batchUpdateBugReportsSchema>;

export const batchDeleteBugReportsSchema = z.object({
	reportIds: z
		.array(z.string().uuid('ID de rapport invalide'))
		.min(1, 'Au moins un rapport doit être sélectionné')
		.max(100, 'Maximum 100 rapports par opération')
});

export type BatchDeleteBugReportsInput = z.infer<typeof batchDeleteBugReportsSchema>;
