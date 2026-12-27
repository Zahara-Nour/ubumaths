/**
 * Invitation de cours particulier : comptes orphelins (base locale)
 * =================================================================
 *
 * Chantier `invitation-cours-particulier`, PR 4 : `cleanupOrphanAccounts`
 * (`#lib/server/private-lessons/orphans.ts`), lancée chaque nuit par le cron des invitations.
 * Une création interrompue (fonction tuée en route) est simulée en créant à la main ce que
 * `redeemInvitation` aurait laissé : compte marqué, profil, classe, adhésion.
 *
 *  - succès de bout en bout : la marque est retirée tout de suite ;
 *  - orphelin de plus d'une heure : compte et classe supprimés, le lien reste valable ;
 *  - orphelin de moins d'une heure : intact ;
 *  - succès dont la marque est restée : marque retirée, compte gardé ;
 *  - compte marqué déjà connecté, ou dont l'invitation a disparu : gardé ;
 *  - élève non marqué de l'école, classe au même nom : jamais regardé ;
 *  - classe qui a un autre élève : gardée.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll, beforeEach } from 'vitest';
import {
	cleanupAllTestData,
	createServiceRoleClient
} from '../helpers/database/trigger-test-helpers';
import { getPostgresClient } from '../helpers/database/postgres-client';
import { TestData } from '../helpers/database/test-data-factory';
import {
	createInvitation,
	type InvitationEmailSender
} from '#lib/server/private-lessons/invitations.ts';
import { redeemInvitation } from '#lib/server/private-lessons/redeem.ts';
import { cleanupOrphanAccounts, INVITATION_MARK } from '#lib/server/private-lessons/orphans.ts';
import { createChildAuthUser } from '#lib/server/child-registration.ts';

// Constantes

const TABLE = 'private_lesson_invitations';
const PARENT_EMAIL = 'parent.orphelin@example.test';
const MOT_DE_PASSE = 'Zz-Orphelin-2026!';
const JOUR = 86_400_000;
const service = createServiceRoleClient();

// Variables

let ecole: { id: string; name: string };
let adminId: string;
let jetons: string[] = [];
const comptes: string[] = [];

// Functions

const expediteur: InvitationEmailSender = async (_to, data) => {
	jetons.push(data.token);
	return { success: true, messageId: 'faux' };
};

let numero = 0;
function prenomNeuf(): string {
	numero += 1;
	return `Orphe${'abcdefghijklmnopqrstuvwxyz'[numero % 26]}`;
}

/** Nom prévu par l'invitation, comme le crée `redeemInvitation`. */
async function nomPrevu(mark: string | null): Promise<string | null> {
	if (!mark) return null;
	const { data } = await service
		.from('private_lesson_invitations')
		.select('class_name')
		.eq('id', mark)
		.maybeSingle();
	return data?.class_name ?? null;
}

async function inviter(firstname = prenomNeuf()) {
	const outcome = await createInvitation(service, expediteur, {
		school: ecole,
		firstname,
		parentEmail: PARENT_EMAIL,
		grade: '5',
		targetClassId: null,
		className: null,
		createdBy: adminId
	});
	if (!outcome.ok) throw new Error(`invitation refusée : ${outcome.reason}`);
	return { id: outcome.invitation.id, token: jetons.at(-1)!, firstname };
}

async function nouvelleClasse(name: string): Promise<string> {
	const { data, error } = await service
		.from('classes')
		.insert({
			name,
			school_id: ecole.id,
			grade: '5',
			join_code: `OR${crypto.randomUUID().replaceAll('-', '').slice(0, 10).toUpperCase()}`,
			is_active: true,
			registration_open: false
		})
		.select('id')
		.single();
	if (error || !data) throw new Error(`classe : ${error?.message}`);
	return data.id;
}

/**
 * Ce que laisse une création tuée après l'adhésion : compte marqué (ou non), profil approuvé,
 * classe au nom de l'identifiant, adhésion. `ageMs` : âge du compte.
 */
async function creationInterrompue(opts: {
	firstname: string;
	mark: string | null;
	ageMs: number;
	/** Groupe existant visé par l'invitation : aucune classe n'est créée. */
	groupId?: string;
}): Promise<{ userId: string; loginId: string; classId: string }> {
	const created = await createChildAuthUser(service, {
		childFirstname: opts.firstname,
		password: MOT_DE_PASSE,
		userMetadata: { firstname: opts.firstname, lastname: '' },
		appMetadata: opts.mark ? { [INVITATION_MARK]: opts.mark } : undefined
	});
	if (!created.ok) throw new Error(created.reason);
	comptes.push(created.userId);

	const { data: profil } = await service
		.from('profiles')
		.update({ status: 'approved', school_id: ecole.id, grade: '5' })
		.eq('id', created.userId)
		.select('id');
	expect(profil).toHaveLength(1);

	const classId =
		opts.groupId ??
		(await nouvelleClasse((await nomPrevu(opts.mark)) ?? created.loginId.toUpperCase()));
	await service.from('class_members').insert({ class_id: classId, student_id: created.userId });

	const pg = await getPostgresClient();
	await pg.query(`update auth.users set created_at = $2 where id = $1`, [
		created.userId,
		new Date(Date.now() - opts.ageMs).toISOString()
	]);
	return { userId: created.userId, loginId: created.loginId, classId };
}

async function existe(userId: string, classId: string) {
	const pg = await getPostgresClient();
	const r = await pg.query(
		`select (select count(*)::int from auth.users where id = $1) as compte,
		        (select count(*)::int from classes where id = $2) as classe`,
		[userId, classId]
	);
	return r.rows[0] as { compte: number; classe: number };
}

async function marque(userId: string): Promise<unknown> {
	const { data, error } = await service.auth.admin.getUserById(userId);
	if (error) throw new Error(error.message);
	return data.user.app_metadata?.[INVITATION_MARK] ?? null;
}

// Tests

describe('invitations de cours particulier : comptes orphelins (base locale)', () => {
	beforeAll(async () => {
		await cleanupAllTestData();
		await TestData.profile().withRole('teacher').create();
		adminId = (await TestData.profile().withRole('admin').create()).id;
		const { data, error } = await service
			.from('schools')
			.insert({ name: 'zz-ORPH Cours particuliers', city: 'Testville', country: 'France' })
			.select('id, name')
			.single();
		if (error || !data) throw new Error(`schools : ${error?.message}`);
		ecole = data;
		const debut = new Date(Date.now() - 30 * JOUR).toISOString().slice(0, 10);
		const fin = new Date(Date.now() + 300 * JOUR).toISOString().slice(0, 10);
		await service
			.from('school_years')
			.insert({ school_id: ecole.id, name: 'Année test', start_date: debut, end_date: fin });
	});

	beforeEach(() => {
		jetons = [];
	});

	afterAll(async () => {
		for (const id of comptes) await service.auth.admin.deleteUser(id);
		const pg = await getPostgresClient();
		await pg.query(`delete from classes where school_id = $1`, [ecole.id]);
		await pg.query(`delete from schools where name like 'zz-ORPH %'`);
		await cleanupAllTestData();
	});

	it('succès de bout en bout : la marque est retirée tout de suite', async () => {
		const inv = await inviter();
		const outcome = await redeemInvitation(
			service,
			{
				welcome: async () => ({ success: true, messageId: 'faux' }),
				studentEmail: async () => ({ success: true, messageId: 'faux' })
			},
			{
				token: inv.token,
				password: MOT_DE_PASSE,
				studentEmail: null,
				termsVersion: 'cgu-test',
				ip: null,
				userAgent: null
			}
		);
		if (!outcome.ok) throw new Error(outcome.reason);
		comptes.push(outcome.studentId);
		expect(await marque(outcome.studentId)).toBeNull();
		// Le retrait de la marque garde les autres marques serveur.
		const { data } = await service.auth.admin.getUserById(outcome.studentId);
		expect(data.user?.app_metadata?.child_account).toBe(true);
	});

	it('orphelin de plus d’une heure : compte et classe supprimés, le lien reste valable', async () => {
		const inv = await inviter();
		const o = await creationInterrompue({
			firstname: inv.firstname,
			mark: inv.id,
			ageMs: 2 * 3600_000
		});

		const report = await cleanupOrphanAccounts(service);
		expect(report.deleted).toBeGreaterThanOrEqual(1);
		expect(await existe(o.userId, o.classId)).toEqual({ compte: 0, classe: 0 });

		const { data } = await service.rpc('get_private_lesson_invitation', { p_token: inv.token });
		expect(data).toMatchObject({ firstname: inv.firstname });
	});

	it('orphelin dans un groupe existant : compte supprimé, groupe et camarade gardés', async () => {
		const groupId = await nouvelleClasse('zz-ORPH Groupe');
		const camarade = await creationInterrompue({
			firstname: prenomNeuf(),
			mark: null,
			ageMs: 2 * 3600_000,
			groupId
		});
		const inv = await inviter();
		const o = await creationInterrompue({
			firstname: inv.firstname,
			mark: inv.id,
			ageMs: 2 * 3600_000,
			groupId
		});

		await cleanupOrphanAccounts(service);
		expect(await existe(o.userId, groupId)).toEqual({ compte: 0, classe: 1 });
		const { data } = await service
			.from('class_members')
			.select('student_id')
			.eq('class_id', groupId);
		expect(data).toEqual([{ student_id: camarade.userId }]);
	});

	it('orphelin de moins d’une heure : intact', async () => {
		const inv = await inviter();
		const o = await creationInterrompue({
			firstname: inv.firstname,
			mark: inv.id,
			ageMs: 10 * 60_000
		});

		await cleanupOrphanAccounts(service);
		expect(await existe(o.userId, o.classId)).toEqual({ compte: 1, classe: 1 });
		expect(await marque(o.userId)).toBe(inv.id);
	});

	it('succès dont la marque est restée : marque retirée, compte et classe gardés', async () => {
		const inv = await inviter();
		const o = await creationInterrompue({
			firstname: inv.firstname,
			mark: inv.id,
			ageMs: 2 * 3600_000
		});
		const { data } = await service
			.from(TABLE)
			.update({ used_at: new Date().toISOString(), student_id: o.userId, class_id: o.classId })
			.eq('id', inv.id)
			.select('id');
		expect(data).toHaveLength(1);

		await cleanupOrphanAccounts(service);
		expect(await existe(o.userId, o.classId)).toEqual({ compte: 1, classe: 1 });
		expect(await marque(o.userId)).toBeNull();
	});

	it('compte marqué déjà connecté : gardé', async () => {
		const inv = await inviter();
		const o = await creationInterrompue({
			firstname: inv.firstname,
			mark: inv.id,
			ageMs: 2 * 3600_000
		});
		const pg = await getPostgresClient();
		await pg.query(`update auth.users set last_sign_in_at = now() where id = $1`, [o.userId]);

		await cleanupOrphanAccounts(service);
		expect(await existe(o.userId, o.classId)).toEqual({ compte: 1, classe: 1 });
	});

	it('invitation disparue : gardé', async () => {
		const o = await creationInterrompue({
			firstname: prenomNeuf(),
			mark: crypto.randomUUID(),
			ageMs: 2 * 3600_000
		});

		await cleanupOrphanAccounts(service);
		expect(await existe(o.userId, o.classId)).toEqual({ compte: 1, classe: 1 });
	});

	it('élève non marqué de l’école, classe au même nom : jamais regardé', async () => {
		const o = await creationInterrompue({ firstname: prenomNeuf(), mark: null, ageMs: 30 * JOUR });

		await cleanupOrphanAccounts(service);
		expect(await existe(o.userId, o.classId)).toEqual({ compte: 1, classe: 1 });
	});

	it('classe qui a un autre élève : gardée, l’orphelin part seul', async () => {
		const inv = await inviter();
		const o = await creationInterrompue({
			firstname: inv.firstname,
			mark: inv.id,
			ageMs: 2 * 3600_000
		});
		const autre = await TestData.profile().withRole('student').create();
		await service.from('class_members').insert({ class_id: o.classId, student_id: autre.id });

		await cleanupOrphanAccounts(service);
		expect(await existe(o.userId, o.classId)).toEqual({ compte: 0, classe: 1 });
	});

	it('invitation d’avant le nom choisi : la classe à l’identifiant part avec le compte', async () => {
		const inv = await inviter();
		await service
			.from('private_lesson_invitations')
			.update({ class_name: null })
			.eq('id', inv.id)
			.select('id');
		const o = await creationInterrompue({
			firstname: inv.firstname,
			mark: inv.id,
			ageMs: 2 * 3600_000
		});
		await cleanupOrphanAccounts(service);
		expect(await existe(o.userId, o.classId)).toEqual({ compte: 0, classe: 0 });
	});

	it('le parent a recommencé : la classe de même nom du second compte est gardée', async () => {
		const inv = await inviter();
		const o = await creationInterrompue({
			firstname: inv.firstname,
			mark: inv.id,
			ageMs: 2 * 3600_000
		});
		const second = await TestData.profile().withRole('student').create();
		const sienne = await nouvelleClasse((await nomPrevu(inv.id))!);
		await service.from('class_members').insert({ class_id: sienne, student_id: second.id });
		await cleanupOrphanAccounts(service);
		expect(await existe(o.userId, o.classId)).toEqual({ compte: 0, classe: 0 });
		expect((await existe(o.userId, sienne)).classe).toBe(1);
	});

	it('classe vide au même nom : née avec le compte → supprimée ; créée plus tard → gardée', async () => {
		const pg = await getPostgresClient();
		for (const [minutes, reste] of [
			[1, 0],
			[20, 1]
		]) {
			const inv = await inviter();
			const o = await creationInterrompue({
				firstname: inv.firstname,
				mark: inv.id,
				ageMs: 2 * 3600_000
			});
			await service.from('class_members').delete().eq('class_id', o.classId).select('id');
			await pg.query(`update classes set created_at = $2 where id = $1`, [
				o.classId,
				new Date(Date.now() - 2 * 3600_000 + minutes * 60_000).toISOString()
			]);
			await cleanupOrphanAccounts(service);
			expect(await existe(o.userId, o.classId)).toEqual({ compte: 0, classe: reste });
		}
	});

	it('classe vide plus ancienne au même nom : gardée', async () => {
		const inv = await inviter();
		const o = await creationInterrompue({
			firstname: inv.firstname,
			mark: inv.id,
			ageMs: 2 * 3600_000
		});
		const { data: ancienne, error } = await service
			.from('classes')
			.insert({
				name: (await nomPrevu(inv.id))!,
				school_id: ecole.id,
				grade: '5',
				join_code: `OA${crypto.randomUUID().replaceAll('-', '').slice(0, 10).toUpperCase()}`,
				is_active: true,
				registration_open: false
			})
			.select('id')
			.single();
		if (error || !ancienne) throw new Error(`classe : ${error?.message}`);
		const pg = await getPostgresClient();
		await pg.query(`update classes set created_at = now() - interval '3 days' where id = $1`, [
			ancienne.id
		]);

		await cleanupOrphanAccounts(service);
		expect(await existe(o.userId, o.classId)).toEqual({ compte: 0, classe: 0 });
		expect((await existe(o.userId, ancienne.id)).classe).toBe(1);
	});
});
