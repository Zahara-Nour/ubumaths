/**
 * Adresse personnelle d'un élève
 * ==============================
 *
 * Chantier `parcours-inscription` (docs/wip/parcours-inscription-progress.md), S4. Saisie par
 * le parent à la création d'un espace de cours particulier, ou par le prof (ou l'admin) sur la
 * fiche de l'élève ; jamais par l'élève (D6). Sans effet avant le clic du courriel envoyé à
 * cette adresse. Une fois confirmée, selon le compte :
 *
 * - **compte à identifiant** (`noelie042`) : l'adresse du compte reste fictive ; l'adresse
 *   confirmée vit dans `student_emails.email`. Elle ouvre la connexion EN PLUS de
 *   l'identifiant (D3, `resolveLoginEmail`) et reçoit « mot de passe oublié » (D4, D5,
 *   `findChildResetTarget`) ;
 * - **compte à vraie adresse** : elle REMPLACE celle du compte (`auth.users`, puis
 *   `profiles.email`), et la ligne disparaît. GoTrue fait le reste.
 *
 * Adresse mal tapée : un inconnu tient le lien. Un compte à identifiant doit donc taper son
 * identifiant pour confirmer (5 essais par lien) ; pour un compte à vraie adresse, l'ancienne est
 * prévenue du remplacement.
 *
 * La table n'est écrite qu'ici, en service role : l'appelant a DÉJÀ passé sa garde. Le jeton
 * n'existe en clair que dans le courriel ; la base garde son sha256. Aucune adresse au journal.
 */
import { createHash, randomBytes } from 'node:crypto';
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import type { EmailSendResult } from '#lib/server/email/brevo.ts';
import type { StudentEmailConfirmationData } from '#lib/email-templates/student-email-confirmation.ts';
import type { StudentEmailReplacedData } from '#lib/email-templates/student-email-replaced.ts';
import { isChildUser, PASSWORD_RESET } from '#lib/server/child-password.ts';
import { mailboxKey } from '#lib/server/rateLimiter.ts';
import {
	childLoginIdOf,
	isChildAccountEmail,
	normalizeLoginIdentifier
} from '#lib/utils/child-account.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

// Types

type Client = SupabaseClient<Database>;

export type StudentEmailSender = (
	to: string,
	data: StudentEmailConfirmationData
) => Promise<EmailSendResult>;

/** Prévient l'ancienne adresse d'un compte à vraie adresse. */
export type StudentEmailReplacedSender = (
	to: string,
	data: StudentEmailReplacedData
) => Promise<EmailSendResult>;

/** Ce que la fiche de l'élève montre : jamais l'empreinte du lien. */
export interface StudentEmailState {
	/** Adresse personnelle confirmée d'un compte à identifiant. */
	email: string | null;
	pendingEmail: string | null;
	pendingExpiresAt: string | null;
	/** Null : le courriel de confirmation n'est pas parti. */
	pendingSentAt: string | null;
	/** L'adresse en attente est celle d'un autre compte ou d'un parent : aucun lien actif. */
	pendingTaken: boolean;
	/** Trop d'identifiants faux sur la page du lien : il ne marche plus. */
	pendingBlocked: boolean;
}

/**
 * - `taken` : l'adresse est celle d'un autre compte ; `parent` : c'est celle d'un parent de
 *   l'élève ; `already` : c'est déjà la sienne.
 */
export type StudentEmailRefusal = 'taken' | 'parent' | 'already';

export type RequestStudentEmailOutcome =
	{ ok: true; emailSent: boolean } | { ok: false; reason: StudentEmailRefusal };

/**
 * - `login_id_required` : compte à identifiant, rien n'a été tapé (aucun essai compté) ;
 * - `wrong_login_id` : il reste des essais ; `blocked` : il n'en reste plus.
 */
export type ConfirmStudentEmailOutcome =
	| { ok: true; loginId: string | null }
	| {
			ok: false;
			reason: 'invalid' | 'server_error' | 'login_id_required' | 'wrong_login_id' | 'blocked';
	  };

// Constantes

/** Comme l'invitation de cours particulier. */
export const STUDENT_EMAIL_VALIDITY_DAYS = 7;
/** Une demande jamais confirmée est effacée 30 jours après son échéance. */
export const STUDENT_EMAIL_RETENTION_DAYS = 30;
/** Identifiants tapés par lien ; même borne dans la base (`student_emails_confirm_attempts`). */
export const STUDENT_EMAIL_MAX_ATTEMPTS = 5;
const DAY_MS = 86_400_000;

/** Aucune demande en cours. */
const NO_PENDING = {
	pending_email: null,
	token_hash: null,
	expires_at: null,
	email_sent_at: null,
	pending_taken: false,
	confirm_attempts: 0
} as const;

const logger = createServerLogger('server/student-email');

// Functions

function sha256Hex(value: string): string {
	return createHash('sha256').update(value).digest('hex');
}

/** Le code seul : le détail d'une erreur de contrainte cite la ligne, donc l'adresse. */
function failure(step: string, code: string | null | undefined): Error {
	return new Error(`${step} : ${code ?? 'sans code'}`);
}

/**
 * Adresse à donner à l'authentification pour ce qui a été tapé (déjà normalisé). Une adresse
 * personnelle confirmée → l'adresse fictive du compte ; tout le reste, inchangé. Panne :
 * inchangé aussi, l'identifiant et les vraies adresses marchent toujours.
 */
export async function resolveLoginEmail(
	createService: () => Client,
	email: string
): Promise<string> {
	if (isChildAccountEmail(email)) return email;
	try {
		const { data, error } = await createService().rpc('resolve_student_login_email', {
			p_email: email
		});
		if (!error) return data ?? email;
		logger.error('Adresse personnelle illisible :', error.code ?? 'sans code');
	} catch {
		logger.error('Adresse personnelle illisible : exception');
	}
	return email;
}

/** Même boîte aux lettres que celle d'un parent (`+tag` et points Gmail ignorés). */
export function isSameMailbox(a: string, b: string): boolean {
	return mailboxKey(a) === mailboxKey(b);
}

/** Adresses connues des parents de l'élève : consentement et carnet de liaison. */
async function parentEmails(service: Client, studentId: string): Promise<string[]> {
	const [consents, contacts] = await Promise.all([
		service.from('parental_consents').select('parent_email').eq('student_id', studentId),
		service.from('parent_contacts').select('email').eq('student_id', studentId)
	]);
	if (consents.error) throw failure('Adresses des parents', consents.error.code);
	if (contacts.error) throw failure('Contacts des parents', contacts.error.code);
	return [
		...(consents.data ?? []).map((row) => row.parent_email),
		...(contacts.data ?? []).map((row) => row.email)
	].filter((email): email is string => !!email);
}

async function isTaken(service: Client, email: string, studentId: string): Promise<boolean> {
	const { data, error } = await service.rpc('student_email_is_taken', {
		p_email: email,
		p_student_id: studentId
	});
	if (error || data === null) throw failure('Adresse prise', error?.code);
	return data;
}

async function readAccount(service: Client, studentId: string) {
	const { data, error } = await service.auth.admin.getUserById(studentId);
	if (error || !data.user) throw failure('Compte', error?.code);
	return data.user;
}

async function readProfileEmail(service: Client, studentId: string): Promise<string | null> {
	const { data, error } = await service
		.from('profiles')
		.select('email')
		.eq('id', studentId)
		.single();
	if (error) throw failure('Profil', error.code);
	return data.email?.toLowerCase() ?? null;
}

/** Écrit la demande en attente, à la place de la précédente ; l'adresse confirmée reste. */
async function savePending(
	service: Client,
	studentId: string,
	email: string,
	expiresAt: Date,
	link: { tokenHash: string } | { taken: true }
): Promise<void> {
	const { data, error } = await service
		.from('student_emails')
		.upsert(
			{
				student_id: studentId,
				pending_email: email,
				token_hash: 'tokenHash' in link ? link.tokenHash : null,
				pending_taken: 'taken' in link,
				confirm_attempts: 0,
				expires_at: expiresAt.toISOString(),
				email_sent_at: null
			},
			{ onConflict: 'student_id' }
		)
		.select('student_id');
	if (error || data?.length !== 1) throw failure('Demande non enregistrée', error?.code);
}

/** Le lien d'une adresse prise entre-temps meurt ; la fiche dit pourquoi. */
async function markPendingTaken(
	service: Client,
	studentId: string,
	tokenHash: string
): Promise<void> {
	const { error } = await service
		.from('student_emails')
		.update({ token_hash: null, pending_taken: true })
		.eq('student_id', studentId)
		.eq('token_hash', tokenHash)
		.select('student_id');
	if (error) logger.error(`[Élève ${studentId}] Adresse prise non notée : ${error.code}`);
}

/**
 * État pour la fiche de l'élève, en service role : `pending_taken` et ses voisines sont fermées
 * aux comptes connectés (l'élève, ou son parent par lui, apprendrait qu'une adresse a un compte).
 */
export async function getStudentEmailState(
	service: Client,
	studentId: string
): Promise<StudentEmailState> {
	const { data, error } = await service
		.from('student_emails')
		.select('email, pending_email, expires_at, email_sent_at, pending_taken, confirm_attempts')
		.eq('student_id', studentId)
		.maybeSingle();
	if (error) throw failure('Adresse de l’élève', error.code);
	return {
		email: data?.email ?? null,
		pendingEmail: data?.pending_email ?? null,
		pendingExpiresAt: data?.expires_at ?? null,
		pendingSentAt: data?.email_sent_at ?? null,
		pendingTaken: data?.pending_taken ?? false,
		pendingBlocked: (data?.confirm_attempts ?? 0) >= STUDENT_EMAIL_MAX_ATTEMPTS
	};
}

/**
 * L'adresse peut-elle devenir celle de l'élève ? `null` : oui. Sans écriture : sert aussi à
 * répondre au prof AVANT une demande de passage en cours particulier (`private-lessons/transfers.ts`).
 */
export async function checkStudentEmail(
	service: Client,
	studentId: string,
	email: string
): Promise<StudentEmailRefusal | null> {
	return emailRefusal(service, await readAccount(service, studentId), email);
}

async function emailRefusal(
	service: Client,
	user: Awaited<ReturnType<typeof readAccount>>,
	email: string
): Promise<StudentEmailRefusal | null> {
	const { email: confirmed } = await getStudentEmailState(service, user.id);
	const isAccountEmail =
		user.email?.toLowerCase() === email &&
		!!user.email_confirmed_at &&
		(await readProfileEmail(service, user.id)) === email;
	if (confirmed === email || isAccountEmail) return 'already';

	const parents = await parentEmails(service, user.id);
	if (parents.some((parent) => isSameMailbox(parent, email))) return 'parent';
	return (await isTaken(service, email, user.id)) ? 'taken' : null;
}

/** Une adresse de l'élève (compte ou adresse confirmée) est-elle dans cette boîte ? */
export async function isOwnMailbox(
	service: Client,
	studentId: string,
	email: string
): Promise<boolean> {
	const [user, state] = await Promise.all([
		readAccount(service, studentId),
		getStudentEmailState(service, studentId)
	]);
	return [user.email, state.email, state.pendingEmail].some(
		(own) => !!own && isSameMailbox(own, email)
	);
}

/**
 * Enregistre l'adresse en attente et envoie le lien de confirmation. Sert aussi à renvoyer :
 * l'ancien lien ne marche plus. Courriel refusé : la demande reste, à renvoyer.
 * `recordTaken` (saisie du parent, à qui l'on ne dit rien) : une adresse prise est gardée sans
 * lien, pour que la fiche le dise au prof.
 */
export async function requestStudentEmail(
	service: Client,
	send: StudentEmailSender,
	input: { studentId: string; firstname: string; email: string; recordTaken?: boolean },
	now: Date = new Date()
): Promise<RequestStudentEmailOutcome> {
	const { studentId, email } = input;
	const user = await readAccount(service, studentId);
	const expiresAt = new Date(now.getTime() + STUDENT_EMAIL_VALIDITY_DAYS * DAY_MS);
	const refusal = await emailRefusal(service, user, email);
	if (refusal) {
		if (refusal === 'taken' && input.recordTaken) {
			await savePending(service, studentId, email, expiresAt, { taken: true });
		}
		return { ok: false, reason: refusal };
	}

	const token = randomBytes(32).toString('base64url');
	const tokenHash = sha256Hex(token);
	await savePending(service, studentId, email, expiresAt, { tokenHash });

	const sent = await send(email, {
		firstname: input.firstname,
		hasLoginId: isChildUser(user),
		token,
		expiresAt
	});
	if (!sent.success) {
		logger.warn(`[Élève ${studentId}] Courriel de confirmation refusé`);
		return { ok: true, emailSent: false };
	}
	const { error: sentError } = await service
		.from('student_emails')
		.update({ email_sent_at: now.toISOString() })
		.eq('student_id', studentId)
		.eq('token_hash', tokenHash)
		.select('student_id');
	// Le courriel est parti : on ne le dit pas raté.
	if (sentError) logger.error(`[Élève ${studentId}] Envoi non noté : ${sentError.code}`);
	return { ok: true, emailSent: true };
}

/**
 * Un lien « mot de passe oublié » déjà parti ne doit pas survivre à un changement d'adresse.
 * Échec sans gravité : le lien échoit au bout d'une heure.
 */
async function dropResetToken(service: Client, studentId: string): Promise<void> {
	const { error } = await service.auth.admin.updateUserById(studentId, {
		app_metadata: { [PASSWORD_RESET]: null }
	});
	if (error) logger.warn(`[Élève ${studentId}] Ancien lien de mot de passe non effacé`);
}

/** Compte à identifiant : l'adresse en attente devient l'adresse personnelle, d'un seul coup. */
async function confirmAlias(
	service: Client,
	row: { student_id: string; pending_email: string },
	tokenHash: string,
	now: Date
): Promise<boolean> {
	const { data, error } = await service
		.from('student_emails')
		.update({ email: row.pending_email, confirmed_at: now.toISOString(), ...NO_PENDING })
		.eq('student_id', row.student_id)
		.eq('token_hash', tokenHash)
		.eq('pending_email', row.pending_email)
		.select('student_id');
	// 23505 : confirmée par un autre compte entre la vérification et l'écriture.
	if (error?.code === '23505') return false;
	if (error) throw failure('Confirmation', error.code);
	return data?.length === 1;
}

/**
 * Compte à vraie adresse : le lien est RÉSERVÉ d'abord (jeton retiré), pour qu'une adresse
 * remplacée entre-temps par le prof ne s'applique pas ; rendu si l'écriture échoue. Le profil
 * en échec remet l'ancienne adresse dans l'authentification : l'élève ne reste pas entre deux.
 */
async function replaceAccountEmail(
	service: Client,
	row: { student_id: string; pending_email: string },
	tokenHash: string,
	previousEmail: string | undefined
): Promise<boolean> {
	const { data: claimed, error: claimError } = await service
		.from('student_emails')
		.update({ token_hash: null })
		.eq('student_id', row.student_id)
		.eq('token_hash', tokenHash)
		.eq('pending_email', row.pending_email)
		.select('student_id');
	if (claimError) throw failure('Réservation', claimError.code);
	if (claimed?.length !== 1) return false;

	try {
		const { error: authError } = await service.auth.admin.updateUserById(row.student_id, {
			email: row.pending_email,
			email_confirm: true
		});
		if (authError) throw failure('Adresse du compte', authError.code);
		const { data: profile, error: profileError } = await service
			.from('profiles')
			.update({ email: row.pending_email })
			.eq('id', row.student_id)
			.select('id');
		if (profileError || profile?.length !== 1) {
			if (previousEmail) {
				const { error: undoError } = await service.auth.admin.updateUserById(row.student_id, {
					email: previousEmail,
					email_confirm: true
				});
				if (undoError) {
					logger.error(`[Élève ${row.student_id}] Ancienne adresse NON remise : ${undoError.code}`);
				}
			}
			throw failure('Profil', profileError?.code);
		}
	} catch (err) {
		const { error } = await service
			.from('student_emails')
			.update({ token_hash: tokenHash })
			.eq('student_id', row.student_id)
			.eq('pending_email', row.pending_email)
			.is('token_hash', null)
			.select('student_id');
		if (error) logger.error(`[Élève ${row.student_id}] Lien non rendu : ${error.code}`);
		throw err;
	}

	const { error: deleteError } = await service
		.from('student_emails')
		.delete()
		.eq('student_id', row.student_id)
		.is('token_hash', null)
		.select('student_id');
	// L'adresse est changée : la ligne restante partira à la purge.
	if (deleteError) logger.error(`[Élève ${row.student_id}] Demande non effacée`);
	return true;
}

/**
 * L'identifiant tapé est-il celui du compte ? L'essai est COMPTÉ avant d'être comparé, d'une
 * écriture gardée sur le compteur lu : des envois simultanés ne donnent pas d'essai gratuit.
 * Au dernier essai raté, le lien meurt. `null` : c'est le bon.
 */
async function checkLoginId(
	service: Client,
	row: { student_id: string; confirm_attempts: number },
	tokenHash: string,
	typed: string,
	accountEmail: string | undefined
): Promise<'login_id_required' | 'wrong_login_id' | 'blocked' | null> {
	const asEmail = normalizeLoginIdentifier(typed);
	if (!asEmail) return 'login_id_required';
	if (row.confirm_attempts >= STUDENT_EMAIL_MAX_ATTEMPTS) return 'blocked';

	const attempts = row.confirm_attempts + 1;
	const { data, error } = await service
		.from('student_emails')
		.update({ confirm_attempts: attempts })
		.eq('student_id', row.student_id)
		.eq('token_hash', tokenHash)
		.eq('confirm_attempts', row.confirm_attempts)
		.select('student_id');
	if (error) throw failure('Essai', error.code);
	if (data?.length !== 1) throw failure('Essai simultané', null);

	if (accountEmail && asEmail === accountEmail.toLowerCase()) return null;
	if (attempts < STUDENT_EMAIL_MAX_ATTEMPTS) return 'wrong_login_id';
	logger.warn(`[Élève ${row.student_id}] Adresse : trop d'identifiants faux, lien coupé`);
	return 'blocked';
}

/** L'ancienne adresse apprend le remplacement. Échec journalisé : le changement est fait. */
async function notifyPreviousEmail(
	service: Client,
	send: StudentEmailReplacedSender,
	studentId: string,
	previousEmail: string
): Promise<void> {
	try {
		const { data } = await service
			.from('profiles')
			.select('firstname')
			.eq('id', studentId)
			.maybeSingle();
		const sent = await send(previousEmail, { firstname: data?.firstname ?? '' });
		if (sent.success) return;
	} catch {
		// Même suite qu'un envoi refusé.
	}
	logger.error(`[Élève ${studentId}] Ancienne adresse non prévenue`);
}

/**
 * Bouton de la page du lien. Lien inconnu, expiré, remplacé, ou adresse prise entre-temps : même
 * refus, rien n'est révélé. `loginId` : ce que l'élève a tapé, exigé d'un compte à identifiant.
 */
export async function confirmStudentEmail(
	service: Client,
	notifyReplaced: StudentEmailReplacedSender,
	token: string,
	loginId = '',
	now: Date = new Date()
): Promise<ConfirmStudentEmailOutcome> {
	const tokenHash = sha256Hex(token);
	try {
		const { data: row, error } = await service
			.from('student_emails')
			.select('student_id, pending_email, confirm_attempts')
			.eq('token_hash', tokenHash)
			.gt('expires_at', now.toISOString())
			.maybeSingle();
		if (error) throw failure('Lecture du lien', error.code);
		if (!row?.pending_email) return { ok: false, reason: 'invalid' };
		const pending = { student_id: row.student_id, pending_email: row.pending_email };

		// L'identifiant d'abord : sans lui, rien d'autre n'est dit ni écrit.
		const user = await readAccount(service, row.student_id);
		const isChild = isChildUser(user);
		if (isChild) {
			const refusal = await checkLoginId(service, row, tokenHash, loginId, user.email);
			if (refusal) return { ok: false, reason: refusal };
		}

		if (await isTaken(service, pending.pending_email, pending.student_id)) {
			logger.warn(`[Élève ${row.student_id}] Adresse prise avant sa confirmation`);
			await markPendingTaken(service, row.student_id, tokenHash);
			return { ok: false, reason: 'invalid' };
		}
		// Un parent a pu donner cette adresse (carnet, consentement) depuis l'envoi.
		const parents = await parentEmails(service, row.student_id);
		if (parents.some((parent) => isSameMailbox(parent, pending.pending_email))) {
			logger.warn(`[Élève ${row.student_id}] Adresse devenue celle d'un parent`);
			await markPendingTaken(service, row.student_id, tokenHash);
			return { ok: false, reason: 'invalid' };
		}

		// Un remplacement coupé en route a déjà changé l'auth : l'ancienne est alors au profil.
		const previousEmail =
			user.email?.toLowerCase() === pending.pending_email
				? await readProfileEmail(service, row.student_id)
				: user.email;
		const done = isChild
			? await confirmAlias(service, pending, tokenHash, now)
			: await replaceAccountEmail(service, pending, tokenHash, user.email);
		if (!done) return { ok: false, reason: 'invalid' };

		if (isChild) await dropResetToken(service, row.student_id);
		else if (previousEmail && previousEmail !== pending.pending_email) {
			await notifyPreviousEmail(service, notifyReplaced, row.student_id, previousEmail);
		}
		return { ok: true, loginId: childLoginIdOf(user.email) };
	} catch (err) {
		logger.error('Confirmation :', err instanceof Error ? err.message : 'exception');
		return { ok: false, reason: 'server_error' };
	}
}

/**
 * Retire l'adresse de l'élève (confirmée et en attente). Un compte à vraie adresse garde la
 * sienne : seule la demande part. Rend `false` s'il n'y avait rien.
 */
export async function removeStudentEmail(service: Client, studentId: string): Promise<boolean> {
	const { data, error } = await service
		.from('student_emails')
		.delete()
		.eq('student_id', studentId)
		.select('student_id, email');
	if (error) throw failure('Retrait', error.code);
	if (!data?.length) return false;
	if (data[0].email) await dropResetToken(service, studentId);
	return true;
}

/** Annule la demande en attente ; l'adresse confirmée, s'il y en a une, reste. */
export async function cancelPendingStudentEmail(service: Client, studentId: string): Promise<void> {
	const kept = await service
		.from('student_emails')
		.update(NO_PENDING)
		.eq('student_id', studentId)
		.not('email', 'is', null)
		.select('student_id');
	if (kept.error) throw failure('Annulation', kept.error.code);
	if (kept.data?.length) return;
	const dropped = await service
		.from('student_emails')
		.delete()
		.eq('student_id', studentId)
		.is('email', null)
		.select('student_id');
	if (dropped.error) throw failure('Annulation', dropped.error.code);
}

/** Efface les demandes jamais confirmées, 30 jours après leur échéance. Rend leur nombre. */
export async function purgeStaleStudentEmails(
	service: Client,
	now: Date = new Date()
): Promise<number> {
	const cutoff = new Date(now.getTime() - STUDENT_EMAIL_RETENTION_DAYS * DAY_MS).toISOString();
	const dropped = await service
		.from('student_emails')
		.delete()
		.is('email', null)
		.lt('expires_at', cutoff)
		.select('student_id');
	if (dropped.error) throw failure('Purge des adresses', dropped.error.code);
	// Une adresse confirmée reste ; seule la nouvelle, jamais confirmée, part.
	const cleared = await service
		.from('student_emails')
		.update(NO_PENDING)
		.not('email', 'is', null)
		.lt('expires_at', cutoff)
		.select('student_id');
	if (cleared.error) throw failure('Purge des adresses', cleared.error.code);
	return (dropped.data?.length ?? 0) + (cleared.data?.length ?? 0);
}
