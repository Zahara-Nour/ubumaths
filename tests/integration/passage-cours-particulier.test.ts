/**
 * Passage en cours particulier d'un élève qui a déjà un compte (base et GoTrue locaux)
 * ===================================================================================
 *
 * Chantier `parcours-inscription`, S3 (D7) : `#lib/server/private-lessons/transfers.ts` et la
 * fonction SQL `apply_private_lesson_transfer`.
 *
 *  - avant le clic du parent, RIEN ne change (école, niveau, classe, accord) ;
 *  - au clic : école, niveau, classe neuve fermée, anciennes classes archivées, accord avec sa
 *    preuve, carnet, lien usé ; le mot de passe et le compte restent ;
 *  - classe choisie rejointe ; archivée entre-temps → classe neuve ;
 *  - deux clics simultanés : un seul passage ; lien annulé, remplacé, expiré, inconnu : refus ;
 *  - échec au milieu (pas d'année scolaire) : rien n'a changé, le lien reste valable ;
 *  - une invitation ordinaire ne passe pas par là, un passage ne crée jamais de second compte ;
 *  - refus à la demande ; adresse de l'élève demandée après l'accord seulement ;
 *  - accès : ni la fonction ni `student_email` pour un compte connecté.
 *
 * ⚠️ Aucune assertion ne se contente d'un `error === null`.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll, beforeEach } from 'vitest';
import {
	cleanupAllTestData,
	createServiceRoleClient,
	createTestSupabaseClient
} from '../helpers/database/trigger-test-helpers';
import { DEFAULT_TEST_PASSWORD } from '../helpers/database/supabase-client';
import { getPostgresClient } from '../helpers/database/postgres-client';
import { TestData } from '../helpers/database/test-data-factory';
import { createChildAuthUser } from '#lib/server/child-registration.ts';
import {
	cancelInvitation,
	createInvitation,
	listOpenInvitations,
	resendInvitation,
	type InvitationEmailSender
} from '#lib/server/private-lessons/invitations.ts';
import { redeemInvitation } from '#lib/server/private-lessons/redeem.ts';
import {
	acceptTransfer,
	getOpenTransfer,
	requestTransfer,
	type TransferDoneSender
} from '#lib/server/private-lessons/transfers.ts';
import {
	getStudentEmailState,
	requestStudentEmail,
	type StudentEmailSender
} from '#lib/server/student-email.ts';
import { childAccountEmail } from '#lib/utils/child-account.ts';

// Constantes

const service = createServiceRoleClient();
const PARENT = 'zz.parent.passage@example.test';
const MOT_DE_PASSE = 'Zz-Passage-2026!';
const IP = '203.0.113.9';
const JOUR = 86_400_000;

// Variables

let akadada: { id: string; name: string };
let sansAnnee: { id: string; name: string };
let lycee: { id: string; name: string };
let adminId: string;
let anneeId: string;
let demandes: { token: string; isTransfer: boolean }[] = [];
let finaux: { to: string; carnet: boolean }[] = [];
let eleves: string[] = [];
const comptes: string[] = [];

// Functions

const envoyer: InvitationEmailSender = async (_to, data) => {
	demandes.push({ token: data.token, isTransfer: data.isTransfer });
	return { success: true, messageId: 'faux' };
};
const final: TransferDoneSender = async (to, data) => {
	finaux.push({ to, carnet: data.carnet !== null });
	return { success: true, messageId: 'faux' };
};
const versEleve: StudentEmailSender = async (to) => {
	eleves.push(to);
	return { success: true, messageId: 'faux' };
};

async function ecole(name: string): Promise<{ id: string; name: string }> {
	const { data, error } = await service
		.from('schools')
		.insert({ name, city: 'Testville', country: 'France' })
		.select('id, name')
		.single();
	if (error || !data) throw new Error(`schools : ${error?.message}`);
	return data;
}

async function classe(name: string, schoolId: string, active = true): Promise<string> {
	const { data: code } = await service.rpc('generate_join_code');
	const { data, error } = await service
		.from('classes')
		.insert({
			name,
			school_id: schoolId,
			grade: '5',
			join_code: code!,
			school_year_id: schoolId === akadada.id ? anneeId : null,
			is_active: active
		})
		.select('id')
		.single();
	if (error || !data) throw new Error(`classes : ${error?.message}`);
	return data.id;
}

/** Élève à identifiant, approuvé, en 5e au lycée de test, dans une classe. */
async function eleve(): Promise<{ id: string; loginId: string; classeId: string }> {
	const compte = await createChildAuthUser(service, {
		childFirstname: 'Zadig',
		password: MOT_DE_PASSE,
		userMetadata: { firstname: 'Zadig', lastname: 'Lebrun' }
	});
	if (!compte.ok) throw new Error(compte.reason);
	comptes.push(compte.userId);
	const { data, error } = await service
		.from('profiles')
		.update({
			firstname: 'Zadig',
			lastname: 'Lebrun',
			status: 'approved',
			school_id: lycee.id,
			grade: '5'
		})
		.eq('id', compte.userId)
		.select('id');
	if (error || data?.length !== 1) throw new Error(`profil : ${error?.message}`);
	const classeId = await classe('zz 5e B', lycee.id);
	const { error: membre } = await service
		.from('class_members')
		.insert({ class_id: classeId, student_id: compte.userId });
	if (membre) throw new Error(membre.message);
	return { id: compte.userId, loginId: compte.loginId, classeId };
}

function demander(
	studentId: string,
	options: {
		targetClassId?: string;
		className?: string;
		studentEmail?: string;
		parentEmail?: string;
		school?: { id: string; name: string };
		now?: Date;
	} = {}
) {
	return requestTransfer(
		service,
		envoyer,
		{
			school: options.school ?? akadada,
			studentId,
			parentEmail: options.parentEmail ?? PARENT,
			grade: '4',
			targetClassId: options.targetClassId ?? null,
			// Tous s'appellent Zadig : un repère, comme le ferait l'admin.
			className: options.className ?? `Zadig 4e ${crypto.randomUUID().slice(0, 8)}`,
			studentEmail: options.studentEmail ?? null,
			createdBy: adminId
		},
		options.now
	);
}

/** Demande acceptée par le module ; rend le lien et l'id. */
async function demande(...args: Parameters<typeof demander>) {
	const outcome = await demander(...args);
	if (!outcome.ok) throw new Error(`demande refusée : ${outcome.reason}`);
	return { id: outcome.invitation.id, token: demandes.at(-1)!.token };
}

function accepter(token: string) {
	return acceptTransfer(
		service,
		{ done: final, studentEmail: versEleve, loginId: async () => ({ success: true }) },
		{ token, ip: IP, userAgent: 'Navigateur de test' }
	);
}

async function etat(studentId: string) {
	const { data: profil, error } = await service
		.from('profiles')
		.select('email, school_id, grade, consent_granted_at, consent_grace_period_ends')
		.eq('id', studentId)
		.single();
	if (error) throw new Error(error.message);
	const { data: adhesions } = await service
		.from('class_members')
		.select('class_id, status')
		.eq('student_id', studentId)
		.order('joined_at');
	const { data: accords } = await service
		.from('parental_consents')
		.select('parent_email, status, consent_ip')
		.eq('student_id', studentId);
	return { profil, adhesions: adhesions ?? [], accords: accords ?? [] };
}

// Tests

describe('passage en cours particulier d’un compte existant (base locale)', () => {
	beforeAll(async () => {
		await cleanupAllTestData();
		// L'insertion d'une classe crée sa conversation, qui exige le prof.
		await TestData.profile().withRole('teacher').create();
		adminId = (await TestData.profile().withRole('admin').create()).id;
		akadada = await ecole('zz-PAS Cours particuliers');
		sansAnnee = await ecole('zz-PAS Sans annee');
		lycee = await ecole('zz-PAS College');
		const { data, error } = await service
			.from('school_years')
			.insert({
				school_id: akadada.id,
				name: 'Année test',
				start_date: new Date(Date.now() - 30 * JOUR).toISOString().slice(0, 10),
				end_date: new Date(Date.now() + 300 * JOUR).toISOString().slice(0, 10)
			})
			.select('id')
			.single();
		if (error || !data) throw new Error(`school_years : ${error?.message}`);
		anneeId = data.id;
	});

	beforeEach(() => {
		demandes = [];
		finaux = [];
		eleves = [];
	});

	afterAll(async () => {
		for (const id of comptes) await service.auth.admin.deleteUser(id);
		const pg = await getPostgresClient();
		await pg.query(
			`delete from classes where school_id in (select id from schools where name like 'zz-PAS %')`
		);
		await pg.query(`delete from schools where name like 'zz-PAS %'`);
		await cleanupAllTestData();
	});

	it('avant le clic, rien ne change ; au clic, tout change et le compte reste', async () => {
		const e = await eleve();
		const avant = await etat(e.id);
		const { id, token } = await demande(e.id, { className: 'Zadig 4e mardi' });
		expect(demandes).toEqual([{ token, isTransfer: true }]);
		expect(await etat(e.id)).toEqual(avant);
		expect((await getOpenTransfer(service, e.id, akadada.id))?.id).toBe(id);

		const { data: vue } = await service.rpc('get_private_lesson_invitation', { p_token: token });
		expect(vue).toMatchObject({ firstname: 'Zadig', grade: '4', is_transfer: true });
		expect(JSON.stringify(vue)).not.toContain(PARENT);

		const outcome = await accepter(token);
		expect(outcome).toMatchObject({ ok: true, childFirstname: 'Zadig', carnetSent: true });
		if (!outcome.ok) return;

		const apres = await etat(e.id);
		expect(apres.profil).toMatchObject({
			email: childAccountEmail(e.loginId),
			school_id: akadada.id,
			grade: '4',
			consent_grace_period_ends: null
		});
		expect(apres.profil.consent_granted_at).not.toBeNull();
		expect(apres.adhesions).toEqual([
			{ class_id: e.classeId, status: 'archived' },
			{ class_id: outcome.classId, status: 'active' }
		]);
		expect(apres.accords).toEqual([{ parent_email: PARENT, status: 'granted', consent_ip: IP }]);

		const { data: neuve } = await service
			.from('classes')
			.select('name, school_id, grade, school_year_id, is_active, registration_open')
			.eq('id', outcome.classId)
			.single();
		expect(neuve).toEqual({
			name: 'Zadig 4e mardi',
			school_id: akadada.id,
			grade: '4',
			school_year_id: anneeId,
			is_active: true,
			registration_open: false
		});
		expect(finaux).toEqual([{ to: PARENT, carnet: true }]);

		// Même mot de passe
		const { data: session } = await createTestSupabaseClient().auth.signInWithPassword({
			email: childAccountEmail(e.loginId),
			password: MOT_DE_PASSE
		});
		expect(session.user?.id).toBe(e.id);

		// Lien usé, demande close, second passage inutile
		expect(await accepter(token)).toEqual({ ok: false, reason: 'invalid' });
		expect(await getOpenTransfer(service, e.id, akadada.id)).toBeNull();
		expect(await demander(e.id)).toEqual({ ok: false, reason: 'already_private' });
	});

	it('demande d’avant le nom choisi : « ZADIG L. », comme alors', async () => {
		const e = await eleve();
		const { id, token } = await demande(e.id);
		await service
			.from('private_lesson_invitations')
			.update({ class_name: null })
			.eq('id', id)
			.select('id');
		const outcome = await accepter(token);
		if (!outcome.ok) throw new Error(outcome.reason);
		const { data } = await service.from('classes').select('name').eq('id', outcome.classId);
		expect(data).toEqual([{ name: 'ZADIG L.' }]);
	});

	it('groupe d’un autre niveau : le niveau de la demande l’emporte', async () => {
		const groupe = await classe('zz Groupe 5e', akadada.id);
		const e = await eleve();
		expect(await accepter((await demande(e.id, { targetClassId: groupe })).token)).toMatchObject({
			classId: groupe
		});
		expect((await etat(e.id)).profil.grade).toBe('4');
	});

	it('prénom changé par l’élève en adresse web : refus', async () => {
		const e = await eleve();
		await service.from('profiles').update({ firstname: 'www.zz.test' }).eq('id', e.id).select('id');
		expect(await demander(e.id)).toEqual({ ok: false, reason: 'bad_firstname' });
	});

	it('classe choisie : rejointe ; archivée entre-temps : une classe neuve', async () => {
		const groupe = await classe('zz Groupe', akadada.id);
		const un = await eleve();
		const premier = await accepter((await demande(un.id, { targetClassId: groupe })).token);
		expect(premier).toMatchObject({ ok: true, classId: groupe });

		const deux = await eleve();
		const { token } = await demande(deux.id, { targetClassId: groupe });
		await service.from('classes').update({ is_active: false }).eq('id', groupe).select('id');
		const second = await accepter(token);
		expect(second.ok).toBe(true);
		if (second.ok) expect(second.classId).not.toBe(groupe);
	});

	it('deux clics simultanés : un seul passage, un seul accord', async () => {
		const e = await eleve();
		const { token } = await demande(e.id);
		const issues = await Promise.all([accepter(token), accepter(token)]);
		expect(issues.filter((i) => i.ok)).toHaveLength(1);
		expect(issues.filter((i) => !i.ok)).toEqual([{ ok: false, reason: 'invalid' }]);
		const { accords, adhesions } = await etat(e.id);
		expect(accords).toHaveLength(1);
		expect(adhesions.filter((a) => a.status === 'active')).toHaveLength(1);
	});

	it('lien annulé, remplacé, expiré ou inconnu : refus, rien ne change', async () => {
		const e = await eleve();
		const avant = await etat(e.id);
		const { id, token } = await demande(e.id);
		expect(await demander(e.id, { parentEmail: 'zz.autre.passage@example.test' })).toEqual({
			ok: false,
			reason: 'duplicate'
		});

		const renvoi = await resendInvitation(service, envoyer, { id, school: akadada });
		expect(renvoi).toMatchObject({ ok: true, emailSent: true });
		expect(demandes.at(-1)).toMatchObject({ isTransfer: true });
		expect(await accepter(token)).toEqual({ ok: false, reason: 'invalid' });

		expect(await cancelInvitation(service, { id, schoolId: akadada.id })).toEqual({ ok: true });
		expect(await accepter(demandes.at(-1)!.token)).toEqual({ ok: false, reason: 'invalid' });

		const vieille = await demande(e.id, { now: new Date(Date.now() - 8 * JOUR) });
		expect(await accepter(vieille.token)).toEqual({ ok: false, reason: 'invalid' });
		expect(await accepter('a'.repeat(43))).toEqual({ ok: false, reason: 'invalid' });
		expect(await etat(e.id)).toEqual(avant);
	});

	it('échec au milieu : tout est défait et le lien reste valable', async () => {
		const e = await eleve();
		const avant = await etat(e.id);
		const { token } = await demande(e.id, { school: sansAnnee });
		expect(await accepter(token)).toEqual({ ok: false, reason: 'server_error' });
		expect(await etat(e.id)).toEqual(avant);

		await service
			.from('school_years')
			.insert({
				school_id: sansAnnee.id,
				name: 'Année tardive',
				start_date: new Date(Date.now() - 3 * JOUR).toISOString().slice(0, 10),
				end_date: new Date(Date.now() + 100 * JOUR).toISOString().slice(0, 10)
			})
			.select('id');
		expect((await accepter(token)).ok).toBe(true);
	});

	it('échec APRÈS les changements d’école et de classe : tout est défait', async () => {
		const e = await eleve();
		const avant = await etat(e.id);
		const { token } = await demande(e.id);
		const pg = await getPostgresClient();
		await pg.query(`create or replace function zz_pas_echec() returns trigger language plpgsql as
			$f$ begin if new.student_id = '${e.id}' then raise exception 'zz'; end if; return new; end $f$`);
		await pg.query(`create trigger zz_pas_echec before insert on parental_consents
			for each row execute function zz_pas_echec()`);
		try {
			expect(await accepter(token)).toEqual({ ok: false, reason: 'server_error' });
			expect(await etat(e.id)).toEqual(avant);
		} finally {
			await pg.query(`drop trigger zz_pas_echec on parental_consents`);
			await pg.query(`drop function zz_pas_echec()`);
		}
		expect((await accepter(token)).ok).toBe(true);
	});

	it('réponse perdue après le passage : le carnet et le courriel partent quand même', async () => {
		const e = await eleve();
		const { token } = await demande(e.id);
		const perdu = new Proxy(service, {
			get(cible, cle) {
				if (cle !== 'rpc') return Reflect.get(cible, cle, cible);
				return (...args: Parameters<typeof service.rpc>) => {
					const appel = cible.rpc(...args);
					if (args[0] !== 'apply_private_lesson_transfer') return appel;
					return Promise.resolve(appel).then(() => {
						throw new Error('coupure');
					});
				};
			}
		});
		const outcome = await acceptTransfer(
			perdu,
			{ done: final, studentEmail: versEleve, loginId: async () => ({ success: true }) },
			{ token, ip: IP, userAgent: null }
		);
		expect(outcome).toMatchObject({ ok: true, carnetSent: true });
		expect(finaux).toEqual([{ to: PARENT, carnet: true }]);
	});

	it('mis dans une classe d’Akadada entre-temps : il y reste', async () => {
		const e = await eleve();
		const { token } = await demande(e.id);
		const groupe = await classe('zz Groupe direct', akadada.id);
		await service.from('class_members').insert({ class_id: groupe, student_id: e.id });
		expect(await accepter(token)).toMatchObject({ ok: true, classId: groupe });
		const { adhesions } = await etat(e.id);
		expect(adhesions.filter((a) => a.status === 'active')).toEqual([
			{ class_id: groupe, status: 'active' }
		]);
	});

	it('refus : invitation ordinaire ouverte, ou deux autres adresses de parents', async () => {
		const e = await eleve();
		const parentEmail = 'zz.double.passage@example.test';
		const ouverte = await createInvitation(service, envoyer, {
			school: akadada,
			firstname: 'zadig',
			parentEmail,
			grade: '5',
			targetClassId: null,
			className: `Zadig 5e ${crypto.randomUUID().slice(0, 8)}`,
			createdBy: adminId
		});
		expect(ouverte.ok).toBe(true);
		expect(await demander(e.id, { parentEmail })).toEqual({
			ok: false,
			reason: 'invitation_open'
		});
		const { error } = await service.from('parent_contacts').insert(
			['a', 'b'].map((x) => ({
				student_id: e.id,
				email: `zz.${x}.passage@example.test`,
				email_hash: x.repeat(64),
				status: 'pending',
				source: 'teacher'
			}))
		);
		expect(error).toBeNull();
		expect(await demander(e.id)).toEqual({ ok: false, reason: 'parents_full' });
	});

	it('adresse de l’élève corrigée sur la fiche après la demande : jamais écrasée', async () => {
		const e = await eleve();
		const suffixe = crypto.randomUUID().slice(0, 8);
		const { token } = await demande(e.id, { studentEmail: `zz-a-${suffixe}@example.test` });
		const corrigee = `zz-b-${suffixe}@example.test`;
		await requestStudentEmail(service, versEleve, {
			studentId: e.id,
			firstname: 'Zadig',
			email: corrigee
		});
		expect((await accepter(token)).ok).toBe(true);
		expect(eleves).toEqual([corrigee]);
		expect((await getStudentEmailState(service, e.id)).pendingEmail).toBe(corrigee);
	});

	it('l’adresse du parent devient celle de l’élève avant le clic : refus', async () => {
		const e = await eleve();
		const parentEmail = `zz-meme-${crypto.randomUUID().slice(0, 8)}@example.test`;
		const { token } = await demande(e.id, { parentEmail });
		await requestStudentEmail(service, versEleve, {
			studentId: e.id,
			firstname: 'Zadig',
			email: parentEmail
		});
		expect(await accepter(token)).toEqual({ ok: false, reason: 'invalid' });
	});

	it('les deux sortes de lien ne se mélangent pas', async () => {
		const e = await eleve();
		const passage = await demande(e.id);
		const creation = await redeemInvitation(
			service,
			{ welcome: async () => ({ success: true }), studentEmail: versEleve },
			{
				token: passage.token,
				password: MOT_DE_PASSE,
				studentEmail: null,
				termsVersion: 'cgu-test',
				ip: IP,
				userAgent: null
			}
		);
		expect(creation).toEqual({ ok: false, reason: 'invalid' });
		// Le lien n'a pas été réservé : le parent peut encore donner son accord.
		expect((await accepter(passage.token)).ok).toBe(true);

		const ordinaire = await createInvitation(service, envoyer, {
			school: akadada,
			firstname: 'Zoltan',
			parentEmail: PARENT,
			grade: '5',
			targetClassId: null,
			className: `Zadig 5e ${crypto.randomUUID().slice(0, 8)}`,
			createdBy: adminId
		});
		expect(ordinaire.ok).toBe(true);
		expect(demandes.at(-1)).toMatchObject({ isTransfer: false });
		expect(await accepter(demandes.at(-1)!.token)).toEqual({ ok: false, reason: 'invalid' });
	});

	it('refus à la demande : pas un élève, adresse de l’élève donnée pour le parent', async () => {
		expect(await demander(adminId)).toEqual({ ok: false, reason: 'not_student' });
		expect(await demander(crypto.randomUUID())).toEqual({ ok: false, reason: 'not_student' });

		const e = await eleve();
		expect(await demander(e.id, { parentEmail: childAccountEmail(e.loginId) })).toEqual({
			ok: false,
			reason: 'parent_is_student'
		});
		expect(await demander(e.id, { studentEmail: 'zz.parent.passage+moi@example.test' })).toEqual({
			ok: false,
			reason: 'student_email_parent'
		});
		const autre = await TestData.profile().withRole('student').create();
		const { data } = await service.from('profiles').select('email').eq('id', autre.id).single();
		expect(await demander(e.id, { studentEmail: data!.email!.toLowerCase() })).toEqual({
			ok: false,
			reason: 'student_email_taken'
		});
		expect(demandes).toEqual([]);
	});

	it('adresse de l’élève : demandée après l’accord, jamais avant', async () => {
		const e = await eleve();
		const adresse = `zz-passage-${crypto.randomUUID().slice(0, 8)}@example.test`;
		const { token } = await demande(e.id, { studentEmail: adresse });
		expect(eleves).toEqual([]);
		expect((await getStudentEmailState(service, e.id)).pendingEmail).toBeNull();
		expect((await accepter(token)).ok).toBe(true);
		expect(eleves).toEqual([adresse]);
		const { data: reste } = await service
			.from('private_lesson_invitations')
			.select('student_email')
			.eq('transfer_student_id', e.id);
		expect(reste).toEqual([{ student_email: null }]);
		expect(await getStudentEmailState(service, e.id)).toMatchObject({
			email: null,
			pendingEmail: adresse
		});
	});

	it('adresse du parent déjà connue du carnet, en attente : confirmée par son accord', async () => {
		const e = await eleve();
		const { error } = await service.from('parent_contacts').insert({
			student_id: e.id,
			email: PARENT,
			email_hash: '0'.repeat(64),
			status: 'pending',
			source: 'teacher'
		});
		expect(error).toBeNull();
		expect(await accepter((await demande(e.id)).token)).toMatchObject({ carnetSent: true });
		const { data } = await service
			.from('parent_contacts')
			.select('email, status')
			.eq('student_id', e.id);
		expect(data).toEqual([{ email: PARENT, status: 'confirmed' }]);
	});

	it('accès : l’admin voit la demande, pas l’adresse de l’élève ; personne n’appelle la fonction', async () => {
		const e = await eleve();
		const { id, token } = await demande(e.id);
		const { data: compteAdmin } = await service
			.from('profiles')
			.select('email')
			.eq('id', adminId)
			.single();
		const admin = createTestSupabaseClient();
		const { error: connexion } = await admin.auth.signInWithPassword({
			email: compteAdmin!.email!,
			password: DEFAULT_TEST_PASSWORD
		});
		expect(connexion).toBeNull();
		const vues = await listOpenInvitations(service, akadada.id);
		expect(vues.find((v) => v.id === id)?.transfer_student_id).toBe(e.id);
		const { error: ferme } = await admin
			.from('private_lesson_invitations')
			.select('student_email')
			.eq('id', id);
		expect(ferme?.code).toBe('42501');
		const { error: nomFerme } = await admin
			.from('private_lesson_invitations')
			.select('class_name')
			.eq('id', id);
		expect(nomFerme?.code).toBe('42501');
		const { data: vue } = await admin
			.from('private_lesson_invitations')
			.select('transfer_student_id')
			.eq('id', id);
		expect(vue).toEqual([{ transfer_student_id: e.id }]);

		const zadig = createTestSupabaseClient();
		await zadig.auth.signInWithPassword({
			email: childAccountEmail(e.loginId),
			password: MOT_DE_PASSE
		});
		const { data: lignes } = await zadig.from('private_lesson_invitations').select('id');
		expect(lignes).toEqual([]);
		for (const client of [createTestSupabaseClient(), zadig, admin]) {
			const { error } = await client.rpc('apply_private_lesson_transfer', {
				p_token: token,
				p_use_target_class: false
			});
			expect(error?.code).toBe('42501');
		}
	});
});
