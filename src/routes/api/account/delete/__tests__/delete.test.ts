/**
 * Account Deletion API Tests
 * ==========================
 *
 * Tests for GDPR Art. 17 compliant account deletion.
 *
 * Tests cover:
 * - Authentication requirement
 * - Confirmation phrase validation
 * - Rate limiting (1 per 24 hours)
 * - Audit logging
 * - Successful deletion flow
 * - Error handling
 */

import { describe, test, expect, vi, beforeEach, afterEach } from 'vitest';
import { DELETE } from '../+server';
import { ACCOUNT_DELETION_CONFIRMATION_PHRASE } from '#lib/server/validation/account.ts';

// ============================================================================
// SHARED TEST STATE
// ============================================================================

// These will be set up fresh in beforeEach
let mockServiceClient: {
	from: ReturnType<typeof vi.fn>;
	rpc: ReturnType<typeof vi.fn>;
	auth: { admin: { deleteUser: ReturnType<typeof vi.fn> } };
	storage: { from: ReturnType<typeof vi.fn> };
};

let mockRateLimitFn: ReturnType<typeof vi.fn>;

const TEST_USER = { id: 'user-123', email: 'test@example.com' };

// ============================================================================
// MOCKS - Must be defined before imports
// ============================================================================

// Mock logger : partagé, pour lire ce que le journal du serveur reçoit
const mockLogger = vi.hoisted(() => ({
	info: vi.fn(),
	error: vi.fn(),
	warn: vi.fn(),
	debug: vi.fn(),
	trace: vi.fn()
}));
vi.mock('#lib/utils/logger.ts', () => ({ createServerLogger: () => mockLogger }));

// Mock auth middleware - returns a fixed user
vi.mock('#lib/server/middleware/auth.ts', () => ({
	requireAuth: vi.fn().mockResolvedValue({
		user: { id: 'user-123', email: 'test@example.com' },
		profile: { id: 'user-123', role: 'student' }
	})
}));

// Mock service role client - uses getter to access mockServiceClient
vi.mock('#lib/server/serviceRoleClient.ts', () => ({
	createServiceRoleClient: vi.fn(() => {
		// This factory function is called at runtime, not at module load
		// So it can access the mockServiceClient variable
		return {
			from: vi.fn(),
			rpc: vi.fn(),
			auth: { admin: { deleteUser: vi.fn() } },
			storage: { from: vi.fn() }
		};
	})
}));

// Mock rate limiter
vi.mock('#lib/server/middleware/rateLimit.ts', () => ({
	rateLimit: vi.fn()
}));

// Import after mocks
import * as auth from '#lib/server/middleware/auth.ts';
import * as rateLimit from '#lib/server/middleware/rateLimit.ts';
import * as serviceRoleClient from '#lib/server/serviceRoleClient.ts';

// ============================================================================
// HELPERS
// ============================================================================

function createMockRequest(body: unknown): Request {
	return {
		json: vi.fn().mockResolvedValue(body),
		headers: new Headers({ 'user-agent': 'test-agent' })
	} as unknown as Request;
}

function createMockEvent(body: unknown) {
	return {
		request: createMockRequest(body),
		locals: { user: TEST_USER },
		getClientAddress: () => '127.0.0.1'
	};
}

function setupMockServiceClient() {
	mockServiceClient = {
		from: vi.fn(),
		rpc: vi.fn(),
		auth: { admin: { deleteUser: vi.fn() } },
		storage: { from: vi.fn() }
	};

	// Make createServiceRoleClient return our mock
	vi.mocked(serviceRoleClient.createServiceRoleClient).mockReturnValue(mockServiceClient as never);

	return mockServiceClient;
}

function setupSuccessfulDeletion() {
	const client = setupMockServiceClient();

	// Mock audit entry creation
	const mockAuditChain = {
		insert: vi.fn().mockReturnThis(),
		select: vi.fn().mockReturnThis(),
		single: vi.fn().mockResolvedValue({
			data: { id: 'audit-123' },
			error: null
		}),
		update: vi.fn().mockReturnThis(),
		eq: vi.fn().mockResolvedValue({ data: null, error: null })
	};
	// Profil relu quand l'effacement répond en erreur : ici, le compte existe toujours
	const profilesChain = {
		select: vi.fn().mockReturnThis(),
		eq: vi.fn().mockReturnThis(),
		limit: vi.fn().mockResolvedValue({ data: [{ id: TEST_USER.id }], error: null })
	};
	client.from.mockImplementation((table: string) =>
		table === 'profiles' ? profilesChain : mockAuditChain
	);

	// Mock RPC call
	client.rpc.mockResolvedValue({
		data: {
			messages_deleted: 10,
			storage_paths: { 'chat-attachments': ['conv-1/msg-1/a.png'] }
		},
		error: null
	});

	// Mock storage cleanup
	client.storage.from.mockReturnValue({
		list: vi.fn().mockResolvedValue({ data: [], error: null }),
		remove: vi.fn().mockResolvedValue({ error: null })
	});

	// Mock auth deletion
	client.auth.admin.deleteUser.mockResolvedValue({ error: null });

	return { client, mockAuditChain };
}

// ============================================================================
// TESTS
// ============================================================================

describe('DELETE /api/account/delete', () => {
	beforeEach(() => {
		vi.clearAllMocks();
		// Reset rate limiter to allow by default
		mockRateLimitFn = vi.mocked(rateLimit.rateLimit);
		mockRateLimitFn.mockImplementation(() => {});
	});

	afterEach(() => {
		vi.resetModules();
	});

	// =========================================================================
	// VALIDATION TESTS
	// =========================================================================

	describe('Validation', () => {
		test('requires correct confirmation phrase', async () => {
			setupSuccessfulDeletion();

			const event = createMockEvent({ confirmation: 'wrong phrase' });

			await expect(DELETE(event as never)).rejects.toThrow();
		});

		test('rejects empty confirmation', async () => {
			setupSuccessfulDeletion();

			const event = createMockEvent({});

			await expect(DELETE(event as never)).rejects.toThrow();
		});

		test('rejects invalid JSON body', async () => {
			setupSuccessfulDeletion();

			const event = {
				request: {
					json: vi.fn().mockRejectedValue(new Error('Invalid JSON')),
					headers: new Headers()
				},
				locals: { user: TEST_USER },
				getClientAddress: () => '127.0.0.1'
			};

			await expect(DELETE(event as never)).rejects.toMatchObject({
				status: 400,
				body: { message: 'Corps de requete JSON invalide' }
			});
		});

		test.each(['teacher', 'admin'])('refuse un compte %s sans rien écrire', async (role) => {
			const { client } = setupSuccessfulDeletion();
			vi.mocked(auth.requireAuth).mockResolvedValueOnce({
				user: { id: 'user-123', email: 'test@example.com' },
				profile: { id: 'user-123', role }
			} as never);

			const event = createMockEvent({
				confirmation: ACCOUNT_DELETION_CONFIRMATION_PHRASE
			});

			await expect(DELETE(event as never)).rejects.toMatchObject({ status: 403 });
			expect(mockRateLimitFn).not.toHaveBeenCalled();
			expect(client.from).not.toHaveBeenCalled();
			expect(client.rpc).not.toHaveBeenCalled();
			expect(client.auth.admin.deleteUser).not.toHaveBeenCalled();
		});

		test('accepts correct confirmation phrase', async () => {
			setupSuccessfulDeletion();

			const event = createMockEvent({
				confirmation: ACCOUNT_DELETION_CONFIRMATION_PHRASE
			});

			const response = await DELETE(event as never);
			const data = await response.json();

			expect(data.success).toBe(true);
		});
	});

	// =========================================================================
	// RATE LIMITING TESTS
	// =========================================================================

	describe('Rate Limiting', () => {
		test('applies rate limit of 1 per 24 hours', async () => {
			setupSuccessfulDeletion();

			const event = createMockEvent({
				confirmation: ACCOUNT_DELETION_CONFIRMATION_PHRASE
			});

			await DELETE(event as never);

			// Verify rate limit was called with correct params
			expect(mockRateLimitFn).toHaveBeenCalledWith(
				`account_delete:${TEST_USER.id}`,
				1, // 1 attempt
				24 * 60 * 60 * 1000 // 24 hours in ms
			);
		});

		test('returns 429 when rate limited', async () => {
			const { client } = setupSuccessfulDeletion();

			// Setup audit for rate limit logging
			const mockAuditChain = {
				insert: vi.fn().mockReturnThis(),
				select: vi.fn().mockReturnThis(),
				single: vi.fn().mockResolvedValue({ data: null, error: null })
			};
			client.from.mockReturnValue(mockAuditChain);

			// Make rate limiter throw
			mockRateLimitFn.mockImplementation(() => {
				const error = new Error('Rate limited') as Error & { status?: number };
				error.status = 429;
				throw error;
			});

			const event = createMockEvent({
				confirmation: ACCOUNT_DELETION_CONFIRMATION_PHRASE
			});

			await expect(DELETE(event as never)).rejects.toMatchObject({
				status: 429
			});
		});

		test('logs rate-limited attempts to audit', async () => {
			const { client } = setupSuccessfulDeletion();

			const mockAuditChain = {
				insert: vi.fn().mockReturnThis(),
				select: vi.fn().mockReturnThis(),
				single: vi.fn().mockResolvedValue({ data: null, error: null })
			};
			client.from.mockReturnValue(mockAuditChain);

			// Make rate limiter throw
			mockRateLimitFn.mockImplementation(() => {
				const error = new Error('Rate limited') as Error & { status?: number };
				error.status = 429;
				throw error;
			});

			const event = createMockEvent({
				confirmation: ACCOUNT_DELETION_CONFIRMATION_PHRASE
			});

			try {
				await DELETE(event as never);
			} catch {
				// Expected
			}

			// Verify audit entry was created for rate-limited attempt
			expect(client.from).toHaveBeenCalledWith('account_deletion_audit');
			expect(mockAuditChain.insert).toHaveBeenCalledWith(
				expect.objectContaining({
					user_id: TEST_USER.id,
					status: 'rate_limited',
					ip_address: '127.0.0.1'
				})
			);
		});
	});

	// =========================================================================
	// AUDIT LOGGING TESTS
	// =========================================================================

	describe('Audit Logging', () => {
		test('creates audit entry on deletion request', async () => {
			const { mockAuditChain } = setupSuccessfulDeletion();

			const event = createMockEvent({
				confirmation: ACCOUNT_DELETION_CONFIRMATION_PHRASE
			});

			await DELETE(event as never);

			// Verify initial audit entry
			expect(mockAuditChain.insert).toHaveBeenCalledWith(
				expect.objectContaining({
					user_id: TEST_USER.id,
					status: 'requested',
					// null = demandée par l'élève lui-même, pas par l'admin
					requested_by: null,
					ip_address: '127.0.0.1',
					user_agent: 'test-agent'
				})
			);
		});

		test('updates audit entry to completed on success', async () => {
			const { mockAuditChain } = setupSuccessfulDeletion();

			const event = createMockEvent({
				confirmation: ACCOUNT_DELETION_CONFIRMATION_PHRASE
			});

			await DELETE(event as never);

			// Verify final audit update : rien qui désigne l'élève, noms de fichiers compris
			expect(mockAuditChain.update).toHaveBeenLastCalledWith(
				expect.objectContaining({
					user_id: null, // Anonymized
					ip_address: null,
					user_agent: null,
					status: 'completed',
					cleanup_result: { messages_deleted: 10, storage_paths: {} }
				})
			);
		});

		test('note les fichiers à retirer avant d’effacer le compte', async () => {
			const { client, mockAuditChain } = setupSuccessfulDeletion();

			await DELETE(
				createMockEvent({ confirmation: ACCOUNT_DELETION_CONFIRMATION_PHRASE }) as never
			);

			expect(mockAuditChain.update.mock.calls[0][0]).toEqual({
				cleanup_result: {
					messages_deleted: 10,
					storage_paths: { 'chat-attachments': ['conv-1/msg-1/a.png'] }
				}
			});
			expect(mockAuditChain.update.mock.invocationCallOrder[0]).toBeLessThan(
				client.auth.admin.deleteUser.mock.invocationCallOrder[0]
			);
		});

		// Sans la liste, le cron ne reprendrait jamais la trace : fichiers laissés pour toujours.
		test('erreur imprévue : la trace en échec porte la liste des fichiers', async () => {
			const { client, mockAuditChain } = setupSuccessfulDeletion();
			mockAuditChain.eq.mockResolvedValueOnce({ data: null, error: { message: 'panne' } });
			client.auth.admin.deleteUser.mockRejectedValueOnce(new Error('réseau coupé'));

			await expect(
				DELETE(createMockEvent({ confirmation: ACCOUNT_DELETION_CONFIRMATION_PHRASE }) as never)
			).rejects.toMatchObject({ status: 500 });

			expect(mockAuditChain.update).toHaveBeenLastCalledWith(
				expect.objectContaining({
					status: 'failed',
					cleanup_result: {
						messages_deleted: 10,
						storage_paths: { 'chat-attachments': ['conv-1/msg-1/a.png'] }
					}
				})
			);
		});

		test('compte effacé : le journal du serveur ne nomme plus l’élève', async () => {
			const { client } = setupSuccessfulDeletion();
			// Retrait des fichiers et second vidage en échec : leurs messages comptent aussi
			client.storage.from.mockReturnValue({
				remove: vi.fn().mockResolvedValue({ error: { message: 'panne' } })
			});
			client.rpc.mockImplementation(async (name: string) =>
				name === 'minimize_account_audit_logs'
					? { data: null, error: { message: 'panne' } }
					: { data: { storage_paths: { 'chat-attachments': ['a.png'] } }, error: null }
			);

			await DELETE(
				createMockEvent({ confirmation: ACCOUNT_DELETION_CONFIRMATION_PHRASE }) as never
			);

			const effacement = client.auth.admin.deleteUser.mock.invocationCallOrder[0];
			const apres = [mockLogger.info, mockLogger.error].flatMap((log) =>
				log.mock.calls.filter((_, i) => log.mock.invocationCallOrder[i] > effacement)
			);
			expect(apres.length).toBeGreaterThanOrEqual(3);
			expect(JSON.stringify(apres)).not.toContain(TEST_USER.id);
		});

		test('updates audit entry to failed on RPC error', async () => {
			const { client, mockAuditChain } = setupSuccessfulDeletion();

			// Make RPC fail
			client.rpc.mockResolvedValueOnce({
				data: null,
				error: { message: 'RPC failed' }
			});

			const event = createMockEvent({
				confirmation: ACCOUNT_DELETION_CONFIRMATION_PHRASE
			});

			await expect(DELETE(event as never)).rejects.toThrow();

			expect(mockAuditChain.update).toHaveBeenCalledWith(
				expect.objectContaining({
					status: 'failed',
					error_message: 'RPC failed'
				})
			);
		});

		test('hashes email in audit (no PII)', async () => {
			const { mockAuditChain } = setupSuccessfulDeletion();

			const event = createMockEvent({
				confirmation: ACCOUNT_DELETION_CONFIRMATION_PHRASE
			});

			await DELETE(event as never);

			// Get the insert call arguments
			const insertCall = mockAuditChain.insert.mock.calls[0][0];

			// email_hash should be a hex string (SHA-256 = 64 chars)
			expect(insertCall.email_hash).toMatch(/^[a-f0-9]{64}$/);

			// Should NOT contain the raw email
			expect(insertCall.email_hash).not.toContain('@');
			expect(insertCall.email_hash).not.toContain('test');
		});
	});

	// =========================================================================
	// DELETION FLOW TESTS
	// =========================================================================

	describe('Deletion Flow', () => {
		test('calls delete_user_account RPC', async () => {
			const { client } = setupSuccessfulDeletion();

			const event = createMockEvent({
				confirmation: ACCOUNT_DELETION_CONFIRMATION_PHRASE
			});

			await DELETE(event as never);

			expect(client.rpc).toHaveBeenCalledWith('delete_user_account', {
				p_user_id: TEST_USER.id
			});
		});

		test('calls auth.admin.deleteUser after RPC', async () => {
			const { client } = setupSuccessfulDeletion();

			const event = createMockEvent({
				confirmation: ACCOUNT_DELETION_CONFIRMATION_PHRASE
			});

			await DELETE(event as never);

			expect(client.auth.admin.deleteUser).toHaveBeenCalledWith(TEST_USER.id);
		});

		// Écart L218 : une ligne d'audit écrite par l'élève entre le RPC et deleteUser
		// n'était jamais vidée.
		test('vide une seconde fois le journal d’audit après auth.admin.deleteUser', async () => {
			const { client } = setupSuccessfulDeletion();

			const event = createMockEvent({
				confirmation: ACCOUNT_DELETION_CONFIRMATION_PHRASE
			});

			await DELETE(event as never);

			expect(client.rpc).toHaveBeenCalledWith('minimize_account_audit_logs', {
				p_user_id: TEST_USER.id
			});
			const indexVidage = client.rpc.mock.calls.findIndex(
				(call: unknown[]) => call[0] === 'minimize_account_audit_logs'
			);
			const ordreVidage = client.rpc.mock.invocationCallOrder[indexVidage];
			const ordreEffacement = client.auth.admin.deleteUser.mock.invocationCallOrder[0];
			expect(ordreVidage).toBeGreaterThan(ordreEffacement);
		});

		test('un second vidage en échec ne fait pas échouer la suppression', async () => {
			const { client } = setupSuccessfulDeletion();
			client.rpc.mockImplementation(async (name: string) =>
				name === 'minimize_account_audit_logs'
					? { data: null, error: { message: 'panne' } }
					: {
							data: { storage_paths: { 'chat-attachments': [] } },
							error: null
						}
			);

			const event = createMockEvent({
				confirmation: ACCOUNT_DELETION_CONFIRMATION_PHRASE
			});

			const response = await DELETE(event as never);
			expect(response.status).toBe(200);
		});

		test('suppression du compte en échec : pas de second vidage', async () => {
			const { client } = setupSuccessfulDeletion();
			client.auth.admin.deleteUser.mockResolvedValueOnce({
				error: { message: 'Auth deletion failed' }
			});

			const event = createMockEvent({
				confirmation: ACCOUNT_DELETION_CONFIRMATION_PHRASE
			});

			try {
				await DELETE(event as never);
			} catch {
				// La route rend 500 : seul compte ici l'absence du second vidage.
			}

			expect(client.rpc).not.toHaveBeenCalledWith('minimize_account_audit_logs', expect.anything());
		});

		test('returns success message on completion', async () => {
			setupSuccessfulDeletion();

			const event = createMockEvent({
				confirmation: ACCOUNT_DELETION_CONFIRMATION_PHRASE
			});

			const response = await DELETE(event as never);
			const data = await response.json();

			expect(data.success).toBe(true);
			expect(data.message).toContain('supprime');
		});

		test('handles auth deletion failure', async () => {
			const { client } = setupSuccessfulDeletion();

			// Make auth deletion fail
			client.auth.admin.deleteUser.mockResolvedValueOnce({
				error: { message: 'Auth deletion failed' }
			});

			const event = createMockEvent({
				confirmation: ACCOUNT_DELETION_CONFIRMATION_PHRASE
			});

			await expect(DELETE(event as never)).rejects.toMatchObject({
				status: 500,
				body: { message: 'Erreur lors de la suppression du compte' }
			});
		});
	});

	// =========================================================================
	// STORAGE CLEANUP TESTS
	// =========================================================================

	describe('Storage Cleanup', () => {
		test('retire les fichiers par les chemins exacts rendus par la fonction', async () => {
			const { client } = setupSuccessfulDeletion();
			const remove = vi.fn().mockResolvedValue({ error: null });
			client.storage.from.mockReturnValue({ list: vi.fn(), remove });
			client.rpc.mockResolvedValue({
				data: {
					messages_deleted: 1,
					storage_paths: {
						'chat-attachments': ['conv-1/msg-1/a.png'],
						'message-attachments': [],
						'bug-report-screenshots': ['user-123/rapport-1/capture.png']
					}
				},
				error: null
			});

			await DELETE(
				createMockEvent({ confirmation: ACCOUNT_DELETION_CONFIRMATION_PHRASE }) as never
			);

			expect(client.storage.from).toHaveBeenCalledWith('chat-attachments');
			expect(client.storage.from).toHaveBeenCalledWith('bug-report-screenshots');
			// Bucket vide : aucun appel inutile.
			expect(client.storage.from).not.toHaveBeenCalledWith('message-attachments');
			expect(remove).toHaveBeenCalledWith(['conv-1/msg-1/a.png']);
			expect(remove).toHaveBeenCalledWith(['user-123/rapport-1/capture.png']);
		});

		// Le cron hebdomadaire reprend les suppressions sans `storage_removed_at` : la route
		// ne date la ligne que si elle a retiré tous les fichiers.
		test('fichiers tous retirés : la ligne d’audit est datée', async () => {
			const { client, mockAuditChain } = setupSuccessfulDeletion();
			client.storage.from.mockReturnValue({
				list: vi.fn(),
				remove: vi.fn().mockResolvedValue({ error: null })
			});
			client.rpc.mockResolvedValue({
				data: { storage_paths: { 'chat-attachments': ['conv-1/msg-1/a.png'] } },
				error: null
			});

			await DELETE(
				createMockEvent({ confirmation: ACCOUNT_DELETION_CONFIRMATION_PHRASE }) as never
			);

			expect(mockAuditChain.update).toHaveBeenCalledWith(
				expect.objectContaining({ status: 'completed', storage_removed_at: expect.any(String) })
			);
		});

		test('un retrait échoué laisse la ligne sans date : le cron la reprendra', async () => {
			const { client, mockAuditChain } = setupSuccessfulDeletion();
			client.storage.from.mockReturnValue({
				list: vi.fn(),
				remove: vi.fn().mockResolvedValue({ error: { message: 'panne' } })
			});
			client.rpc.mockResolvedValue({
				data: { storage_paths: { 'chat-attachments': ['conv-1/msg-1/a.png'] } },
				error: null
			});

			await DELETE(
				createMockEvent({ confirmation: ACCOUNT_DELETION_CONFIRMATION_PHRASE }) as never
			);

			const payloads = mockAuditChain.update.mock.calls.map(
				(call: unknown[]) => call[0] as Record<string, unknown>
			);
			const completed = payloads.find((payload) => payload.status === 'completed');
			expect(completed).toBeDefined();
			expect(completed).not.toHaveProperty('storage_removed_at');
		});

		test('une phrase de confirmation fausse ne consomme pas la limite de débit', async () => {
			setupSuccessfulDeletion();

			await expect(
				DELETE(createMockEvent({ confirmation: 'SUPRIMER MON COMPTE' }) as never)
			).rejects.toMatchObject({ status: 400 });
			expect(mockRateLimitFn).not.toHaveBeenCalled();
		});

		test('continues even if storage cleanup fails', async () => {
			const { client, mockAuditChain } = setupSuccessfulDeletion();

			// Make storage fail
			client.storage.from.mockReturnValue({
				list: vi.fn(),
				remove: vi.fn().mockRejectedValue(new Error('Storage error'))
			});

			const event = createMockEvent({
				confirmation: ACCOUNT_DELETION_CONFIRMATION_PHRASE
			});

			// Should not throw - storage cleanup is best-effort
			const response = await DELETE(event as never);
			const data = await response.json();

			expect(data.success).toBe(true);

			// Audit should still show completion
			expect(mockAuditChain.update).toHaveBeenCalledWith(
				expect.objectContaining({
					status: 'completed'
				})
			);
		});
	});
});

// ============================================================================
// HASH EMAIL TESTS
// ============================================================================

describe('Email Hashing', () => {
	beforeEach(() => {
		vi.clearAllMocks();
		vi.mocked(rateLimit.rateLimit).mockResolvedValue(undefined);
	});

	test('produces consistent hash for same email', async () => {
		const { client, mockAuditChain } = setupSuccessfulDeletion();

		const event = createMockEvent({
			confirmation: ACCOUNT_DELETION_CONFIRMATION_PHRASE
		});

		await DELETE(event as never);

		const hash1 = mockAuditChain.insert.mock.calls[0][0].email_hash;

		// Reset mocks but keep the same setup
		mockAuditChain.insert.mockClear();
		mockAuditChain.single.mockResolvedValue({ data: { id: 'audit-456' }, error: null });
		client.rpc.mockResolvedValue({ data: {}, error: null });
		client.auth.admin.deleteUser.mockResolvedValue({ error: null });

		await DELETE(event as never);

		const hash2 = mockAuditChain.insert.mock.calls[0][0].email_hash;

		expect(hash1).toBe(hash2);
	});
});
