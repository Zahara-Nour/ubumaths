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
 *   identifiant (`login-id.ts`), carnet de liaison, adresse de l'élève (à confirmer, S4), courriels.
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
import {
	hashParentEmail,
	MAX_ACTIVE_CONTACTS,
	recordLinkDelivery
} from '#lib/server/carnet/envois.ts';
import {
	createInvitation,
	INVITATION_COLUMNS,
	listPrivateLessonClasses,
	type InvitationEmailSender,
	type PrivateLessonInvitation,
	type RefusalReason,
	type SendOutcome
} from '#lib/server/private-lessons/invitations.ts';
import {
	giveLoginId,
	sendLoginId,
	type LoginIdSender
} from '#lib/server/private-lessons/login-id.ts';
import { openCarnet, requestChildEmail } from '#lib/server/private-lessons/redeem.ts';
import {
	checkStudentEmail,
	isOwnMailbox,
	isSameMailbox,
	getStudentEmailState,
	STUDENT_EMAIL_VALIDITY_DAYS,
	type StudentEmailSender
} from '#lib/server/student-email.ts';
import { childFirstnameSchema } from '#lib/server/validation/auth.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

// Types

type Client = SupabaseClient<Database>;

export type TransferDoneSender = (
	to: string,
	data: PrivateLessonTransferDoneData
) => Promise<EmailSendResult>;

/**
 * - `not_student` : compte inconnu, pas un élève, ou pas approuvé ;
 * - `bad_firstname` : prénom vide, ou autre chose qu'un prénom ;
 * - `already_private` : déjà dans une classe de l'école des cours particuliers ;
 * - `parent_is_student` : l'adresse donnée pour le parent est celle de l'élève (D11) ;
 * - `invitation_open` : une invitation ordinaire, encore ouverte, créerait un second compte ;
 * - `parents_full` : deux autres adresses de parents, donc pas de place au carnet (A3, D10) ;
 * - `student_email_*` : nouvelle adresse de l'élève refusée (celle du parent, prise, déjà la sienne).
 */
export type TransferRefusal =
	| RefusalReason
	| 'not_student'
	| 'bad_firstname'
	| 'already_private'
	| 'parent_is_student'
	| 'student_email_parent'
	| 'student_email_taken'
	| 'student_email_already'
	| 'invitation_open'
	| 'parents_full';

export type RequestTransferOutcome =
	Extract<SendOutcome, { ok: true }> | { ok: false; reason: TransferRefusal };

export type AcceptTransferOutcome =
	| { ok: true; childFirstname: string; studentId: string; classId: string; carnetSent: boolean }
	| { ok: false; reason: 'invalid' | 'server_error' };

// Constantes

const DAY_MS = 86_400_000;

const appliedSchema = z
	.object({
		invitation_id: z.string().uuid(),
		student_id: z.string().uuid(),
		class_id: z.string().uuid(),
		consent_id: z.string().uuid(),
		firstname: z.string(),
		parent_email: z.string(),
		student_email: z.string().nullable(),
		requested_at: z.string()
	})
	.nullable();
type AppliedTransfer = z.infer<typeof appliedSchema>;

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
): Promise<(PrivateLessonInvitation & { student_email: string | null }) | null> {
	const { data, error } = await service
		.from('private_lesson_invitations')
		.select(`${INVITATION_COLUMNS}, student_email`)
		.eq('transfer_student_id', studentId)
		.eq('school_id', schoolId)
		.is('used_at', null)
		.is('cancelled_at', null)
		.maybeSingle();
	if (error) throw new Error(`Demande de passage illisible : ${error.code ?? 'sans code'}`);
	return data;
}

/** Une invitation ordinaire ouverte pour cet enfant : son lien créerait un second compte. */
async function hasOrdinaryInvitation(
	service: Client,
	schoolId: string,
	parentEmail: string,
	firstname: string
): Promise<boolean> {
	const { data, error } = await service
		.from('private_lesson_invitations')
		.select('id')
		.eq('school_id', schoolId)
		.eq('parent_email', parentEmail)
		.ilike('firstname', firstname)
		.is('transfer_student_id', null)
		.is('used_at', null)
		.is('cancelled_at', null)
		.limit(1);
	if (error) throw new Error(`Invitations illisibles : ${error.code ?? 'sans code'}`);
	return (data ?? []).length > 0;
}

/** Deux AUTRES adresses de parents sont déjà actives : celle-ci n'aurait pas de carnet. */
async function areParentContactsFull(
	service: Client,
	studentId: string,
	parentEmail: string
): Promise<boolean> {
	const { data, error } = await service
		.from('parent_contacts')
		.select('email_hash')
		.eq('student_id', studentId)
		.in('status', ['pending', 'confirmed']);
	if (error) throw new Error(`Contacts illisibles : ${error.code ?? 'sans code'}`);
	const others = (data ?? []).filter((c) => c.email_hash !== hashParentEmail(parentEmail));
	return others.length >= MAX_ACTIVE_CONTACTS;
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
		className: string | null;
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
	if (student?.role !== 'student' || student.status !== 'approved') {
		return { ok: false, reason: 'not_student' };
	}
	// L'élève peut changer son prénom : il part dans un courriel signé du prof, donc mêmes
	// règles que l'invitation (ni adresse web, ni texte).
	const parsedName = childFirstnameSchema.safeParse(student.firstname ?? '');
	if (!parsedName.success) return { ok: false, reason: 'bad_firstname' };
	const firstname = parsedName.data;
	if (await isInPrivateLessons(service, studentId, input.school.id)) {
		return { ok: false, reason: 'already_private' };
	}
	// L'élève se donnerait l'accord lui-même.
	if (await isOwnMailbox(service, studentId, parentEmail)) {
		return { ok: false, reason: 'parent_is_student' };
	}
	if (await hasOrdinaryInvitation(service, input.school.id, parentEmail, firstname)) {
		return { ok: false, reason: 'invitation_open' };
	}
	if (await areParentContactsFull(service, studentId, parentEmail)) {
		return { ok: false, reason: 'parents_full' };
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
			className: input.className,
			transfer: { studentId, studentEmail },
			createdBy: input.createdBy
		},
		now
	);
}

/**
 * Avant le passage : la classe choisie est-elle encore proposable (sinon, classe neuve) ? L'adresse
 * du parent est-elle devenue celle de l'élève depuis la demande ? `null` : lien refusé.
 */
async function prepare(
	service: Client,
	tokenHash: string
): Promise<{ useTargetClass: boolean } | null> {
	const { data, error } = await service
		.from('private_lesson_invitations')
		.select('school_id, target_class_id, transfer_student_id, parent_email')
		.eq('token_hash', tokenHash)
		.is('used_at', null)
		.is('cancelled_at', null)
		.maybeSingle();
	if (error) throw new Error(`Demande illisible : ${error.code ?? 'sans code'}`);
	if (!data?.transfer_student_id) return null;
	if (await isOwnMailbox(service, data.transfer_student_id, data.parent_email)) {
		logger.warn(`[Élève ${data.transfer_student_id}] Adresse du parent devenue la sienne`);
		return null;
	}
	if (!data.target_class_id) return { useTargetClass: false };
	const classes = await listPrivateLessonClasses(service, data.school_id);
	return { useTargetClass: classes.some((c) => c.id === data.target_class_id) };
}

/** Réponse perdue : le passage a peut-être eu lieu. Le relire, pour finir (carnet, courriels). */
async function readApplied(service: Client, tokenHash: string): Promise<AppliedTransfer> {
	const { data: used, error } = await service
		.from('private_lesson_invitations')
		.select('id, student_id, class_id, firstname, parent_email, student_email, created_at')
		.eq('token_hash', tokenHash)
		.not('transfer_student_id', 'is', null)
		.not('used_at', 'is', null)
		.maybeSingle();
	if (error) throw new Error(`Relecture : ${error.code ?? 'sans code'}`);
	if (!used?.student_id || !used.class_id) return null;
	const { data: consent, error: consentError } = await service
		.from('parental_consents')
		.select('id')
		.eq('student_id', used.student_id)
		.eq('parent_email', used.parent_email)
		.eq('status', 'granted')
		.order('created_at', { ascending: false })
		.limit(1)
		.single();
	if (consentError) throw new Error(`Accord relu : ${consentError.code ?? 'sans code'}`);
	return {
		invitation_id: used.id,
		student_id: used.student_id,
		class_id: used.class_id,
		consent_id: consent.id,
		firstname: used.firstname,
		parent_email: used.parent_email,
		student_email: used.student_email,
		requested_at: used.created_at
	};
}

/** Une adresse de l'élève saisie sur sa fiche APRÈS la demande de passage l'emporte. */
async function hasNewerStudentEmail(
	service: Client,
	studentId: string,
	requestedAt: string
): Promise<boolean> {
	try {
		const { pendingExpiresAt } = await getStudentEmailState(service, studentId);
		if (!pendingExpiresAt) return false;
		const typedAt = Date.parse(pendingExpiresAt) - STUDENT_EMAIL_VALIDITY_DAYS * DAY_MS;
		return typedAt > Date.parse(requestedAt);
	} catch {
		// Illisible : ne rien écraser.
		return true;
	}
}

/** La transaction du passage. `null` : lien plus valable. */
async function apply(
	service: Client,
	input: { token: string; ip: string | null; userAgent: string | null },
	tokenHash: string,
	useTargetClass: boolean
): Promise<AppliedTransfer> {
	let failure: string;
	try {
		const { data, error } = await service.rpc('apply_private_lesson_transfer', {
			p_token: input.token,
			p_use_target_class: useTargetClass,
			p_ip: input.ip ?? undefined,
			p_user_agent: input.userAgent ?? undefined
		});
		const parsed = appliedSchema.safeParse(data);
		if (!error && parsed.success) return parsed.data;
		// Le code seul : le détail d'une erreur de contrainte cite la ligne (prénom, adresse).
		failure = error ? error.code || 'sans code' : 'réponse mal formée';
	} catch {
		failure = 'exception';
	}
	const done = await readApplied(service, tokenHash);
	if (!done) throw new Error(`Passage défait : ${failure}`);
	logger.warn(`[Invitation ${done.invitation_id}] Passage fait, réponse perdue : ${failure}`);
	return done;
}

/** Le parent donne son accord. Voir l'en-tête du fichier. */
export async function acceptTransfer(
	service: Client,
	senders: { done: TransferDoneSender; studentEmail: StudentEmailSender; loginId: LoginIdSender },
	input: { token: string; ip: string | null; userAgent: string | null }
): Promise<AcceptTransferOutcome> {
	const tokenHash = createHash('sha256').update(input.token).digest('hex');
	let applied: AppliedTransfer;
	try {
		const ready = await prepare(service, tokenHash);
		if (!ready) return { ok: false, reason: 'invalid' };
		applied = await apply(service, input, tokenHash, ready.useTargetClass);
	} catch (err) {
		logger.error(err instanceof Error ? err.message : 'Passage : exception');
		return { ok: false, reason: 'server_error' };
	}
	if (!applied) return { ok: false, reason: 'invalid' };

	const { firstname, invitation_id: invitationId, student_id: studentId } = applied;
	// Échec : l'élève garde sa connexion par adresse, la fiche propose « Créer un identifiant ».
	const login = await giveLoginId(service, { studentId, firstname });
	if (!login.ok) logger.warn(`[Élève ${studentId}] Sans identifiant : ${login.reason}`);
	// Sans adresse d'élève, « mot de passe oublié » écrirait à ce parent : ne pas lui dire l'identifiant.
	const loginIdForParent = login.ok && login.personalEmail ? login.loginId : null;
	const carnet = await openCarnet(service, applied.class_id, {
		id: applied.consent_id,
		student_id: studentId,
		parent_email: applied.parent_email
	});

	if (
		applied.student_email &&
		!(await hasNewerStudentEmail(service, studentId, applied.requested_at))
	) {
		await requestChildEmail(
			service,
			senders.studentEmail,
			{ id: invitationId, firstname },
			studentId,
			applied.student_email
		);
	}

	if (login.ok && login.created && login.personalEmail) {
		await sendLoginId(senders.loginId, studentId, login.personalEmail, {
			firstname,
			loginId: login.loginId
		});
	}

	let emailSent = false;
	try {
		const sent = await senders.done(applied.parent_email, {
			childFirstname: firstname,
			loginId: loginIdForParent,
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
