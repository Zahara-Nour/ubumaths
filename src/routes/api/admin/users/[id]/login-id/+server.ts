/**
 * Donner un identifiant à un élève déjà passé en cours particulier
 * ================================================================
 *
 * Endpoint: POST /api/admin/users/[id]/login-id
 *
 * Bouton « Créer un identifiant » de la fiche (chantier `identifiant-cours-particulier`) : l'élève
 * inscrit avec son adresse se connecte ensuite au choix avec elle ou avec l'identifiant. Le parent
 * et l'élève sont prévenus. Rejouer est sans danger : même identifiant.
 *
 * Security: admin (vrai compte ou élévation), `requireAdmin` d'abord ; écritures en service role
 * APRÈS la garde ; élève approuvé, dans une classe de cours particuliers. Aucune adresse au journal.
 *
 * @module api/admin/users/[id]/login-id
 */

import { error } from '@sveltejs/kit';
import type { RequestHandler } from './$types';
import { requireAdmin } from '#lib/server/middleware/auth.ts';
import { rateLimit } from '#lib/server/middleware/rateLimit.ts';
import { createServiceRoleClient } from '#lib/server/serviceRoleClient.ts';
import { sendLoginIdCreated } from '#lib/server/email/brevo.ts';
import { getPrivateLessonsSchool } from '#lib/server/private-lessons/invitations.ts';
import {
	announceLoginId,
	giveLoginId,
	type GiveLoginIdOutcome
} from '#lib/server/private-lessons/login-id.ts';
import { isInPrivateLessons } from '#lib/server/private-lessons/transfers.ts';
import { childFirstnameSchema } from '#lib/server/validation/auth.ts';
import { uuidSchema } from '#lib/server/validation/common.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

// Constantes

const logger = createServerLogger('api/admin/users/[id]/login-id/+server');

const MAX_PER_HOUR = 5;
const FAILED = 'L’identifiant n’a pas pu être créé. Réessayer.';

const REFUSALS: Record<Extract<GiveLoginIdOutcome, { ok: false }>['reason'], [number, string]> = {
	unconfirmed: [409, 'L’élève n’a jamais confirmé son adresse : la confirmer d’abord.'],
	invalid_firstname: [
		409,
		'Corriger d’abord le prénom sur la fiche : lettres, espaces, tirets, apostrophes.'
	],
	email_unusable: [
		409,
		'Cette adresse ne peut pas servir avec un identifiant : la changer d’abord.'
	],
	server_error: [500, FAILED]
};

// Functions

/** Une panne du module → 500 avec un message lisible ; le détail reste au journal. */
async function orFail<T>(work: Promise<T>): Promise<T> {
	try {
		return await work;
	} catch (err) {
		logger.error('Login id failed', err instanceof Error ? err.message : '');
		throw error(500, FAILED);
	}
}

export const POST: RequestHandler = async ({ locals, params }) => {
	await requireAdmin(locals);
	const id = uuidSchema.safeParse(params.id);
	if (!id.success) throw error(400, 'Identifiant d’utilisateur invalide');
	const studentId = id.data;
	await rateLimit(`login-id:${studentId}`, MAX_PER_HOUR, 3_600_000);

	const service = createServiceRoleClient();
	const { data: student, error: readError } = await service
		.from('profiles')
		.select('firstname, role, status')
		.eq('id', studentId)
		.maybeSingle();
	if (readError) {
		logger.error('Student lookup failed', readError.code);
		throw error(500, FAILED);
	}
	if (student?.role !== 'student' || student.status !== 'approved') {
		throw error(409, 'Réservé aux élèves validés.');
	}
	const school = await orFail(getPrivateLessonsSchool(service));
	if (!school || !(await orFail(isInPrivateLessons(service, studentId, school.id)))) {
		throw error(409, 'Réservé aux élèves en cours particulier.');
	}

	// L'élève peut changer son prénom : il part dans un courriel, donc ni texte ni adresse web.
	const parsedName = childFirstnameSchema.safeParse(student.firstname ?? '');
	if (!parsedName.success) throw error(...REFUSALS.invalid_firstname);
	const firstname = parsedName.data;
	const given = await giveLoginId(service, { studentId, firstname });
	if (!given.ok) throw error(...REFUSALS[given.reason]);

	const { loginId, personalEmail } = given;
	// Sans adresse d'élève, l'identifiant n'est pas dit au parent (voir `private-lesson-transfer.ts`).
	const sent = personalEmail
		? await announceLoginId(service, sendLoginIdCreated, {
				studentId,
				firstname,
				loginId,
				personalEmail
			})
		: { parent: null, student: null };
	return Response.json(
		{ loginId, parentInformed: sent.parent, studentInformed: sent.student },
		{ headers: { 'Cache-Control': 'no-store' } }
	);
};
