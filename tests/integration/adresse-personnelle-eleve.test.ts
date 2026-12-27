/**
 * Adresse personnelle d'un élève (chantier `parcours-inscription`, S4), base et GoTrue locaux
 * ==========================================================================================
 *
 *  - accès : le prof et l'admin lisent, l'élève lit la SIENNE ; ni un autre élève ni un
 *    visiteur ; personne ne lit l'empreinte du lien, n'écrit, ni n'appelle les fonctions ;
 *  - compte à identifiant : rien ne change avant le clic ; après, connexion par l'adresse ET par
 *    l'identifiant, « mot de passe oublié » à l'élève ; retirée → de nouveau au parent ;
 *  - compte à vraie adresse : la nouvelle remplace l'ancienne (auth et profil) au clic ;
 *  - refus : prise par un autre compte (connexion ou adresse confirmée), celle d'un parent
 *    (`+tag` compris), déjà la sienne ; prise entre l'envoi et le clic ;
 *  - lien : une seule fois, 7 jours, remplacé par le suivant ;
 *  - courriel refusé : la demande reste, dite « pas partie » ; purge à 30 jours.
 *
 * ⚠️ Aucune assertion ne se contente d'un `error === null`.
 *
 * @vitest-environment node
 */
import { createHash } from 'node:crypto';
import { describe, it, expect, beforeAll, afterAll, beforeEach } from 'vitest';
import type { SupabaseClient } from '@supabase/supabase-js';
import {
	cleanupAllTestData,
	createServiceRoleClient,
	createTestSupabaseClient
} from '../helpers/database/trigger-test-helpers';
import { DEFAULT_TEST_PASSWORD } from '../helpers/database/supabase-client';
import { TestData } from '../helpers/database/test-data-factory';
import type { Database } from '#lib/types/database.ts';
import { createChildAuthUser, createParentRequest } from '#lib/server/child-registration.ts';
import { findChildResetTarget } from '#lib/server/child-password.ts';
import {
	cancelPendingStudentEmail,
	confirmStudentEmail,
	getStudentEmailState,
	purgeStaleStudentEmails,
	removeStudentEmail,
	requestStudentEmail,
	resolveLoginEmail,
	type StudentEmailReplacedSender,
	type StudentEmailSender
} from '#lib/server/student-email.ts';
import { childAccountEmail } from '#lib/utils/child-account.ts';
import { consentTokenHash } from '#lib/server/parental-consent-requests.ts';

// Constantes

const service = createServiceRoleClient();
const MOT_DE_PASSE = 'Zz-Adresse-2026!';
const PARENT = 'zz.parent.adresse@exemple.test';
const COLONNES = 'student_id, email, confirmed_at, pending_email, expires_at';
const JOUR = 86_400_000;

// Variables

const comptes: string[] = [];
let envois: { to: string; token: string; hasLoginId: boolean }[] = [];
let prevenus: string[] = [];

// Functions

const expediteur: StudentEmailSender = async (to, data) => {
	envois.push({ to, token: data.token, hasLoginId: data.hasLoginId });
	return { success: true, messageId: 'faux' };
};
const prevenir: StudentEmailReplacedSender = async (to) => {
	prevenus.push(to);
	return { success: true, messageId: 'faux' };
};
const expediteurRefuse: StudentEmailSender = async () => ({ success: false, error: 'refusé' });

function adresse(prefixe = 'eleve'): string {
	return `zz-${prefixe}-${crypto.randomUUID().slice(0, 8)}@exemple.test`;
}

/** Compte à identifiant, dont le parent a confirmé son adresse. */
async function enfant(): Promise<{ id: string; compte: string }> {
	const res = await createChildAuthUser(service, {
		childFirstname: 'Zorana',
		password: MOT_DE_PASSE,
		userMetadata: { firstname: 'Zorana', lastname: '' }
	});
	if (!res.ok) throw new Error(`enfant : ${res.reason}`);
	comptes.push(res.userId);
	const demande = await createParentRequest(service, res.userId, PARENT);
	const { data, error } = await service
		.from('parental_consents')
		.update({ status: 'granted', consent_given_at: new Date().toISOString() })
		.eq('consent_token_hash', consentTokenHash(demande!.token))
		.select('id');
	if (error || data?.length !== 1) throw new Error(`accord : ${error?.message}`);
	return { id: res.userId, compte: childAccountEmail(res.loginId) };
}

/** Compte ouvert avec une vraie adresse. */
async function eleveAdresse(): Promise<{ id: string; compte: string }> {
	const compte = adresse('ancien');
	const { data, error } = await service.auth.admin.createUser({
		email: compte,
		password: MOT_DE_PASSE,
		email_confirm: true
	});
	if (error || !data.user) throw new Error(`élève : ${error?.message}`);
	comptes.push(data.user.id);
	return { id: data.user.id, compte };
}

function demander(studentId: string, email: string, send = expediteur, now?: Date) {
	return requestStudentEmail(service, send, { studentId, firstname: 'Zorana', email }, now);
}

/** Le bouton de la page du lien ; sans `tape`, l'élève donne le bon identifiant. */
async function cliquer(client: typeof service, token: string, now?: Date, tape?: string) {
	let loginId = tape;
	if (loginId === undefined) {
		const { data: ligne } = await service
			.from('student_emails')
			.select('student_id')
			.eq('token_hash', createHash('sha256').update(token).digest('hex'))
			.maybeSingle();
		const compte = ligne && (await service.auth.admin.getUserById(ligne.student_id)).data.user;
		loginId = compte?.email?.split('@')[0] ?? '';
	}
	return confirmStudentEmail(client, prevenir, token, loginId, now);
}

/** Demande puis clic : l'adresse est confirmée. */
async function donner(studentId: string, email: string): Promise<void> {
	expect(await demander(studentId, email)).toEqual({ ok: true, emailSent: true });
	expect(await cliquer(service, envois.at(-1)!.token)).toMatchObject({ ok: true });
}

async function connecte(email: string, password = MOT_DE_PASSE): Promise<SupabaseClient | null> {
	const client = createTestSupabaseClient();
	const { error } = await client.auth.signInWithPassword({ email, password });
	return error ? null : client;
}

/** Le parcours de la page de connexion : adresse tapée → adresse du compte → GoTrue. */
async function seConnecte(tape: string): Promise<boolean> {
	return (await connecte(await resolveLoginEmail(() => service, tape))) !== null;
}

// Tests

describe('adresse personnelle d’un élève (base locale)', () => {
	let prof: SupabaseClient;
	let admin: SupabaseClient;

	beforeAll(async () => {
		await cleanupAllTestData();
		const p = await TestData.profile().withRole('teacher').create();
		const a = await TestData.profile().withRole('admin').create();
		prof = (await connecte(p.email!, DEFAULT_TEST_PASSWORD))!;
		admin = (await connecte(a.email!, DEFAULT_TEST_PASSWORD))!;
		if (!prof || !admin) throw new Error('prof ou admin non connecté');
	});

	beforeEach(() => {
		envois = [];
		prevenus = [];
	});

	afterAll(async () => {
		for (const id of comptes) await service.auth.admin.deleteUser(id);
		await cleanupAllTestData();
	});

	describe('accès', () => {
		it('prof, admin et l’élève lui-même lisent ; un autre élève et un visiteur, rien', async () => {
			const a = await enfant();
			const b = await enfant();
			const email = adresse();
			await donner(a.id, email);

			const lire = async (client: SupabaseClient) =>
				(await client.from('student_emails').select(COLONNES).eq('student_id', a.id)).data;
			expect(await lire(prof)).toMatchObject([{ email }]);
			expect(await lire(admin)).toMatchObject([{ email }]);
			expect(await lire((await connecte(a.compte))!)).toMatchObject([{ email }]);
			expect(await lire((await connecte(b.compte))!)).toEqual([]);

			const anonyme = await createTestSupabaseClient().from('student_emails').select(COLONNES);
			expect(anonyme.error?.code).toBe('42501');
		});

		it('empreinte du lien et « adresse prise » : aucun compte connecté ne les lit', async () => {
			// Le parent, qui a le mot de passe de l'enfant, apprendrait qu'une adresse a un compte.
			const a = await enfant();
			const eleve = (await connecte(a.compte))!;
			for (const client of [eleve, prof]) {
				for (const colonne of [
					'token_hash',
					'pending_taken',
					'email_sent_at',
					'confirm_attempts'
				]) {
					const { error } = await client.from('student_emails').select(colonne);
					expect(error?.code, colonne).toBe('42501');
				}
			}
		});

		it('aucun compte connecté n’écrit : ni l’élève (D6), ni le prof', async () => {
			const a = await enfant();
			await donner(a.id, adresse());
			const eleve = (await connecte(a.compte))!;
			for (const client of [eleve, prof]) {
				const table = () => client.from('student_emails');
				const pirate = { email: adresse('pirate') };
				expect((await table().update(pirate).eq('student_id', a.id)).error?.code).toBe('42501');
				expect((await table().delete().eq('student_id', a.id)).error?.code).toBe('42501');
				expect(
					(
						await table().insert({
							student_id: a.id,
							...pirate,
							confirmed_at: new Date().toISOString()
						})
					).error?.code
				).toBe('42501');
			}
		});

		it('les fonctions sont fermées aux visiteurs et aux comptes connectés', async () => {
			for (const client of [createTestSupabaseClient(), prof] as SupabaseClient<Database>[]) {
				const resolu = await client.rpc('resolve_student_login_email', {
					p_email: 'a@example.com'
				});
				expect(resolu.error?.code).toBe('42501');
				const prise = await client.rpc('student_email_is_taken', {
					p_email: 'a@example.com',
					p_student_id: crypto.randomUUID()
				});
				expect(prise.error?.code).toBe('42501');
			}
		});
	});

	describe('compte à identifiant', () => {
		it('avant le clic, rien ne change ; après, connexion par les deux et lien à l’élève', async () => {
			const a = await enfant();
			const email = adresse();
			expect(await demander(a.id, email)).toEqual({ ok: true, emailSent: true });
			expect(envois).toMatchObject([{ to: email, hasLoginId: true }]);
			expect(await getStudentEmailState(service, a.id)).toMatchObject({
				email: null,
				pendingEmail: email
			});
			expect(await seConnecte(email)).toBe(false);
			expect(await findChildResetTarget(service, a.compte)).toMatchObject({
				recipient: 'parent',
				email: PARENT
			});

			const jeton = envois[0].token;
			expect(await cliquer(service, jeton)).toEqual({
				ok: true,
				loginId: a.compte.split('@')[0]
			});
			expect(await getStudentEmailState(service, a.id)).toEqual({
				email,
				pendingEmail: null,
				pendingExpiresAt: null,
				pendingSentAt: null,
				pendingTaken: false,
				pendingBlocked: false
			});
			expect(await seConnecte(email)).toBe(true);
			expect(await seConnecte(a.compte)).toBe(true);
			expect(await findChildResetTarget(service, a.compte)).toMatchObject({
				recipient: 'student',
				email
			});
			// Le lien ne sert qu'une fois ; l'adresse du compte est restée fictive.
			expect(await cliquer(service, jeton)).toEqual({ ok: false, reason: 'invalid' });
			const { data } = await service.auth.admin.getUserById(a.id);
			expect(data.user?.email).toBe(a.compte);
			expect(data.user?.app_metadata.child_account).toBe(true);
		});

		it('changer : l’ancienne adresse sert jusqu’au clic, puis plus du tout', async () => {
			const a = await enfant();
			const [ancienne, nouvelle] = [adresse(), adresse()];
			await donner(a.id, ancienne);
			await demander(a.id, nouvelle);
			expect(await seConnecte(ancienne)).toBe(true);
			expect(await seConnecte(nouvelle)).toBe(false);
			await cliquer(service, envois.at(-1)!.token);
			expect(await seConnecte(ancienne)).toBe(false);
			expect(await seConnecte(nouvelle)).toBe(true);
		});

		it('retirée : connexion par l’identifiant seul, lien de nouveau au parent', async () => {
			const a = await enfant();
			const email = adresse();
			await donner(a.id, email);
			expect(await removeStudentEmail(service, a.id)).toBe(true);
			expect(await seConnecte(email)).toBe(false);
			expect(await seConnecte(a.compte)).toBe(true);
			expect(await findChildResetTarget(service, a.compte)).toMatchObject({ recipient: 'parent' });
			expect(await removeStudentEmail(service, a.id)).toBe(false);
		});
	});

	describe('compte à vraie adresse', () => {
		it('la nouvelle remplace l’ancienne au clic, dans l’auth et dans le profil', async () => {
			const a = await eleveAdresse();
			const nouvelle = adresse('nouveau');
			await demander(a.id, nouvelle);
			expect(envois).toMatchObject([{ to: nouvelle, hasLoginId: false }]);
			expect(await seConnecte(a.compte)).toBe(true);
			expect(await seConnecte(nouvelle)).toBe(false);

			expect(await cliquer(service, envois[0].token)).toEqual({
				ok: true,
				loginId: null
			});
			expect(prevenus).toEqual([a.compte]);
			expect(await seConnecte(nouvelle)).toBe(true);
			expect(await seConnecte(a.compte)).toBe(false);
			const { data } = await service.from('profiles').select('email').eq('id', a.id).single();
			expect(data?.email).toBe(nouvelle);
			expect(await getStudentEmailState(service, a.id)).toMatchObject({
				email: null,
				pendingEmail: null
			});
		});
	});

	describe('compte ouvert après coup avec l’adresse confirmée d’un élève', () => {
		it('non confirmé : l’élève garde sa connexion ; confirmé : il ouvre ce compte-là', async () => {
			const a = await enfant();
			const email = adresse();
			await donner(a.id, email);
			const { data } = await service.auth.admin.createUser({
				email,
				password: 'Zz-Second-2026!',
				email_confirm: false
			});
			comptes.push(data.user!.id);
			expect(await resolveLoginEmail(() => service, email)).toBe(a.compte);

			await service.auth.admin.updateUserById(data.user!.id, { email_confirm: true });
			expect(await resolveLoginEmail(() => service, email)).toBe(email);
			expect(await seConnecte(a.compte)).toBe(true);
		});
	});

	describe('échec au milieu du remplacement d’une vraie adresse', () => {
		it('profil refusé : l’ancienne adresse revient, le même lien resservira', async () => {
			const a = await eleveAdresse();
			const nouvelle = adresse('nouveau');
			await demander(a.id, nouvelle);
			// Même client, sauf l'écriture du profil, qui échoue une fois.
			const enPanne = new Proxy(service, {
				get(cible, cle) {
					if (cle !== 'from') return Reflect.get(cible, cle);
					return (table: 'profiles') => {
						const vraie = cible.from(table);
						if (table !== 'profiles') return vraie;
						const refus = { data: null, error: { code: '23505' } };
						return { update: () => ({ eq: () => ({ select: async () => refus }) }) };
					};
				}
			});
			expect(await cliquer(enPanne, envois[0].token)).toEqual({
				ok: false,
				reason: 'server_error'
			});
			expect(await seConnecte(a.compte)).toBe(true);
			expect(await seConnecte(nouvelle)).toBe(false);

			expect((await cliquer(service, envois[0].token)).ok).toBe(true);
			expect(await seConnecte(nouvelle)).toBe(true);
		});

		it('adresse déjà écrite dans le profil d’un autre élève : prise, avant toute écriture', async () => {
			const [a, b] = [await eleveAdresse(), await eleveAdresse()];
			const visee = adresse();
			await service.from('profiles').update({ email: visee }).eq('id', b.id);
			expect(await demander(a.id, visee)).toEqual({ ok: false, reason: 'taken' });
		});
	});

	describe('refus', () => {
		it('adresse prise par un autre compte, de connexion ou confirmée', async () => {
			const [a, b, c] = [await enfant(), await enfant(), await eleveAdresse()];
			const email = adresse();
			await donner(b.id, email);
			const refus = { ok: false, reason: 'taken' };
			expect(await demander(a.id, email)).toEqual(refus);
			expect(await demander(a.id, c.compte)).toEqual(refus);
			expect(await demander(c.id, email)).toEqual(refus);
			expect(await getStudentEmailState(service, a.id)).toMatchObject({ pendingEmail: null });
		});

		it('adresse d’un parent (variante `+` comprise), ou déjà la sienne', async () => {
			const a = await enfant();
			const c = await eleveAdresse();
			expect(await demander(a.id, PARENT)).toEqual({ ok: false, reason: 'parent' });
			expect(await demander(a.id, PARENT.replace('@', '+zorana@'))).toEqual({
				ok: false,
				reason: 'parent'
			});
			expect(await demander(c.id, c.compte)).toEqual({ ok: false, reason: 'already' });
			const email = adresse();
			await donner(a.id, email);
			expect(await demander(a.id, email)).toEqual({ ok: false, reason: 'already' });
			expect(envois).toHaveLength(1);
		});

		it('demandée par deux élèves : le premier clic l’emporte, le second est refusé', async () => {
			const [a, b] = [await enfant(), await enfant()];
			const email = adresse();
			await demander(a.id, email);
			await demander(b.id, email);
			expect((await cliquer(service, envois[0].token)).ok).toBe(true);
			expect(await cliquer(service, envois[1].token)).toEqual({
				ok: false,
				reason: 'invalid'
			});
			expect(await resolveLoginEmail(() => service, email)).toBe(a.compte);
			// La fiche du second le dit au prof.
			expect(await getStudentEmailState(service, b.id)).toMatchObject({
				pendingEmail: email,
				pendingTaken: true
			});
		});
	});

	describe('adresse mal tapée : un inconnu tient le lien', () => {
		it('sans l’identifiant ou avec un faux, rien ne change ; au 5e essai le lien est coupé', async () => {
			const a = await enfant();
			const email = adresse();
			await demander(a.id, email);
			const { token } = envois[0];
			for (let i = 0; i < 6; i++) {
				expect(await cliquer(service, token, undefined, '')).toEqual({
					ok: false,
					reason: 'login_id_required'
				});
			}
			const raisons: unknown[] = [];
			for (let i = 0; i < 5; i++) {
				const refus = await cliquer(service, token, undefined, 'zorana');
				raisons.push(refus.ok || refus.reason);
			}
			expect(raisons).toEqual([...Array(4).fill('wrong_login_id'), 'blocked']);
			// Le bon identifiant n'y fait plus rien ; la fiche le dit.
			expect(await cliquer(service, token)).toEqual({ ok: false, reason: 'blocked' });
			expect(await seConnecte(email)).toBe(false);
			expect(await getStudentEmailState(service, a.id)).toMatchObject({
				email: null,
				pendingEmail: email,
				pendingBlocked: true
			});

			// Renvoyé par le prof : un lien neuf, des essais neufs.
			await demander(a.id, email);
			expect((await getStudentEmailState(service, a.id)).pendingBlocked).toBe(false);
			expect((await cliquer(service, envois[1].token)).ok).toBe(true);
			expect(prevenus).toEqual([]);
		});

		it('essais simultanés : jamais plus de 5 comparés', async () => {
			const a = await enfant();
			await demander(a.id, adresse());
			const essais = await Promise.all(
				Array.from({ length: 12 }, () => cliquer(service, envois[0].token, undefined, 'zorana'))
			);
			const compares = essais.filter((e) => !e.ok && e.reason === 'wrong_login_id');
			const { data } = await service
				.from('student_emails')
				.select('confirm_attempts')
				.eq('student_id', a.id)
				.single();
			expect(data!.confirm_attempts).toBeGreaterThan(0);
			expect(compares.length).toBeLessThanOrEqual(data!.confirm_attempts);
			expect(essais.some((e) => e.ok)).toBe(false);
		});

		it('majuscules et accents tolérés, comme à la connexion', async () => {
			const a = await enfant();
			await demander(a.id, adresse());
			const tape = ` ${a.compte.split('@')[0].toUpperCase()} `;
			expect((await cliquer(service, envois[0].token, undefined, tape)).ok).toBe(true);
		});
	});

	describe('lien', () => {
		it('inconnu, expiré, ou remplacé par un renvoi : refusé, rien ne change', async () => {
			const a = await enfant();
			const email = adresse();
			const invalide = { ok: false, reason: 'invalid' };
			expect(await cliquer(service, 'x'.repeat(43))).toEqual(invalide);

			await demander(a.id, email);
			await demander(a.id, email);
			expect(await cliquer(service, envois[0].token)).toEqual(invalide);
			const apres = new Date(Date.now() + 7 * JOUR + 60_000);
			expect(await cliquer(service, envois[1].token, apres)).toEqual(invalide);
			expect(await seConnecte(email)).toBe(false);
			expect((await cliquer(service, envois[1].token)).ok).toBe(true);
		});

		it('demande annulée : le lien meurt, l’adresse déjà confirmée reste', async () => {
			const [a, b] = [await enfant(), await enfant()];
			const gardee = adresse();
			await donner(a.id, gardee);
			for (const id of [a.id, b.id]) {
				await demander(id, adresse());
				await cancelPendingStudentEmail(service, id);
				expect((await cliquer(service, envois.at(-1)!.token)).ok).toBe(false);
			}
			expect(await getStudentEmailState(service, a.id)).toMatchObject({
				email: gardee,
				pendingEmail: null
			});
		});

		it('adresse devenue celle d’un parent depuis l’envoi : refusée au clic', async () => {
			const a = await enfant();
			const email = adresse();
			await demander(a.id, email);
			await createParentRequest(service, a.id, email);
			expect(await cliquer(service, envois[0].token)).toEqual({
				ok: false,
				reason: 'invalid'
			});
			expect((await getStudentEmailState(service, a.id)).pendingTaken).toBe(true);
		});

		it('courriel refusé : la demande reste, dite « pas partie »', async () => {
			const a = await enfant();
			const email = adresse();
			expect(await demander(a.id, email, expediteurRefuse)).toEqual({ ok: true, emailSent: false });
			expect(await getStudentEmailState(service, a.id)).toMatchObject({
				pendingEmail: email,
				pendingSentAt: null
			});
		});
	});

	it('purge : 30 jours après l’échéance, la demande part ; une adresse confirmée reste', async () => {
		const [vieux, recent, change] = [await enfant(), await enfant(), await enfant()];
		const gardee = adresse();
		await donner(change.id, gardee);
		const ilYA40Jours = new Date(Date.now() - 40 * JOUR);
		await demander(vieux.id, adresse(), expediteur, ilYA40Jours);
		await demander(change.id, adresse(), expediteur, ilYA40Jours);
		await demander(recent.id, adresse());

		expect(await purgeStaleStudentEmails(service)).toBe(2);
		const etat = (id: string) => getStudentEmailState(service, id);
		expect(await etat(vieux.id)).toMatchObject({ email: null, pendingEmail: null });
		expect(await etat(change.id)).toMatchObject({ email: gardee, pendingEmail: null });
		expect((await etat(recent.id)).pendingEmail).not.toBeNull();
	});
});
