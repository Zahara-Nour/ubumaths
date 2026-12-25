/**
 * Security — chat attachment signed URLs (needs a running DB + storage)
 * =====================================================================
 * Finding M1: chat-attachments is now a PRIVATE bucket. Access is via a signed
 * URL, gated by the storage.objects policy "Users can view chat attachments in
 * their conversations" (path prefix = conversation_id → participant check).
 * A participant can mint a signed URL; a non-participant cannot.
 *
 * Le bucket privé vient de `supabase/seed.sql`, la règle de la migration des règles de
 * stockage (écart L259) : le test n'en pose aucune lui-même.
 *
 * @vitest-environment node
 */
import { describe, it, expect, beforeAll, afterAll } from 'vitest';
import {
	cleanupAllTestData,
	createServiceRoleClient
} from '../helpers/database/trigger-test-helpers';
import { createAuthenticatedClient } from '../helpers/database/supabase-client';
import { TestData } from '../helpers/database/test-data-factory';

const BUCKET = 'chat-attachments';

describe('Security — chat attachment signing (M1)', () => {
	let studentAEmail: string;
	let studentBEmail: string;
	let convId: string;
	let objectPath: string;

	beforeAll(async () => {
		await cleanupAllTestData();
		const svc = createServiceRoleClient();
		const studentA = await TestData.profile().withRole('student').create();
		const studentB = await TestData.profile().withRole('student').create();
		studentAEmail = studentA.email;
		studentBEmail = studentB.email;

		const { data: conv } = await svc
			.from('conversations')
			.insert({ is_group: false })
			.select('id')
			.single();
		convId = conv!.id;
		await svc
			.from('conversation_participants')
			.insert({ conversation_id: convId, user_id: studentA.id });

		objectPath = `${convId}/msg1/test.txt`;
		const up = await svc.storage
			.from(BUCKET)
			.upload(objectPath, new Uint8Array([116, 101, 115, 116]), {
				upsert: true,
				contentType: 'text/plain'
			});
		if (up.error) throw new Error(`upload failed: ${up.error.message}`);
		// Sanity: service role (RLS-bypass) must be able to sign — proves the object exists.
		const svcSign = await svc.storage.from(BUCKET).createSignedUrl(objectPath, 60);
		if (svcSign.error)
			throw new Error(`svc sign failed (object missing?): ${svcSign.error.message}`);
	});

	afterAll(async () => {
		const svc = createServiceRoleClient();
		await svc.storage.from(BUCKET).remove([objectPath]);
		await svc.from('conversation_participants').delete().eq('conversation_id', convId);
		await svc.from('conversations').delete().eq('id', convId);
		await cleanupAllTestData();
	});

	it('a participant can mint a signed URL, a non-participant cannot', async () => {
		expect.assertions(3);

		const clientA = await createAuthenticatedClient(studentAEmail);
		const a = await clientA.storage.from(BUCKET).createSignedUrl(objectPath, 60);
		expect(a.error).toBeNull();
		expect(a.data?.signedUrl).toBeTruthy();

		const clientB = await createAuthenticatedClient(studentBEmail);
		const b = await clientB.storage.from(BUCKET).createSignedUrl(objectPath, 60);
		expect(b.data?.signedUrl).toBeFalsy(); // non-participant: no signed URL
	});
});
