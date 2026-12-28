/**
 * Un identifiant pour l'élève déjà inscrit qui passe en cours particulier (base et GoTrue locaux)
 * ==============================================================================================
 *
 * Chantier `identifiant-cours-particulier` : `#lib/server/private-lessons/login-id.ts`, appelé par
 * le passage (`transfers.ts`) et par le bouton de la fiche.
 *
 *  - au passage : identifiant créé, connexion par lui ET par l'adresse, même mot de passe ;
 *    « mot de passe oublié » à l'élève ; parent et élève prévenus ;
 *  - échec à chaque étape : rien n'a changé, l'élève se connecte par son adresse ;
 *  - réponse perdue de GoTrue, profil resté en arrière : fini à l'essai suivant ;
 *  - une demande d'adresse en attente reste ; adresse jamais confirmée : refus ;
 *  - compte à identifiant sans adresse d'élève : l'identifiant n'est pas dit au parent.
 *
 * @vitest-environment node
 */
import { afterAll, beforeAll, beforeEach, describe, expect, it } from 'vitest';
import {
	cleanupAllTestData,
	createServiceRoleClient,
	createTestSupabaseClient
} from '../helpers/database/trigger-test-helpers';
import { getPostgresClient } from '../helpers/database/postgres-client';
import { TestData } from '../helpers/database/test-data-factory';
import { createChildAuthUser, createParentRequest } from '#lib/server/child-registration.ts';
import {
	createChildResetToken,
	findChildResetTarget,
	setChildPasswordFromToken
} from '#lib/server/child-password.ts';
import {
	announceLoginId,
	giveLoginId,
	type LoginIdSender
} from '#lib/server/private-lessons/login-id.ts';
import type { InvitationEmailSender } from '#lib/server/private-lessons/invitations.ts';
import { acceptTransfer, requestTransfer } from '#lib/server/private-lessons/transfers.ts';
import {
	confirmStudentEmail,
	getStudentEmailState,
	removeStudentEmail,
	requestStudentEmail,
	resolveLoginEmail
} from '#lib/server/student-email.ts';
import { childLoginIdOf } from '#lib/utils/child-account.ts';

// Constantes

const service = createServiceRoleClient();
const PARENT = 'zz.parent.identifiant@example.test';
const MOT_DE_PASSE = 'Zz-Identifiant-2026!';
const JOUR = 86_400_000;

// Variables

let akadada: { id: string; name: string };
let adminId: string;
let jeton = '';
let finaux: { to: string; loginId: string | null }[] = [];
let annonces: { to: string; loginId: string }[] = [];
const comptes: string[] = [];

// Functions

const envoyer: InvitationEmailSender = async (_to, data) => {
	jeton = data.token;
	return { success: true, messageId: 'faux' };
};
const annoncer: LoginIdSender = async (to, data) => {
	annonces.push({ to, loginId: data.loginId });
	return { success: true, messageId: 'faux' };
};
const accepte = { success: true, messageId: 'faux' };

function adresse(): string {
	return `zz-ident-${crypto.randomUUID().slice(0, 8)}@example.test`;
}

/** Élève approuvé, inscrit avec sa vraie adresse. */
async function eleve(confirmee = true): Promise<{ id: string; email: string }> {
	const email = adresse();
	const { data, error } = await service.auth.admin.createUser({
		email,
		password: MOT_DE_PASSE,
		email_confirm: confirmee,
		user_metadata: { firstname: 'Zélie', lastname: 'Lebrun' }
	});
	if (error || !data.user) throw new Error(`compte : ${error?.message}`);
	comptes.push(data.user.id);
	const { data: profil, error: refus } = await service
		.from('profiles')
		.update({ firstname: 'Zélie', lastname: 'Lebrun', status: 'approved', grade: 'T_SPE' })
		.eq('id', data.user.id)
		.select('id');
	if (refus || profil?.length !== 1) throw new Error(`profil : ${refus?.message}`);
	return { id: data.user.id, email };
}

/** Élève approuvé à identifiant, sans adresse à lui (inscrit par son parent). */
async function enfantAIdentifiant() {
	const compte = await createChildAuthUser(service, {
		childFirstname: 'Zélie',
		password: MOT_DE_PASSE,
		userMetadata: { firstname: 'Zélie', lastname: '' }
	});
	if (!compte.ok) throw new Error(compte.reason);
	comptes.push(compte.userId);
	await service
		.from('profiles')
		.update({ firstname: 'Zélie', status: 'approved', grade: '4' })
		.eq('id', compte.userId)
		.select('id');
	return compte;
}

async function passer(studentId: string, studentEmail: string | null = null) {
	const demande = await requestTransfer(service, envoyer, {
		school: akadada,
		studentId,
		parentEmail: PARENT,
		grade: 'T_SPE',
		targetClassId: null,
		className: `Zélie Tle ${crypto.randomUUID().slice(0, 8)}`,
		studentEmail,
		createdBy: adminId
	});
	if (!demande.ok) throw new Error(demande.reason);
	return acceptTransfer(
		service,
		{
			done: async (to, data) => {
				finaux.push({ to, loginId: data.loginId });
				return accepte;
			},
			studentEmail: async () => accepte,
			loginId: annoncer
		},
		{ token: jeton, ip: null, userAgent: null }
	);
}

/** Le parcours de la page de connexion : ce qui est tapé → l'adresse du compte → GoTrue. */
async function seConnecte(tape: string): Promise<string | undefined> {
	const { data } = await createTestSupabaseClient().auth.signInWithPassword({
		email: await resolveLoginEmail(() => service, tape),
		password: MOT_DE_PASSE
	});
	return data.user?.id;
}

async function adresses(id: string) {
	const { data: auth } = await service.auth.admin.getUserById(id);
	const { data: profil } = await service.from('profiles').select('email').eq('id', id).single();
	return { auth: auth.user?.email, profil: profil?.email };
}

function donner(id: string) {
	return giveLoginId(service, { studentId: id, firstname: 'Zélie' });
}

// Tests

describe('identifiant d’un élève déjà inscrit (base locale)', () => {
	beforeAll(async () => {
		await cleanupAllTestData();
		await TestData.profile().withRole('teacher').create();
		adminId = (await TestData.profile().withRole('admin').create()).id;
		const { data, error } = await service
			.from('schools')
			.insert({ name: 'zz-IDE Cours particuliers', city: 'Testville', country: 'France' })
			.select('id, name')
			.single();
		if (error || !data) throw new Error(`schools : ${error?.message}`);
		akadada = data;
		const { error: annee } = await service.from('school_years').insert({
			school_id: akadada.id,
			name: 'Année test',
			start_date: new Date(Date.now() - 30 * JOUR).toISOString().slice(0, 10),
			end_date: new Date(Date.now() + 300 * JOUR).toISOString().slice(0, 10)
		});
		if (annee) throw new Error(`school_years : ${annee.message}`);
	});

	beforeEach(() => {
		finaux = [];
		annonces = [];
	});

	afterAll(async () => {
		for (const id of comptes) await service.auth.admin.deleteUser(id);
		const pg = await getPostgresClient();
		await pg.query(
			`delete from classes where school_id in (select id from schools where name like 'zz-IDE %')`
		);
		await pg.query(`delete from schools where name like 'zz-IDE %'`);
		await cleanupAllTestData();
	});

	it('au passage : identifiant ET adresse ouvrent le compte ; parent et élève prévenus', async () => {
		const e = await eleve();
		expect((await passer(e.id)).ok).toBe(true);

		const { auth, profil } = await adresses(e.id);
		const loginId = childLoginIdOf(auth);
		expect(loginId).toMatch(/^zelie\d{3,}$/);
		expect(profil).toBe(auth);
		expect(await seConnecte(auth!)).toBe(e.id);
		expect(await seConnecte(e.email)).toBe(e.id);

		expect(await findChildResetTarget(service, auth!)).toMatchObject({
			ok: true,
			recipient: 'student',
			email: e.email
		});
		expect(finaux).toEqual([{ to: PARENT, loginId }]);
		expect(annonces).toEqual([{ to: e.email, loginId }]);
	});

	it('nouvelle adresse demandée au passage : l’ancienne sert encore, la neuve attend', async () => {
		const e = await eleve();
		const neuve = adresse();
		expect((await passer(e.id, neuve)).ok).toBe(true);
		expect(await getStudentEmailState(service, e.id)).toMatchObject({
			email: e.email,
			pendingEmail: neuve
		});
	});

	it('déjà un identifiant, sans adresse d’élève : le parent ne le lit pas', async () => {
		const compte = await enfantAIdentifiant();
		expect((await passer(compte.userId)).ok).toBe(true);
		expect(finaux).toEqual([{ to: PARENT, loginId: null }]);
		expect(annonces).toEqual([]);
		expect(childLoginIdOf((await adresses(compte.userId)).auth)).toBe(compte.loginId);
	});

	it('passage avec une autre adresse de parent : « mot de passe oublié » reste au parent qui a inscrit', async () => {
		const compte = await enfantAIdentifiant();
		const inscrit = adresse();
		const demande = await createParentRequest(service, compte.userId, inscrit);
		const { auth } = await adresses(compte.userId);

		// L'accord du passage ne vaut pas pour le lien, même si l'inscription n'est pas confirmée.
		expect((await passer(compte.userId)).ok).toBe(true);
		expect(await findChildResetTarget(service, auth!)).toEqual({
			ok: false,
			reason: 'unconfirmed'
		});

		const { data: accord, error } = await service.rpc('grant_parental_consent', {
			p_token: demande!.token
		});
		if (error) throw new Error(error.message);
		expect(accord).toMatchObject({ success: true });
		expect(await findChildResetTarget(service, auth!)).toMatchObject({
			ok: true,
			recipient: 'parent',
			email: inscrit
		});
	});

	it('inscription jamais confirmée, passage accepté depuis la MÊME adresse : le lien y part', async () => {
		const compte = await enfantAIdentifiant();
		await createParentRequest(service, compte.userId, PARENT);
		const { auth } = await adresses(compte.userId);
		expect(await findChildResetTarget(service, auth!)).toMatchObject({ reason: 'unconfirmed' });
		expect((await passer(compte.userId)).ok).toBe(true);
		expect(await findChildResetTarget(service, auth!)).toMatchObject({
			ok: true,
			recipient: 'parent',
			email: PARENT
		});
	});

	it('aucun parent à l’inscription : l’accord du passage n’ouvre pas « mot de passe oublié »', async () => {
		const compte = await enfantAIdentifiant();
		expect((await passer(compte.userId)).ok).toBe(true);
		const { auth } = await adresses(compte.userId);
		expect(await findChildResetTarget(service, auth!)).toEqual({ ok: false, reason: 'no_parent' });
	});

	it('refaire : même identifiant ; profil resté en arrière : remis d’accord', async () => {
		const e = await eleve();
		const premier = await donner(e.id);
		if (!premier.ok) throw new Error(premier.reason);
		expect(premier).toMatchObject({ personalEmail: e.email, created: true });
		await service.from('profiles').update({ email: e.email }).eq('id', e.id).select('id');
		expect(await donner(e.id)).toEqual({ ...premier, created: false });
		const { auth, profil } = await adresses(e.id);
		expect(profil).toBe(auth);
	});

	it('adresse de l’élève retirée plus tard : « mot de passe oublié » n’écrit jamais au parent', async () => {
		const e = await eleve();
		expect((await passer(e.id)).ok).toBe(true);
		const { auth } = await adresses(e.id);
		expect(await removeStudentEmail(service, e.id)).toBe(true);
		expect(await findChildResetTarget(service, auth!)).toEqual({
			ok: false,
			reason: 'student_only'
		});
	});

	it('adresse remplacée : le lien exige l’identifiant, l’ancienne adresse est prévenue', async () => {
		const e = await eleve();
		const donne = await donner(e.id);
		if (!donne.ok) throw new Error(donne.reason);
		let lien = '';
		const neuve = adresse();
		await requestStudentEmail(
			service,
			async (_to, data) => {
				lien = data.token;
				return accepte;
			},
			{ studentId: e.id, firstname: 'Zélie', email: neuve }
		);
		const prevenus: string[] = [];
		const prevenir = async (to: string) => {
			prevenus.push(to);
			return accepte;
		};
		expect(await confirmStudentEmail(service, prevenir, lien)).toMatchObject({
			reason: 'login_id_required'
		});
		expect(prevenus).toEqual([]);
		expect((await confirmStudentEmail(service, prevenir, lien, donne.loginId)).ok).toBe(true);
		expect(prevenus).toEqual([e.email]);
		expect(await seConnecte(neuve)).toBe(e.id);
		expect(await seConnecte(e.email)).toBeUndefined();
	});

	it('ancien compte Google, sans mot de passe : il en choisit un, puis les deux connexions', async () => {
		const e = await eleve();
		const pg = await getPostgresClient();
		await pg.query(
			`update auth.users set encrypted_password = null,
				raw_app_meta_data = '{"provider":"google","providers":["google"]}' where id = $1`,
			[e.id]
		);
		await pg.query(`update auth.identities set provider = 'google' where user_id = $1`, [e.id]);
		expect(await seConnecte(e.email)).toBeUndefined();
		const donne = await donner(e.id);
		if (!donne.ok) throw new Error(donne.reason);
		const { auth } = await adresses(e.id);
		expect(await findChildResetTarget(service, auth!)).toMatchObject({ email: e.email });
		const jetonMdp = await createChildResetToken(service, e.id);
		expect((await setChildPasswordFromToken(service, e.id, jetonMdp!, MOT_DE_PASSE)).ok).toBe(true);
		expect(await seConnecte(e.email)).toBe(e.id);
		expect(await seConnecte(auth!)).toBe(e.id);
	});

	it('deux appels simultanés : compte, profil et adresse d’accord', async () => {
		const e = await eleve();
		const issues = await Promise.all([donner(e.id), donner(e.id), donner(e.id)]);
		expect(issues.some((i) => i.ok)).toBe(true);
		const { auth, profil } = await adresses(e.id);
		expect(childLoginIdOf(auth)).not.toBeNull();
		expect(profil).toBe(auth);
		expect(await seConnecte(e.email)).toBe(e.id);
	});

	it('adresse que la table refuse : motif lisible, rien ne change', async () => {
		const e = await eleve();
		const bizarre = `zz.o'neil-${crypto.randomUUID().slice(0, 8)}@example.test`;
		await service.auth.admin.updateUserById(e.id, { email: bizarre, email_confirm: true });
		expect(await donner(e.id)).toEqual({ ok: false, reason: 'email_unusable' });
		expect((await adresses(e.id)).auth).toBe(bizarre);
	});

	it('adresse jamais confirmée : refus, rien ne change', async () => {
		const e = await eleve(false);
		expect(await donner(e.id)).toEqual({ ok: false, reason: 'unconfirmed' });
		expect(await adresses(e.id)).toEqual({ auth: e.email, profil: e.email });
	});

	it('demande d’adresse en attente : gardée, et rendue telle quelle après un échec', async () => {
		const e = await eleve();
		const attente = adresse();
		await requestStudentEmail(service, async () => accepte, {
			studentId: e.id,
			firstname: 'Zélie',
			email: attente
		});
		const avant = await getStudentEmailState(service, e.id);
		const panne = panneAuth(false);
		expect(await giveLoginId(panne, { studentId: e.id, firstname: 'Zélie' })).toMatchObject({
			ok: false
		});
		expect(await getStudentEmailState(service, e.id)).toEqual(avant);
		expect((await donner(e.id)).ok).toBe(true);
		expect(await getStudentEmailState(service, e.id)).toEqual({ ...avant, email: e.email });
	});

	it('GoTrue refuse : rien n’a changé ; réponse perdue : l’identifiant est donné', async () => {
		const e = await eleve();
		expect(await giveLoginId(panneAuth(false), { studentId: e.id, firstname: 'Zélie' })).toEqual({
			ok: false,
			reason: 'server_error'
		});
		expect(await adresses(e.id)).toEqual({ auth: e.email, profil: e.email });
		expect((await getStudentEmailState(service, e.id)).email).toBeNull();
		expect(await seConnecte(e.email)).toBe(e.id);

		expect(
			await giveLoginId(panneAuth(true), { studentId: e.id, firstname: 'Zélie' })
		).toMatchObject({ ok: true, created: true });
		expect(await seConnecte(e.email)).toBe(e.id);
	});

	it('profil refusé : le compte reprend son adresse ; le passage reste valable', async () => {
		const e = await eleve();
		const pg = await getPostgresClient();
		await pg.query(`create or replace function zz_ide_echec() returns trigger language plpgsql as
			$f$ begin if new.id = '${e.id}' and new.email like '%@eleves.chiph.re' then
			raise exception 'zz'; end if; return new; end $f$`);
		await pg.query(`create trigger zz_ide_echec before update on profiles
			for each row execute function zz_ide_echec()`);
		try {
			expect((await passer(e.id)).ok).toBe(true);
		} finally {
			await pg.query(`drop trigger zz_ide_echec on profiles`);
			await pg.query(`drop function zz_ide_echec()`);
		}
		expect(finaux).toEqual([{ to: PARENT, loginId: null }]);
		expect(annonces).toEqual([]);
		expect(await adresses(e.id)).toEqual({ auth: e.email, profil: e.email });
		expect((await getStudentEmailState(service, e.id)).email).toBeNull();
		expect(await seConnecte(e.email)).toBe(e.id);
		// Le bouton de la fiche finit le travail.
		expect((await donner(e.id)).ok).toBe(true);
	});

	it('bouton de la fiche : le parent qui a donné son accord et l’élève sont prévenus', async () => {
		const e = await eleve();
		expect((await passer(e.id)).ok).toBe(true);
		annonces = [];
		const donne = await donner(e.id);
		if (!donne.ok) throw new Error(donne.reason);
		expect(
			await announceLoginId(service, annoncer, {
				studentId: e.id,
				firstname: 'Zélie',
				loginId: donne.loginId,
				personalEmail: e.email
			})
		).toEqual({ parent: true, student: true });
		expect(annonces.map((a) => a.to).sort()).toEqual([PARENT, e.email].sort());
	});
});

/** Client dont `updateUserById` échoue : avant l'écriture, ou après (réponse perdue). */
function panneAuth(apresEcriture: boolean): typeof service {
	const admin = new Proxy(service.auth.admin, {
		get(cible, cle) {
			const valeur = Reflect.get(cible, cle, cible);
			if (cle !== 'updateUserById') {
				return typeof valeur === 'function' ? valeur.bind(cible) : valeur;
			}
			return async (...args: Parameters<typeof service.auth.admin.updateUserById>) => {
				if (apresEcriture) await cible.updateUserById(...args);
				throw new Error('coupure');
			};
		}
	});
	return new Proxy(service, {
		get(cible, cle) {
			if (cle === 'auth') return { admin };
			const valeur = Reflect.get(cible, cle, cible);
			return typeof valeur === 'function' ? valeur.bind(cible) : valeur;
		}
	});
}
