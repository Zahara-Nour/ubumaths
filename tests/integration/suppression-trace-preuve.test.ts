/**
 * Suppression d'un élève : trace réduite, preuve de l'accord des parents (vraie base)
 * ===================================================================================
 *
 * Migration …_suppression_trace_et_preuve_accord.sql (phase 0 validée par David le
 * 2026-12-26, journal `docs/wip/admin-suppression-eleve-progress.md`) :
 *   B. une suppression réussie ne garde ni IP, ni navigateur, ni nom de fichier ; les traces
 *      en échec d'avant perdent l'identifiant de l'élève, sauf s'il reste des fichiers ;
 *      une suppression coupée en plein vol est reprise par la tâche hebdomadaire ;
 *   D. un accord parental donné laisse date, date de suppression et empreinte, un an ;
 *   et l'identifiant de l'élève quitte les metadata des échanges de ses partenaires.
 *
 * @vitest-environment node
 */
import { describe, it, expect, vi, beforeAll, beforeEach, afterAll } from 'vitest';
import { AuthError } from '@supabase/supabase-js';
import {
	createServiceRoleClient,
	cleanupAllTestData
} from '../helpers/database/trigger-test-helpers';
import { getPostgresClient } from '../helpers/database/postgres-client';
import { TestData } from '../helpers/database/test-data-factory';
import { deleteStudentAccount, hashEmail } from '#lib/server/account-deletion.ts';
import { sweepDeletedAccountFiles } from '#lib/server/deleted-account-files.ts';

// ============================================================================
// TYPES
// ============================================================================

interface Trace {
	user_id: string | null;
	status: string;
	ip_address: string | null;
	user_agent: string | null;
	cleanup_result: { storage_paths?: Record<string, string[]> } | null;
	storage_removed_at: string | null;
}

// ============================================================================
// CONSTANTES
// ============================================================================

const service = createServiceRoleClient();
const IP = '192.0.2.30';
const NAVIGATEUR = 'zz-navigateur-fictif-trace';
const PARENT = 'Parent.Fictif@Exemple.test';
const FICHIERS = { storage_paths: { 'bug-report-screenshots': ['zz/zz/capture.png'] } };

// ============================================================================
// HELPERS
// ============================================================================

async function sql<T>(texte: string, params: unknown[] = []): Promise<T[]> {
	const pg = await getPostgresClient();
	return (await pg.query(texte, params)).rows as T[];
}

async function supprimer(eleve: { id: string; email: string }): Promise<void> {
	await deleteStudentAccount(service, {
		userId: eleve.id,
		email: eleve.email,
		ipAddress: IP,
		userAgent: NAVIGATEUR,
		requestedBy: null
	});
}

/** Trace posée à la main, comme si une suppression passée s'était arrêtée là. */
async function poserTrace(
	userId: string,
	statut: string,
	cleanupResult: unknown,
	age = '2 hours'
): Promise<string> {
	const [ligne] = await sql<{ id: string }>(
		`insert into account_deletion_audit
		   (user_id, email_hash, status, cleanup_result, requested_at, ip_address, user_agent)
		 values ($1, 'zz-empreinte-trace', $2, $3::jsonb, now() - $4::interval, $5::inet, $6)
		 returning id`,
		[userId, statut, cleanupResult ? JSON.stringify(cleanupResult) : null, age, IP, NAVIGATEUR]
	);
	return ligne.id;
}

async function lireTrace(id: string): Promise<Trace> {
	const [ligne] = await sql<Trace>('select * from account_deletion_audit where id = $1', [id]);
	return ligne;
}

async function poserAccord(eleveId: string, statut: 'granted' | 'expired'): Promise<void> {
	await sql(
		`insert into parental_consents
		   (student_id, parent_email, status, consent_given_at, consent_ip, consent_token_hash)
		 values ($1, $2, $3::consent_status,
		   case when $3 = 'granted' then timestamptz '2026-09-10 10:00+00' end, $4::inet,
		   encode(extensions.digest(gen_random_uuid()::text, 'sha256'), 'hex'))`,
		[eleveId, PARENT, statut, IP]
	);
}

async function preuves(): Promise<Record<string, unknown>[]> {
	return sql('select * from parental_consent_proofs where parent_email_hash = $1', [
		await hashEmail(PARENT)
	]);
}

async function nettoyer(): Promise<void> {
	await cleanupAllTestData();
	await sql(
		`delete from account_deletion_audit
	           where email_hash = 'zz-empreinte-trace' or user_agent = $1`,
		[NAVIGATEUR]
	);
	await sql('delete from parental_consent_proofs where parent_email_hash = $1', [
		await hashEmail(PARENT)
	]);
}

// ============================================================================
// TESTS
// ============================================================================

beforeAll(nettoyer);
beforeEach(nettoyer);
afterAll(nettoyer);

describe('trace d’une suppression réussie', () => {
	it('ni IP, ni navigateur, ni identifiant', async () => {
		const eleve = await TestData.profile().create();
		await supprimer(eleve);

		const [trace] = await sql<Trace>('select * from account_deletion_audit where email_hash = $1', [
			await hashEmail(eleve.email)
		]);
		expect(trace).toMatchObject({
			status: 'completed',
			user_id: null,
			ip_address: null,
			user_agent: null
		});
		// toEqual : toMatchObject accepterait des noms restants dans un objet vide attendu
		expect(trace.cleanup_result?.storage_paths).toEqual({});
		expect(trace.storage_removed_at).not.toBeNull();
	});

	it('compte effacé mais réponse perdue : finie comme une réussite', async () => {
		const eleve = await TestData.profile().create();
		const effacer = service.auth.admin.deleteUser.bind(service.auth.admin);
		const coupure = vi
			.spyOn(service.auth.admin, 'deleteUser')
			.mockImplementationOnce(async (id) => {
				await effacer(id);
				return { data: { user: null }, error: new AuthError('504') };
			});
		try {
			await supprimer(eleve);
		} finally {
			coupure.mockRestore();
		}

		const [trace] = await sql<Trace>('select * from account_deletion_audit where email_hash = $1', [
			await hashEmail(eleve.email)
		]);
		expect(trace).toMatchObject({
			status: 'completed',
			user_id: null,
			ip_address: null,
			user_agent: null
		});
		expect(trace.cleanup_result?.storage_paths).toEqual({});
	});

	it('les traces d’avant perdent l’identifiant, sauf s’il reste des fichiers', async () => {
		const eleve = await TestData.profile().create();
		const autre = await TestData.profile().create();
		const echec = await poserTrace(eleve.id, 'failed', null);
		const vide = await poserTrace(eleve.id, 'failed', {
			storage_paths: { 'chat-attachments': [] }
		});
		const limite = await poserTrace(eleve.id, 'rate_limited', null);
		const avecFichiers = await poserTrace(eleve.id, 'failed', FICHIERS);
		const dUnAutre = await poserTrace(autre.id, 'failed', null);

		await supprimer(eleve);

		for (const id of [echec, vide, limite]) expect((await lireTrace(id)).user_id).toBeNull();
		expect((await lireTrace(avecFichiers)).user_id).toBe(eleve.id);
		expect((await lireTrace(dUnAutre)).user_id).toBe(autre.id);
		// Une suppression en échec garde son IP (un an au plus)
		expect((await lireTrace(echec)).ip_address).toBe(IP);

		// Listes vides : datée, la tâche hebdomadaire ne la relira pas sans fin
		expect((await lireTrace(vide)).storage_removed_at).not.toBeNull();

		// La tâche hebdomadaire retire les derniers fichiers, puis l'identifiant et les noms
		await sweepDeletedAccountFiles(service);
		const reprise = await lireTrace(avecFichiers);
		expect(reprise.user_id).toBeNull();
		expect(reprise.cleanup_result?.storage_paths).toEqual({});
	});
});

describe('suppression coupée en plein vol', () => {
	it('compte disparu : finie, sans identifiant ni noms de fichiers', async () => {
		const eleve = await TestData.profile().create();
		const { error } = await service.auth.admin.deleteUser(eleve.id);
		expect(error).toBeNull();
		const id = await poserTrace(eleve.id, 'requested', FICHIERS);

		await sweepDeletedAccountFiles(service);

		const trace = await lireTrace(id);
		expect(trace).toMatchObject({
			status: 'completed',
			user_id: null,
			ip_address: null,
			user_agent: null
		});
		// toEqual : toMatchObject accepterait des noms restants dans un objet vide attendu
		expect(trace.cleanup_result?.storage_paths).toEqual({});
		expect(trace.storage_removed_at).not.toBeNull();
	});

	it('compte présent : « failed », rien d’autre supprimé', async () => {
		const eleve = await TestData.profile().create();
		const id = await poserTrace(eleve.id, 'requested', FICHIERS);

		await sweepDeletedAccountFiles(service);

		expect(await lireTrace(id)).toMatchObject({
			status: 'failed',
			user_id: eleve.id,
			cleanup_result: FICHIERS,
			storage_removed_at: null
		});
		expect(await sql('select 1 from profiles where id = $1', [eleve.id])).toHaveLength(1);
	});

	it('coupée après l’effacement du compte : la trace garde de quoi finir', async () => {
		const eleve = await TestData.profile().create();
		const id = await poserTrace(eleve.id, 'requested', FICHIERS);
		const { error } = await service.auth.admin.deleteUser(eleve.id);
		expect(error).toBeNull();

		// Les déclencheurs de profiles ne touchent pas la ligne de la suppression en cours
		expect(await lireTrace(id)).toMatchObject({
			status: 'requested',
			user_id: eleve.id,
			cleanup_result: FICHIERS
		});

		await sweepDeletedAccountFiles(service);
		const trace = await lireTrace(id);
		expect(trace).toMatchObject({ status: 'completed', user_id: null, ip_address: null });
		expect(trace.cleanup_result?.storage_paths).toEqual({});
	});

	it('demande récente (peut-être en cours) : laissée', async () => {
		const eleve = await TestData.profile().create();
		const id = await poserTrace(eleve.id, 'requested', null, '5 minutes');
		await sweepDeletedAccountFiles(service);
		expect((await lireTrace(id)).status).toBe('requested');
	});
});

describe('preuve de l’accord des parents', () => {
	it('accord donné : deux dates et une empreinte, rien d’autre', async () => {
		const eleve = await TestData.profile().create();
		await poserAccord(eleve.id, 'granted');
		await supprimer(eleve);

		const lignes = await preuves();
		expect(lignes).toHaveLength(1);
		expect(Object.keys(lignes[0]).sort()).toEqual([
			'account_deleted_at',
			'consent_given_at',
			'id',
			'parent_email_hash'
		]);
		expect(new Date(lignes[0].consent_given_at as string).toISOString()).toBe(
			'2026-09-10T10:00:00.000Z'
		);
		expect(JSON.stringify(lignes)).not.toMatch(new RegExp(`@|${eleve.id}`));
	});

	// À l'instant près, la date rejoindrait la ligne d'audit_logs qui nomme l'élève (60 jours)
	it('date de la suppression : le jour, sans l’heure', async () => {
		const [colonne] = await sql<{ data_type: string }>(
			`select data_type from information_schema.columns
			 where table_schema = 'public' and table_name = 'parental_consent_proofs'
			   and column_name = 'account_deleted_at'`
		);
		expect(colonne.data_type).toBe('date');
	});

	it('purge de conservation (5 ans sans connexion) : la preuve est gardée aussi', async () => {
		const eleve = await TestData.profile().withRole('student').create();
		await poserAccord(eleve.id, 'granted');
		await sql(
			`update auth.users set last_sign_in_at = now() - interval '6 years',
			   created_at = now() - interval '6 years' where id = $1`,
			[eleve.id]
		);

		await sql('select public.run_retention_c11()');

		expect(await sql('select 1 from profiles where id = $1', [eleve.id])).toHaveLength(0);
		expect(await preuves()).toHaveLength(1);
	});

	it('demande sans accord : aucune preuve', async () => {
		const eleve = await TestData.profile().create();
		await poserAccord(eleve.id, 'expired');
		await supprimer(eleve);
		expect(await preuves()).toHaveLength(0);
	});

	it('purge à un an', async () => {
		const empreinte = await hashEmail(PARENT);
		await sql(
			`insert into parental_consent_proofs (consent_given_at, account_deleted_at, parent_email_hash)
			 values (now() - interval '3 years', now() - interval '366 days', $1),
			        (now() - interval '3 years', now() - interval '360 days', $1)`,
			[empreinte]
		);
		await sql('select cleanup_account_deletion_audit()');
		expect(await preuves()).toHaveLength(1);
	});

	it.each(['anon', 'authenticated'])('%s ne lit pas les preuves', async (role) => {
		const pg = await getPostgresClient();
		await pg.query('begin');
		try {
			await pg.query(`set local role ${role}`);
			await expect(pg.query('select * from parental_consent_proofs')).rejects.toMatchObject({
				code: '42501'
			});
		} finally {
			await pg.query('rollback');
		}
	});

	it('le serveur les lit, sans pouvoir les écrire', async () => {
		const lecture = await service.from('parental_consent_proofs').select('id').limit(1);
		expect(lecture.error).toBeNull();
		const ecriture = await service.from('parental_consent_proofs').insert({
			consent_given_at: new Date().toISOString(),
			parent_email_hash: 'a'.repeat(64)
		});
		expect(ecriture.error?.code).toBe('42501');
	});
});

describe('identifiant dans les échanges des partenaires', () => {
	it('retiré des metadata ; le reste et les autres élèves ne bougent pas', async () => {
		const parti = await TestData.profile().create();
		const reste = await TestData.profile().create();
		const tiers = await TestData.profile().create();
		for (const [cle, qui] of [
			['traded_to', parti.id],
			['received_from', parti.id],
			['partner_id', parti.id],
			['removed_by', parti.id],
			['traded_to', tiers.id],
			['removed_by', tiers.id]
		]) {
			await sql(
				`insert into vip_cards_activity (student_id, action, card_instance_id, card_template_id, metadata)
				 values ($1, 'traded', gen_random_uuid()::text, 'carte-test', $2::jsonb)`,
				[reste.id, JSON.stringify({ [cle]: qui, trade_id: 'zz-echange' })]
			);
		}

		await supprimer(parti);

		for (const table of ['vip_cards_activity', 'reward_events']) {
			const lignes = await sql<{ metadata: Record<string, unknown> }>(
				`select metadata from ${table} where student_id = $1 and metadata ->> 'trade_id' = 'zz-echange'`,
				[reste.id]
			);
			expect(lignes, table).toHaveLength(6);
			const texte = JSON.stringify(lignes);
			expect(texte, table).not.toContain(parti.id);
			expect(texte.split(tiers.id), table).toHaveLength(3);
		}
	});
});
