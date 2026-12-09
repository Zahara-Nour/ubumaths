/**
 * POST /api/blockly-exercises/[id]/verifier — « Vérifier » d'un exercice Blocs
 *
 * Ouvert sans compte (exercice public), borné en fréquence. Le programme de l'élève est
 * rejoué par l'interpréteur de Chiphre (ADR 0039), jamais évalué en JavaScript. La solution et
 * les cas cachés ne quittent pas le serveur : lus par le client service, seulement pour un
 * exercice que la personne vient de lire sous sa propre RLS ; un cas caché ne rend que son
 * verdict (`verifierExercice`).
 *
 * Exercice DONNÉ (`affectationId`, élève connecté) : la vérification est un essai, écrit par
 * le client service après la vérification (journal `blockly-playground` § 11, Q2) ; refusée
 * quand les essais sont épuisés. Sans affectation, rien n'est enregistré (Q5).
 */
import { error } from '@sveltejs/kit';

import {
	compterEssais,
	enregistrerEssai,
	type AffectationPourEssai
} from '#lib/server/blockly-exercise-assignments.ts';
import {
	CORPS_VERIFIER_MAX,
	lireCorpsJson,
	lireSolution,
	messageZod,
	verifierSchema
} from '#lib/server/blockly-exercises.ts';
import { requireRole } from '#lib/server/middleware/auth.ts';
import { rateLimit } from '#lib/server/middleware/rateLimit.ts';
import { createServiceRoleClient } from '#lib/server/serviceRoleClient.ts';
import { validateUuidParam } from '#lib/server/validation/params.ts';
import {
	verifierExercice,
	type VerdictExercice
} from '#lib/shared/blockly/exercices/verification.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

import type { RequestHandler } from './$types';

// ============================================================================
// CONSTANTES
// ============================================================================

const logger = createServerLogger('api/blockly-exercises/[id]/verifier/+server');

/** Une vérification coûte jusqu'à 2 × `BUDGET_DE_PAS` : 20 par minute et par personne. */
const VERIFICATIONS_PAR_MINUTE = 20;

// ============================================================================
// FUNCTIONS
// ============================================================================

function messageEpuise(max: number): string {
	return `Tu as utilisé tes ${max} essai${max > 1 ? 's' : ''}.`;
}

// ============================================================================
// HANDLERS
// ============================================================================

export const POST: RequestHandler = async ({ locals, params, request, getClientAddress }) => {
	const exerciceId = validateUuidParam(params.id);
	const qui = locals.user ? `u:${locals.user.id}` : `ip:${getClientAddress()}`;
	await rateLimit(`blocs-verifier:${qui}`, VERIFICATIONS_PAR_MINUTE, 60_000);

	const corps = verifierSchema.safeParse(await lireCorpsJson(request, CORPS_VERIFIER_MAX));
	if (!corps.success) throw error(400, messageZod(corps.error.issues));

	// (0) Exercice donné : l'affectation, sous la RLS de l'élève (classe où il est actif, ou à
	// son nom). Seul un élève fait un essai ; ses essais épuisés, on ne vérifie même pas.
	let affectation: AffectationPourEssai | null = null;
	let eleveId: string | null = null;
	if (corps.data.affectationId !== undefined) {
		const { user } = await requireRole(locals, 'student');
		eleveId = user.id;
		const { data, error: erreurAffectation } = await locals.supabase
			.from('blockly_exercise_assignments')
			.select('id, due_date, max_attempts')
			.eq('id', corps.data.affectationId)
			.eq('exercise_id', exerciceId)
			.maybeSingle();
		if (erreurAffectation) {
			logger.error('Lecture d’une affectation Blocs impossible :', erreurAffectation);
			throw error(500, 'Impossible de vérifier');
		}
		if (!data) throw error(404, 'Affectation introuvable');
		affectation = data;
		if (affectation.max_attempts !== null) {
			const faits = await compterEssais(createServiceRoleClient(), affectation.id, eleveId);
			if (faits === null) throw error(500, 'Impossible de vérifier');
			if (faits >= affectation.max_attempts) {
				throw error(409, messageEpuise(affectation.max_attempts));
			}
		}
	}

	// (1) L'exercice, sous la RLS de la personne : public, à elle, ou donné à elle. Sinon 404.
	const { data: exercice, error: erreur } = await locals.supabase
		.from('blockly_exercises')
		.select('id, starter, updated_at')
		.eq('id', exerciceId)
		.maybeSingle();
	if (erreur) {
		logger.error('Lecture d’un exercice Blocs impossible :', erreur);
		throw error(500, 'Impossible de vérifier');
	}
	if (!exercice) throw error(404, 'Exercice introuvable');

	// (2) Sa solution, par le client service : l'exercice vient d'être lu ci-dessus.
	const { solution, erreur: erreurSolution } = await lireSolution(
		createServiceRoleClient(),
		exercice.id
	);
	if (erreurSolution || !solution) {
		logger.error('Solution d’un exercice Blocs illisible :', erreurSolution ?? 'absente');
		throw error(500, 'Impossible de vérifier');
	}

	// (3) La vérification ne lève pas (verdict « programme » si illisible). Seul un programme
	// pathologique qui dépasse la pile reste une faute de l'envoi (400) ; le reste est un
	// incident serveur (500, journalisé).
	let verdict: VerdictExercice;
	try {
		verdict = verifierExercice(
			{
				configuration: solution.configuration,
				depart: exercice.starter,
				solution: solution.solution
			},
			corps.data.programme
		);
	} catch (cause) {
		if (cause instanceof RangeError) throw error(400, 'Programme illisible.');
		logger.error('Vérification d’un exercice Blocs impossible :', cause);
		throw error(500, 'Impossible de vérifier');
	}
	if (affectation === null || eleveId === null) return Response.json({ verdict });

	// (4) L'essai, écrit par le client service : la personne ne peut pas écrire son verdict.
	const ecrit = await enregistrerEssai(createServiceRoleClient(), {
		exerciceId: exercice.id,
		exerciceModifieLe: exercice.updated_at,
		affectation,
		eleveId,
		programme: corps.data.programme,
		verdict
	});
	if (!ecrit.ok) {
		if (ecrit.raison === 'epuise') throw error(409, messageEpuise(ecrit.max));
		if (ecrit.raison === 'concurrence') {
			throw error(409, 'Un autre essai vient d’être envoyé : réessaie.');
		}
		logger.error('Essai Blocs non enregistré :', ecrit.cause);
		throw error(500, 'Ton programme est vérifié, mais l’essai n’a pas pu être enregistré.');
	}
	return Response.json({ verdict, essai: ecrit.essai });
};
