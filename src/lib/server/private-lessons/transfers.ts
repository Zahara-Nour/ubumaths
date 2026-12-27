/**
 * Passage en cours particulier d'un élève qui a déjà un compte
 * ===========================================================
 *
 * Chantier `parcours-inscription` (docs/wip/parcours-inscription-progress.md), S3 et D7.
 *
 * - La demande, depuis la fiche de l'élève, est une invitation (`invitations.ts`) qui porte
 *   `transfer_student_id` : même lien haché de 7 jours, mêmes « Renvoyer », « Annuler » et purge.
 *   Avant le clic du parent, RIEN ne change pour l'élève.
 * - Le clic (`acceptTransfer`) : la fonction SQL `apply_private_lesson_transfer` change école,
 *   niveau et classe, archive les anciennes classes et enregistre l'accord, en une transaction ;
 *   un échec ne laisse rien et le lien reste valable. Puis, sans rien annuler s'ils échouent :
 *   carnet de liaison, adresse de l'élève (à confirmer, S4), courriel final.
 *
 * Client SERVICE : l'appelant a DÉJÀ passé sa garde (`requireAdmin`, ou le jeton du lien).
 * Aucune adresse au journal.
 */
import { createHash } from 'node:crypto';
import type { SupabaseClient } from '@supabase/supabase-js';
import { z } from 'zod';
import type { Database } from '#lib/types/database.ts';
import type { GradeCode } from '#lib/types/grades.ts';
import type { EmailSendResult } from '#lib/server/email/brevo.ts';
import type { PrivateLessonTransferDoneData } from '#lib/email-templates/private-lesson-transfer.ts';
import { recordLinkDelivery } from '#lib/server/carnet/envois.ts';
import {
	createInvitation,
	INVITATION_COLUMNS,
	listPrivateLessonClasses,
	type InvitationEmailSender,
	type PrivateLessonInvitation,
	type RefusalReason,
	type SendOutcome
} from '#lib/server/private-lessons/invitations.ts';
import { openCarnet, requestChildEmail } from '#lib/server/private-lessons/redeem.ts';
import {
	checkStudentEmail,
	isOwnMailbox,
	isSameMailbox,
	type StudentEmailSender
} from '#lib/server/student-email.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

// Types

type Client = SupabaseClient<Database>;

export type TransferDoneSender = (
	to: string,
	data: PrivateLessonTransferDoneData
) => Promise<EmailSendResult>;

/**
 * - `not_student` : compte inconnu, pas un élève, pas approuvé ou sans prénom ;
 * - `already_private` : déjà dans une classe de l'école des cours particuliers ;
 * - `parent_is_student` : l'adresse donnée pour le parent est celle de l'élève (D11) ;
 * - `student_email_*` : nouvelle adresse de l'élève refusée (celle du parent, prise, déjà la sienne).
 */
export type TransferRefusal =
	| RefusalReason
	| 'not_student'
	| 'already_private'
	| 'parent_is_student'
	| 'student_email_parent'
	| 'student_email_taken'
	| 'student_email_already';

export type RequestTransferOutcome =
	Extract<SendOutcome, { ok: true }> | { ok: false; reason: TransferRefusal };

export type AcceptTransferOutcome =
	| { ok: true; childFirstname: string; studentId: string; classId: string; carnetSent: boolean }
	| { ok: false; reason: 'invalid' | 'server_error' };

// Constantes

/** Borne de `private_lesson_invitations.firstname`. */
const FIRSTNAME_MAX = 50;

const appliedSchema = z
	.object({
		invitation_id: z.string().uuid(),
		student_id: z.string().uuid(),
		class_id: z.string().uuid(),
		consent_id: z.string().uuid(),
		firstname: z.string(),
		parent_email: z.string(),
		student_email: z.string().nullable()
	})
	.nullable();

const logger = createServerLogger('server/private-lessons/transfers');

// Functions

/** L'élève a-t-il une classe active dans cette école ? */
export async function isInPrivateLessons(
	service: Client,
	studentId: string,
	schoolId: string
): Promise<boolean> {
	const { data, error } = await service
		.from('class_members')
		.select('id, classes!inner(school_id, is_active)')
		.eq('student_id', studentId)
		.eq('status', 'active')
		.eq('classes.school_id', schoolId)
		.eq('classes.is_active', true)
		.limit(1);
	if (error) throw new Error(`Classes de l'élève illisibles : ${error.code ?? 'sans code'}`);
	return (data ?? []).length > 0;
}

/** La demande ouverte de cet élève (en attente ou expirée), s'il y en a une. */
export async function getOpenTransfer(
	service: Client,
	studentId: string,
	schoolId: string
): Promise<PrivateLessonInvitation | null> {
	const { data, error } = await service
		.from('private_lesson_invitations')
		.select(INVITATION_COLUMNS)
		.eq('transfer_student_id', studentId)
		.eq('school_id', schoolId)
		.is('used_at', null)
		.is('cancelled_at', null)
		.maybeSingle();
	if (error) throw new Error(`Demande de passage illisible : ${error.code ?? 'sans code'}`);
	return data;
}

/** « Passer en cours particulier » : contrôles, puis la demande et le courriel au parent. */
export async function requestTransfer(
	service: Client,
	send: InvitationEmailSender,
	input: {
		school: { id: string; name: string };
		studentId: string;
		parentEmail: string;
		grade: GradeCode;
		targetClassId: string | null;
		studentEmail: string | null;
		createdBy: string;
	},
	now: Date = new Date()
): Promise<RequestTransferOutcome> {
	const { studentId, parentEmail, studentEmail } = input;
	const { data: student, error } = await service
		.from('profiles')
		.select('firstname, role, status')
		.eq('id', studentId)
		.maybeSingle();
	if (error) throw new Error(`Élève illisible : ${error.code ?? 'sans code'}`);
	const firstname = student?.firstname?.trim().slice(0, FIRSTNAME_MAX) ?? '';
	if (student?.role !== 'student' || student.status !== 'approved' || !firstname) {
		return { ok: false, reason: 'not_student' };
	}
	if (await isInPrivateLessons(service, studentId, input.school.id)) {
		return { ok: false, reason: 'already_private' };
	}
	// L'élève se donnerait l'accord lui-même.
	if (await isOwnMailbox(service, studentId, parentEmail)) {
		return { ok: false, reason: 'parent_is_student' };
	}
	if (studentEmail) {
		if (isSameMailbox(studentEmail, parentEmail)) {
			return { ok: false, reason: 'student_email_parent' };
		}
		const refusal = await checkStudentEmail(service, studentId, studentEmail);
		if (refusal) return { ok: false, reason: `student_email_${refusal}` };
	}

	return createInvitation(
		service,
		send,
		{
			school: input.school,
			firstname,
			parentEmail,
			grade: input.grade,
			targetClassId: input.targetClassId,
			transfer: { studentId, studentEmail },
			createdBy: input.createdBy
		},
		now
	);
}

/** La classe choisie est-elle encore proposable ? Sinon l'élève a une classe neuve. */
async function isTargetClassUsable(service: Client, token: string): Promise<boolean> {
	const { data, error } = await service
		.from('private_lesson_invitations')
		.select('school_id, target_class_id')
		.eq('token_hash', createHash('sha256').update(token).digest('hex'))
		.maybeSingle();
	if (error) throw new Error(`Demande illisible : ${error.code ?? 'sans code'}`);
	if (!data?.target_class_id) return false;
	const classes = await listPrivateLessonClasses(service, data.school_id);
	return classes.some((c) => c.id === data.target_class_id);
}

/** Le parent donne son accord. Voir l'en-tête du fichier. */
export async function acceptTransfer(
	service: Client,
	senders: { done: TransferDoneSender; studentEmail: StudentEmailSender },
	input: { token: string; ip: string | null; userAgent: string | null }
): Promise<AcceptTransferOutcome> {
	let applied: z.infer<typeof appliedSchema>;
	try {
		const { data, error } = await service.rpc('apply_private_lesson_transfer', {
			p_token: input.token,
			p_use_target_class: await isTargetClassUsable(service, input.token),
			p_ip: input.ip ?? undefined,
			p_user_agent: input.userAgent ?? undefined
		});
		// Le code seul : le détail d'une erreur de contrainte cite la ligne (prénom, adresse).
		if (error) throw new Error(`Passage défait : ${error.code ?? 'sans code'}`);
		const parsed = appliedSchema.safeParse(data);
		if (!parsed.success) throw new Error('Passage : réponse mal formée');
		applied = parsed.data;
	} catch (err) {
		logger.error(err instanceof Error ? err.message : 'Passage : exception');
		return { ok: false, reason: 'server_error' };
	}
	if (!applied) return { ok: false, reason: 'invalid' };

	const { firstname, invitation_id: invitationId, student_id: studentId } = applied;
	const carnet = await openCarnet(service, applied.class_id, {
		id: applied.consent_id,
		student_id: studentId,
		parent_email: applied.parent_email
	});

	if (applied.student_email) {
		await requestChildEmail(
			service,
			senders.studentEmail,
			{ id: invitationId, firstname },
			studentId,
			applied.student_email
		);
	}

	let emailSent = false;
	try {
		const sent = await senders.done(applied.parent_email, {
			childFirstname: firstname,
			carnet: carnet && { token: carnet.token, expiresAt: carnet.expiresAt }
		});
		emailSent = sent.success;
		if (!sent.success) logger.warn(`[Invitation ${invitationId}] Courriel final refusé`);
	} catch {
		logger.error(`[Invitation ${invitationId}] Courriel final : exception`);
	}
	if (carnet) {
		try {
			await recordLinkDelivery(carnet, emailSent, service);
		} catch {
			logger.error(`[Invitation ${invitationId}] Lien du carnet : suite non notée`);
		}
	}

	return {
		ok: true,
		childFirstname: firstname,
		studentId,
		classId: applied.class_id,
		carnetSent: emailSent && carnet !== null
	};
}
