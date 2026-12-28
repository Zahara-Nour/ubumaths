/**
 * Un identifiant pour l'élève déjà inscrit qui passe en cours particulier
 * ======================================================================
 *
 * Chantier `identifiant-cours-particulier` (docs/wip/identifiant-cours-particulier-progress.md).
 * L'élève s'était inscrit avec son adresse ; il se connecte ensuite AU CHOIX avec elle ou avec un
 * identifiant (`zoe042`), même mot de passe. Son compte devient un compte à identifiant comme les
 * autres : adresse fictive dans `auth.users` et `profiles`, vraie adresse rangée, déjà confirmée,
 * dans `student_emails` (voir `student-email.ts`).
 *
 * Ordre : l'adresse rangée d'abord (sans effet tant que le compte la porte), puis le compte, puis
 * le profil. À chaque étape l'élève peut se connecter par son adresse ; un échec défait. Rien n'est
 * défait sans relire le compte : un autre appel a pu réussir entre-temps.
 *
 * Client SERVICE : l'appelant a DÉJÀ passé sa garde. Aucune adresse au journal.
 */
import type { SupabaseClient, User } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import type { EmailSendResult } from '#lib/server/email/brevo.ts';
import type { LoginIdCreatedData } from '#lib/email-templates/login-id-created.ts';
import { isChildUser, RESET_TO_STUDENT_ONLY } from '#lib/server/child-password.ts';
import { takenLoginIds } from '#lib/server/child-registration.ts';
import { getStudentEmailState } from '#lib/server/student-email.ts';
import {
	childAccountEmail,
	childLoginBase,
	childLoginIdOf,
	pickChildLoginId
} from '#lib/utils/child-account.ts';
import { createServerLogger } from '#lib/utils/logger.ts';

// Types

type Client = SupabaseClient<Database>;

export type LoginIdSender = (to: string, data: LoginIdCreatedData) => Promise<EmailSendResult>;

/**
 * - `personalEmail` : adresse confirmée de l'élève ; null pour un compte qui avait déjà un
 *   identifiant et aucune adresse ;
 * - `unconfirmed` : l'adresse du compte n'a jamais été confirmée ;
 * - `invalid_firstname` : aucun identifiant ne se tire de ce prénom ;
 * - `email_unusable` : l'adresse ne peut pas être rangée (forme refusée, ou prise par un autre).
 */
export type GiveLoginIdOutcome =
	| { ok: true; loginId: string; personalEmail: string | null; created: boolean }
	| { ok: false; reason: 'unconfirmed' | 'invalid_firstname' | 'email_unusable' | 'server_error' };

// Constantes

/** Deux comptes du même prénom créés au même instant : quelques essais suffisent. */
const MAX_ATTEMPTS = 5;

const logger = createServerLogger('server/private-lessons/login-id');

// Functions

function failure(step: string, code: string | null | undefined): Error {
	return new Error(`${step} : ${code ?? 'sans code'}`);
}

async function readAccount(service: Client, studentId: string): Promise<User> {
	const { data, error } = await service.auth.admin.getUserById(studentId);
	if (error || !data.user) throw failure('Compte illisible', error?.code);
	return data.user;
}

/** Range l'adresse du compte comme adresse confirmée ; une demande en attente reste. */
async function storePersonalEmail(
	service: Client,
	studentId: string,
	email: string,
	confirmedAt: string
): Promise<'stored' | 'unusable'> {
	const { data, error } = await service
		.from('student_emails')
		.upsert(
			{ student_id: studentId, email, confirmed_at: confirmedAt },
			{ onConflict: 'student_id' }
		)
		.select('student_id');
	// 23514 : forme refusée par la table (apostrophe…) ; 23505 : confirmée par un autre élève.
	if (error?.code === '23514' || error?.code === '23505') return 'unusable';
	if (error || data?.length !== 1) throw failure('Adresse non rangée', error?.code);
	return 'stored';
}

/**
 * Défait `storePersonalEmail` : la ligne part, sauf s'il y a une demande en attente. Un compte
 * devenu « à identifiant » (autre appel) garde la sienne : c'est sa connexion par adresse.
 */
async function dropPersonalEmail(service: Client, studentId: string): Promise<void> {
	if (isChildUser(await readAccount(service, studentId))) return;
	const kept = await service
		.from('student_emails')
		.update({ email: null, confirmed_at: null })
		.eq('student_id', studentId)
		.not('pending_email', 'is', null)
		.select('student_id');
	const dropped = await service
		.from('student_emails')
		.delete()
		.eq('student_id', studentId)
		.is('pending_email', null)
		.select('student_id');
	const code = kept.error?.code ?? dropped.error?.code;
	// Sans gravité : le compte porte cette adresse, qui l'emporte à la connexion.
	if (code) logger.error(`[Élève ${studentId}] Adresse rangée non retirée : ${code}`);
}

/**
 * Donne un identifiant libre au compte. Réponse perdue ou erreur : le compte est RELU, lui seul
 * dit si l'écriture a eu lieu. Rend l'identifiant, ou `null` si rien n'a changé.
 */
async function renameAccount(
	service: Client,
	studentId: string,
	base: string
): Promise<string | null> {
	const taken = await takenLoginIds(service, base);
	if (!taken) return null;
	for (let attempt = 0; attempt < MAX_ATTEMPTS; attempt++) {
		const candidate = pickChildLoginId(base, taken);
		let code: string | undefined;
		try {
			const { error } = await service.auth.admin.updateUserById(studentId, {
				email: childAccountEmail(candidate),
				email_confirm: true,
				app_metadata: { child_account: true, [RESET_TO_STUDENT_ONLY]: true }
			});
			if (!error) return candidate;
			code = error.code;
		} catch {
			code = 'exception';
		}
		if (code === 'email_exists') {
			taken.add(candidate);
			continue;
		}
		logger.error(`[Élève ${studentId}] Identifiant : ${code ?? 'sans code'}`);
		const after = await readAccount(service, studentId);
		return isChildUser(after) ? childLoginIdOf(after.email) : null;
	}
	logger.error(`[Élève ${studentId}] Aucun identifiant libre après plusieurs essais`);
	return null;
}

async function saveProfileEmail(
	service: Client,
	studentId: string,
	email: string
): Promise<boolean> {
	const { data, error } = await service
		.from('profiles')
		.update({ email })
		.eq('id', studentId)
		.select('id');
	if (!error && data?.length === 1) return true;
	logger.error(`[Élève ${studentId}] Profil non mis à jour : ${error?.code ?? 'sans code'}`);
	return false;
}

/**
 * Le profil suit le COMPTE, relu après l'écriture : deux appels simultanés finissent d'accord.
 * Rend l'identifiant en vigueur, ou `null`.
 */
async function alignProfile(service: Client, studentId: string): Promise<string | null> {
	let account = await readAccount(service, studentId);
	for (let attempt = 0; attempt < MAX_ATTEMPTS; attempt++) {
		if (!isChildUser(account)) return null;
		const { email } = account;
		if (!(await saveProfileEmail(service, studentId, email))) return null;
		account = await readAccount(service, studentId);
		if (account.email === email) return childLoginIdOf(email);
	}
	return null;
}

/** Le compte reprend sa vraie adresse. Échec : l'élève garde ses deux connexions. */
async function restoreAccount(service: Client, studentId: string, email: string): Promise<void> {
	const { error } = await service.auth.admin.updateUserById(studentId, {
		email,
		email_confirm: true,
		app_metadata: { child_account: null, [RESET_TO_STUDENT_ONLY]: null }
	});
	if (error) {
		logger.error(`[Élève ${studentId}] Adresse du compte NON remise : ${error.code}`);
		return;
	}
	// L'écriture du profil a pu réussir, réponse perdue.
	await saveProfileEmail(service, studentId, email);
	await dropPersonalEmail(service, studentId);
}

/**
 * Donne un identifiant à l'élève. Sans effet s'il en a déjà un (le profil est remis d'accord si
 * un essai précédent s'était arrêté avant lui). Voir l'en-tête du fichier.
 */
export async function giveLoginId(
	service: Client,
	input: { studentId: string; firstname: string }
): Promise<GiveLoginIdOutcome> {
	const { studentId } = input;
	try {
		// `profiles.email` est modifiable par l'élève : seul le compte fait foi.
		const user = await readAccount(service, studentId);
		if (isChildUser(user)) {
			const loginId = await alignProfile(service, studentId);
			if (!loginId) return { ok: false, reason: 'server_error' };
			const { email } = await getStudentEmailState(service, studentId);
			// `personalEmail` rendu = identifiant dicible au parent : la marque d'abord.
			if (email && user.app_metadata?.[RESET_TO_STUDENT_ONLY] !== true) {
				const { error } = await service.auth.admin.updateUserById(studentId, {
					app_metadata: { [RESET_TO_STUDENT_ONLY]: true }
				});
				if (error) throw failure('Marque', error.code);
			}
			return { ok: true, loginId, personalEmail: email, created: false };
		}

		const email = user.email?.toLowerCase();
		// Jamais prouvée, elle deviendrait « confirmée » et recevrait « mot de passe oublié ».
		if (!email || !user.email_confirmed_at) return { ok: false, reason: 'unconfirmed' };
		const base = childLoginBase(input.firstname);
		if (!base) return { ok: false, reason: 'invalid_firstname' };

		const stored = await storePersonalEmail(service, studentId, email, user.email_confirmed_at);
		if (stored === 'unusable') return { ok: false, reason: 'email_unusable' };
		if (!(await renameAccount(service, studentId, base))) {
			await dropPersonalEmail(service, studentId);
			return { ok: false, reason: 'server_error' };
		}
		const loginId = await alignProfile(service, studentId);
		if (!loginId) {
			await restoreAccount(service, studentId, email);
			return { ok: false, reason: 'server_error' };
		}
		return { ok: true, loginId, personalEmail: email, created: true };
	} catch (err) {
		logger.error(
			`[Élève ${studentId}] ${err instanceof Error ? err.message : 'Identifiant : exception'}`
		);
		return { ok: false, reason: 'server_error' };
	}
}

/** Envoie l'identifiant à une adresse ; un échec est journalisé et rendu, jamais lancé. */
export async function sendLoginId(
	send: LoginIdSender,
	studentId: string,
	to: string,
	data: LoginIdCreatedData
): Promise<boolean> {
	try {
		if ((await send(to, data)).success) return true;
	} catch {
		// Même suite qu'un envoi refusé.
	}
	logger.warn(`[Élève ${studentId}] Courriel de l'identifiant non parti`);
	return false;
}

/**
 * Bouton de la fiche : prévient l'élève, et le parent dont l'accord est le plus récent (le parent
 * d'un cours particulier est toujours informé). `parent: null` : aucun parent connu.
 */
export async function announceLoginId(
	service: Client,
	send: LoginIdSender,
	input: { studentId: string; firstname: string; loginId: string; personalEmail: string }
): Promise<{ parent: boolean | null; student: boolean }> {
	const { studentId } = input;
	const data = { firstname: input.firstname, loginId: input.loginId };
	const { data: consent, error } = await service
		.from('parental_consents')
		.select('parent_email')
		.eq('student_id', studentId)
		.eq('status', 'granted')
		.order('created_at', { ascending: false })
		.limit(1)
		.maybeSingle();
	if (error) logger.error(`[Élève ${studentId}] Parent illisible : ${error.code}`);

	const [parent, student] = await Promise.all([
		consent ? sendLoginId(send, studentId, consent.parent_email, data) : error ? false : null,
		sendLoginId(send, studentId, input.personalEmail, data)
	]);
	return { parent, student };
}
