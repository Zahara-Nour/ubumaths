/**
 * Messagerie privée : écarts du lot `messagerie-2` (base locale)
 * ===============================================================
 *
 * Écarts L128 et L130 du registre (`docs/ecarts/registre.md`). L129 (brouillon
 * long) a sa preuve dans les tests de `saveDraftSchema` ; L136 est clos sans
 * code (l'index de recherche n'a plus de lecteur).
 *
 * Décisions de David (2026-12-04) :
 * - supprimer un message qu'on a envoyé ne le retire que chez soi : le
 *   destinataire le garde, dans sa boîte comme dans le fil (L128) ;
 * - la mention « Conversation » ne vaut que pour un message dont le fil compte
 *   au moins deux messages que l'on voit (L130).
 *
 * Les appels passent par des clients connectés, jamais par le rôle de service
 * (`auth.uid()` vide y contourne les gardes).
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import type { SupabaseClient } from '@supabase/supabase-js';
import {
	cleanupAllTestData,
	createServiceRoleClient
} from '../helpers/database/trigger-test-helpers';
import { createAuthenticatedClient } from '../helpers/database/supabase-client';
import { TestData } from '../helpers/database/test-data-factory';
import type { Database } from '#lib/types/database.ts';

// Types
type Profile = Database['public']['Tables']['profiles']['Row'];
type Client = SupabaseClient<Database>;

// Constantes
const CONTENT = {
	type: 'doc',
	content: [{ type: 'paragraph', content: [{ type: 'text', text: 'Bonjour' }] }]
};

describe('Messagerie privée : écarts du lot messagerie-2', () => {
	const service = createServiceRoleClient();

	let teacher: Profile;
	let lea: Profile;
	let tom: Profile;
	let teacherClient: Client;
	let leaClient: Client;
	let tomClient: Client;

	async function envoye(
		client: Client,
		senderId: string,
		recipientIds: string[],
		parentId: string | null = null
	): Promise<string> {
		const { data, error } = await client.rpc('send_private_message', {
			p_sender_id: senderId,
			p_recipient_ids: recipientIds,
			p_subject: 'Sujet fictif',
			p_content: CONTENT,
			p_parent_message_id: parentId ?? undefined
		});
		expect(error).toBeNull();
		expect(data).toEqual(expect.any(String));
		return data as string;
	}

	// Comme DELETE /api/messages/[id] pour l'expéditeur
	async function supprimeParExpediteur(client: Client, messageId: string) {
		const { data, error } = await client
			.from('private_messages')
			.update({ deleted_by_sender: true })
			.eq('id', messageId)
			.select('id');
		expect(error).toBeNull();
		expect(data).toHaveLength(1);
	}

	async function boite(client: Client, userId: string) {
		const { data, error } = await client.rpc('get_user_inbox', { p_user_id: userId });
		expect(error).toBeNull();
		return data ?? [];
	}

	async function envoyes(client: Client, userId: string) {
		const { data, error } = await client.rpc('get_user_sent_messages', { p_user_id: userId });
		expect(error).toBeNull();
		return data ?? [];
	}

	async function fil(client: Client, rootId: string, userId: string) {
		const { data, error } = await client.rpc('get_message_thread', {
			p_thread_root_id: rootId,
			p_user_id: userId
		});
		expect(error).toBeNull();
		return (data ?? []).map((m) => m.message_id);
	}

	async function detail(client: Client, messageId: string, userId: string) {
		const { data, error } = await client.rpc('get_message_details', {
			p_message_id: messageId,
			p_user_id: userId
		});
		expect(error).toBeNull();
		expect(data).toHaveLength(1);
		return data![0];
	}

	async function nonLus(client: Client, userId: string) {
		const { data, error } = await client.rpc('get_private_messages_unread_count', {
			p_user_id: userId
		});
		expect(error).toBeNull();
		return data;
	}

	beforeAll(async () => {
		await cleanupAllTestData();
		teacher = await TestData.profile().withRole('teacher').create();
		lea = await TestData.profile().withRole('student').create();
		tom = await TestData.profile().withRole('student').create();

		const created = await TestData.class().withName('Classe fictive').create();
		const { error } = await service.from('class_members').insert([
			{ class_id: created.id, student_id: lea.id, status: 'active' },
			{ class_id: created.id, student_id: tom.id, status: 'active' }
		]);
		expect(error).toBeNull();

		teacherClient = await createAuthenticatedClient(teacher.email);
		leaClient = await createAuthenticatedClient(lea.email);
		tomClient = await createAuthenticatedClient(tom.email);
	});

	afterAll(async () => {
		await cleanupAllTestData();
	});

	// ========================================================================
	// L128 : supprimer un message envoyé ne le retire que chez soi
	// ========================================================================

	describe('message supprimé par son expéditeur', () => {
		it('reste dans la boîte du destinataire, et le compteur de non-lus le compte', async () => {
			const avant = await nonLus(teacherClient, teacher.id);
			const messageId = await envoye(leaClient, lea.id, [teacher.id]);
			await supprimeParExpediteur(leaClient, messageId);

			const recus = await boite(teacherClient, teacher.id);
			expect(recus.map((m) => m.message_id)).toContain(messageId);
			expect(await nonLus(teacherClient, teacher.id)).toBe((avant ?? 0) + 1);
		});

		it('témoin : quitte les envoyés de son expéditeur', async () => {
			const messageId = await envoye(leaClient, lea.id, [teacher.id]);
			await supprimeParExpediteur(leaClient, messageId);

			expect((await envoyes(leaClient, lea.id)).map((m) => m.message_id)).not.toContain(messageId);
		});

		it('reste dans le fil du destinataire, avec sa réponse ; disparaît du fil de son expéditeur seul', async () => {
			const question = await envoye(leaClient, lea.id, [teacher.id]);
			const reponse = await envoye(teacherClient, teacher.id, [lea.id], question);
			await supprimeParExpediteur(leaClient, question);

			expect(await fil(teacherClient, question, teacher.id)).toEqual([question, reponse]);
			expect(await fil(leaClient, question, lea.id)).toEqual([reponse]);
		});
	});

	// ========================================================================
	// L130 : « Conversation » seulement pour un fil d'au moins deux messages vus
	// ========================================================================

	describe('mention « Conversation »', () => {
		it('un message seul n’est pas dans une conversation (boîte, envoyés, détail)', async () => {
			const messageId = await envoye(teacherClient, teacher.id, [lea.id]);

			const recu = (await boite(leaClient, lea.id)).find((m) => m.message_id === messageId);
			expect(recu?.in_conversation).toBe(false);
			const envoi = (await envoyes(teacherClient, teacher.id)).find(
				(m) => m.message_id === messageId
			);
			expect(envoi?.in_conversation).toBe(false);
			expect((await detail(leaClient, messageId, lea.id)).in_conversation).toBe(false);
		});

		it('un message et sa réponse sont dans une conversation, des deux côtés', async () => {
			const question = await envoye(leaClient, lea.id, [teacher.id]);
			const reponse = await envoye(teacherClient, teacher.id, [lea.id], question);

			const recuParProf = (await boite(teacherClient, teacher.id)).find(
				(m) => m.message_id === question
			);
			expect(recuParProf?.in_conversation).toBe(true);
			const recuParLea = (await boite(leaClient, lea.id)).find((m) => m.message_id === reponse);
			expect(recuParLea?.in_conversation).toBe(true);
			const envoi = (await envoyes(leaClient, lea.id)).find((m) => m.message_id === question);
			expect(envoi?.in_conversation).toBe(true);
			expect((await detail(leaClient, question, lea.id)).in_conversation).toBe(true);
			expect((await detail(teacherClient, reponse, teacher.id)).in_conversation).toBe(true);
		});

		it('une réponse qu’on ne voit pas ne fait pas une conversation', async () => {
			// Le prof écrit à Léa et Tom ; Tom lui répond, à lui seul
			const annonce = await envoye(teacherClient, teacher.id, [lea.id, tom.id]);
			await envoye(tomClient, tom.id, [teacher.id], annonce);

			const recuParLea = (await boite(leaClient, lea.id)).find((m) => m.message_id === annonce);
			expect(recuParLea?.in_conversation).toBe(false);
			const recuParTom = (await boite(tomClient, tom.id)).find((m) => m.message_id === annonce);
			expect(recuParTom?.in_conversation).toBe(true);
		});

		it('une réponse que son expéditeur a supprimée ne compte plus pour lui seul', async () => {
			const question = await envoye(teacherClient, teacher.id, [lea.id]);
			const reponse = await envoye(leaClient, lea.id, [teacher.id], question);
			await supprimeParExpediteur(leaClient, reponse);

			expect((await detail(leaClient, question, lea.id)).in_conversation).toBe(false);
			expect((await detail(teacherClient, question, teacher.id)).in_conversation).toBe(true);
		});

		it('témoin : une réponse que son destinataire a supprimée ne compte plus pour lui', async () => {
			const question = await envoye(leaClient, lea.id, [teacher.id]);
			const reponse = await envoye(teacherClient, teacher.id, [lea.id], question);
			const { data, error } = await leaClient
				.from('message_inbox')
				.update({ deleted: true })
				.eq('message_id', reponse)
				.eq('recipient_id', lea.id)
				.select('id');
			expect(error).toBeNull();
			expect(data).toHaveLength(1);

			const envoi = (await envoyes(leaClient, lea.id)).find((m) => m.message_id === question);
			expect(envoi?.in_conversation).toBe(false);
			expect(await fil(leaClient, question, lea.id)).toEqual([question]);
		});

		it('la fonction d’aide reste fermée aux comptes connectés (elle prend un compte libre)', async () => {
			const messageId = await envoye(teacherClient, teacher.id, [tom.id]);
			const { error } = await leaClient.rpc('messagerie_dans_une_conversation', {
				p_message_id: messageId,
				p_user_id: tom.id
			});
			expect(error?.code).toBe('42501');
		});
	});
});
