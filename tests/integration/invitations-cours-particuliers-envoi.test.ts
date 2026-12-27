/**
 * Invitations de cours particulier : envoi, renvoi, annulation, purge (base locale)
 * =================================================================================
 *
 * Chantier `invitation-cours-particulier` (docs/wip/invitation-cours-particulier-progress.md),
 * PR 2 : ce que le serveur écrit dans `private_lesson_invitations`, en service role, après la
 * garde `requireAdmin` de la page admin (`#lib/server/private-lessons/invitations.ts`).
 * Le courriel est remplacé par un faux expéditeur : on lit le jeton qu'il reçoit.
 *
 *  - envoi accepté : `email_sent_at` posé, `sent_count` = 1, le lien du courriel s'ouvre ;
 *  - envoi refusé par Brevo : ligne gardée, `email_sent_at` null, `sent_count` = 0 ;
 *  - « Renvoyer » : nouveau lien, l'ancien ne s'ouvre plus ; compté si le courriel part ;
 *    refusé après utilisation, annulation, réservation récente, ou 5 courriels ;
 *  - « Annuler » : le lien ne s'ouvre plus ; une seconde annulation est refusée ;
 *  - classe choisie : active et de l'école, sinon refusée avant tout courriel ;
 *  - purge (décision 8) : finie depuis plus de 30 jours → effacée ; en cours, ou finie
 *    depuis moins de 30 jours → gardée ;
 *  - l'école de cours particuliers et son année scolaire.
 *
 * ⚠️ Aucune assertion ne se contente d'un `error === null`.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import {
	cleanupAllTestData,
	createServiceRoleClient
} from '../helpers/database/trigger-test-helpers';
import { TestData } from '../helpers/database/test-data-factory';
import {
	cancelInvitation,
	createInvitation,
	getPrivateLessonsSchool,
	listOpenInvitations,
	listPrivateLessonClasses,
	purgeEndedInvitations,
	resendInvitation,
	type InvitationEmailSender
} from '#lib/server/private-lessons/invitations.ts';
import type { PrivateLessonInvitationEmailData } from '#lib/email-templates/private-lesson-invitation.ts';

// Types

interface SentEmail {
	to: string;
	data: PrivateLessonInvitationEmailData;
}

// Constantes

const TABLE = 'private_lesson_invitations';
const PARENT_EMAIL = 'parent.lina@example.test';
const JOUR = 86_400_000;
const service = createServiceRoleClient();

// Variables

let ecole: { id: string; name: string };
let adminId: string;
let envoyes: SentEmail[] = [];

// Functions

const expediteurOk: InvitationEmailSender = async (to, data) => {
	envoyes.push({ to, data });
	return { success: true, messageId: 'faux' };
};

const expediteurRefuse: InvitationEmailSender = async (to, data) => {
	envoyes.push({ to, data });
	return { success: false, error: 'Envoi refusé par Brevo (statut 400)' };
};

function dernierJeton(): string {
	const dernier = envoyes.at(-1);
	if (!dernier) throw new Error('aucun courriel envoyé');
	return dernier.data.token;
}

async function lireParLien(jeton: string): Promise<{ firstname: string } | null> {
	const { data, error } = await service.rpc('get_private_lesson_invitation', { p_token: jeton });
	if (error) throw new Error(`get_private_lesson_invitation : ${error.message}`);
	return data as { firstname: string } | null;
}

/** Un prénom neuf par appel : une 2e invitation ouverte pour le même enfant est refusée. */
let numero = 0;
function prenomNeuf(): string {
	numero += 1;
	return `Enfant${'abcdefghijklmnopqrstuvwxyz'[numero % 26]}`;
}

async function inviter(sender: InvitationEmailSender = expediteurOk, firstname = prenomNeuf()) {
	const outcome = await createInvitation(service, sender, {
		school: ecole,
		firstname,
		parentEmail: PARENT_EMAIL,
		grade: '6',
		targetClassId: null,
		className: null,
		createdBy: adminId
	});
	if (!outcome.ok) throw new Error(`invitation refusée : ${outcome.reason}`);
	return outcome;
}

async function ligne(id: string) {
	const { data, error } = await service
		.from(TABLE)
		.select('id, email_sent_at, sent_count, cancelled_at, created_by, expires_at, token_hash')
		.eq('id', id)
		.maybeSingle();
	if (error) throw new Error(error.message);
	return data;
}

/** Invitation écrite à la main (dates du passé) pour la purge. */
async function inviterALaMain(champs: Record<string, unknown>): Promise<string> {
	const { data, error } = await service
		.from(TABLE)
		.insert({
			school_id: ecole.id,
			firstname: 'Purge',
			parent_email: PARENT_EMAIL,
			grade: '5',
			token_hash: crypto.randomUUID().replaceAll('-', '').padEnd(64, '0'),
			expires_at: new Date(Date.now() + 7 * JOUR).toISOString(),
			...champs
		})
		.select('id')
		.single();
	if (error) throw new Error(`${TABLE} : ${error.message}`);
	return (data as { id: string }).id;
}

function ilYA(jours: number): string {
	return new Date(Date.now() - jours * JOUR).toISOString();
}

// Tests

describe('invitations de cours particulier : écritures du serveur (base locale)', () => {
	beforeAll(async () => {
		await cleanupAllTestData();
		const { data, error } = await service
			.from('schools')
			.insert({ name: 'Cours particuliers envoi test', city: 'Testville', country: 'France' })
			.select('id, name')
			.single();
		if (error) throw new Error(`schools : ${error.message}`);
		ecole = data as { id: string; name: string };
		adminId = (await TestData.profile().withRole('admin').create()).id;
		// L'insertion d'une classe crée sa conversation, qui exige le prof.
		await TestData.profile().withRole('teacher').create();
	});

	afterAll(async () => {
		// Les invitations et les années partent avec leur école (on delete cascade).
		await service.from('schools').delete().eq('id', ecole.id);
		await cleanupAllTestData();
	});

	describe("l'école de cours particuliers", () => {
		it('aucune école réglée : null', async () => {
			expect(await getPrivateLessonsSchool(service)).toBeNull();
		});

		it('réglée, sans année scolaire : rendue, sans année ; avec une année commencée : avec', async () => {
			const { error } = await service
				.from('schools')
				.update({ is_private_lessons: true })
				.eq('id', ecole.id)
				.select('id');
			expect(error).toBeNull();

			expect(await getPrivateLessonsSchool(service)).toEqual({
				id: ecole.id,
				name: ecole.name,
				hasSchoolYear: false
			});

			const debut = new Date(Date.now() - 30 * JOUR).toISOString().slice(0, 10);
			const fin = new Date(Date.now() + 300 * JOUR).toISOString().slice(0, 10);
			const { data: annee, error: eAnnee } = await service
				.from('school_years')
				.insert({ school_id: ecole.id, name: 'Année test', start_date: debut, end_date: fin })
				.select('id');
			expect(eAnnee).toBeNull();
			expect(annee).toHaveLength(1);

			expect(await getPrivateLessonsSchool(service)).toEqual({
				id: ecole.id,
				name: ecole.name,
				hasSchoolYear: true
			});
		});
	});

	describe('envoyer', () => {
		it('courriel accepté : envoi noté, lien du courriel ouvert, auteur posé', async () => {
			envoyes = [];
			const outcome = await inviter(expediteurOk, 'Lina');

			expect(outcome.emailSent).toBe(true);
			expect(envoyes).toHaveLength(1);
			expect(envoyes[0].to).toBe(PARENT_EMAIL);
			expect(envoyes[0].data.childFirstname).toBe('Lina');
			expect(envoyes[0].data.schoolName).toBe(ecole.name);

			const l = await ligne(outcome.invitation.id);
			expect(l?.sent_count).toBe(1);
			expect(l?.email_sent_at).not.toBeNull();
			expect(l?.created_by).toBe(adminId);
			// Le jeton en clair n'est pas en base : seulement son empreinte.
			expect(l?.token_hash).not.toBe(dernierJeton());
			expect(l?.token_hash).toMatch(/^[0-9a-f]{64}$/);
			// 7 jours, à la minute près.
			const echeance = new Date(l!.expires_at).getTime();
			expect(Math.abs(echeance - (Date.now() + 7 * JOUR))).toBeLessThan(60_000);

			expect(await lireParLien(dernierJeton())).toMatchObject({ firstname: 'Lina' });
		});

		it('courriel refusé : ligne gardée, ni envoi noté ni compté', async () => {
			envoyes = [];
			const outcome = await inviter(expediteurRefuse, 'Noé');

			expect(outcome.emailSent).toBe(false);
			const l = await ligne(outcome.invitation.id);
			expect(l?.sent_count).toBe(0);
			expect(l?.email_sent_at).toBeNull();
		});

		it("la liste rend les invitations ouvertes, sans l'empreinte du lien", async () => {
			const liste = await listOpenInvitations(service, ecole.id);
			expect(liste.map((i) => i.firstname).sort()).toEqual(['Lina', 'Noé']);
			for (const i of liste) expect(i).not.toHaveProperty('token_hash');
		});
	});

	describe('nom de la classe neuve', () => {
		function nommer(
			firstname: string,
			className: string | null,
			targetClassId: string | null = null
		) {
			return createInvitation(service, expediteurOk, {
				school: ecole,
				firstname,
				parentEmail: `zz.${crypto.randomUUID().slice(0, 8)}@example.test`,
				grade: '4',
				targetClassId,
				className,
				createdBy: adminId
			});
		}

		it('« Prénom 4e » d’office ; pris par une invitation ouverte : refus, aucun courriel', async () => {
			const premier = await nommer('zoltan', null);
			expect(premier).toMatchObject({ ok: true, invitation: { class_name: 'Zoltan 4e' } });
			envoyes = [];
			for (const nom of [null, 'ZOLTAN  4E']) {
				expect(await nommer('Zoltan', nom)).toEqual({ ok: false, reason: 'class_name_taken' });
			}
			expect(envoyes).toHaveLength(0);
			expect(await nommer('Zoltan', 'Zoltan 4e mardi')).toMatchObject({
				ok: true,
				invitation: { class_name: 'Zoltan 4e mardi' }
			});
			// Annulée : le nom redevient libre.
			if (!premier.ok) return;
			await cancelInvitation(service, { id: premier.invitation.id, schoolId: ecole.id });
			expect((await nommer('Zoltan', null)).ok).toBe(true);
		});

		it('pris par une classe active : refus ; archivée : libre ; groupe choisi : nom de secours', async () => {
			const { data: code } = await service.rpc('generate_join_code');
			const { data: prise, error } = await service
				.from('classes')
				.insert({ name: 'Zelda 4e', school_id: ecole.id, join_code: code!, is_active: true })
				.select('id')
				.single();
			expect(error).toBeNull();
			try {
				expect(await nommer('Zelda', null)).toEqual({ ok: false, reason: 'class_name_taken' });
				expect(await nommer('Zelda', null, prise!.id)).toMatchObject({
					ok: true,
					invitation: { target_class_id: prise!.id, class_name: 'Zelda 4e 2' }
				});
				await service.from('classes').update({ is_active: false }).eq('id', prise!.id).select('id');
				expect((await nommer('Zelda', null)).ok).toBe(true);
			} finally {
				await service.from('classes').delete().eq('id', prise!.id).select('id');
			}
		});
	});

	describe('une seule invitation ouverte par enfant et par adresse', () => {
		it('même prénom (casse comprise) et même adresse : refusée, aucun courriel ; autre prénom : acceptée', async () => {
			await inviter(expediteurOk, 'Léon');
			envoyes = [];
			for (const firstname of ['Léon', 'léon']) {
				expect(
					await createInvitation(service, expediteurOk, {
						school: ecole,
						firstname,
						parentEmail: PARENT_EMAIL,
						grade: '6',
						targetClassId: null,
						className: null,
						createdBy: adminId
					})
				).toEqual({ ok: false, reason: 'duplicate' });
			}
			expect(envoyes).toHaveLength(0);
			expect((await inviter(expediteurOk, 'Léonie')).emailSent).toBe(true);
		});

		it('après annulation, une nouvelle invitation est acceptée', async () => {
			const { invitation } = await inviter(expediteurOk, 'Hugo');
			expect(await cancelInvitation(service, { id: invitation.id, schoolId: ecole.id })).toEqual({
				ok: true
			});
			expect((await inviter(expediteurOk, 'Hugo')).emailSent).toBe(true);
		});
	});

	describe('renvoyer', () => {
		it("nouveau lien : l'ancien ne s'ouvre plus, le nouveau oui ; envoi compté", async () => {
			envoyes = [];
			const { invitation } = await inviter(expediteurOk, 'Mila');
			const ancien = dernierJeton();

			const outcome = await resendInvitation(service, expediteurOk, {
				id: invitation.id,
				school: ecole
			});
			expect(outcome).toMatchObject({ ok: true, emailSent: true });
			const nouveau = dernierJeton();
			expect(nouveau).not.toBe(ancien);

			expect(await lireParLien(ancien)).toBeNull();
			expect(await lireParLien(nouveau)).toMatchObject({ firstname: 'Mila' });
			expect((await ligne(invitation.id))?.sent_count).toBe(2);
		});

		it('courriel refusé au renvoi : nouveau lien posé, mais ni « envoyée » ni compté', async () => {
			envoyes = [];
			const { invitation } = await inviter();

			const outcome = await resendInvitation(service, expediteurRefuse, {
				id: invitation.id,
				school: ecole
			});
			expect(outcome).toMatchObject({ ok: true, emailSent: false });
			const l = await ligne(invitation.id);
			expect(l?.email_sent_at).toBeNull();
			expect(l?.sent_count).toBe(1);
		});

		it('une invitation expirée se renvoie : nouvelle échéance à 7 jours', async () => {
			const id = await inviterALaMain({ expires_at: ilYA(3), sent_count: 1 });
			const outcome = await resendInvitation(service, expediteurOk, { id, school: ecole });
			expect(outcome).toMatchObject({ ok: true, emailSent: true });
			const l = await ligne(id);
			expect(new Date(l!.expires_at).getTime()).toBeGreaterThan(Date.now() + 6 * JOUR);
		});

		it('refusé : utilisée, annulée, réservée il y a moins de 5 min, 5 courriels, autre école', async () => {
			const utilisee = await inviterALaMain({ used_at: new Date().toISOString() });
			const annulee = await inviterALaMain({ cancelled_at: new Date().toISOString() });
			const reservee = await inviterALaMain({ claimed_at: ilYA(1 / (24 * 60)) });
			const plafond = await inviterALaMain({ sent_count: 5 });
			const autre = { id: crypto.randomUUID(), name: 'Autre' };

			envoyes = [];
			const r = (id: string, school = ecole) =>
				resendInvitation(service, expediteurOk, { id, school });
			expect(await r(utilisee)).toEqual({ ok: false, reason: 'ended' });
			expect(await r(annulee)).toEqual({ ok: false, reason: 'ended' });
			expect(await r(reservee)).toEqual({ ok: false, reason: 'in_use' });
			expect(await r(plafond)).toEqual({ ok: false, reason: 'cap' });
			expect(await r(plafond, autre)).toEqual({ ok: false, reason: 'not_found' });
			expect(envoyes).toHaveLength(0);
		});

		it('deux « Renvoyer » simultanés : un seul passe, un seul courriel ; l’autre est « busy »', async () => {
			const { invitation } = await inviter();
			envoyes = [];
			const r = () => resendInvitation(service, expediteurOk, { id: invitation.id, school: ecole });
			const resultats = await Promise.all([r(), r()]);

			expect(resultats.filter((x) => x.ok)).toHaveLength(1);
			expect(resultats.filter((x) => !x.ok)).toEqual([{ ok: false, reason: 'busy' }]);
			expect(envoyes).toHaveLength(1);
			// Le courriel parti porte le lien qui s'ouvre.
			expect(await lireParLien(dernierJeton())).not.toBeNull();
			expect((await ligne(invitation.id))?.sent_count).toBe(2);
		});

		it('une réservation périmée (plus de 5 min) ne bloque pas le renvoi', async () => {
			const id = await inviterALaMain({ claimed_at: ilYA(1 / 24) });
			expect(await resendInvitation(service, expediteurOk, { id, school: ecole })).toMatchObject({
				ok: true
			});
		});
	});

	describe('annuler', () => {
		it("le lien ne s'ouvre plus ; l'invitation quitte la liste ; une seconde annulation est refusée", async () => {
			envoyes = [];
			const { invitation } = await inviter(expediteurOk, 'Sacha');
			const jeton = dernierJeton();

			expect(await cancelInvitation(service, { id: invitation.id, schoolId: ecole.id })).toEqual({
				ok: true
			});
			expect((await ligne(invitation.id))?.cancelled_at).not.toBeNull();
			expect(await lireParLien(jeton)).toBeNull();
			const liste = await listOpenInvitations(service, ecole.id);
			expect(liste.map((i) => i.id)).not.toContain(invitation.id);

			expect(await cancelInvitation(service, { id: invitation.id, schoolId: ecole.id })).toEqual({
				ok: false,
				reason: 'ended'
			});
		});

		it('réservée il y a moins de 5 min : refusée (in_use) ; réservation périmée : annulée', async () => {
			const reservee = await inviterALaMain({ claimed_at: ilYA(1 / (24 * 60)) });
			expect(await cancelInvitation(service, { id: reservee, schoolId: ecole.id })).toEqual({
				ok: false,
				reason: 'in_use'
			});
			expect((await ligne(reservee))?.cancelled_at).toBeNull();

			const perimee = await inviterALaMain({ claimed_at: ilYA(1 / 24) });
			expect(await cancelInvitation(service, { id: perimee, schoolId: ecole.id })).toEqual({
				ok: true
			});
		});

		it("inconnue, ou d'une autre école : introuvable", async () => {
			const { invitation } = await inviter();
			expect(
				await cancelInvitation(service, { id: crypto.randomUUID(), schoolId: ecole.id })
			).toEqual({ ok: false, reason: 'not_found' });
			expect(
				await cancelInvitation(service, { id: invitation.id, schoolId: crypto.randomUUID() })
			).toEqual({ ok: false, reason: 'not_found' });
			expect((await ligne(invitation.id))?.cancelled_at).toBeNull();
		});
	});

	describe('classe choisie (chantier `parcours-inscription`, D8)', () => {
		const classes: string[] = [];
		let autreEcole: string;

		async function classe(name: string, schoolId: string, isActive = true): Promise<string> {
			const { data: code } = await service.rpc('generate_join_code');
			const { data, error } = await service
				.from('classes')
				.insert({ name, school_id: schoolId, join_code: code!, is_active: isActive })
				.select('id')
				.single();
			if (error || !data) throw new Error(`classes : ${error?.message}`);
			classes.push(data.id);
			return data.id;
		}

		function inviterDans(targetClassId: string) {
			return createInvitation(service, expediteurOk, {
				school: ecole,
				firstname: prenomNeuf(),
				parentEmail: 'parent.groupe@example.test',
				grade: '6',
				targetClassId,
				className: null,
				createdBy: adminId
			});
		}

		beforeAll(async () => {
			const { data, error } = await service
				.from('schools')
				.insert({ name: 'Lycée envoi test', city: 'Testville', country: 'France' })
				.select('id')
				.single();
			if (error || !data) throw new Error(`schools : ${error?.message}`);
			autreEcole = data.id;
		});

		afterAll(async () => {
			await service.from('classes').delete().in('id', classes).select('id');
			await service.from('schools').delete().eq('id', autreEcole).select('id');
		});

		it('classe active de l’école : gardée, aussi après « Renvoyer »', async () => {
			const groupe = await classe('zz Groupe', ecole.id);
			const outcome = await inviterDans(groupe);
			expect(outcome).toMatchObject({ ok: true, invitation: { target_class_id: groupe } });
			if (!outcome.ok) return;
			const renvoi = await resendInvitation(service, expediteurOk, {
				id: outcome.invitation.id,
				school: ecole
			});
			expect(renvoi).toMatchObject({ ok: true, invitation: { target_class_id: groupe } });
			const proposees = await listPrivateLessonClasses(service, ecole.id);
			expect(proposees.map((c) => c.id)).toEqual([groupe]);
		});

		it('autre école, archivée ou inconnue : refusée, aucun courriel', async () => {
			const refusees = [
				await classe('zz Ailleurs', autreEcole),
				await classe('zz Archivée', ecole.id, false),
				crypto.randomUUID()
			];
			const avant = envoyes.length;
			for (const id of refusees) {
				expect(await inviterDans(id)).toEqual({ ok: false, reason: 'class_unavailable' });
			}
			expect(envoyes).toHaveLength(avant);
		});
	});

	describe('purge à 30 jours (décision 8)', () => {
		it('efface les finies depuis plus de 30 jours, garde les autres', async () => {
			await service.from(TABLE).delete().eq('school_id', ecole.id).select('id');

			const effacees = [
				await inviterALaMain({ used_at: ilYA(31), expires_at: ilYA(35) }),
				await inviterALaMain({ cancelled_at: ilYA(31) }),
				await inviterALaMain({ expires_at: ilYA(31) })
			];
			const gardees = [
				await inviterALaMain({ used_at: ilYA(29), expires_at: ilYA(35) }),
				await inviterALaMain({ cancelled_at: ilYA(29), expires_at: ilYA(40) }),
				await inviterALaMain({ expires_at: ilYA(29) }),
				await inviterALaMain({})
			];

			const rapport = await purgeEndedInvitations(service);
			expect(rapport).toEqual({ used: 1, cancelled: 1, expired: 1 });

			const { data, error } = await service.from(TABLE).select('id').eq('school_id', ecole.id);
			expect(error).toBeNull();
			const restantes = (data ?? []).map((r) => r.id).sort();
			expect(restantes).toEqual([...gardees].sort());
			for (const id of effacees) expect(restantes).not.toContain(id);
		});
	});
});
