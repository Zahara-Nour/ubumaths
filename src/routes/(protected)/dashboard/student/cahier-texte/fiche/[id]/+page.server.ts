/**
 * Sujet d'évaluation passée, ouvert par un élève avec compte
 * ==========================================================
 *
 * Un sujet d'évaluation n'est jamais distribué : la page des fiches
 * distribuées ne l'ouvre pas. Une fois l'évaluation passée (fin du cours de la
 * dernière séance qui le cite, toutes classes), l'élève dont une séance
 * publiée le cite en lit l'énoncé ET la correction (décisions de David,
 * 2026-12-08 et 2026-12-09).
 *
 * Toute la décision d'accès est prise en base
 * (`get_assessment_worksheet_for_student`, SECURITY DEFINER) : ici, seulement
 * la forme du paramètre, et le sens de `AB` ajouté aux lignes rendues. Sujet encore caché, fiche non citée ou inexistante :
 * même 404.
 */

import { error } from '@sveltejs/kit';
import type { PageServerLoad } from './$types';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { validateUuidParam } from '#lib/server/validation/params.ts';
import { withLineCapitalPairs } from '#lib/server/worksheets/line-contents.ts';
import { withBranches } from '#lib/server/worksheets/worksheet-classification.ts';
import type { PublicWorksheet } from '#lib/server/journal-share-tokens.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

const logger = createServerLogger(
	'(protected)/dashboard/student/cahier-texte/fiche/[id]/+page.server'
);

export const load: PageServerLoad = async ({ params, locals }) => {
	await requireRole(locals, 'student');

	const worksheetId = validateUuidParam(params.id, 'fiche');

	const { data, error: rpcError } = await locals.supabase.rpc(
		'get_assessment_worksheet_for_student',
		{ p_worksheet_id: worksheetId }
	);

	if (rpcError) {
		logger.error('[sujet/élève] lecture impossible:', rpcError.message);
		throw error(500, 'Erreur lors du chargement de la fiche');
	}

	const worksheet = (data as PublicWorksheet | null) ?? null;
	// Même message que la page des fiches distribuées : rien n'apprend qu'il
	// s'agit d'un sujet à venir.
	if (!worksheet) {
		throw error(404, "Cette fiche n'a pas encore été distribuée");
	}

	// Branche des notions, pour le titre imprimé (ADR 0041)
	const classifications = worksheet.classifications
		? await withBranches(locals.supabase, worksheet.classifications)
		: worksheet.classifications;

	// Sens de `AB` d'après les thèmes, pour le PDF : lignes rendues par la base à CET élève
	const exercises = await withLineCapitalPairs(
		worksheet.exercises as { id: string; exercise?: object | null }[]
	);

	return { worksheet: { ...worksheet, classifications, exercises } };
};
