/**
 * GET /api/blockly-exercises/[id]/essais — les essais d'un élève sur un exercice Blocs
 *
 * - l'élève : SES essais (les plus récents d'abord, programme compris pour « Reprendre ce
 *   programme »), ses affectations de l'exercice (à son nom ou à sa classe, avec le nombre
 *   d'essais déjà faits) et `reussi` : un essai réussi, même au-delà des essais relus (Q4) ;
 * - le prof : `?eleve=<uuid>`, les essais de cet élève.
 *
 * Tout est lu sous la RLS de la personne : un élève ne lit que ses essais (même sorti de la
 * classe), le prof ceux de tout élève, l'admin rien.
 */
import { error } from '@sveltejs/kit';

import {
	aReussi,
	compterEssais,
	essaisQuerySchema,
	lireEssais
} from '#lib/server/blockly-exercise-assignments.ts';
import { messageZod } from '#lib/server/blockly-exercises.ts';
import { requireAuth } from '#lib/server/middleware/auth.ts';
import { validateUuidParam } from '#lib/server/validation/params.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

import type { RequestHandler } from './$types';

// ============================================================================
// CONSTANTES
// ============================================================================

const logger = createServerLogger('api/blockly-exercises/[id]/essais/+server');

// ============================================================================
// HANDLERS
// ============================================================================

export const GET: RequestHandler = async ({ locals, params, url }) => {
	const exerciceId = validateUuidParam(params.id);
	const { user, profile } = await requireAuth(locals);
	const query = essaisQuerySchema.safeParse({ eleve: url.searchParams.get('eleve') ?? undefined });
	if (!query.success) throw error(400, messageZod(query.error.issues));

	const { eleve } = query.data;
	if (eleve !== undefined && profile.role !== 'teacher') {
		throw error(403, 'Réservé au professeur');
	}
	const eleveId = eleve ?? user.id;

	const { essais, erreur } = await lireEssais(locals.supabase, exerciceId, eleveId);
	if (erreur) {
		logger.error('Lecture des essais Blocs impossible :', erreur);
		throw error(500, 'Impossible de charger les essais');
	}
	if (eleve !== undefined) return Response.json({ essais });

	// L'élève : ses affectations de cet exercice (classe où il est actif, ou à son nom).
	const { data: affectations, error: erreurAffectations } = await locals.supabase
		.from('blockly_exercise_assignments')
		.select('id, due_date, max_attempts, student_id')
		.eq('exercise_id', exerciceId)
		.order('created_at', { ascending: true })
		.order('id', { ascending: true });
	if (erreurAffectations) {
		logger.error('Lecture des affectations Blocs impossible :', erreurAffectations);
		throw error(500, 'Impossible de charger les essais');
	}
	// Le prof lit toutes les affectations : elles ne sont pas « les siennes » d'élève.
	const siennes = profile.role === 'student' ? (affectations ?? []) : [];

	// Compté en base, par affectation : les essais relus ci-dessus sont bornés (`ESSAIS_LUS_MAX`).
	const [faits, reussi] = await Promise.all([
		Promise.all(
			siennes.map((affectation) => compterEssais(locals.supabase, affectation.id, user.id))
		),
		aReussi(locals.supabase, exerciceId, user.id)
	]);
	if (faits.some((nombre) => nombre === null) || reussi === null) {
		logger.error('Comptage des essais Blocs impossible');
		throw error(500, 'Impossible de charger les essais');
	}

	return Response.json({
		essais,
		reussi,
		affectations: siennes.map((affectation, i) => ({
			id: affectation.id,
			aSonNom: affectation.student_id === user.id,
			dueDate: affectation.due_date,
			maxAttempts: affectation.max_attempts,
			essaisFaits: faits[i] ?? 0
		}))
	});
};
