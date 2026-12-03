/**
 * Validation des routes de versions d'une fiche (ADR 0050)
 * =========================================================
 *
 * Note facultative, bornée comme en base (500 caractères une fois les espaces retirés ; vide = pas
 * de note) ; état « en préparation » ou « prête ».
 *
 * @module server/validation/worksheet-versions
 */

import { z } from 'zod';
import { VERSION_NOTE_MAX } from '#lib/server/validation/exercise-versions.ts';

// ============================================================================
// CONSTANTES
// ============================================================================

const noteSchema = z
	.string()
	.trim()
	.max(VERSION_NOTE_MAX, `Note trop longue (${VERSION_NOTE_MAX} caractères au plus)`)
	.nullable()
	.transform((note) => (note ? note : null));

/** POST /api/worksheets/[id]/versions */
export const createWorksheetVersionSchema = z.object({ note: noteSchema.optional() }).strict();

/** PATCH /api/worksheets/[id]/versions/[versionId] : la note, l'état, ou les deux */
export const updateWorksheetVersionSchema = z
	.object({
		note: noteSchema.optional(),
		status: z.enum(['preparing', 'ready']).optional()
	})
	.strict()
	.refine((body) => body.note !== undefined || body.status !== undefined, {
		message: 'Aucune modification demandée'
	});
