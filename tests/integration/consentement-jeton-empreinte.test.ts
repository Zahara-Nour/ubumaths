/**
 * Accord des parents : le lien n'est gardé qu'en empreinte (T52)
 * ===============================================================
 *
 * Avant : `parental_consents.consent_token`, le code du lien envoyé au parent, était gardé en
 * clair, lisible par le prof et l'admin ; une copie de la base suffisait à donner l'accord à la
 * place du parent tant que la demande était en attente. Le carnet et les invitations ne gardent
 * que l'empreinte (SHA-256) de leur lien ; l'accord des parents fait désormais pareil.
 *
 * Ce que le fichier prouve (ROUGE avant la migration `consentement_jeton_empreinte`) :
 *   1. une demande créée comme avant (sans empreinte) reçoit l'empreinte de son code : les
 *      liens déjà envoyés, et ceux de l'ancien code pendant la mise en prod, marchent encore ;
 *   2. une demande créée avec la seule empreinte (ce que fait le serveur) s'ouvre et
 *      s'accorde par son lien ;
 *   3. le code gardé en clair n'ouvre plus rien quand l'empreinte est celle d'un autre code ;
 *   4. le serveur change l'empreinte au renvoi du lien : l'ancien lien est refusé, le
 *      nouveau accorde ;
 *   5. le prof, lui, ne la change pas (garde Q76 : un lien reçu pour un élève ne se
 *      déplace pas sur la demande d'un autre) ;
 *   6. l'ancien code du serveur, client du prof, crée encore une demande sans empreinte ;
 *   7. une empreinte mal formée est refusée.
 *
 * @vitest-environment node
 */
import { createHash, randomUUID } from 'node:crypto';
import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import {
	createServiceRoleClient,
	cleanupAllTestData
} from '../helpers/database/trigger-test-helpers';
import { DEFAULT_TEST_PASSWORD } from '../helpers/database/supabase-client';
import { getPostgresClient } from '../helpers/database/postgres-client';
import { TestData } from '../helpers/database/test-data-factory';
import type { Database } from '#lib/types/database.ts';

// ============================================================================
// CONSTANTS
// ============================================================================

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';

const PARENT_EMAIL = 'parent.zz-empreinte@example.com';

const service = createServiceRoleClient();

// ============================================================================
// HELPERS
// ============================================================================

function empreinte(token: string): string {
	return createHash('sha256').update(token).digest('hex');
}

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

/** Ce que lit la page /consent/[token]. */
async function ouvrir(token: string): Promise<{ success: boolean; error?: string }> {
	const { data, error } = await service.rpc('get_consent_info', { p_token: token });
	if (error) throw new Error(error.message);
	return data as { success: boolean; error?: string };
}

/** Ce que fait la page /consent/[token] quand le parent accepte. */
async function accorder(token: string): Promise<{ success: boolean; error?: string }> {
	const { data, error } = await service.rpc('grant_parental_consent', {
		p_token: token,
		p_ip: '198.51.100.8',
		p_user_agent: 'Firefox'
	});
	if (error) throw new Error(error.message);
	return data as { success: boolean; error?: string };
}

// ============================================================================
// TESTS
// ============================================================================

describe('accord des parents : lien gardé en empreinte (T52)', () => {
	let studentId: string;
	let prof: SupabaseClient<Database>;

	beforeAll(async () => {
		await cleanupAllTestData();
		const teacher = await TestData.profile().withRole('teacher').create();
		const klass = await TestData.class().withName('3e consentement empreinte ZZ').create();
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

	it('une demande créée sans empreinte reçoit celle de son code, et son lien accorde', async () => {
		// Insertion de l'ancien code : sans empreinte (les types d'aujourd'hui l'exigent, d'où le SQL).
		const pg = await getPostgresClient();
		const { rows } = await pg.query<{
			id: string;
			consent_token: string;
			consent_token_hash: string;
		}>(
			`insert into public.parental_consents (student_id, parent_email)
			 values ($1, $2) returning id, consent_token, consent_token_hash`,
			[studentId, PARENT_EMAIL]
		);
		const [ligne] = rows;
		expect(ligne.consent_token_hash).toBe(empreinte(ligne.consent_token));
		expect(await accorder(ligne.consent_token)).toMatchObject({ success: true });
		await service.from('parental_consents').delete().eq('id', ligne.id);
	});

	it('une demande créée avec la seule empreinte s’ouvre et s’accorde par son lien', async () => {
		const token = randomUUID();
		const { data, error } = await service
			.from('parental_consents')
			.insert({
				student_id: studentId,
				parent_email: PARENT_EMAIL,
				consent_token_hash: empreinte(token)
			})
			.select('id')
			.single();
		expect(error).toBeNull();
		expect(await ouvrir(token)).toMatchObject({ success: true });
		expect(await accorder(token)).toMatchObject({ success: true });
		await service.from('parental_consents').delete().eq('id', data!.id);
	});

	it('le code gardé en clair n’ouvre plus rien', async () => {
		const token = randomUUID();
		const { data, error } = await service
			.from('parental_consents')
			.insert({
				student_id: studentId,
				parent_email: PARENT_EMAIL,
				consent_token_hash: empreinte(token)
			})
			.select('id, consent_token')
			.single();
		expect(error).toBeNull();
		expect(data!.consent_token).not.toBe(token);
		expect(await ouvrir(data!.consent_token)).toMatchObject({
			success: false,
			error: 'TOKEN_NOT_FOUND'
		});
		expect(await accorder(data!.consent_token)).toMatchObject({
			success: false,
			error: 'TOKEN_NOT_FOUND'
		});
		await service.from('parental_consents').delete().eq('id', data!.id);
	});

	it('renvoi du lien par le serveur : l’ancien lien est refusé, le nouveau accorde', async () => {
		const ancien = randomUUID();
		const nouveau = randomUUID();
		const { data: demande, error } = await prof
			.from('parental_consents')
			.insert({
				student_id: studentId,
				parent_email: PARENT_EMAIL,
				consent_token_hash: empreinte(ancien)
			})
			.select('id')
			.single();
		expect(error).toBeNull();

		// Ce que fait /api/consent/send-email : client service.
		const { data: changees, error: updateError } = await service
			.from('parental_consents')
			.update({ consent_token_hash: empreinte(nouveau) })
			.eq('id', demande!.id)
			.select('id');
		expect(updateError).toBeNull();
		expect(changees).toHaveLength(1);

		expect(await ouvrir(ancien)).toMatchObject({ success: false, error: 'TOKEN_NOT_FOUND' });
		expect(await accorder(nouveau)).toMatchObject({ success: true });
		await service.from('parental_consents').delete().eq('id', demande!.id);
	});

	it('le prof ne change pas l’empreinte d’une demande (lien déplacé d’un élève à un autre)', async () => {
		const lien = randomUUID();
		const { data: demande, error } = await prof
			.from('parental_consents')
			.insert({
				student_id: studentId,
				parent_email: PARENT_EMAIL,
				consent_token_hash: empreinte(randomUUID())
			})
			.select('id')
			.single();
		expect(error).toBeNull();

		const { error: updateError } = await prof
			.from('parental_consents')
			.update({ consent_token_hash: empreinte(lien) })
			.eq('id', demande!.id)
			.select('id');
		expect(updateError?.code).toBe('42501');
		expect(await ouvrir(lien)).toMatchObject({ success: false, error: 'TOKEN_NOT_FOUND' });
		await service.from('parental_consents').delete().eq('id', demande!.id);
	});

	it('l’ancien code du serveur (client du prof, sans empreinte) crée encore une demande', async () => {
		// Entre le db:migrate et le deploy:prod : insertion sans empreinte, que les types
		// d'aujourd'hui refusent, d'où la conversion.
		type Insert = Database['public']['Tables']['parental_consents']['Insert'];
		const ancienneInsertion = {
			student_id: studentId,
			parent_email: PARENT_EMAIL,
			status: 'pending',
			email_count: 0
		} as unknown as Insert;
		const { data, error } = await prof
			.from('parental_consents')
			.insert(ancienneInsertion)
			.select('id, consent_token, consent_token_hash')
			.single();
		expect(error).toBeNull();
		expect(data?.consent_token_hash).toBe(empreinte(data!.consent_token));
		await service.from('parental_consents').delete().eq('id', data!.id);
	});

	it('une empreinte mal formée est refusée', async () => {
		const { error } = await service.from('parental_consents').insert({
			student_id: studentId,
			parent_email: PARENT_EMAIL,
			consent_token_hash: 'pas-une-empreinte'
		});
		expect(error?.code).toBe('23514');
	});
});
