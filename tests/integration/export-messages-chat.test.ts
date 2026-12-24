/**
 * Export RGPD : les messages de chat écrits par la personne (écart T44)
 * =====================================================================
 *
 * Décisions de David du 2026-12-24 (journal `ecarts-export-messages`) :
 *   - l'export contient tous les messages de chat de la personne, ceux d'une
 *     conversation quittée compris, et ceux qui sont supprimés mais encore en
 *     base, avec leur date de suppression (jamais qui a supprimé) ;
 *   - il ne contient jamais le message de quelqu'un d'autre.
 *
 * La route est appelée avec le client du compte (RLS réelle).
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll, vi } from 'vitest';
import { createClient, type SupabaseClient, type User } from '@supabase/supabase-js';
import {
	createServiceRoleClient,
	cleanupAllTestData
} from '../helpers/database/trigger-test-helpers';
import { DEFAULT_TEST_PASSWORD } from '../helpers/database/supabase-client';
import { TestData } from '../helpers/database/test-data-factory';
import type { Database } from '#lib/types/database.ts';

// Le client service des modules serveur lit process.env (qui peut viser la prod
// via .env) : on le branche explicitement sur la base LOCALE de test.
vi.mock('#lib/server/serviceRoleClient.ts', async () => {
	const helpers = await import('../helpers/database/trigger-test-helpers');
	return { createServiceRoleClient: helpers.createServiceRoleClient };
});
// Un export par heure : hors sujet ici
vi.mock('#lib/server/middleware/rateLimit.ts', () => ({ rateLimit: vi.fn() }));

import { GET } from '../../src/routes/api/account/export/+server';

const SUPABASE_URL = process.env.SUPABASE_TEST_URL || 'http://localhost:54321';
const ANON_KEY =
	process.env.SUPABASE_TEST_ANON_KEY ||
	'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZS1kZW1vIiwicm9sZSI6ImFub24iLCJleHAiOjE5ODM4MTI5OTZ9.CRXP1A7WOeoJeXxjNni43kdQwgnWNReilDMblYTn_I0';

const service = createServiceRoleClient();

interface ExportedMessage {
	id: string;
	plain_text: string | null;
	deleted_at: string | null;
}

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

async function envoyer(conversationId: string, senderId: string, text: string): Promise<string> {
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

async function exporter(
	client: SupabaseClient<Database>,
	userId: string
): Promise<{ text: string; messages: ExportedMessage[] }> {
	const user = { id: userId } as User;
	const response = await GET({
		locals: {
			supabase: client as unknown as App.Locals['supabase'],
			user,
			safeGetSession: async () => ({ user })
		}
	} as unknown as Parameters<typeof GET>[0]);
	expect(response.status).toBe(200);
	const text = await response.text();
	return { text, messages: JSON.parse(text).communications.messages_sent };
}

describe('T44 — messages de chat dans l’export RGPD', () => {
	let student: SupabaseClient<Database>;
	let studentId: string;
	let otherId: string;
	let teacherId: string;
	let classId: string;
	let salon: string;
	let ecrit: string;
	let supprime: string;
	let dUnAutre: string;

	beforeAll(async () => {
		await cleanupAllTestData();
		const t = await TestData.profile().withRole('teacher').create();
		const s = await TestData.profile().withRole('student').create();
		const o = await TestData.profile().withRole('student').create();
		teacherId = t.id;
		studentId = s.id;
		otherId = o.id;
		classId = (await TestData.class().create()).id;

		const { data, error } = await service
			.from('conversations')
			.insert({ is_group: true, name: 'zz-salon', class_id: classId, created_by: teacherId })
			.select('id')
			.single();
		if (error || !data) throw new Error(`conversation impossible : ${error?.message}`);
		salon = data.id;

		// L'inscription dans la classe fait entrer les deux élèves dans le salon (trigger)
		const { error: cmError } = await service.from('class_members').insert([
			{ class_id: classId, student_id: studentId },
			{ class_id: classId, student_id: otherId }
		]);
		if (cmError) throw new Error(`class_members impossible : ${cmError.message}`);

		ecrit = await envoyer(salon, studentId, 'zz-mon-message');
		supprime = await envoyer(salon, studentId, 'zz-mon-message-supprime');
		dUnAutre = await envoyer(salon, otherId, 'zz-message-d-un-autre');
		const { data: removed, error: delError } = await service
			.from('messages')
			.update({ deleted_at: new Date().toISOString() })
			.eq('id', supprime)
			.select('id');
		if (delError || removed?.length !== 1) throw new Error('suppression impossible');
		student = await clientFor(s.email);
	});

	afterAll(async () => {
		await service.from('messages').delete().eq('conversation_id', salon);
		await service.from('conversation_participants').delete().eq('conversation_id', salon);
		await service.from('conversations').delete().eq('id', salon);
		await service.from('class_members').delete().eq('class_id', classId);
		await cleanupAllTestData();
	});

	it('témoin : membre du salon, l’élève exporte son message', async () => {
		const { messages } = await exporter(student, studentId);
		expect(messages.map((m) => m.id)).toContain(ecrit);
		expect(messages.find((m) => m.id === ecrit)?.deleted_at ?? null).toBeNull();
	});

	it('un message supprimé, encore en base, est exporté avec sa date de suppression', async () => {
		const { messages } = await exporter(student, studentId);
		const message = messages.find((m) => m.id === supprime);
		expect(message?.plain_text).toBe('zz-mon-message-supprime');
		expect(message?.deleted_at).toEqual(expect.any(String));
	});

	it('après son départ de la classe, l’élève exporte encore ses messages', async () => {
		const { data: left, error } = await service
			.from('class_members')
			.delete()
			.eq('class_id', classId)
			.eq('student_id', studentId)
			.select('student_id');
		expect(error).toBeNull();
		expect(left).toHaveLength(1);

		// Décor : le départ l'a bien sorti du salon, la RLS ne lui rend plus rien
		const { data: visible } = await student
			.from('messages')
			.select('id')
			.eq('conversation_id', salon);
		expect(visible).toEqual([]);

		const { messages } = await exporter(student, studentId);
		expect(messages.map((m) => m.id).sort()).toEqual([ecrit, supprime].sort());
	});

	it('jamais le message d’un autre, ni son auteur', async () => {
		const { text } = await exporter(student, studentId);
		expect(text).not.toContain(dUnAutre);
		expect(text).not.toContain('zz-message-d-un-autre');
		expect(text).not.toContain(otherId);
	});
});
