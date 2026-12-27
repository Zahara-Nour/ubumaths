/**
 * Passage d'un élève en cours particulier, depuis sa fiche
 * ========================================================
 *
 * Endpoint: GET | POST | PATCH | DELETE /api/admin/users/[id]/private-lessons
 *
 * - GET : demande en attente, classes proposées, élève déjà en cours particulier ou non ;
 * - POST `{ parentEmail, grade, targetClassId, className?, studentEmail? }` : envoie le lien au parent ;
 *   rien ne change pour l'élève avant son accord (D7) ;
 * - PATCH : renvoie le lien (l'ancien ne marche plus) ;
 * - DELETE : annule la demande.
 *
 * Security: admin (vrai compte ou élévation, comme « Inviter un élève »), `requireAdmin` d'abord ;
 * écritures en service role APRÈS la garde. L'école est celle du réglage `is_private_lessons`,
 * relue par le serveur. Aucune adresse au journal.
 *
 * @module api/admin/users/[id]/private-lessons
 */

import { error } from '@sveltejs/kit';
import type { RequestEvent, RequestHandler } from './$types';
import { requireAdmin } from '#lib/server/middleware/auth.ts';
import { createServiceRoleClient } from '#lib/server/serviceRoleClient.ts';
import { sendPrivateLessonInvitationEmail } from '#lib/server/email/brevo.ts';
import { checkPrivateLessonInvitationRateLimit } from '#lib/server/rateLimiter.ts';
import {
	cancelInvitation,
	getPrivateLessonsSchool,
	INVITATION_MAX_SENDS,
	listPrivateLessonClasses,
	resendInvitation,
	type PrivateLessonsSchool
} from '#lib/server/private-lessons/invitations.ts';
import {
	getOpenTransfer,
	isInPrivateLessons,
	requestTransfer,
	type TransferRefusal
} from '#lib/server/private-lessons/transfers.ts';
import { uuidSchema } from '#lib/server/validation/common.ts';
import { privateLessonTransferCreateSchema } from '#lib/server/validation/private-lessons.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

// Constantes

const logger = createServerLogger('api/admin/users/[id]/private-lessons/+server');

const NO_STORE = { headers: { 'Cache-Control': 'no-store' } };
const NO_SCHOOL = 'Aucune école n’est réglée pour les cours particuliers.';
const NO_YEAR =
	'L’école des cours particuliers n’a pas d’année scolaire en cours : la créer d’abord.';
const NO_REQUEST = 'Aucune demande en attente pour cet élève.';
const FAILED = 'La demande n’a pas abouti. Réessayer.';

const REFUSALS: Record<TransferRefusal, string> = {
	not_found: NO_REQUEST,
	ended: 'Cette demande a déjà servi ou a été annulée.',
	in_use: 'Le parent est en train de répondre : réessayer dans quelques minutes.',
	busy: 'La demande vient de changer : réessayer.',
	cap: `Déjà ${INVITATION_MAX_SENDS} courriels pour cette demande : l’annuler et en refaire une.`,
	class_unavailable: 'Cette classe n’est plus disponible : recharger la page.',
	class_name_taken:
		'Ce nom de classe est déjà pris : ajouter un repère, par exemple « Jade 4e mardi ».',
	duplicate: 'Une demande est déjà en attente pour cet élève.',
	not_student: 'Réservé aux élèves validés.',
	bad_firstname: 'Corriger d’abord le prénom sur la fiche : lettres, espaces, tirets, apostrophes.',
	already_private: 'Cet élève est déjà dans une classe de cours particuliers.',
	parent_is_student: 'C’est l’adresse de l’élève : donner celle d’un parent.',
	invitation_open:
		'Une invitation est ouverte pour ce prénom et cette adresse : l’annuler d’abord, dans « Cours particuliers ».',
	parents_full:
		'Deux autres adresses de parents sont déjà enregistrées : en retirer une dans le carnet de liaison.',
	student_email_parent: 'L’adresse de l’élève est celle d’un parent : la laisser vide.',
	student_email_taken: 'L’adresse de l’élève sert déjà à un autre compte.',
	student_email_already: 'L’élève a déjà cette adresse : laisser le champ vide.'
};

// Types

type Service = ReturnType<typeof createServiceRoleClient>;

// Functions

/** Garde commune : admin, identifiant valide. */
async function guard({ locals, params }: Pick<RequestEvent, 'locals' | 'params'>) {
	const { adminUserId } = await requireAdmin(locals);
	const id = uuidSchema.safeParse(params.id);
	if (!id.success) throw error(400, 'Identifiant d’utilisateur invalide');
	return { adminUserId, studentId: id.data, service: createServiceRoleClient() };
}

/** Une panne du module → 500 avec un message lisible ; le détail reste au journal. */
async function orFail<T>(work: Promise<T>): Promise<T> {
	try {
		return await work;
	} catch (err) {
		logger.error('Private lessons transfer failed', err instanceof Error ? err.message : '');
		throw error(500, FAILED);
	}
}

async function requireSchool(service: Service): Promise<PrivateLessonsSchool> {
	const school = await orFail(getPrivateLessonsSchool(service));
	if (!school) throw error(409, NO_SCHOOL);
	return school;
}

async function requireSchoolForSending(service: Service): Promise<PrivateLessonsSchool> {
	const school = await requireSchool(service);
	if (!school.hasSchoolYear) throw error(409, NO_YEAR);
	return school;
}

/** Chaque envoi compte dans le plafond des invitations (quota de Brevo). */
async function requireQuota(adminUserId: string): Promise<void> {
	const limit = await checkPrivateLessonInvitationRateLimit(adminUserId);
	if (!limit.allowed) throw error(429, limit.message);
}

/** Ce que la fiche montre ; `school: null` = aucune école réglée, la rubrique se cache. */
async function readState(service: Service, studentId: string) {
	const school = await getPrivateLessonsSchool(service);
	if (!school) {
		return { school: null, alreadyIn: false, classes: [], pending: null };
	}
	const [alreadyIn, classes, open] = await Promise.all([
		isInPrivateLessons(service, studentId, school.id),
		listPrivateLessonClasses(service, school.id),
		getOpenTransfer(service, studentId, school.id)
	]);
	return {
		school: { name: school.name, hasSchoolYear: school.hasSchoolYear },
		alreadyIn,
		classes: classes.map(({ id, name }) => ({ id, name })),
		pending: open && {
			parentEmail: open.parent_email,
			studentEmail: open.student_email,
			grade: open.grade,
			targetClassId: open.target_class_id,
			className: open.class_name,
			expiresAt: open.expires_at,
			emailSentAt: open.email_sent_at,
			canResend: open.sent_count < INVITATION_MAX_SENDS
		}
	};
}

export const GET: RequestHandler = async (event) => {
	const { service, studentId } = await guard(event);
	return Response.json(await orFail(readState(service, studentId)), NO_STORE);
};

export const POST: RequestHandler = async (event) => {
	const { adminUserId, service, studentId } = await guard(event);
	const body = privateLessonTransferCreateSchema.safeParse(
		await event.request.json().catch(() => null)
	);
	if (!body.success) throw error(400, body.error.issues[0]?.message ?? 'Demande invalide');
	await requireQuota(adminUserId);

	const school = await requireSchoolForSending(service);
	const outcome = await orFail(
		requestTransfer(service, sendPrivateLessonInvitationEmail, {
			school,
			studentId,
			...body.data,
			createdBy: adminUserId
		})
	);
	if (!outcome.ok) throw error(409, REFUSALS[outcome.reason]);
	const state = await orFail(readState(service, studentId));
	return Response.json({ ...state, emailSent: outcome.emailSent }, NO_STORE);
};

export const PATCH: RequestHandler = async (event) => {
	const { adminUserId, service, studentId } = await guard(event);
	await requireQuota(adminUserId);

	const school = await requireSchoolForSending(service);
	const open = await orFail(getOpenTransfer(service, studentId, school.id));
	if (!open) throw error(409, NO_REQUEST);
	const outcome = await orFail(
		resendInvitation(service, sendPrivateLessonInvitationEmail, { id: open.id, school })
	);
	if (!outcome.ok) throw error(409, REFUSALS[outcome.reason]);
	const state = await orFail(readState(service, studentId));
	return Response.json({ ...state, emailSent: outcome.emailSent }, NO_STORE);
};

export const DELETE: RequestHandler = async (event) => {
	const { service, studentId } = await guard(event);
	const school = await requireSchool(service);
	const open = await orFail(getOpenTransfer(service, studentId, school.id));
	if (!open) throw error(409, NO_REQUEST);
	const outcome = await orFail(cancelInvitation(service, { id: open.id, schoolId: school.id }));
	if (!outcome.ok) throw error(409, REFUSALS[outcome.reason]);
	return Response.json(await orFail(readState(service, studentId)), NO_STORE);
};
