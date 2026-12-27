/**
 * Invitations de cours particulier : envoi, renvoi, annulation, purge
 * ===================================================================
 *
 * Chantier `invitation-cours-particulier` (docs/wip/invitation-cours-particulier-progress.md),
 * PR 2. La table `private_lesson_invitations` (PR 1) n'est écrite que par le serveur, en
 * service role : ces fonctions reçoivent le client service d'un appelant qui a DÉJÀ passé
 * sa garde (`requireAdmin` de la page admin, `verifyCronAuth` du cron de purge).
 *
 * - Le jeton n'existe en clair que dans le courriel ; la base garde son sha256.
 * - `email_sent_at` et `sent_count` ne bougent que si Brevo accepte le courriel : la liste
 *   ne dit jamais « envoyée » à tort (phase 0, « Erreurs »).
 * - « Renvoyer » pose une nouvelle empreinte : l'ancien lien ne marche plus.
 * - Décision 8 : une invitation finie (expirée, annulée, utilisée) est effacée 30 jours
 *   après sa fin.
 *
 * Lectures : colonnes nommées, jamais `select('*')` (l'empreinte n'est lisible que par le
 * service role ; un client connecté recevrait 42501).
 */
import { createHash, randomBytes } from 'node:crypto';
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import type { GradeCode } from '#lib/types/grades.ts';
import type { EmailSendResult } from '#lib/server/email/brevo.ts';
import type { PrivateLessonInvitationEmailData } from '#lib/email-templates/private-lesson-invitation.ts';
import { CLASS_NAME_MAX, defaultClassName } from '#lib/utils/private-lesson-class-name.ts';
import { childLoginIdOf } from '#lib/utils/child-account.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

// Types

type Client = SupabaseClient<Database>;

export type InvitationEmailSender = (
	to: string,
	data: PrivateLessonInvitationEmailData
) => Promise<EmailSendResult>;

/** Ce que la page admin montre d'une invitation : jamais l'empreinte du lien. */
export interface PrivateLessonInvitation {
	id: string;
	firstname: string;
	parent_email: string;
	grade: string;
	/** Classe existante choisie par l'admin ; null = une classe neuve au nom de l'enfant. */
	target_class_id: string | null;
	/** Nom de la classe neuve ; null = invitation d'avant ce champ. Serveur seul. */
	class_name: string | null;
	/** Passage d'un élève qui a déjà un compte ; null = l'invitation crée le compte. */
	transfer_student_id: string | null;
	expires_at: string;
	email_sent_at: string | null;
	sent_count: number;
	cancelled_at: string | null;
	claimed_at: string | null;
	used_at: string | null;
	created_at: string;
}

/** Une classe proposée dans « Inviter un élève ». */
export interface PrivateLessonClass {
	id: string;
	name: string;
	grade: string | null;
}

export interface PrivateLessonsSchool {
	id: string;
	name: string;
	/** Une année scolaire commencée (`current_school_year`) : sans elle, pas d'envoi. */
	hasSchoolYear: boolean;
}

export type SendOutcome =
	| { ok: true; invitation: PrivateLessonInvitation; emailSent: boolean }
	| { ok: false; reason: RefusalReason };

/**
 * - `ended` : utilisée ou annulée ; `in_use` : le parent crée le compte (réservation de moins
 *   de 5 min) ; `busy` : changée entre la lecture et l'écriture (autre clic) ; `cap` :
 *   5 courriels ; `duplicate` : une invitation ouverte existe pour cet enfant et cette adresse ;
 *   `class_unavailable` : classe choisie inconnue, archivée, d'une autre école, ou nommée
 *   d'après l'identifiant d'un de ses élèves ; `class_name_taken` : une classe active, ou une
 *   invitation ouverte, porte déjà ce nom.
 */
export type RefusalReason =
	| 'not_found'
	| 'ended'
	| 'in_use'
	| 'busy'
	| 'cap'
	| 'duplicate'
	| 'class_unavailable'
	| 'class_name_taken';

export type CancelOutcome =
	{ ok: true } | { ok: false; reason: Extract<RefusalReason, 'not_found' | 'ended' | 'in_use'> };

export interface PurgeReport {
	used: number;
	cancelled: number;
	expired: number;
}

// Constantes

/** Décision 2 : 7 jours. */
export const INVITATION_VALIDITY_DAYS = 7;
/** Décision 8 : effacée 30 jours après sa fin. */
export const INVITATION_RETENTION_DAYS = 30;
/** Même plafond que la contrainte `private_lesson_invitations_sent_count`. */
export const INVITATION_MAX_SENDS = 5;
/** Réservation du lien pendant la création du compte (PR 3) ; se périme au bout de 5 min. */
const CLAIM_WINDOW_MS = 5 * 60_000;
const DAY_MS = 86_400_000;

export const INVITATION_COLUMNS =
	'id, firstname, parent_email, grade, target_class_id, class_name, transfer_student_id, expires_at, email_sent_at, sent_count, cancelled_at, claimed_at, used_at, created_at';

const logger = createServerLogger('server/private-lessons/invitations');

// Functions

function sha256Hex(value: string): string {
	return createHash('sha256').update(value).digest('hex');
}

/** 32 octets au hasard, base64url : 43 caractères, dans les bornes de la lecture par lien. */
function newToken(): string {
	return randomBytes(32).toString('base64url');
}

function inDays(days: number, now: Date): string {
	return new Date(now.getTime() + days * DAY_MS).toISOString();
}

/** Réservation absente ou périmée : le parent n'est pas en train de créer le compte. */
function claimFreeFilter(now: Date): string {
	return `claimed_at.is.null,claimed_at.lt.${new Date(now.getTime() - CLAIM_WINDOW_MS).toISOString()}`;
}

/** Réservation de moins de 5 minutes : le parent est en train de créer le compte. */
function isClaimed(claimedAt: string | null, now: Date): boolean {
	return claimedAt !== null && new Date(claimedAt).getTime() > now.getTime() - CLAIM_WINDOW_MS;
}

/**
 * Pourquoi une écriture gardée n'a touché aucune ligne : relit l'invitation. `fallback` quand
 * rien ne l'explique (elle a changé entre-temps, un autre clic l'a renouvelée).
 */
async function explainNoRow(
	service: Client,
	id: string,
	schoolId: string,
	now: Date,
	fallback: 'busy' | 'ended'
): Promise<'not_found' | 'ended' | 'in_use' | 'busy'> {
	const { data, error } = await service
		.from('private_lesson_invitations')
		.select('used_at, cancelled_at, claimed_at')
		.eq('id', id)
		.eq('school_id', schoolId)
		.maybeSingle();
	if (error) throw new Error(`Invitation illisible : ${error.code ?? 'sans code'}`);
	if (!data) return 'not_found';
	if (data.used_at || data.cancelled_at) return 'ended';
	if (isClaimed(data.claimed_at, now)) return 'in_use';
	return fallback;
}

/**
 * L'école de cours particuliers (Akadada, réglage `is_private_lessons`), avec la présence
 * d'une année scolaire. Null si aucune école n'est réglée.
 */
export async function getPrivateLessonsSchool(
	client: Client
): Promise<PrivateLessonsSchool | null> {
	const { data: school, error: schoolError } = await client
		.from('schools')
		.select('id, name')
		.eq('is_private_lessons', true)
		.maybeSingle();
	if (schoolError)
		throw new Error(`École de cours particuliers illisible : ${schoolError.message}`);
	if (!school) return null;

	const { data: year, error: yearError } = await client
		.rpc('current_school_year', { p_school_id: school.id })
		.maybeSingle();
	if (yearError) throw new Error(`Année scolaire illisible : ${yearError.message}`);

	return { id: school.id, name: school.name, hasSchoolYear: year !== null };
}

/**
 * Les classes actives de l'école où l'élève invité peut entrer (D8). Client SERVICE : la RLS
 * masquerait le salon ou les élèves sans erreur, et la règle ci-dessous passerait à tort.
 *
 * Écartée : une classe nommée d'après l'identifiant de connexion d'un de ses élèves
 * (`JADE123`, classe née d'une invitation). Un camarade y lirait cet identifiant, dans le nom
 * de la classe ou dans celui de son salon, que renommer la classe ne change pas.
 */
export async function listPrivateLessonClasses(
	service: Client,
	schoolId: string
): Promise<PrivateLessonClass[]> {
	const { data, error } = await service
		.from('classes')
		.select(
			'id, name, grade, conversations(name), class_members(profiles!class_members_student_id_fkey(email))'
		)
		.eq('school_id', schoolId)
		.eq('is_active', true)
		.order('name');
	if (error) throw new Error(`Classes illisibles : ${error.code ?? 'sans code'}`);
	return (data ?? [])
		.filter((cls) => {
			const words = [cls.name, ...cls.conversations.map((c) => c.name ?? '')].flatMap((name) =>
				name.toLowerCase().split(/\s+/)
			);
			return !cls.class_members.some((m) => {
				const loginId = childLoginIdOf(m.profiles?.email);
				return loginId !== null && words.includes(loginId);
			});
		})
		.map(({ id, name, grade }) => ({ id, name, grade }));
}

/** Noms déjà pris dans l'école : classes actives, et classes neuves des invitations ouvertes. */
async function takenClassNames(service: Client, schoolId: string): Promise<Set<string>> {
	const [classes, invitations] = await Promise.all([
		service.from('classes').select('name').eq('school_id', schoolId).eq('is_active', true),
		service
			.from('private_lesson_invitations')
			.select('class_name')
			.eq('school_id', schoolId)
			.is('target_class_id', null)
			.is('used_at', null)
			.is('cancelled_at', null)
			.not('class_name', 'is', null)
	]);
	const error = classes.error ?? invitations.error;
	if (error) throw new Error(`Noms de classes illisibles : ${error.code ?? 'sans code'}`);
	return new Set(
		[
			...(classes.data ?? []).map((c) => c.name),
			...(invitations.data ?? []).map((i) => i.class_name ?? '')
		].map(nameKey)
	);
}

/** Deux noms qui se lisent pareil : casse, espaces et façon d'écrire les accents ignorés. */
function nameKey(name: string): string {
	return name.normalize('NFC').trim().replace(/\s+/g, ' ').toLocaleLowerCase('fr');
}

/**
 * Le nom de la classe neuve, ou `null` s'il est pris (l'admin ajoute un repère). Un groupe
 * choisi : nom de secours, numéroté au besoin (« Jade 4e 2 »), si ce groupe disparaît.
 */
async function resolveClassName(
	service: Client,
	input: {
		school: { id: string };
		firstname: string;
		grade: GradeCode;
		targetClassId: string | null;
		className: string | null;
	}
): Promise<string | null> {
	const taken = await takenClassNames(service, input.school.id);
	const base = defaultClassName(input.firstname, input.grade)
		.slice(0, CLASS_NAME_MAX - 4)
		.trim();
	if (input.targetClassId === null) {
		const name = input.className ?? base;
		return taken.has(nameKey(name)) ? null : name;
	}
	let name = base;
	for (let n = 2; taken.has(nameKey(name)); n++) name = `${base} ${n}`;
	return name;
}

/**
 * Invitations encore ouvertes de l'école : ni utilisées ni annulées. Une expirée reste
 * jusqu'à sa purge et peut être renvoyée (décision 8). Client SERVICE, après la garde admin :
 * `class_name` n'est ouverte à aucun compte connecté.
 */
export async function listOpenInvitations(
	service: Client,
	schoolId: string
): Promise<PrivateLessonInvitation[]> {
	const { data, error } = await service
		.from('private_lesson_invitations')
		.select(INVITATION_COLUMNS)
		.eq('school_id', schoolId)
		.is('used_at', null)
		.is('cancelled_at', null)
		.order('created_at', { ascending: false })
		.limit(200);
	if (error) throw new Error(`Invitations illisibles : ${error.message}`);
	return data ?? [];
}

/**
 * Envoie le courriel du lien ACTUEL, puis note l'envoi si Brevo l'accepte. L'empreinte et
 * le compteur lus servent de garde : un renvoi concurrent ne se fait pas écraser.
 */
async function sendAndRecord(
	service: Client,
	send: InvitationEmailSender,
	invitation: PrivateLessonInvitation,
	token: string,
	schoolName: string
): Promise<SendOutcome> {
	const result = await send(invitation.parent_email, {
		childFirstname: invitation.firstname,
		schoolName,
		isTransfer: invitation.transfer_student_id !== null,
		token,
		expiresAt: new Date(invitation.expires_at)
	});
	if (!result.success) {
		logger.warn(`[Invitation ${invitation.id}] Courriel refusé : ${result.error ?? 'sans motif'}`);
		return { ok: true, invitation, emailSent: false };
	}

	const { data, error } = await service
		.from('private_lesson_invitations')
		.update({ email_sent_at: new Date().toISOString(), sent_count: invitation.sent_count + 1 })
		.eq('id', invitation.id)
		.eq('token_hash', sha256Hex(token))
		.eq('sent_count', invitation.sent_count)
		.select(INVITATION_COLUMNS);
	if (error || !data || data.length === 0) {
		// Le courriel est parti : on ne le dit pas raté. Seule la liste reste en retard.
		// Le code seul : le détail d'une erreur de contrainte cite la ligne (prénom, adresse).
		logger.error(`[Invitation ${invitation.id}] Envoi non noté : ${error?.code ?? 'aucune ligne'}`);
		return { ok: true, invitation, emailSent: true };
	}
	return { ok: true, invitation: data[0], emailSent: true };
}

/** « Envoyer l'invitation » : nouvelle ligne, puis le courriel. */
export async function createInvitation(
	service: Client,
	send: InvitationEmailSender,
	input: {
		school: { id: string; name: string };
		firstname: string;
		parentEmail: string;
		grade: GradeCode;
		/** null = une classe neuve au nom de l'enfant. */
		targetClassId: string | null;
		/** Nom de la classe neuve ; null = « Jade 4e ». Sans effet si une classe est choisie. */
		className: string | null;
		/** Passage d'un compte existant (`transfers.ts` a vérifié l'élève et l'adresse). */
		transfer?: { studentId: string; studentEmail: string | null };
		createdBy: string;
	},
	now: Date = new Date()
): Promise<SendOutcome> {
	if (input.targetClassId !== null) {
		const classes = await listPrivateLessonClasses(service, input.school.id);
		if (!classes.some((c) => c.id === input.targetClassId)) {
			return { ok: false, reason: 'class_unavailable' };
		}
	}

	// Une seule invitation ouverte par enfant et par adresse : la suivante se fait par
	// « Renvoyer » (plafond de 5 courriels), jamais par une nouvelle ligne.
	// Un passage : une seule par élève, quelle que soit l'adresse.
	const openInvitations = service
		.from('private_lesson_invitations')
		.select('id')
		.eq('school_id', input.school.id)
		.is('used_at', null)
		.is('cancelled_at', null)
		.limit(1);
	const { data: open, error: openError } = await (input.transfer
		? openInvitations.eq('transfer_student_id', input.transfer.studentId)
		: openInvitations.eq('parent_email', input.parentEmail).ilike('firstname', input.firstname));
	if (openError) throw new Error(`Invitations illisibles : ${openError.code ?? 'sans code'}`);
	if (open && open.length > 0) return { ok: false, reason: 'duplicate' };

	const className = await resolveClassName(service, input);
	if (className === null) return { ok: false, reason: 'class_name_taken' };

	const token = newToken();
	const { data, error } = await service
		.from('private_lesson_invitations')
		.insert({
			school_id: input.school.id,
			firstname: input.firstname,
			parent_email: input.parentEmail,
			grade: input.grade,
			target_class_id: input.targetClassId,
			class_name: className,
			transfer_student_id: input.transfer?.studentId ?? null,
			student_email: input.transfer?.studentEmail ?? null,
			token_hash: sha256Hex(token),
			expires_at: inDays(INVITATION_VALIDITY_DAYS, now),
			created_by: input.createdBy
		})
		.select(INVITATION_COLUMNS)
		.single();
	// Deux demandes simultanées pour le même élève (`idx_private_lesson_invitations_one_transfer`).
	if (error?.code === '23505' && input.transfer) return { ok: false, reason: 'duplicate' };
	if (error || !data) throw new Error(`Invitation non créée : ${error?.code ?? 'aucune ligne'}`);

	return sendAndRecord(service, send, data, token, input.school.name);
}

/**
 * « Renvoyer » : nouveau lien de 7 jours, l'ancien ne marche plus ; l'envoi n'est compté
 * que si le courriel part. Refusé si l'invitation a servi ou été annulée, si le parent est
 * en train de créer le compte, ou après 5 courriels.
 */
export async function resendInvitation(
	service: Client,
	send: InvitationEmailSender,
	input: { id: string; school: { id: string; name: string } },
	now: Date = new Date()
): Promise<SendOutcome> {
	// L'empreinte n'est lue qu'ici, en service role, pour garder l'écriture : jamais rendue.
	const { data: current, error: readError } = await service
		.from('private_lesson_invitations')
		.select(`${INVITATION_COLUMNS}, token_hash`)
		.eq('id', input.id)
		.eq('school_id', input.school.id)
		.maybeSingle();
	if (readError) throw new Error(`Invitation illisible : ${readError.message}`);
	if (!current) return { ok: false, reason: 'not_found' };
	if (current.used_at || current.cancelled_at) return { ok: false, reason: 'ended' };
	if (isClaimed(current.claimed_at, now)) return { ok: false, reason: 'in_use' };
	if (current.sent_count >= INVITATION_MAX_SENDS) return { ok: false, reason: 'cap' };

	const token = newToken();
	const { data, error } = await service
		.from('private_lesson_invitations')
		.update({
			token_hash: sha256Hex(token),
			expires_at: inDays(INVITATION_VALIDITY_DAYS, now),
			email_sent_at: null
		})
		.eq('id', current.id)
		// Deux « Renvoyer » simultanés : un seul trouve encore l'empreinte qu'il a lue.
		.eq('token_hash', current.token_hash)
		.eq('sent_count', current.sent_count)
		.is('used_at', null)
		.is('cancelled_at', null)
		.or(claimFreeFilter(now))
		.select(INVITATION_COLUMNS);
	if (error) throw new Error(`Invitation non renouvelée : ${error.message}`);
	// Changée entre la lecture et l'écriture : dire pourquoi (utilisée, réservée, autre clic).
	if (!data || data.length === 0) {
		return {
			ok: false,
			reason: await explainNoRow(service, current.id, input.school.id, now, 'busy')
		};
	}

	return sendAndRecord(service, send, data[0], token, input.school.name);
}

/**
 * « Annuler » : le lien ne marche plus ; l'invitation quitte la liste. Refusé pendant une
 * réservation de moins de 5 min : la création du compte échouerait à sa dernière étape.
 */
export async function cancelInvitation(
	service: Client,
	input: { id: string; schoolId: string },
	now: Date = new Date()
): Promise<CancelOutcome> {
	const { data, error } = await service
		.from('private_lesson_invitations')
		// Passage : l'adresse de l'élève ne sert plus, elle part tout de suite.
		.update({ cancelled_at: now.toISOString(), student_email: null })
		.eq('id', input.id)
		.eq('school_id', input.schoolId)
		.is('used_at', null)
		.is('cancelled_at', null)
		.or(claimFreeFilter(now))
		.select('id');
	if (error) throw new Error(`Invitation non annulée : ${error.message}`);
	if (data && data.length > 0) return { ok: true };

	// Zéro ligne : inconnue, déjà finie, ou réservée par le parent.
	const reason = await explainNoRow(service, input.id, input.schoolId, now, 'ended');
	return { ok: false, reason: reason === 'busy' ? 'ended' : reason };
}

/**
 * Décision 8 : efface les invitations finies depuis plus de 30 jours. La fin est la date
 * d'utilisation, d'annulation, ou à défaut d'expiration. Une invitation en cours n'est
 * jamais touchée (son échéance est dans le futur, ou passée depuis moins de 30 jours).
 */
export async function purgeEndedInvitations(
	service: Client,
	now: Date = new Date()
): Promise<PurgeReport> {
	const cutoff = new Date(now.getTime() - INVITATION_RETENTION_DAYS * DAY_MS).toISOString();
	const table = () => service.from('private_lesson_invitations');

	const used = await table().delete().lt('used_at', cutoff).select('id');
	if (used.error) throw new Error(`Purge des utilisées : ${used.error.message}`);

	const cancelled = await table().delete().lt('cancelled_at', cutoff).select('id');
	if (cancelled.error) throw new Error(`Purge des annulées : ${cancelled.error.message}`);

	const expired = await table()
		.delete()
		.is('used_at', null)
		.is('cancelled_at', null)
		.lt('expires_at', cutoff)
		.select('id');
	if (expired.error) throw new Error(`Purge des expirées : ${expired.error.message}`);

	return {
		used: used.data?.length ?? 0,
		cancelled: cancelled.data?.length ?? 0,
		expired: expired.data?.length ?? 0
	};
}
