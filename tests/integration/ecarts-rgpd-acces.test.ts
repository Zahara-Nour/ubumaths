/**
 * Lot d'écarts `rgpd-acces` : T39, T40, L163, L174
 * ================================================
 *
 * Questions d'accès tranchées par David le 2026-12-13
 * (docs/wip/ecarts-rgpd-acces-progress.md) :
 *
 * T39 — modération :
 *   - le prof lit le fil d'un message SIGNALÉ ; un message non signalé est refusé ;
 *   - le nombre de messages précédents est borné à 50 par la base ;
 *   - le prof supprime un message signalé écrit par un élève, pas celui de l'admin ;
 *     refus = rien d'écrit (signalement toujours « pending ») ; l'admin supprime tout.
 * T40 — profils : le prof écrit le statut d'un élève, pas celui de l'admin.
 * L163 — exercices : l'élève enregistre sa réponse à un exercice assigné par son
 *   auteur ; ni une assignation « public », ni une assignation posée par un autre
 *   que l'auteur ne l'ouvrent.
 * L174 — journal d'audit : le prof ne lit plus `audit_logs` d'un élève ; l'admin oui.
 *
 * Tout passe par le client du compte (ce que la RLS et les gardes laissent faire).
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import {
	createServiceRoleClient,
	cleanupAllTestData
} from '../helpers/database/trigger-test-helpers';
import { DEFAULT_TEST_PASSWORD } from '../helpers/database/supabase-client';
import { TestData } from '../helpers/database/test-data-factory';
import type { Database } from '#lib/types/database.ts';

// ============================================================================
// CONSTANTES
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
	if (error) throw new Error(`sign-in failed for ${email}: ${error.message}`);
	return client;
}

async function conversation(): Promise<string> {
	const { data, error } = await service
		.from('conversations')
		.insert({ is_group: false })
		.select('id')
		.single();
	if (error || !data) throw new Error(`conversation impossible : ${error?.message}`);
	return data.id;
}

async function envoyer(
	conversationId: string,
	senderId: string,
	text: string,
	createdAt: string
): Promise<string> {
	const { data, error } = await service
		.from('messages')
		.insert({
			conversation_id: conversationId,
			sender_id: senderId,
			content: { type: 'doc', content: [{ type: 'paragraph', content: [{ type: 'text', text }] }] },
			created_at: createdAt
		})
		.select('id')
		.single();
	if (error || !data) throw new Error(`message impossible : ${error?.message}`);
	return data.id;
}

async function signaler(messageId: string, reportedBy: string): Promise<string> {
	const { data, error } = await service
		.from('message_reports')
		.insert({ message_id: messageId, reported_by: reportedBy, reason: 'inappropriate' })
		.select('id')
		.single();
	if (error || !data) throw new Error(`signalement impossible : ${error?.message}`);
	return data.id;
}

/** Instant `i` minutes après une origine fixe, pour ordonner les messages. */
function minute(i: number): string {
	return new Date(Date.UTC(2026, 0, 1, 8, i)).toISOString();
}

// ============================================================================
// TESTS
// ============================================================================

describe('lot rgpd-acces', () => {
	let teacher: SupabaseClient<Database>;
	let admin: SupabaseClient<Database>;
	let student: SupabaseClient<Database>;
	let teacherId: string;
	let adminId: string;
	let studentId: string;
	let otherStudentId: string;
	const conversations: string[] = [];

	beforeAll(async () => {
		await cleanupAllTestData();
		const t = await TestData.profile().withRole('teacher').create();
		const a = await TestData.profile().withRole('admin').create();
		const s = await TestData.profile().withRole('student').create();
		const o = await TestData.profile().withRole('student').create();
		teacherId = t.id;
		adminId = a.id;
		studentId = s.id;
		otherStudentId = o.id;
		teacher = await clientFor(t.email);
		admin = await clientFor(a.email);
		student = await clientFor(s.email);
	});

	afterAll(async () => {
		if (conversations.length > 0) {
			const { data: msgs } = await service
				.from('messages')
				.select('id')
				.in('conversation_id', conversations);
			const ids = (msgs ?? []).map((m) => m.id);
			if (ids.length > 0) await service.from('message_reports').delete().in('message_id', ids);
			await service.from('messages').delete().in('conversation_id', conversations);
			await service.from('conversations').delete().in('id', conversations);
		}
		await service.from('audit_logs').delete().eq('record_id', studentId);
		await cleanupAllTestData();
	});

	// ------------------------------------------------------------------------
	// T39
	// ------------------------------------------------------------------------
	describe('T39 — contexte de modération', () => {
		let signale: string;
		let nonSignale: string;
		let signalement: string;

		beforeAll(async () => {
			const conv = await conversation();
			const autre = await conversation();
			conversations.push(conv, autre);
			// 60 messages avant le message signalé, pour éprouver le plafond de 50
			for (let i = 0; i < 60; i++) {
				await envoyer(conv, i % 2 ? studentId : otherStudentId, `zz-avant-${i}`, minute(i));
			}
			signale = await envoyer(conv, studentId, 'zz-signale', minute(60));
			signalement = await signaler(signale, otherStudentId);
			await envoyer(autre, otherStudentId, 'zz-prive-1', minute(0));
			nonSignale = await envoyer(autre, studentId, 'zz-prive-2', minute(1));
		});

		it('message signalé : le prof lit le message et ce qui le précède', async () => {
			const { data, error } = await teacher.rpc('get_message_context_for_moderation', {
				p_message_id: signale,
				p_before_count: 10
			});
			expect(error).toBeNull();
			expect(data).toHaveLength(11);
			expect(data?.filter((m) => m.is_reported_message).map((m) => m.id)).toEqual([signale]);
		});

		it('message non signalé : refusé', async () => {
			const { data, error } = await teacher.rpc('get_message_context_for_moderation', {
				p_message_id: nonSignale,
				p_before_count: 10
			});
			expect(error?.code).toBe('42501');
			expect(data ?? []).toHaveLength(0);
		});

		it('identifiant inconnu : même refus qu’un message non signalé', async () => {
			const { error } = await teacher.rpc('get_message_context_for_moderation', {
				p_message_id: '00000000-0000-4000-8000-000000000000',
				p_before_count: 10
			});
			expect(error?.code).toBe('42501');
		});

		it('le prof ne fait pas pointer un signalement sur un autre message', async () => {
			const { error } = await teacher
				.from('message_reports')
				.update({ message_id: nonSignale })
				.eq('id', signalement)
				.select('id');
			expect(error?.code).toBe('42501');
			const { data: row } = await service
				.from('message_reports')
				.select('message_id')
				.eq('id', signalement)
				.single();
			expect(row?.message_id).toBe(signale);
			const { error: lecture } = await teacher.rpc('get_message_context_for_moderation', {
				p_message_id: nonSignale,
				p_before_count: 10
			});
			expect(lecture?.code).toBe('42501');
		});

		it('le prof change toujours le statut d’un signalement', async () => {
			const { data, error } = await teacher
				.from('message_reports')
				.update({ review_notes: 'zz-note' })
				.eq('id', signalement)
				.select('id');
			expect(error).toBeNull();
			expect(data).toHaveLength(1);
		});

		it('plafond de 50 messages précédents tenu par la base', async () => {
			const { data, error } = await teacher.rpc('get_message_context_for_moderation', {
				p_message_id: signale,
				p_before_count: 1000
			});
			expect(error).toBeNull();
			expect(data).toHaveLength(51);
		});
	});

	describe('T39 — suppression d’un message signalé', () => {
		let conv: string;

		beforeAll(async () => {
			conv = await conversation();
			conversations.push(conv);
		});

		async function etat(reportId: string, messageId: string) {
			const { data: r } = await service
				.from('message_reports')
				.select('status')
				.eq('id', reportId)
				.single();
			const { data: m } = await service
				.from('messages')
				.select('deleted_at')
				.eq('id', messageId)
				.single();
			return { status: r?.status, supprime: m?.deleted_at !== null };
		}

		it('le prof supprime le message d’un élève', async () => {
			const msg = await envoyer(conv, studentId, 'zz-eleve', minute(1));
			const report = await signaler(msg, otherStudentId);
			const { error } = await teacher.rpc('review_report', {
				p_report_id: report,
				p_new_status: 'actioned',
				p_delete_message: true
			});
			expect(error).toBeNull();
			expect(await etat(report, msg)).toEqual({ status: 'actioned', supprime: true });
		});

		it('le prof ne supprime pas le message de l’admin, et rien n’est écrit', async () => {
			const msg = await envoyer(conv, adminId, 'zz-admin', minute(2));
			const report = await signaler(msg, studentId);
			const { error } = await teacher.rpc('review_report', {
				p_report_id: report,
				p_new_status: 'actioned',
				p_delete_message: true
			});
			expect(error?.code).toBe('42501');
			expect(await etat(report, msg)).toEqual({ status: 'pending', supprime: false });
		});

		it('le prof classe sans suppression le signalement d’un message de l’admin', async () => {
			const msg = await envoyer(conv, adminId, 'zz-admin-2', minute(3));
			const report = await signaler(msg, studentId);
			const { error } = await teacher.rpc('review_report', {
				p_report_id: report,
				p_new_status: 'dismissed',
				p_delete_message: false
			});
			expect(error).toBeNull();
			expect(await etat(report, msg)).toEqual({ status: 'dismissed', supprime: false });
		});

		it('l’admin supprime le message du prof', async () => {
			const msg = await envoyer(conv, teacherId, 'zz-prof', minute(4));
			const report = await signaler(msg, studentId);
			const { error } = await admin.rpc('review_report', {
				p_report_id: report,
				p_new_status: 'actioned',
				p_delete_message: true
			});
			expect(error).toBeNull();
			expect(await etat(report, msg)).toEqual({ status: 'actioned', supprime: true });
		});
	});

	// ------------------------------------------------------------------------
	// T40
	// ------------------------------------------------------------------------
	describe('T40 — statut des profils', () => {
		it('le prof change le statut d’un élève', async () => {
			const { data, error } = await teacher
				.from('profiles')
				.update({ status: 'rejected' })
				.eq('id', otherStudentId)
				.select('id');
			expect(error).toBeNull();
			expect(data).toHaveLength(1);
			await service.from('profiles').update({ status: 'approved' }).eq('id', otherStudentId);
		});

		it('le prof ne change pas le statut ni l’école de l’admin', async () => {
			const { data, error } = await teacher
				.from('profiles')
				.update({ status: 'rejected', school_id: null })
				.eq('id', adminId)
				.select('id');
			expect(error).toBeNull();
			expect(data ?? []).toHaveLength(0);
			const { data: row } = await service
				.from('profiles')
				.select('status')
				.eq('id', adminId)
				.single();
			expect(row?.status).toBe('approved');
		});

		// Cas rouge réel sans la migration : le prof LIT un profil « pending »
		// (« Teachers can view pending users for approval »), donc l'ancienne policy
		// le laissait écrire un profil d'admin en attente (un second prof est
		// refusé par l'invariant mono-professeur).
		it('le prof n’approuve pas un compte d’admin en attente ; l’admin oui', async () => {
			const p = await TestData.profile().withRole('admin').create();
			await service.from('profiles').update({ status: 'pending' }).eq('id', p.id);

			const { data: vu } = await teacher.from('profiles').select('id').eq('id', p.id);
			expect(vu).toHaveLength(1);

			const { data, error } = await teacher
				.from('profiles')
				.update({ status: 'approved' })
				.eq('id', p.id)
				.select('id');
			expect(error).toBeNull();
			expect(data ?? []).toHaveLength(0);
			const { data: row } = await service.from('profiles').select('status').eq('id', p.id).single();
			expect(row?.status).toBe('pending');

			const { data: parAdmin } = await admin
				.from('profiles')
				.update({ status: 'approved' })
				.eq('id', p.id)
				.select('id');
			expect(parAdmin).toHaveLength(1);
		});

		it('l’admin change toujours le statut d’un élève', async () => {
			const { data, error } = await admin
				.from('profiles')
				.update({ status: 'pending' })
				.eq('id', otherStudentId)
				.select('id');
			expect(error).toBeNull();
			expect(data).toHaveLength(1);
			await service.from('profiles').update({ status: 'approved' }).eq('id', otherStudentId);
		});
	});

	// ------------------------------------------------------------------------
	// L163
	// ------------------------------------------------------------------------
	describe('L163 — enregistrer sa réponse à un exercice assigné', () => {
		let parAuteur: string;
		let parPublic: string;
		let parAutre: string;
		let parClasse: string;

		beforeAll(async () => {
			const mk = async () => ((await TestData.exercise(teacherId).create()) as { id: string }).id;
			parAuteur = await mk();
			parPublic = await mk();
			parAutre = await mk();
			parClasse = await mk();
			const classe = await TestData.class(teacherId).create();
			const { error: membre } = await service
				.from('class_members')
				.insert({ class_id: classe.id, student_id: studentId, status: 'active' });
			if (membre) throw new Error(`membre impossible : ${membre.message}`);
			const { error } = await service.from('exercise_assignments').insert([
				{
					exercise_id: parAuteur,
					assigned_by: teacherId,
					assigned_to_type: 'student',
					student_id: studentId,
					is_active: true
				},
				{
					exercise_id: parPublic,
					assigned_by: teacherId,
					assigned_to_type: 'public',
					is_active: true
				},
				{
					exercise_id: parClasse,
					assigned_by: teacherId,
					assigned_to_type: 'class',
					class_id: classe.id,
					is_active: true
				},
				{
					exercise_id: parAutre,
					assigned_by: adminId,
					assigned_to_type: 'student',
					student_id: studentId,
					is_active: true
				}
			]);
			if (error) throw new Error(`assignations impossibles : ${error.message}`);
		});

		async function enregistrer(exerciseId: string) {
			return student
				.from('exercise_completions')
				.insert({ exercise_id: exerciseId, student_id: studentId })
				.select('id');
		}

		it('assignation posée par l’auteur : la réponse s’enregistre', async () => {
			const { data, error } = await enregistrer(parAuteur);
			expect(error).toBeNull();
			expect(data).toHaveLength(1);
		});

		it('assignation « public » : refusée', async () => {
			const { error } = await enregistrer(parPublic);
			expect(error?.code).toBe('42501');
		});

		it('assignation posée par un autre que l’auteur : refusée', async () => {
			const { error } = await enregistrer(parAutre);
			expect(error?.code).toBe('42501');
		});

		it('assignation à sa classe posée par l’auteur : la réponse s’enregistre', async () => {
			const { data, error } = await enregistrer(parClasse);
			expect(error).toBeNull();
			expect(data).toHaveLength(1);
		});

		it('une réponse existante à une assignation « public » ne se modifie plus', async () => {
			const { data: ligne, error: insertion } = await service
				.from('exercise_completions')
				.insert({ exercise_id: parPublic, student_id: studentId })
				.select('id')
				.single();
			if (insertion || !ligne) throw new Error(`complétion impossible : ${insertion?.message}`);
			const { data, error } = await student
				.from('exercise_completions')
				.update({ view_count: 2 })
				.eq('id', ligne.id)
				.select('id');
			expect(error).toBeNull();
			expect(data ?? []).toHaveLength(0);
		});

		it('le prof enregistre toujours sa propre réponse', async () => {
			const { data, error } = await teacher
				.from('exercise_completions')
				.insert({ exercise_id: parPublic, student_id: teacherId })
				.select('id');
			expect(error).toBeNull();
			expect(data).toHaveLength(1);
		});
	});

	// ------------------------------------------------------------------------
	// L174
	// ------------------------------------------------------------------------
	describe('L174 — journal d’audit', () => {
		// Le déclencheur d'audit écrit aussi des lignes sur ce profil : on ne compte que la nôtre.
		let ligneId: string;

		beforeAll(async () => {
			const { data, error } = await service
				.from('audit_logs')
				.insert({
					user_id: studentId,
					action: 'UPDATE',
					table_name: 'profiles',
					record_id: studentId,
					old_values: { email: 'zz-eleve@exemple.invalid' }
				})
				.select('id')
				.single();
			if (error || !data) throw new Error(`journal impossible : ${error?.message}`);
			ligneId = data.id;
		});

		async function lignes(client: SupabaseClient<Database>) {
			const { data, error } = await client.from('audit_logs').select('id').eq('id', ligneId);
			expect(error).toBeNull();
			return (data ?? []).length;
		}

		it('le prof ne lit pas le journal d’un élève', async () => {
			expect(await lignes(teacher)).toBe(0);
		});

		it('l’admin le lit', async () => {
			expect(await lignes(admin)).toBe(1);
		});

		it('l’élève lit le sien', async () => {
			expect(await lignes(student)).toBe(1);
		});
	});
});
