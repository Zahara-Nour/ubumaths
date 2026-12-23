/**
 * Accord des parents : une demande n'est modifiée que par le serveur (T54)
 * =========================================================================
 *
 * L'adresse d'une demande accordée est celle où part le lien « Mot de passe oublié » de
 * l'enfant. Avant : par PostgREST direct, le prof ou l'admin pouvait la réécrire, ou rouvrir
 * une demande fermée. La page du prof passe par le client service (PR #4449).
 *
 * Ce que le fichier prouve (migration `consentement_modification_serveur`) :
 *   1. ni le prof ni l'admin ne modifient une demande par l'API, quel que soit le champ, le
 *      statut ou la classe de l'élève : 42501, ligne intacte ;
 *      Deux barrières : le droit UPDATE retiré, et la garde Q76 ;
 *   2. ni l'un ni l'autre ne la suppriment par l'API (l'admin effaçait une preuve d'accord) ;
 *      la suppression du compte de l'élève emporte toujours ses demandes ;
 *   3. le serveur (client service) la modifie toujours ;
 *   4. le lien d'une demande fermée n'accorde rien, même si le parent clique PENDANT la
 *      fermeture (la fonction lisait la demande sans la verrouiller).
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, beforeEach, afterAll } from 'vitest';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import {
	createServiceRoleClient,
	cleanupAllTestData
} from '../helpers/database/trigger-test-helpers';
import { DEFAULT_TEST_PASSWORD } from '../helpers/database/supabase-client';
import { connectPostgresClient } from '../helpers/database/postgres-client';
import { TestData } from '../helpers/database/test-data-factory';
import { newConsentLink } from '#lib/server/parental-consent-requests.ts';
import type { Database } from '#lib/types/database.ts';

// ============================================================================
// CONSTANTS
// ============================================================================

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';
const ADRESSE = 'parent.zz-modif@example.com';
const DEMAIN = new Date(Date.now() + 86_400_000).toISOString();

type Statut = Database['public']['Enums']['consent_status'];

const service = createServiceRoleClient();

// ============================================================================
// HELPERS
// ============================================================================

async function clientFor(email: string): Promise<SupabaseClient<Database>> {
	const client = createClient<Database>(SUPABASE_URL, ANON_KEY, {
		auth: { persistSession: false, autoRefreshToken: false }
	});
	const { error } = await client.auth.signInWithPassword({
		email,
		password: DEFAULT_TEST_PASSWORD
	});
	if (error) throw new Error(`connexion impossible pour ${email} : ${error.message}`);
	return client;
}

async function lire(id: string) {
	const { data, error } = await service.from('parental_consents').select('*').eq('id', id).single();
	if (error) throw new Error(error.message);
	return data;
}

/** Ce que fait la page /consent/[token] (client service). */
async function accorder(token: string) {
	const { data, error } = await service.rpc('grant_parental_consent', {
		p_token: token,
		p_ip: '198.51.100.7',
		p_user_agent: 'Firefox'
	});
	if (error) throw new Error(error.message);
	return data as { success: boolean; error?: string };
}

// ============================================================================
// TESTS
// ============================================================================

describe('accord des parents : demande modifiée par le serveur seul (T54)', () => {
	let enClasse: string;
	let horsClasse: string;
	let profId: string;
	let prof: SupabaseClient<Database>;
	let admin: SupabaseClient<Database>;

	async function poser(studentId: string, status: Statut, expiresAt = DEMAIN) {
		const lien = newConsentLink();
		const { data, error } = await service
			.from('parental_consents')
			.insert({
				student_id: studentId,
				parent_email: ADRESSE,
				status,
				email_count: 3,
				expires_at: expiresAt,
				consent_given_at: status === 'granted' ? new Date().toISOString() : null,
				consent_token_hash: lien.hash
			})
			.select('id')
			.single();
		if (error) throw new Error(`demande non posée : ${error.message}`);
		return { id: data.id, token: lien.token };
	}

	const purger = () =>
		service.from('parental_consents').delete().in('student_id', [enClasse, horsClasse]);

	beforeAll(async () => {
		await cleanupAllTestData();
		const teacher = await TestData.profile().withRole('teacher').create();
		const adminProfile = await TestData.profile().withRole('admin').create();
		const klass = await TestData.class().withName('3e consentement modif ZZ').create();
		enClasse = (await TestData.profile().withRole('student').create()).id;
		horsClasse = (await TestData.profile().withRole('student').create()).id;
		const { error } = await service
			.from('class_members')
			.insert({ class_id: klass.id, student_id: enClasse, status: 'active' });
		expect(error, 'le décor n’a pas pu être posé').toBeNull();
		profId = teacher.id;
		prof = await clientFor(teacher.email);
		admin = await clientFor(adminProfile.email);
	});

	beforeEach(async () => {
		await purger();
	});

	afterAll(async () => {
		await purger();
		await cleanupAllTestData();
	});

	const CAS: [string, Statut, Database['public']['Tables']['parental_consents']['Update']][] = [
		['réécrire l’adresse d’une demande accordée', 'granted', { parent_email: 'b.zz@example.com' }],
		[
			'réécrire l’adresse d’une demande en attente',
			'pending',
			{ parent_email: 'b.zz@example.com' }
		],
		['rouvrir une demande fermée', 'expired', { status: 'pending', expires_at: DEMAIN }],
		['retirer un accord', 'granted', { status: 'expired' }],
		['remettre le compteur d’envois à zéro', 'pending', { email_count: 0 }]
	];

	describe.each([
		['le prof, élève en classe', () => prof, () => enClasse],
		['le prof, élève hors classe', () => prof, () => horsClasse],
		['l’admin', () => admin, () => enClasse]
	])('%s', (_qui, client, eleve) => {
		it.each(CAS)('ne peut pas %s', async (_cas, status, changement) => {
			const { id } = await poser(eleve(), status);
			const avant = await lire(id);
			const { error } = await client()
				.from('parental_consents')
				.update(changement)
				.eq('id', id)
				.select('id');
			expect(error?.code).toBe('42501');
			expect(await lire(id)).toEqual(avant);
		});

		it('ne peut pas supprimer une demande accordée', async () => {
			const { id } = await poser(eleve(), 'granted');
			const avant = await lire(id);
			const { error } = await client().from('parental_consents').delete().eq('id', id).select('id');
			expect(error?.code).toBe('42501');
			expect(await lire(id)).toEqual(avant);
		});

		it('lit toujours la demande (témoin)', async () => {
			const { id } = await poser(eleve(), 'pending');
			const { data } = await client().from('parental_consents').select('id').eq('id', id);
			expect(data).toHaveLength(1);
		});
	});

	it.each(['UPDATE', 'DELETE', 'TRUNCATE'])(
		'droit %s : aucun pour les rôles de l’API, gardé par le serveur',
		async (droit) => {
			// UPDATE peut aussi être accordé colonne par colonne ; DELETE et TRUNCATE, non.
			const fonction = droit === 'UPDATE' ? 'has_any_column_privilege' : 'has_table_privilege';
			const pg = await connectPostgresClient();
			try {
				const { rows } = await pg.query(
					`select r as role, ${fonction}(r, 'public.parental_consents', $1) as permis
					 from unnest(array['anon', 'authenticated', 'service_role']) r order by r`,
					[droit]
				);
				expect(rows).toEqual([
					{ role: 'anon', permis: false },
					{ role: 'authenticated', permis: false },
					{ role: 'service_role', permis: true }
				]);
			} finally {
				await pg.end();
			}
		}
	);

	it('supprimer le compte de l’élève emporte toujours ses demandes', async () => {
		const partant = (await TestData.profile().withRole('student').create()).id;
		const { id } = await poser(partant, 'granted');
		const { error } = await service.auth.admin.deleteUser(partant);
		expect(error).toBeNull();
		const { data } = await service.from('parental_consents').select('id').eq('id', id);
		expect(data).toEqual([]);
	});

	it('la garde refuse encore si le droit UPDATE était rendu (seconde barrière)', async () => {
		const { id } = await poser(enClasse, 'granted');
		const pg = await connectPostgresClient();
		await pg.query('begin');
		try {
			await pg.query('grant update on public.parental_consents to authenticated');
			await pg.query(`select set_config('request.jwt.claims', $1, true)`, [
				JSON.stringify({ sub: profId, role: 'authenticated' })
			]);
			await pg.query('set local role authenticated');
			await expect(
				pg.query(
					`update public.parental_consents set parent_email = 'b.zz@example.com' where id = $1`,
					[id]
				)
			).rejects.toMatchObject({
				code: '42501',
				message: expect.stringContaining('modifiée que par le serveur')
			});
		} finally {
			await pg.query('rollback');
			await pg.end();
		}
	});

	it('le serveur modifie toujours une demande', async () => {
		const { id } = await poser(enClasse, 'expired');
		const { data, error } = await service
			.from('parental_consents')
			.update({ parent_email: 'b.zz@example.com' })
			.eq('id', id)
			.select('parent_email');
		expect(error).toBeNull();
		expect(data).toEqual([{ parent_email: 'b.zz@example.com' }]);
	});

	it('demande fermée dont l’échéance n’est pas passée : son lien n’accorde rien', async () => {
		const { id, token } = await poser(enClasse, 'expired');
		expect(await accorder(token)).toMatchObject({ success: false, error: 'TOKEN_EXPIRED' });
		expect((await lire(id)).status).toBe('expired');
	});

	it('le parent clique pendant la fermeture : la demande reste fermée', async () => {
		const { id, token } = await poser(enClasse, 'pending');
		const pg = await connectPostgresClient();
		let clic: ReturnType<typeof accorder> | undefined;
		await pg.query('begin');
		try {
			await pg.query(
				`update public.parental_consents set status = 'expired', expires_at = now() where id = $1`,
				[id]
			);
			clic = accorder(token);
			// Le clic doit attendre le verrou de la fermeture avant qu'elle soit validée.
			await expect
				.poll(
					async () =>
						(
							await pg.query(
								`select count(*)::int as n from pg_locks l where not l.granted and pg_backend_pid() = any(pg_blocking_pids(l.pid))`
							)
						).rows[0].n,
					{ timeout: 5000 }
				)
				.toBeGreaterThan(0);
		} finally {
			await pg.query('commit');
			await pg.end();
			// Attente en échec : ne pas laisser le clic courir pendant le test suivant.
			await clic?.catch(() => {});
		}
		expect(await clic).toMatchObject({ success: false, error: 'TOKEN_EXPIRED' });
		expect(await lire(id)).toMatchObject({ status: 'expired', consent_given_at: null });
	});

	it('demande en attente : son lien accorde toujours (témoin)', async () => {
		const { id, token } = await poser(enClasse, 'pending');
		expect(await accorder(token)).toMatchObject({ success: true });
		expect((await lire(id)).status).toBe('granted');
	});
});
