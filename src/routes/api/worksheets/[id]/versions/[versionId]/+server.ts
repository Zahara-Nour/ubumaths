/**
 * API Route: /api/worksheets/[id]/versions/[versionId] — une version d'une fiche (ADR 0050)
 * PATCH  - change la note et/ou l'état ; retour « en préparation » refusé (409) si une affectation
 *          l'utilise (Q11)
 * DELETE - supprime la version et ses lignes : refusé (409) si une affectation l'utilise (le refus
 *          les nomme), si c'est la seule, ou si un signalement d'élève cite une de ses lignes
 *
 * Auteur de la fiche, ou admin de son école (la RLS de `worksheet_versions` le tient aussi).
 */

import { error } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { requireRoles } from '#lib/server/middleware/auth.ts';
import { validateUuidParam } from '#lib/server/validation/params.ts';
import { updateWorksheetVersionSchema } from '#lib/server/validation/worksheet-versions.ts';
import {
	deleteWorksheetVersion,
	requireWorksheetVersionsAccess,
	updateWorksheetVersion
} from '#lib/server/worksheets/worksheet-versions.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger('api/worksheets/[id]/versions/[versionId]/+server');

function usedByMessage(assignments: string[]): string {
	return assignments.length > 0
		? `Cette version est utilisée par : ${assignments.join(' ; ')}`
		: 'Cette version est utilisée par une affectation';
}

export const PATCH: RequestHandler = async ({ locals, params, request }) => {
	const { user, profile } = await requireRoles(locals, ['teacher', 'admin']);
	const versionId = validateUuidParam(params.versionId, 'versionId');

	const parsed = updateWorksheetVersionSchema.safeParse(await request.json().catch(() => null));
	if (!parsed.success) {
		throw error(400, parsed.error.issues[0]?.message ?? 'Données invalides');
	}
	const worksheet = await requireWorksheetVersionsAccess(
		locals.supabase,
		params.id,
		user.id,
		profile.role as string,
		profile.school_id
	);

	let result;
	try {
		result = await updateWorksheetVersion(locals.supabase, worksheet.id, versionId, parsed.data);
	} catch (e) {
		logger.error('Version de fiche non modifiée :', e);
		throw error(500, 'Impossible de modifier la version');
	}
	if (result.updated) return Response.json({ success: true });
	if (result.reason === 'in_use') {
		throw error(
			409,
			`${usedByMessage(result.assignments)}. Elle ne peut pas redevenir « en préparation ».`
		);
	}
	if (result.reason === 'other_preparing') {
		throw error(
			409,
			'Une autre version est déjà en préparation : marque-la prête, ou supprime-la, d’abord.'
		);
	}
	throw error(404, 'Version introuvable');
};

export const DELETE: RequestHandler = async ({ locals, params }) => {
	const { user, profile } = await requireRoles(locals, ['teacher', 'admin']);
	const versionId = validateUuidParam(params.versionId, 'versionId');
	const worksheet = await requireWorksheetVersionsAccess(
		locals.supabase,
		params.id,
		user.id,
		profile.role as string,
		profile.school_id
	);

	let result;
	try {
		result = await deleteWorksheetVersion(locals.supabase, worksheet.id, versionId);
	} catch (e) {
		logger.error('Version de fiche non supprimée :', e);
		throw error(500, 'Impossible de supprimer la version');
	}
	if (result.deleted) return Response.json({ success: true });

	switch (result.reason) {
		case 'not_found':
			throw error(404, 'Version introuvable');
		case 'only_version':
			throw error(409, 'C’est la seule version de la fiche : elle ne se supprime pas.');
		case 'reported':
			throw error(
				409,
				'Des élèves ont signalé une erreur sur un exercice de cette version : elle ne se supprime pas.'
			);
		case 'in_use':
			throw error(409, usedByMessage(result.assignments));
	}
};
