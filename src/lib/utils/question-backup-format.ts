/**
 * Sauvegarde de la banque de modèles de questions : forme du fichier et des options.
 *
 * Le fichier porte les modèles (brouillons compris), leur nœud de rangement et leurs points du
 * programme. Les images voyagent à côté, dans l'archive (`backup-images.ts`).
 *
 * Sans dépendance au serveur : la page admin valide tout le fichier avant le premier envoi.
 *
 * @module utils/question-backup-format
 */

import { z } from 'zod';

// ============================================================================
// CONSTANTES
// ============================================================================

export const QUESTION_BACKUP_FORMAT = 'chiphre-backup-modeles' as const;
export const QUESTION_BACKUP_VERSION = '1.0' as const;

/** Modèles par envoi de restauration : chacun coûte plusieurs écritures */
export const MAX_TEMPLATES_PER_BATCH = 200;

/** Modèles par page de lecture */
export const EXPORT_PAGE_SIZE = 200;

/** Identifiants par demande d'aperçu (la banque en compte 7 308 le 2026-12-30) */
export const MAX_PREVIEW_IDS = 100_000;

// ============================================================================
// SCHÉMAS
// ============================================================================

const uuid = z.string().uuid('Identifiant invalide');
const timestamp = z.string().min(1).max(64).nullable().optional();

/** Une colonne JSON : sa taille est bornée par celle de l'envoi */
const json = z.unknown().optional();

export const questionTemplateRecordSchema = z.object({
	id: uuid,
	type: z.string().min(1).max(50),
	title: z.string().min(1).max(1000),
	description: z.string().max(20_000).nullable().optional(),
	status: z.enum(['draft', 'published']),
	grades: z.array(z.string().min(1).max(50)).max(50),
	level: z.number().int().min(1).max(100_000),
	delay: z.number().int().min(0).max(1_000_000).nullable().optional(),
	exercise_instruction: z.string().max(20_000).nullable().optional(),
	variations: z.array(z.unknown()).min(1).max(1000),
	options: json,
	precision: json,
	shared: json,
	default_display_options: json,
	test_specs: json,
	created_by: uuid.nullable().optional(),
	created_at: timestamp,
	updated_at: timestamp,
	classification_node_id: uuid.nullable().optional(),
	/** Sans doublon : la clé (modèle, point) refuserait le second */
	point_ids: z
		.array(uuid)
		.max(50)
		.default([])
		.transform((ids) => [...new Set(ids)])
});

export const questionBackupSchema = z.object({
	format: z.literal(QUESTION_BACKUP_FORMAT, {
		message: 'Ce fichier n’est pas une sauvegarde de modèles de questions'
	}),
	version: z.literal(QUESTION_BACKUP_VERSION, {
		message: 'Version de sauvegarde inconnue'
	}),
	created_at: z.string().max(64).optional(),
	data: z.object({
		question_templates: z
			.array(questionTemplateRecordSchema)
			.max(MAX_TEMPLATES_PER_BATCH, `Au plus ${MAX_TEMPLATES_PER_BATCH} modèles par envoi`)
	})
});

export const questionRestoreOptionsSchema = z.object({
	conflict_strategy: z.enum(['skip', 'replace']).default('skip')
});

export const questionPreviewSchema = z.object({
	ids: z.array(uuid).max(MAX_PREVIEW_IDS)
});

// ============================================================================
// TYPES
// ============================================================================

export type QuestionTemplateBackupRecord = z.infer<typeof questionTemplateRecordSchema>;
export type QuestionBackup = z.infer<typeof questionBackupSchema>;
export type QuestionRestoreOptions = z.infer<typeof questionRestoreOptionsSchema>;

export interface QuestionBackupStats {
	question_templates: number;
	published: number;
	question_template_points: number;
}

export interface QuestionRestorePreview {
	/** Modèles du fichier déjà en base */
	present: number;
	/** … dont publiés : « remplacer » change ce que voient les élèves */
	present_published: number;
	/** Modèles du fichier absents de la base : ils reviendront */
	absent: number;
}

interface Counts {
	imported: number;
	skipped: number;
	replaced: number;
	failed: number;
}

export interface QuestionRestoreResult {
	success: boolean;
	stats: {
		question_templates: Counts;
		/** Rattachements aux points du programme */
		points: { restored: number; removed: number; failed: number };
	};
	/** Le modèle est revenu, mais pas tout à fait comme dans le fichier */
	warnings: { record_id: string; title: string; message: string }[];
	/** Le modèle n'est pas revenu */
	errors: { record_id: string; title: string; error: string }[];
}

// ============================================================================
// FONCTIONS
// ============================================================================

export function emptyQuestionRestoreResult(): QuestionRestoreResult {
	return {
		success: true,
		stats: {
			question_templates: { imported: 0, skipped: 0, replaced: 0, failed: 0 },
			points: { restored: 0, removed: 0, failed: 0 }
		},
		warnings: [],
		errors: []
	};
}
