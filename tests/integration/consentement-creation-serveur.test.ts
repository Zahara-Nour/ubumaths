/**
 * Accord des parents : la demande est créée par le serveur seul (T53)
 * ===================================================================
 *
 * Qui crée la demande choisit l'empreinte du lien, donc connaîtrait le lien qui l'accorde.
 * La garde Q76 refuse toute création aux rôles de l'API ; l'action « Modifier l'adresse du
 * parent » de la page prof crée la demande par le client service, après avoir vérifié
 * l'accès à l'élève.
 *
 * Ce que le fichier prouve, avec la vraie action et la vraie base de test :
 *   1. sans demande, l'action du prof crée une demande en attente à l'adresse donnée ;
 *   2. demande en attente à une autre adresse : l'ancienne est fermée, une nouvelle est créée ;
 *   3. le prof, par son propre client, ne crée toujours rien (42501) ;
 *   4. élève hors classe (T55) : l'adresse se change aussi, demande en attente ou expirée ;
 *      une demande accordée reste intacte ;
 *   5. la page liste l'élève hors classe dans « Non assignés », et lui seul.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, beforeEach, afterAll, vi } from 'vitest';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import {
	createServiceRoleClient,
	cleanupAllTestData
} from '../helpers/database/trigger-test-helpers';
import { DEFAULT_TEST_PASSWORD } from '../helpers/database/supabase-client';
import { TestData } from '../helpers/database/test-data-factory';
import type { Database } from '#lib/types/database.ts';
import { newConsentLink } from '#lib/server/parental-consent-requests.ts';

// Le client service des modules serveur lit process.env (qui peut viser la prod via .env) :
// on le branche explicitement sur la base LOCALE de test.
vi.mock('#lib/server/serviceRoleClient.ts', async () => {
	const helpers = await import('../helpers/database/trigger-test-helpers');
	return { createServiceRoleClient: helpers.createServiceRoleClient };
});

// La session est hors sujet : le prof est celui du décor.
const { prof: profConnecte } = vi.hoisted(() => ({ prof: { id: '' } }));
vi.mock('#lib/server/middleware/auth.ts', () => ({
	requireRole: vi.fn(async () => ({ user: { id: profConnecte.id } })),
	requireRoles: vi.fn()
}));

const { actions, load } =
	await import('../../src/routes/(protected)/dashboard/teacher/consent/+page.server');

// ============================================================================
// CONSTANTS
// ============================================================================

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';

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

async function demandes(studentId: string) {
	const { data, error } = await service
		.from('parental_consents')
		.select('id, status, parent_email')
		.eq('student_id', studentId)
		.order('created_at', { ascending: true });
	if (error) throw new Error(error.message);
	return data;
}

// ============================================================================
// TESTS
// ============================================================================

describe('accord des parents : demande créée par le serveur seul (T53)', () => {
	let studentId: string;
	let prof: SupabaseClient<Database>;

	async function changerAdresse(parentEmail: string, eleveId = studentId) {
		const form = new FormData();
		form.set('studentId', eleveId);
		form.set('parentEmail', parentEmail);
		return actions.updateParentEmail({
			request: new Request('http://localhost/dashboard/teacher/consent', {
				method: 'POST',
				body: form
			}),
			locals: { supabase: prof }
		} as never);
	}

	beforeAll(async () => {
		await cleanupAllTestData();
		const teacher = await TestData.profile().withRole('teacher').create();
		profConnecte.id = teacher.id;
		const klass = await TestData.class().withName('3e consentement serveur ZZ').create();
		const eleve = await TestData.profile().withRole('student').create();
		studentId = eleve.id;
		const { error } = await service
			.from('class_members')
			.insert({ class_id: klass.id, student_id: studentId, status: 'active' });
		expect(error, 'le décor n’a pas pu être posé').toBeNull();
		prof = await clientFor(teacher.email);
	});

	afterAll(async () => {
		await service.from('parental_consents').delete().eq('student_id', studentId);
		await cleanupAllTestData();
	});

	it('sans demande, l’action du prof crée une demande en attente', async () => {
		expect(await changerAdresse('a.zz-serveur@example.com')).toEqual({ success: true });
		expect(await demandes(studentId)).toMatchObject([
			{ status: 'pending', parent_email: 'a.zz-serveur@example.com' }
		]);
	});

	it('autre adresse : l’ancienne demande est fermée, une nouvelle est créée', async () => {
		expect(await changerAdresse('b.zz-serveur@example.com')).toEqual({ success: true });
		expect(await demandes(studentId)).toMatchObject([
			{ status: 'expired', parent_email: 'a.zz-serveur@example.com' },
			{ status: 'pending', parent_email: 'b.zz-serveur@example.com' }
		]);
	});

	it('le prof, par son propre client, ne crée toujours rien', async () => {
		const { error } = await prof.from('parental_consents').insert({
			student_id: studentId,
			parent_email: 'c.zz-serveur@example.com',
			consent_token_hash: newConsentLink().hash
		});
		expect(error?.code).toBe('42501');
		expect(await demandes(studentId)).toHaveLength(2);
	});

	// La policy UPDATE du prof exige une ligne class_members : par son client, zéro ligne,
	// donc 409 (T55). Le serveur écrit par le client service.
	describe('élève hors classe (T55)', () => {
		let horsClasseId: string;

		beforeAll(async () => {
			horsClasseId = (await TestData.profile().withRole('student').create()).id;
			const { count } = await service
				.from('class_members')
				.select('*', { count: 'exact', head: true })
				.eq('student_id', horsClasseId);
			expect(count, 'l’élève doit être hors classe').toBe(0);
		});

		beforeEach(async () => {
			await service.from('parental_consents').delete().eq('student_id', horsClasseId);
		});

		afterAll(async () => {
			await service.from('parental_consents').delete().eq('student_id', horsClasseId);
		});

		async function poser(status: 'pending' | 'granted' | 'expired') {
			const { error } = await service.from('parental_consents').insert({
				student_id: horsClasseId,
				parent_email: 'd.zz-serveur@example.com',
				status,
				consent_given_at: status === 'granted' ? new Date().toISOString() : null,
				consent_token_hash: newConsentLink().hash
			});
			expect(error, 'la demande n’a pas pu être posée').toBeNull();
		}

		it('la page le montre dans « Non assignés », l’élève en classe dans sa classe', async () => {
			await poser('pending');
			const page = (await load({ locals: { supabase: prof } } as never)) as {
				classes: { name: string; students: { id: string; parent_email: string | null }[] }[];
			};
			// « Non assignés » peut aussi contenir un compte fixe de la base de test.
			const groupesDe = (id: string) =>
				page.classes.filter((c) => c.students.some((s) => s.id === id)).map((c) => c.name);
			expect(groupesDe(studentId)).toEqual(['3e consentement serveur ZZ']);
			expect(groupesDe(horsClasseId)).toEqual(['Non assignés']);
			const horsClasse = page.classes.at(-1)?.students.find((s) => s.id === horsClasseId);
			expect(horsClasse?.parent_email).toBe('d.zz-serveur@example.com');
		});

		it('demande en attente : fermée, une nouvelle est créée', async () => {
			await poser('pending');
			expect(await changerAdresse('e.zz-serveur@example.com', horsClasseId)).toEqual({
				success: true
			});
			expect(await demandes(horsClasseId)).toMatchObject([
				{ status: 'expired', parent_email: 'd.zz-serveur@example.com' },
				{ status: 'pending', parent_email: 'e.zz-serveur@example.com' }
			]);
		});

		it('demande expirée : adresse mise à jour', async () => {
			await poser('expired');
			expect(await changerAdresse('e.zz-serveur@example.com', horsClasseId)).toEqual({
				success: true
			});
			expect(await demandes(horsClasseId)).toMatchObject([
				{ status: 'expired', parent_email: 'e.zz-serveur@example.com' }
			]);
		});

		it('demande accordée : 409, adresse intacte', async () => {
			await poser('granted');
			expect(await changerAdresse('e.zz-serveur@example.com', horsClasseId)).toMatchObject({
				status: 409
			});
			expect(await demandes(horsClasseId)).toMatchObject([
				{ status: 'granted', parent_email: 'd.zz-serveur@example.com' }
			]);
		});
	});
});
