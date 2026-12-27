/**
 * Adresse personnelle d'un élève, depuis sa fiche
 * ===============================================
 *
 * Endpoint: GET | POST | DELETE /api/admin/users/[id]/email
 *
 * - GET : adresse confirmée et demande en attente ;
 * - POST `{ email }` : l'ajoute, la change ou renvoie le lien (sans effet avant le clic) ;
 * - DELETE : retire l'adresse confirmée d'un compte à identifiant et la demande en attente ;
 *   `?pending=1` : annule la demande seule.
 *
 * Security: Teacher OR Admin role (D6 : jamais l'élève), target must be an approved student
 * (`verifyTeacherStudent`, comme `../password`). Aucune adresse au journal.
 *
 * @module api/admin/users/[id]/email
 */

import { error } from '@sveltejs/kit';
import type { RequestEvent, RequestHandler } from './$types';
import { z } from 'zod';
import { requireRoles } from '#lib/server/middleware/auth.ts';
import { rateLimit } from '#lib/server/middleware/rateLimit.ts';
import { verifyTeacherStudent } from '#lib/server/middleware/student-access.ts';
import { createServiceRoleClient } from '#lib/server/serviceRoleClient.ts';
import { sendStudentEmailConfirmation } from '#lib/server/email/brevo.ts';
import {
	cancelPendingStudentEmail,
	getStudentEmailState,
	removeStudentEmail,
	requestStudentEmail,
	type StudentEmailRefusal
} from '#lib/server/student-email.ts';
import { studentEmailSchema } from '#lib/server/validation/auth.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

// Constantes

const logger = createServerLogger('api/admin/users/[id]/email/+server');

const NO_STORE = { headers: { 'Cache-Control': 'no-store' } };
const FAILED = 'L’adresse n’a pas pu être enregistrée. Réessayer.';
/** Courriels par élève et par heure. */
const MAX_SENDS_PER_HOUR = 5;

const uuidSchema = z.string().uuid();
const bodySchema = z.object({ email: studentEmailSchema });

const REFUSALS: Record<StudentEmailRefusal, string> = {
	taken: 'Cette adresse sert déjà à un autre compte.',
	parent: 'C’est l’adresse d’un parent de cet élève : en donner une autre, ou laisser vide.',
	already: 'C’est déjà l’adresse de cet élève.'
};

// Functions

/** Garde commune : prof ou admin, élève approuvé. Rend l'élève. */
async function requireStudent({ locals, params }: Pick<RequestEvent, 'locals' | 'params'>) {
	const { user } = await requireRoles(locals, ['teacher', 'admin']);
	const id = uuidSchema.safeParse(params.id);
	if (!id.success) throw error(400, 'Identifiant d’utilisateur invalide');

	if (!(await verifyTeacherStudent(user.id, id.data, locals.supabase))) {
		throw error(403, 'Réservé aux comptes d’élèves');
	}
	const { data: student, error: readError } = await locals.supabase
		.from('profiles')
		.select('id, firstname, status')
		.eq('id', id.data)
		.maybeSingle();
	if (readError) {
		logger.error('Student lookup failed', readError.code);
		throw error(500, 'Élève illisible. Réessayer.');
	}
	if (!student) throw error(403, 'Réservé aux comptes d’élèves');
	if (student.status !== 'approved') throw error(409, 'Ce compte n’est pas validé');
	return student;
}

/** Une panne du module → 500 avec un message lisible ; le détail reste au journal. */
async function orFail<T>(work: Promise<T>): Promise<T> {
	try {
		return await work;
	} catch (err) {
		logger.error('Student email failed', err instanceof Error ? err.message : 'exception');
		throw error(500, FAILED);
	}
}

export const GET: RequestHandler = async (event) => {
	const student = await requireStudent(event);
	return Response.json(
		await orFail(getStudentEmailState(createServiceRoleClient(), student.id)),
		NO_STORE
	);
};

export const POST: RequestHandler = async (event) => {
	const student = await requireStudent(event);
	const body = bodySchema.safeParse(await event.request.json().catch(() => null));
	if (!body.success) throw error(400, body.error.issues[0]?.message ?? 'Adresse invalide');
	await rateLimit(`student-email:${student.id}`, MAX_SENDS_PER_HOUR, 3_600_000);

	const outcome = await orFail(
		requestStudentEmail(createServiceRoleClient(), sendStudentEmailConfirmation, {
			studentId: student.id,
			firstname: student.firstname ?? '',
			email: body.data.email
		})
	);
	if (!outcome.ok) throw error(409, REFUSALS[outcome.reason]);
	const state = await orFail(getStudentEmailState(createServiceRoleClient(), student.id));
	return Response.json({ ...state, emailSent: outcome.emailSent }, NO_STORE);
};

export const DELETE: RequestHandler = async (event) => {
	const student = await requireStudent(event);
	const service = createServiceRoleClient();
	const pendingOnly = event.url.searchParams.get('pending') === '1';
	await orFail<unknown>(
		pendingOnly
			? cancelPendingStudentEmail(service, student.id)
			: removeStudentEmail(service, student.id)
	);
	return Response.json(
		await orFail(getStudentEmailState(createServiceRoleClient(), student.id)),
		NO_STORE
	);
};
