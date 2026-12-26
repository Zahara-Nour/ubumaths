/**
 * Lot d'écarts `rgpd-acces`, seconde PR : T41, T42
 * ================================================
 *
 * Questions d'accès tranchées par David le 2026-12-13
 * (docs/wip/ecarts-rgpd-acces-progress.md) :
 *
 * T41 — lecture des messages du chat :
 *   - le prof (et l'admin) ne lit plus directement une conversation à deux entre
 *     élèves ; il n'y accède que par un signalement (T39,
 *     `get_message_context_for_moderation`) ;
 *   - il garde la lecture des chats de groupe ;
 *   - l'élève lit toujours ses propres conversations.
 * T42 — suppression dans les chats de groupe :
 *   - le prof ne supprime qu'un message d'élève (policy UPDATE et
 *     `soft_delete_message`), comme dans `review_report` ; l'admin supprime tout ;
 *   - `soft_delete_message` refusait mal un message sans auteur (compte supprimé) :
 *     `NULL != auth.uid()` n'est pas vrai, la garde était sautée et n'importe quel
 *     compte le supprimait.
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

async function conversation(
	isGroup: boolean,
	participants: string[],
	extra: { created_by?: string; class_id?: string } = {}
): Promise<string> {
	const { data, error } = await service
		.from('conversations')
		.insert({ is_group: isGroup, name: isGroup ? 'zz-groupe' : null, ...extra })
		.select('id')
		.single();
	if (error || !data) throw new Error(`conversation impossible : ${error?.message}`);
	if (participants.length > 0) {
		const { error: pError } = await service
			.from('conversation_participants')
			.insert(participants.map((user_id) => ({ conversation_id: data.id, user_id })));
		if (pError) throw new Error(`participants impossibles : ${pError.message}`);
	}
	return data.id;
}

async function envoyer(
	conversationId: string,
	senderId: string | null,
	text: string
): Promise<string> {
	const { data, error } = await service
		.from('messages')
		.insert({
			conversation_id: conversationId,
			sender_id: senderId,
			content: { type: 'doc', content: [{ type: 'paragraph', content: [{ type: 'text', text }] }] }
		})
		.select('id')
		.single();
	if (error || !data) throw new Error(`message impossible : ${error?.message}`);
	return data.id;
}

async function signaler(messageId: string, reportedBy: string): Promise<void> {
	const { error } = await service
		.from('message_reports')
		.insert({ message_id: messageId, reported_by: reportedBy, reason: 'inappropriate' });
	if (error) throw new Error(`signalement impossible : ${error.message}`);
}

/** `deleted_at` lu par le client service (la vérité, hors RLS). */
async function supprimeLe(messageId: string): Promise<string | null> {
	const { data, error } = await service
		.from('messages')
		.select('deleted_at')
		.eq('id', messageId)
		.single();
	if (error || !data) throw new Error(`relecture impossible : ${error?.message}`);
	return data.deleted_at;
}

/** `is_flagged` lu par le client service. */
async function marque(messageId: string): Promise<boolean | null> {
	const { data, error } = await service
		.from('messages')
		.select('is_flagged')
		.eq('id', messageId)
		.single();
	if (error || !data) throw new Error(`relecture impossible : ${error?.message}`);
	return data.is_flagged;
}

// ============================================================================
// TESTS
// ============================================================================

describe('lot rgpd-acces, messages', () => {
	let teacher: SupabaseClient<Database>;
	let admin: SupabaseClient<Database>;
	let student: SupabaseClient<Database>;
	let otherStudent: SupabaseClient<Database>;
	let teacherId: string;
	let adminId: string;
	let studentId: string;
	let otherStudentId: string;
	let classId: string;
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
		// Les deux élèves dans une classe : c'est le cas que la policy ouvrait au prof.
		const c = await TestData.class().create();
		classId = c.id;
		const { error } = await service.from('class_members').insert([
			{ class_id: classId, student_id: studentId },
			{ class_id: classId, student_id: otherStudentId }
		]);
		if (error) throw new Error(`class_members impossible : ${error.message}`);
		teacher = await clientFor(t.email);
		admin = await clientFor(a.email);
		student = await clientFor(s.email);
		otherStudent = await clientFor(o.email);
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
			await service.from('conversation_participants').delete().in('conversation_id', conversations);
			await service.from('conversations').delete().in('id', conversations);
		}
		await service.from('class_members').delete().eq('class_id', classId);
		await cleanupAllTestData();
	});

	// ------------------------------------------------------------------------
	// T41
	// ------------------------------------------------------------------------
	describe('T41 — lecture directe des messages', () => {
		let prive: string;
		let messagePrive: string;
		let messageSignale: string;
		let groupe: string;
		let messageGroupe: string;

		beforeAll(async () => {
			prive = await conversation(false, [studentId, otherStudentId]);
			groupe = await conversation(true, [teacherId, studentId, otherStudentId], {
				created_by: teacherId,
				class_id: classId
			});
			conversations.push(prive, groupe);
			messagePrive = await envoyer(prive, studentId, 'zz-a-deux');
			messageSignale = await envoyer(prive, otherStudentId, 'zz-a-deux-signale');
			await signaler(messageSignale, studentId);
			messageGroupe = await envoyer(groupe, studentId, 'zz-groupe');
		});

		it('conversation à deux entre élèves : le prof ne lit aucun message', async () => {
			const { data, error } = await teacher
				.from('messages')
				.select('id')
				.eq('conversation_id', prive);
			expect(error).toBeNull();
			expect(data).toEqual([]);
		});

		it('conversation à deux entre élèves : l’admin ne lit aucun message', async () => {
			const { data, error } = await admin
				.from('messages')
				.select('id')
				.eq('conversation_id', prive);
			expect(error).toBeNull();
			expect(data).toEqual([]);
		});

		it('conversation à deux entre élèves : ni le prof ni l’admin ne lisent la conversation', async () => {
			for (const client of [teacher, admin]) {
				const { data, error } = await client
					.from('conversations')
					.select('id, last_message_preview')
					.eq('id', prive);
				expect(error).toBeNull();
				expect(data).toEqual([]);
			}
		});

		it('chat de groupe : l’admin non participant voit toujours la conversation', async () => {
			const { data, error } = await admin.from('conversations').select('id').eq('id', groupe);
			expect(error).toBeNull();
			expect((data ?? []).map((c) => c.id)).toEqual([groupe]);
		});

		it('conversation à deux : chacun des deux élèves lit toujours ses messages', async () => {
			for (const client of [student, otherStudent]) {
				const { data, error } = await client
					.from('messages')
					.select('id')
					.eq('conversation_id', prive);
				expect(error).toBeNull();
				expect((data ?? []).map((m) => m.id).sort()).toEqual([messagePrive, messageSignale].sort());
			}
		});

		it('message signalé d’une conversation à deux : le prof le lit par la modération (T39)', async () => {
			const { data, error } = await teacher.rpc('get_message_context_for_moderation', {
				p_message_id: messageSignale,
				p_before_count: 10
			});
			expect(error).toBeNull();
			expect((data ?? []).map((m) => m.id)).toContain(messageSignale);
		});

		it('chat de groupe : le prof lit toujours les messages, même sans y participer', async () => {
			// Participant : par la première branche de la policy.
			const { data, error } = await teacher
				.from('messages')
				.select('id')
				.eq('conversation_id', groupe);
			expect(error).toBeNull();
			expect((data ?? []).map((m) => m.id)).toEqual([messageGroupe]);

			// Non participant (l'admin) : par la branche « groupe ».
			const { data: dataAdmin, error: errorAdmin } = await admin
				.from('messages')
				.select('id')
				.eq('conversation_id', groupe);
			expect(errorAdmin).toBeNull();
			expect((dataAdmin ?? []).map((m) => m.id)).toEqual([messageGroupe]);
		});
	});

	// ------------------------------------------------------------------------
	// T42
	// ------------------------------------------------------------------------
	describe('T42 — suppression dans un chat de groupe', () => {
		let groupeProf: string;
		let groupeAdmin: string;

		beforeAll(async () => {
			groupeProf = await conversation(true, [teacherId, adminId, studentId], {
				created_by: teacherId,
				class_id: classId
			});
			groupeAdmin = await conversation(true, [teacherId, adminId, studentId], {
				created_by: adminId
			});
			conversations.push(groupeProf, groupeAdmin);
		});

		// Par un UPDATE direct, personne ne remplit `deleted_at` : la nouvelle ligne ne
		// passe plus la policy SELECT (`deleted_at IS NULL`), la suppression passe par
		// `soft_delete_message` ou le serveur. La policy UPDATE du prof ne sert donc
		// qu'aux colonnes de la liste blanche (`guard_message_reecriture`) : la marque.
		it('policy : le prof ne marque pas le message de l’admin dans son chat de groupe', async () => {
			const id = await envoyer(groupeProf, adminId, 'zz-admin');
			await teacher.from('messages').update({ is_flagged: true }).eq('id', id);
			expect(await marque(id)).toBe(false);
		});

		it('policy : le prof marque le message d’un élève dans son chat de groupe', async () => {
			const id = await envoyer(groupeProf, studentId, 'zz-eleve');
			await teacher.from('messages').update({ is_flagged: true }).eq('id', id);
			expect(await marque(id)).toBe(true);
		});

		it('policy : l’admin marque le message du prof dans son chat de groupe', async () => {
			const id = await envoyer(groupeAdmin, teacherId, 'zz-prof');
			await admin.from('messages').update({ is_flagged: true }).eq('id', id);
			expect(await marque(id)).toBe(true);
		});

		it('policy : par un UPDATE direct, le prof ne remplit pas `deleted_at`', async () => {
			const id = await envoyer(groupeProf, studentId, 'zz-eleve-direct');
			const { error } = await teacher
				.from('messages')
				.update({ deleted_at: new Date().toISOString() })
				.eq('id', id);
			expect(error?.code).toBe('42501');
			expect(await supprimeLe(id)).toBeNull();
		});

		it('soft_delete_message : le prof ne supprime pas le message de l’admin', async () => {
			const id = await envoyer(groupeProf, adminId, 'zz-admin-rpc');
			const { error } = await teacher.rpc('soft_delete_message', { p_message_id: id });
			expect(error).not.toBeNull();
			expect(await supprimeLe(id)).toBeNull();
		});

		it('soft_delete_message : le prof supprime le message d’un élève', async () => {
			const id = await envoyer(groupeProf, studentId, 'zz-eleve-rpc');
			const { error } = await teacher.rpc('soft_delete_message', { p_message_id: id });
			expect(error).toBeNull();
			expect(await supprimeLe(id)).not.toBeNull();
		});

		it('soft_delete_message : l’admin supprime le message du prof', async () => {
			const id = await envoyer(groupeAdmin, teacherId, 'zz-prof-rpc');
			const { error } = await admin.rpc('soft_delete_message', { p_message_id: id });
			expect(error).toBeNull();
			expect(await supprimeLe(id)).not.toBeNull();
		});

		it('soft_delete_message : chacun supprime toujours son propre message', async () => {
			const id = await envoyer(groupeProf, studentId, 'zz-le-mien');
			const { error } = await student.rpc('soft_delete_message', { p_message_id: id });
			expect(error).toBeNull();
			expect(await supprimeLe(id)).not.toBeNull();
		});

		it('soft_delete_message : un visiteur non connecté ne supprime pas un message sans auteur', async () => {
			const id = await envoyer(groupeProf, null, 'zz-sans-auteur-anon');
			const anon = createClient<Database>(SUPABASE_URL, ANON_KEY, {
				auth: { persistSession: false, autoRefreshToken: false }
			});
			const { error } = await anon.rpc('soft_delete_message', { p_message_id: id });
			expect(error).not.toBeNull();
			expect(await supprimeLe(id)).toBeNull();
		});

		it('soft_delete_message : un élève ne supprime pas un message sans auteur', async () => {
			const id = await envoyer(groupeProf, null, 'zz-sans-auteur');
			const { error } = await student.rpc('soft_delete_message', { p_message_id: id });
			expect(error).not.toBeNull();
			expect(await supprimeLe(id)).toBeNull();
		});
	});
});
