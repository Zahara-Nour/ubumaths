/**
 * Invitation de cours particulier : le parent crée l'espace de son enfant
 * =======================================================================
 *
 * Chantier `invitation-cours-particulier` (docs/wip/invitation-cours-particulier-progress.md),
 * PR 3. Page `/auth/register/invitation/[token]` : le parent choisit le mot de passe, accepte
 * les CGU et donne son consentement ; le serveur crée tout en service role, sans session.
 *
 * DÉROULÉ (phase 0, « Nominal ») :
 * 1. RÉSERVATION du lien : `claimed_at` posé par un `update` atomique gardé (encore valable,
 *    pas déjà réservé depuis moins de 5 min). Deux validations simultanées : une seule
 *    réserve, donc un seul compte.
 * 2. Compte de l'enfant (identifiant `prenom` + 3 chiffres, domaine fictif) : sans code de
 *    classe, le trigger `handle_new_user` le crée EN ATTENTE ; le serveur le complète
 *    (approuvé, école, niveau). Pourquoi pas un code de classe : la classe naît inscriptions
 *    fermées (phase 0), et le trigger n'inscrit que dans une classe ouverte.
 * 3. Classe choisie par l'admin (`target_class_id`, chantier `parcours-inscription`, D8), si
 *    elle est encore active ; sinon une classe nommée d'après l'identifiant (`JADE123`), de
 *    l'école de cours particuliers, du niveau de l'invitation, année en cours, inscriptions
 *    fermées. L'enfant y est inscrit.
 * 4. CGU notées ; demande au parent créée puis accordée par `grant_parental_consent`, avec
 *    l'IP et le navigateur de la requête (même preuve que le lien de consentement).
 * 5. Invitation « utilisée » (`used_at` + `student_id` + `class_id` ensemble), gardée sur
 *    NOTRE réservation et sur `cancelled_at is null` : une annulation passée entre-temps
 *    fait échouer la création.
 * 6. Carnet de liaison (D10) : activé dans la classe une fois l'invitation utilisée, jamais
 *    avant : un échec n'a rien changé pour les autres élèves d'un groupe, et le passage de nuit
 *    du carnet n'écrit pas au parent pour un compte orphelin. L'accord confirme l'adresse du
 *    parent, son lien est émis. Activation en échec : journalisée, le prof l'active à la main.
 * 7. Adresse de l'élève, si le parent l'a donnée (chantier `parcours-inscription`, S4) : la
 *    demande est enregistrée et le courriel de confirmation part à l'élève. Refusée (adresse déjà
 *    prise : la fiche le dit au prof) ou en panne : le compte reste, rien n'est dit au parent. Celle du parent lui-même est
 *    refusée AVANT toute création.
 * 8. UN courriel final au parent : identifiant, adresse de connexion, lien du carnet. Son échec
 *    n'annule rien ; le lien du carnet est alors révoqué et le passage de nuit en envoie un.
 *
 * ÉCHEC au milieu (phase 0, « Erreurs ») : tout est défait (classe neuve, compte — le profil, la
 * classe, les CGU et le consentement partent avec lui), la réservation est retirée, le lien
 * reste valable.
 *
 * L'adresse du parent ne quitte jamais le serveur : elle n'est ni rendue à la page ni écrite
 * au journal.
 */
import { createHash } from 'node:crypto';
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import type { EmailSendResult } from '#lib/server/email/brevo.ts';
import type { PrivateLessonWelcomeEmailData } from '#lib/email-templates/private-lesson-welcome.ts';
import {
	createChildAuthUser,
	createParentRequest,
	deleteChildAccount
} from '#lib/server/child-registration.ts';
import {
	enableClassCarnet,
	issueLinkForNewConsent,
	recordLinkDelivery,
	type GrantedConsent,
	type IssuedCarnetLink
} from '#lib/server/carnet/envois.ts';
import { createServerLogger } from '#lib/utils/logger.ts';
import { listPrivateLessonClasses } from '#lib/server/private-lessons/invitations.ts';
import {
	isSameMailbox,
	requestStudentEmail,
	type StudentEmailSender
} from '#lib/server/student-email.ts';
import { clearInvitationMark, INVITATION_MARK } from '#lib/server/private-lessons/orphans.ts';

// Types

type Client = SupabaseClient<Database>;

export type WelcomeEmailSender = (
	to: string,
	data: PrivateLessonWelcomeEmailData
) => Promise<EmailSendResult>;

export interface RedeemInput {
	/** Jeton en clair, tel que dans l'adresse de la page. */
	token: string;
	password: string;
	/** Adresse personnelle de l'élève, facultative. */
	studentEmail: string | null;
	termsVersion: string;
	/** Preuve du consentement : la requête reçue par le serveur. */
	ip: string | null;
	userAgent: string | null;
}

/**
 * - `invalid` : lien inconnu, expiré, annulé ou utilisé (aussi : annulé pendant la création) ;
 * - `in_use` : une autre validation de ce lien est en cours (moins de 5 min) ;
 * - `weak_password` : refusé par l'authentification ;
 * - `parent_email` : l'adresse donnée pour l'élève est celle du parent (rien n'est créé) ;
 * - `server_error` : échec en route (tout est défait, le lien reste valable).
 */
export type RedeemRefusal =
	'invalid' | 'in_use' | 'weak_password' | 'parent_email' | 'server_error';

export type RedeemOutcome =
	| {
			ok: true;
			loginId: string;
			childFirstname: string;
			studentId: string;
			classId: string;
			emailSent: boolean;
			/** Le courriel final portait le lien du carnet de liaison. */
			carnetSent: boolean;
	  }
	| { ok: false; reason: RedeemRefusal };

export interface RedeemOptions {
	now?: Date;
	/**
	 * Appelé juste avant de marquer l'invitation utilisée. Pour les tests seulement : y
	 * simuler une annulation par l'admin pendant la création. Jamais passé par la page.
	 */
	beforeFinalize?: () => Promise<void>;
}

interface ClaimedInvitation {
	id: string;
	school_id: string;
	firstname: string;
	parent_email: string;
	grade: string;
	target_class_id: string | null;
	class_name: string | null;
}

/** Ce qui a été créé, pour le défaire en cas d'échec. */
interface Created {
	userId?: string;
	/** Classe NEUVE seulement : une classe existante n'est jamais supprimée. */
	classId?: string;
}

interface CreatedSpace {
	loginId: string;
	studentId: string;
	classId: string;
}

// Constantes

/** Même fenêtre que `#lib/server/private-lessons/invitations.ts` (réservation de 5 min). */
const CLAIM_WINDOW_MS = 5 * 60_000;

const logger = createServerLogger('server/private-lessons/redeem');

// Functions

function sha256Hex(value: string): string {
	return createHash('sha256').update(value).digest('hex');
}

class RedeemStepError extends Error {
	constructor(
		step: string,
		readonly reason: RedeemRefusal = 'server_error',
		code?: string | null
	) {
		// Le code seul : le détail d'une erreur PostgREST peut citer la ligne (prénom, adresse).
		super(`${step} : ${code ?? 'sans code'}`);
	}
}

/**
 * Étape 1 : réserve le lien. `null` si aucune ligne ne l'est : on dit alors pourquoi
 * (réservé par une autre validation, ou plus valable).
 */
async function claim(
	service: Client,
	tokenHash: string,
	claimedAt: string,
	now: Date
): Promise<ClaimedInvitation | RedeemRefusal> {
	const staleBefore = new Date(now.getTime() - CLAIM_WINDOW_MS).toISOString();
	const { data, error } = await service
		.from('private_lesson_invitations')
		.update({ claimed_at: claimedAt })
		.eq('token_hash', tokenHash)
		// Un passage vise un compte existant : jamais un second compte (`transfers.ts`).
		.is('transfer_student_id', null)
		.is('used_at', null)
		.is('cancelled_at', null)
		.gt('expires_at', now.toISOString())
		.or(`claimed_at.is.null,claimed_at.lt.${staleBefore}`)
		.select('id, school_id, firstname, parent_email, grade, target_class_id, class_name');
	if (error) throw new RedeemStepError('Réservation', 'server_error', error.code);
	if (data && data.length === 1) return data[0];

	// Aucune ligne : réservée par une autre validation, ou plus valable.
	const { data: row, error: readError } = await service
		.from('private_lesson_invitations')
		.select('used_at, cancelled_at, expires_at, claimed_at')
		.eq('token_hash', tokenHash)
		.maybeSingle();
	if (readError) throw new RedeemStepError('Relecture', 'server_error', readError.code);
	const stillValid =
		row !== null &&
		row.used_at === null &&
		row.cancelled_at === null &&
		new Date(row.expires_at).getTime() > now.getTime();
	return stillValid && row.claimed_at !== null ? 'in_use' : 'invalid';
}

/** Retire NOTRE réservation : le lien redevient utilisable. Sans retrait, il se libère seul au bout de 5 min. */
async function release(service: Client, invitationId: string, claimedAt: string): Promise<void> {
	try {
		const { error } = await service
			.from('private_lesson_invitations')
			.update({ claimed_at: null })
			.eq('id', invitationId)
			.eq('claimed_at', claimedAt)
			.is('used_at', null)
			.select('id');
		if (error) logger.error(`[Invitation ${invitationId}] Réservation non retirée : ${error.code}`);
	} catch {
		logger.error(`[Invitation ${invitationId}] Réservation non retirée : exception`);
	}
}

/** Supprime la classe créée (adhésion et conversation de classe partent avec elle). */
async function deleteClass(service: Client, classId: string): Promise<boolean> {
	try {
		const { data, error } = await service.from('classes').delete().eq('id', classId).select('id');
		if (!error && data?.length === 1) return true;
		logger.error(`Classe ${classId} NON supprimée (à retirer) : ${error?.code ?? 'aucune ligne'}`);
	} catch {
		logger.error(`Classe ${classId} NON supprimée (à retirer) : exception`);
	}
	return false;
}

/**
 * Défait ce qui a été créé : la classe, puis le compte (profil, CGU, consentement partent
 * avec lui). Chaque suppression est tentée même si l'autre échoue. Rend `true` si tout est
 * défait.
 */
async function undo(service: Client, created: Created): Promise<boolean> {
	const classGone = created.classId ? await deleteClass(service, created.classId) : true;
	const accountGone = created.userId ? await deleteChildAccount(service, created.userId) : true;
	return classGone && accountGone;
}

/** Vrai si l'invitation est marquée utilisée par ce compte (relecture après une réponse perdue). */
async function usedBy(service: Client, invitationId: string, userId: string): Promise<boolean> {
	try {
		const { data } = await service
			.from('private_lesson_invitations')
			.select('used_at, student_id')
			.eq('id', invitationId)
			.maybeSingle();
		return Boolean(data?.used_at) && data?.student_id === userId;
	} catch {
		return false;
	}
}

/**
 * La classe choisie par l'admin, si elle est encore proposable (`listPrivateLessonClasses`).
 * Archivée depuis l'envoi : `null`, le parent n'est pas bloqué, l'enfant a une classe neuve.
 */
async function targetClass(service: Client, invitation: ClaimedInvitation): Promise<string | null> {
	if (!invitation.target_class_id) return null;
	const classes = await listPrivateLessonClasses(service, invitation.school_id);
	if (classes.some((c) => c.id === invitation.target_class_id)) return invitation.target_class_id;
	logger.warn(`[Invitation ${invitation.id}] Classe choisie indisponible : classe neuve`);
	return null;
}

/** Classe neuve au nom choisi par l'admin (« Jade 4e »), inscriptions fermées. */
async function createOwnClass(
	service: Client,
	invitation: ClaimedInvitation,
	loginId: string,
	schoolYearId: string,
	created: Created
): Promise<string> {
	const { data: joinCode, error: codeError } = await service.rpc('generate_join_code');
	if (codeError || !joinCode)
		throw new RedeemStepError('Code de classe', 'server_error', codeError?.code);

	const { data: cls, error: classError } = await service
		.from('classes')
		.insert({
			// Invitation d'avant `class_name` : l'identifiant, comme alors.
			name: invitation.class_name ?? loginId.toUpperCase(),
			school_id: invitation.school_id,
			grade: invitation.grade,
			join_code: joinCode,
			school_year_id: schoolYearId,
			is_active: true,
			registration_open: false
		})
		.select('id')
		.single();
	if (classError || !cls) throw new RedeemStepError('Classe', 'server_error', classError?.code);
	created.classId = cls.id;
	return cls.id;
}

/** Étapes 2 à 5, sur une invitation réservée. Toute erreur lève : l'appelant défait. */
async function createEverything(
	service: Client,
	invitation: ClaimedInvitation,
	input: RedeemInput,
	claimedAt: string,
	created: Created,
	options: RedeemOptions
): Promise<{ space: CreatedSpace; consent: GrantedConsent }> {
	// Année en cours de l'école : la classe y est rattachée (phase 0).
	const { data: year, error: yearError } = await service
		.rpc('current_school_year', { p_school_id: invitation.school_id })
		.maybeSingle();
	if (yearError) throw new RedeemStepError('Année scolaire', 'server_error', yearError.code);
	if (!year) throw new RedeemStepError('Année scolaire absente');

	// 2. Compte (profil en attente, complété ci-dessous)
	const account = await createChildAuthUser(service, {
		childFirstname: invitation.firstname,
		password: input.password,
		userMetadata: { firstname: invitation.firstname, lastname: '' },
		// Marque « en cours de création » : un compte resté marqué est un orphelin si
		// l'invitation n'est pas utilisée par lui (fonction tuée en route, `orphans.ts`).
		appMetadata: { [INVITATION_MARK]: invitation.id }
	});
	if (!account.ok) {
		throw new RedeemStepError(
			'Compte',
			account.reason === 'weak_password' ? 'weak_password' : 'server_error'
		);
	}
	created.userId = account.userId;
	const { userId, loginId } = account;

	const { data: profile, error: profileError } = await service
		.from('profiles')
		.update({
			firstname: invitation.firstname,
			lastname: '',
			status: 'approved',
			school_id: invitation.school_id,
			grade: invitation.grade
		})
		.eq('id', userId)
		.select('id');
	if (profileError || profile?.length !== 1) {
		throw new RedeemStepError('Profil', 'server_error', profileError?.code ?? 'aucune ligne');
	}

	// 3. Classe choisie par l'admin, ou classe neuve.
	const classId =
		(await targetClass(service, invitation)) ??
		(await createOwnClass(service, invitation, loginId, year.id, created));

	const { error: memberError } = await service
		.from('class_members')
		.insert({ class_id: classId, student_id: userId });
	if (memberError) throw new RedeemStepError('Adhésion', 'server_error', memberError.code);

	// 4. CGU, puis consentement (dernier : il retire le délai de grâce que les règles de
	// niveau et d'adhésion ont pu poser).
	const { error: termsError } = await service
		.from('terms_acceptances')
		.insert({ user_id: userId, terms_version: input.termsVersion });
	if (termsError) throw new RedeemStepError('CGU', 'server_error', termsError.code);

	const request = await createParentRequest(service, userId, invitation.parent_email);
	if (!request) throw new RedeemStepError('Demande au parent');

	const { data: grant, error: grantError } = await service.rpc('grant_parental_consent', {
		p_token: request.token,
		p_ip: input.ip ?? undefined,
		p_user_agent: input.userAgent ?? undefined
	});
	const granted =
		typeof grant === 'object' && grant !== null && 'success' in grant && grant.success === true;
	if (grantError || !granted) {
		throw new RedeemStepError('Consentement', 'server_error', grantError?.code ?? 'refusé');
	}
	const { data: consent, error: consentError } = await service
		.from('parental_consents')
		.select('id, student_id, parent_email')
		.eq('student_id', userId)
		.eq('status', 'granted')
		.single();
	if (consentError)
		throw new RedeemStepError('Consentement relu', 'server_error', consentError.code);
	const result = { space: { loginId, studentId: userId, classId }, consent };

	// 5. Invitation utilisée, sur NOTRE réservation, si personne ne l'a annulée entre-temps.
	await options.beforeFinalize?.();
	let usedError: string | null = null;
	let usedRows = 0;
	try {
		const { data: used, error } = await service
			.from('private_lesson_invitations')
			.update({
				used_at: (options.now ?? new Date()).toISOString(),
				student_id: userId,
				class_id: classId
			})
			.eq('id', invitation.id)
			.eq('claimed_at', claimedAt)
			.is('used_at', null)
			.is('cancelled_at', null)
			.select('id');
		usedError = error ? (error.code ?? 'sans code') : null;
		usedRows = used?.length ?? 0;
	} catch {
		usedError = 'exception';
	}
	if (usedError) {
		// Réponse perdue : l'écriture a peut-être eu lieu. Défaire un compte que l'invitation
		// désigne déjà effacerait l'invitation avec lui (cascade) : on relit d'abord.
		if (await usedBy(service, invitation.id, userId)) {
			return result;
		}
		throw new RedeemStepError('Utilisation', 'server_error', usedError);
	}
	if (usedRows !== 1) throw new RedeemStepError('Utilisation', 'invalid', 'annulée');

	return result;
}

/** Étape 6 : le carnet. Son échec n'annule rien (journalisé) : le courriel part sans le lien. */
export async function openCarnet(
	service: Client,
	classId: string,
	consent: GrantedConsent
): Promise<IssuedCarnetLink | null> {
	try {
		if (!(await enableClassCarnet(classId, service))) return null;
		return await issueLinkForNewConsent(consent, service);
	} catch (err) {
		logger.error(`Carnet non ouvert : ${err instanceof Error ? err.message : 'exception'}`);
		return null;
	}
}

/** Étape 7 : l'adresse de l'élève. Son échec n'annule rien et n'est pas dit au parent. */
export async function requestChildEmail(
	service: Client,
	send: StudentEmailSender,
	invitation: { id: string; firstname: string },
	studentId: string,
	email: string
): Promise<void> {
	try {
		const outcome = await requestStudentEmail(service, send, {
			studentId,
			firstname: invitation.firstname,
			email,
			recordTaken: true
		});
		if (!outcome.ok) {
			logger.warn(`[Invitation ${invitation.id}] Adresse de l’élève refusée : ${outcome.reason}`);
		}
	} catch (err) {
		logger.error(
			`[Invitation ${invitation.id}] Adresse de l’élève : ${err instanceof Error ? err.message : 'exception'}`
		);
	}
}

/** Crée l'espace de l'enfant à partir du lien. Voir l'en-tête du fichier. */
export async function redeemInvitation(
	service: Client,
	senders: { welcome: WelcomeEmailSender; studentEmail: StudentEmailSender },
	input: RedeemInput,
	options: RedeemOptions = {}
): Promise<RedeemOutcome> {
	const now = options.now ?? new Date();
	const claimedAt = now.toISOString();

	const claimed = await claim(service, sha256Hex(input.token), claimedAt, now);
	if (typeof claimed === 'string') return { ok: false, reason: claimed };

	if (input.studentEmail && isSameMailbox(input.studentEmail, claimed.parent_email)) {
		await release(service, claimed.id, claimedAt);
		return { ok: false, reason: 'parent_email' };
	}

	const created: Created = {};
	let result: { space: CreatedSpace; consent: GrantedConsent };
	try {
		result = await createEverything(service, claimed, input, claimedAt, created, options);
	} catch (err) {
		const reason = err instanceof RedeemStepError ? err.reason : 'server_error';
		logger.error(
			`[Invitation ${claimed.id}] Création défaite : ${err instanceof Error ? err.message : 'exception'}`
		);
		// Tout défait → le lien redevient utilisable. Défait en partie → la réservation reste
		// (5 min) : un compte prêt à l'emploi peut encore exister, à retirer à la main d'après
		// le journal ; retenter tout de suite en créerait un second.
		if (await undo(service, created)) {
			await release(service, claimed.id, claimedAt);
		} else {
			logger.error(
				`[Invitation ${claimed.id}] Défaite en partie (à retirer) : compte ${created.userId ?? '-'}, classe ${created.classId ?? '-'}`
			);
		}
		return { ok: false, reason };
	}

	const { space, consent } = result;
	const carnet = await openCarnet(service, space.classId, consent);

	if (input.studentEmail) {
		await requestChildEmail(
			service,
			senders.studentEmail,
			claimed,
			space.studentId,
			input.studentEmail
		);
	}

	// 8. Courriel final : son échec n'annule rien (l'écran a déjà l'identifiant).
	let emailSent = false;
	try {
		const sent = await senders.welcome(claimed.parent_email, {
			childFirstname: claimed.firstname,
			loginId: space.loginId,
			studentEmailGiven: input.studentEmail !== null,
			carnet: carnet && { token: carnet.token, expiresAt: carnet.expiresAt }
		});
		emailSent = sent.success;
		if (!sent.success) logger.warn(`[Invitation ${claimed.id}] Courriel final refusé`);
	} catch {
		logger.error(`[Invitation ${claimed.id}] Courriel final : exception`);
	}
	if (carnet) {
		try {
			await recordLinkDelivery(carnet, emailSent, service);
		} catch {
			logger.error(`[Invitation ${claimed.id}] Lien du carnet : suite non notée`);
		}
	}

	// Succès : la marque tombe. Un échec ici ne gêne pas : la tâche de nuit la retirera en
	// voyant l'invitation utilisée par ce compte.
	await clearInvitationMark(service, space.studentId);

	return {
		ok: true,
		childFirstname: claimed.firstname,
		emailSent,
		carnetSent: emailSent && carnet !== null,
		...space
	};
}
