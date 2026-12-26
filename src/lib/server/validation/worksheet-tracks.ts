/**
 * Validation des routes de déclinaisons d'une fiche (ADR 0050, PR 2b-2)
 * =====================================================================
 *
 * Nom d'une déclinaison : 1 à 60 caractères une fois les espaces retirés, comme en base ; la
 * principale n'a pas de nom (« Principale » à l'écran). Les déclinaisons d'un exercice : celles
 * qui le CONTIENNENT (cases cochées, Principale comprise, Q25), au moins une (B12).
 *
 * @module server/validation/worksheet-tracks
 */

import { z } from 'zod';
import { uuidSchema } from '#lib/server/validation/common.ts';

// ============================================================================
// CONSTANTES
// ============================================================================

export const TRACK_NAME_MAX = 60;
/** Bien au-delà de l'usage (deux ou trois déclinaisons) ; borne la requête */
export const TRACKS_PER_WORKSHEET_MAX = 20;

const trackNameSchema = z
	.string()
	.trim()
	.min(1, 'Donnez un nom à la déclinaison')
	.max(TRACK_NAME_MAX, `Nom trop long (${TRACK_NAME_MAX} caractères au plus)`);

/** POST /api/worksheets/[id]/tracks */
export const createWorksheetTrackSchema = z.object({ name: trackNameSchema }).strict();

/** PATCH /api/worksheets/[id]/tracks/[trackId] */
export const renameWorksheetTrackSchema = z.object({ name: trackNameSchema }).strict();

/** PUT /api/worksheets/[id]/exercises/[exerciseId]/tracks */
export const setLineTracksSchema = z
	.object({
		track_ids: z
			.array(uuidSchema)
			.min(1, 'Un exercice doit être dans au moins une déclinaison ; retirez-le de la fiche')
			.max(TRACKS_PER_WORKSHEET_MAX, `${TRACKS_PER_WORKSHEET_MAX} déclinaisons au plus`)
			.refine((ids) => new Set(ids).size === ids.length, 'Déclinaison en double')
	})
	.strict();
