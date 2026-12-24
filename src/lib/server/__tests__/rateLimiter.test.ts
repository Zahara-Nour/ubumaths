/**
 * Rate Limiter Tests (Database-backed Implementation)
 *
 * Tests for the new database-backed rate limiting system that replaced Redis.
 *
 * MIGRATION NOTES:
 * - All functions are now async and require Supabase client
 * - Return type changed from boolean to RateLimitResult { allowed, message? }
 * - Removed: getRateLimitStatus(), getRateLimiterStats(), resetRateLimit()
 * - Removed: remainingAttempts, retryAfter, violationCount fields
 * - Simplified: No exponential backoff tracking
 * - Configuration: Signup window changed from 30min to 1 hour
 */
/* eslint-disable @typescript-eslint/no-explicit-any */

import { describe, it, expect, beforeEach, vi } from 'vitest';
import { createClient } from '@supabase/supabase-js';
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';

// Mock the logger to avoid console noise in tests (must be hoisted)
vi.mock('#lib/utils/logger.ts', () => ({
	createServerLogger: vi.fn(() => ({
		info: vi.fn(),
		warn: vi.fn(),
		error: vi.fn(),
		debug: vi.fn(),
		trace: vi.fn()
	}))
}));

// Mock Supabase createClient to return our mock
vi.mock('@supabase/supabase-js', () => ({
	createClient: vi.fn()
}));

// Import after mocks are set up
import {
	checkLoginRateLimitByIP,
	LOGIN_IP_LIMIT,
	SIGNUP_IP_LIMIT,
	checkLoginRateLimitByEmail,
	clearLoginRateLimitByEmail,
	clearEndpointRateLimit,
	checkSignupRateLimitByIP,
	checkSignupRateLimitByEmail,
	checkOAuthRateLimitByIP,
	checkNotificationCreateRateLimit,
	checkNotificationMarkRateLimit,
	checkNotificationDeleteRateLimit,
	checkElevationRateLimitByIP,
	checkElevationRateLimitByEmail,
	checkChildSignupRateLimitByClass,
	checkClassSignupLinkRateLimitByIP,
	checkPasswordResetRateLimitByIP,
	checkEndpointRateLimit
} from '../rateLimiter';

// ============================================================================
// MOCK SUPABASE CLIENT
// ============================================================================

/**
 * Create a mock Supabase client for testing rate limiting
 *
 * This simulates the rate_limits table with in-memory storage
 */

// In-memory storage for rate limit entries (global to persist across function calls)
const rateLimits = new Map<
	string,
	{
		key: string;
		count: number;
		expires_at: string;
	}
>();

/**
 * Panne simulée de la base (B8) : lue par le faux `rpc`, quel que soit le client mis en
 * cache par le module. `'error'` = la RPC rend une erreur, `'throw'` = elle lève.
 */
let rpcFailure: 'error' | 'throw' | null = null;

/**
 * Build a mock Supabase client whose `rpc('check_and_increment_rate_limit')`
 * call mirrors the SQL function defined in
 * `supabase/migrations/20260524133645_atomic_check_and_increment_rate_limit.sql`.
 *
 * The handler is fully synchronous so concurrent `Promise.all([...])` calls in
 * tests still serialize on the shared `rateLimits` Map — simulating
 * PostgreSQL's per-row exclusive lock under ON CONFLICT DO UPDATE.
 */
function createMockSupabase() {
	type Args = { p_key: string; p_max_count: number; p_window_seconds: number };

	const handleCheckAndIncrement = (args: Args) => {
		const { p_key, p_max_count, p_window_seconds } = args;
		const now = Date.now();
		const newExpiresAtIso = new Date(now + p_window_seconds * 1000).toISOString();
		const existing = rateLimits.get(p_key);

		// Case 1: no entry → insert
		if (!existing) {
			const row = { key: p_key, count: 1, expires_at: newExpiresAtIso };
			rateLimits.set(p_key, row);
			return Promise.resolve({
				data: [{ allowed: true, current_count: 1, expires_at: newExpiresAtIso }],
				error: null
			});
		}

		const isExpired = new Date(existing.expires_at).getTime() < now;

		// Case 2: expired → reset
		if (isExpired) {
			existing.count = 1;
			existing.expires_at = newExpiresAtIso;
			return Promise.resolve({
				data: [{ allowed: true, current_count: 1, expires_at: newExpiresAtIso }],
				error: null
			});
		}

		// Case 3: valid + under max → increment
		if (existing.count < p_max_count) {
			existing.count += 1;
			return Promise.resolve({
				data: [{ allowed: true, current_count: existing.count, expires_at: existing.expires_at }],
				error: null
			});
		}

		// Case 4: valid + at/above max → block (no state change)
		return Promise.resolve({
			data: [{ allowed: false, current_count: existing.count, expires_at: existing.expires_at }],
			error: null
		});
	};

	const mockSupabase = {
		// Seul usage : `from('rate_limits').delete().eq('key', k).select('key')`
		// (remise à zéro du compteur par adresse après une connexion réussie).
		from: (table: string) => {
			if (table !== 'rate_limits') throw new Error(`Unexpected table: ${table}`);
			return {
				delete: () => ({
					eq: (column: string, value: string) => ({
						select: () => {
							if (rpcFailure === 'throw') return Promise.reject(new Error('panne simulée'));
							if (rpcFailure === 'error') {
								return Promise.resolve({ data: null, error: { message: 'panne simulée' } });
							}
							if (column !== 'key') throw new Error(`Unexpected column: ${column}`);
							const existed = rateLimits.delete(value);
							return Promise.resolve({ data: existed ? [{ key: value }] : [], error: null });
						}
					})
				})
			};
		},
		rpc: (fn: string, args: Args) => {
			if (fn !== 'check_and_increment_rate_limit') {
				throw new Error(`Unexpected RPC: ${fn}`);
			}
			if (rpcFailure === 'error') {
				return Promise.resolve({ data: null, error: { message: 'panne simulée' } });
			}
			if (rpcFailure === 'throw') {
				return Promise.reject(new Error('panne simulée'));
			}
			return handleCheckAndIncrement(args);
		}
	} as unknown as SupabaseClient<Database>;

	const clearAll = () => rateLimits.clear();
	const getEntryCount = () => rateLimits.size;

	// Manually expire an entry to simulate time passing without sleeping in tests.
	const expireEntry = (key: string) => {
		const entry = rateLimits.get(key);
		if (entry) {
			entry.expires_at = new Date(Date.now() - 1000).toISOString();
		}
	};

	return { mockSupabase, clearAll, getEntryCount, expireEntry };
}

// ============================================================================
// TESTS
// ============================================================================

describe('Rate Limiter (Database-backed)', () => {
	let expireEntry: (key: string) => void;

	beforeEach(() => {
		// Clear the in-memory storage
		rateLimits.clear();
		rpcFailure = null;

		// Reset the singleton service role client
		const globalForSupabase = globalThis as unknown as {
			supabaseServiceRoleClient: SupabaseClient<Database> | undefined;
		};
		globalForSupabase.supabaseServiceRoleClient = undefined;

		const mock = createMockSupabase();
		expireEntry = mock.expireEntry;

		// Reset the mock implementation for createClient

		vi.mocked(createClient).mockReturnValue(mock.mockSupabase as any);

		// NOTE: Do NOT call vi.clearAllMocks() here as it clears the logger mock
		// and the createClient mock we just configured above, breaking all tests
	});

	describe('Login Rate Limiting by IP', () => {
		it('should allow first login attempt', async () => {
			const testIP = '192.168.1.100';
			const result = await checkLoginRateLimitByIP(testIP);
			expect(result.allowed).toBe(true);
			expect(result.message).toBeUndefined();
		});

		it('should track multiple attempts within window', async () => {
			const testIP = '192.168.1.101';

			// Attempts 1-LOGIN_IP_LIMIT should be allowed
			for (let i = 1; i <= LOGIN_IP_LIMIT; i++) {
				const result = await checkLoginRateLimitByIP(testIP);
				expect(result.allowed).toBe(true);
			}

			// Next attempt should be blocked
			const blocked = await checkLoginRateLimitByIP(testIP);
			expect(blocked.allowed).toBe(false);
			expect(blocked.message).toContain('Trop de tentatives');
			expect(blocked.message).toContain('15 minutes');
		});

		it('should block after exceeding limit', async () => {
			const testIP = '192.168.1.102';

			// Exceed limit (LOGIN_IP_LIMIT allowed + 1 blocked)
			for (let i = 0; i <= LOGIN_IP_LIMIT; i++) {
				await checkLoginRateLimitByIP(testIP);
			}

			// Verify subsequent attempts are blocked
			const result = await checkLoginRateLimitByIP(testIP);
			expect(result.allowed).toBe(false);
			expect(result.message).toBeDefined();
			expect(result.message).toContain('Trop de tentatives');
		});

		it('lets a whole class log in from one school network', async () => {
			// 2026-12-11 : la 6e connexion d'une classe bloquait le prof devant ses élèves.
			const schoolIP = '192.168.1.104';
			for (let i = 1; i <= 60; i++) {
				const result = await checkLoginRateLimitByIP(schoolIP);
				expect(result.allowed).toBe(true);
			}
		});

		it('should handle missing IP gracefully', async () => {
			const result = await checkLoginRateLimitByIP('');
			expect(result.allowed).toBe(true); // Fail open for security
		});

		it('should reset after time window expires', async () => {
			const testIP = '192.168.1.103';

			// Exceed limit
			for (let i = 0; i <= LOGIN_IP_LIMIT; i++) {
				await checkLoginRateLimitByIP(testIP);
			}

			// Verify blocked
			let result = await checkLoginRateLimitByIP(testIP);
			expect(result.allowed).toBe(false);

			// Manually expire the entry (simulates time passing)
			expireEntry(`ratelimit:login:ip:${testIP}`);

			// Should be allowed again
			result = await checkLoginRateLimitByIP(testIP);
			expect(result.allowed).toBe(true);
		});
	});

	describe('Login Rate Limiting by Email', () => {
		it('should allow first login attempt', async () => {
			const testEmail = 'unique-email-test@example.com';
			const result = await checkLoginRateLimitByEmail(testEmail);
			expect(result.allowed).toBe(true);
		});

		it('should normalize email to lowercase', async () => {
			const normalizeTestEmail = 'NORMALIZE@EXAMPLE.COM';

			// First attempt with uppercase
			const first = await checkLoginRateLimitByEmail(normalizeTestEmail);
			expect(first.allowed).toBe(true);

			// Second attempt with mixed case
			const second = await checkLoginRateLimitByEmail('Normalize@Example.Com');
			expect(second.allowed).toBe(true);

			// Third attempt with lowercase - should track as same email
			const third = await checkLoginRateLimitByEmail('normalize@example.com');
			expect(third.allowed).toBe(true);

			// Fourth attempt should be blocked (limit is 3)
			const fourth = await checkLoginRateLimitByEmail('normalize@example.com');
			expect(fourth.allowed).toBe(false);
			expect(fourth.message).toContain('Trop de tentatives');
		});

		it('should block after 3 attempts (stricter than IP)', async () => {
			const strictTestEmail = 'strict@example.com';

			// Attempts 1-3 should be allowed
			for (let i = 1; i <= 3; i++) {
				const result = await checkLoginRateLimitByEmail(strictTestEmail);
				expect(result.allowed).toBe(true);
			}

			// 4th attempt should be blocked
			const blocked = await checkLoginRateLimitByEmail(strictTestEmail);
			expect(blocked.allowed).toBe(false);
			expect(blocked.message).toContain('email');
		});

		it('should handle missing email gracefully', async () => {
			const result = await checkLoginRateLimitByEmail('');
			expect(result.allowed).toBe(true); // Fail open
		});

		it('should track email separately from IP', async () => {
			const separateTestEmail = 'separate@example.com';

			// Exceed email rate limit
			for (let i = 0; i < 4; i++) {
				await checkLoginRateLimitByEmail(separateTestEmail);
			}
			const emailResult = await checkLoginRateLimitByEmail(separateTestEmail);
			expect(emailResult.allowed).toBe(false);

			// IP should still work (different rate limit key)
			const ipResult = await checkLoginRateLimitByIP('192.168.1.999');
			expect(ipResult.allowed).toBe(true);
		});
	});

	describe('Connexion réussie : le compteur par adresse repart de zéro', () => {
		// 2026-12-11 : des élèves qui se connectaient sans se tromper étaient bloqués au 4e
		// essai en 15 min. Seuls les échecs consécutifs doivent compter.
		it('un élève qui se connecte souvent sans se tromper n’est jamais bloqué', async () => {
			const email = 'eleve.assidu@exemple.fr';
			for (let i = 0; i < 10; i++) {
				const result = await checkLoginRateLimitByEmail(email);
				expect(result.allowed).toBe(true);
				await clearLoginRateLimitByEmail(email);
			}
		});

		it('remet à zéro le compteur de l’adresse normalisée', async () => {
			const email = 'eleve.distrait@exemple.fr';
			for (let i = 0; i < 3; i++) await checkLoginRateLimitByEmail(email);
			expect((await checkLoginRateLimitByEmail(email)).allowed).toBe(false);

			await clearLoginRateLimitByEmail('  Eleve.Distrait@Exemple.fr ');

			expect((await checkLoginRateLimitByEmail(email)).allowed).toBe(true);
		});

		it('trois échecs de suite bloquent toujours', async () => {
			const email = 'cible@exemple.fr';
			for (let i = 0; i < 3; i++) await checkLoginRateLimitByEmail(email);
			expect((await checkLoginRateLimitByEmail(email)).allowed).toBe(false);
		});

		it('ne touche ni le compteur par IP ni celui d’une autre adresse', async () => {
			const ip = '192.168.1.105';
			await checkLoginRateLimitByIP(ip);
			for (let i = 0; i < 3; i++) await checkLoginRateLimitByEmail('autre@exemple.fr');

			await clearLoginRateLimitByEmail('eleve@exemple.fr');

			expect(rateLimits.get(`ratelimit:login:ip:${ip}`)?.count).toBe(1);
			expect(rateLimits.get('ratelimit:login:email:autre@exemple.fr')?.count).toBe(3);
		});

		it.each(['error', 'throw'] as const)(
			'base en panne (%s) : ne lève pas, la connexion déjà réussie n’échoue pas',
			async (mode) => {
				rpcFailure = mode;
				await expect(clearLoginRateLimitByEmail('eleve@exemple.fr')).resolves.toBeUndefined();
			}
		);

		it('adresse vide : ne fait rien', async () => {
			await expect(clearLoginRateLimitByEmail('')).resolves.toBeUndefined();
		});
	});

	it('L256 — le quota rendu d’un endpoint laisse repasser aussitôt, sans toucher les autres clés', async () => {
		await checkEndpointRateLimit('account_export:a', 1, 3600);
		await checkEndpointRateLimit('account_export:b', 1, 3600);
		expect((await checkEndpointRateLimit('account_export:a', 1, 3600)).allowed).toBe(false);

		await clearEndpointRateLimit('account_export:a');

		expect((await checkEndpointRateLimit('account_export:a', 1, 3600)).allowed).toBe(true);
		expect((await checkEndpointRateLimit('account_export:b', 1, 3600)).allowed).toBe(false);
	});

	describe('Signup Rate Limiting by IP', () => {
		it('should allow first signup attempt', async () => {
			const testIP = '192.168.1.200';
			const result = await checkSignupRateLimitByIP(testIP);
			expect(result.allowed).toBe(true);
		});

		it('should block after SIGNUP_IP_LIMIT attempts (class-sized burst from one shared school IP)', async () => {
			const testIP = '192.168.1.201';

			// Attempts 1-SIGNUP_IP_LIMIT should be allowed
			for (let i = 1; i <= SIGNUP_IP_LIMIT; i++) {
				const result = await checkSignupRateLimitByIP(testIP);
				expect(result.allowed).toBe(true);
			}

			// 41st attempt should be blocked
			const blocked = await checkSignupRateLimitByIP(testIP);
			expect(blocked.allowed).toBe(false);
			expect(blocked.message).toContain('inscriptions');
			expect(blocked.message).toContain('réseau');
		});

		it('should have 1 hour block duration (not 30 minutes)', async () => {
			const testIP = '192.168.1.202';

			// Exceed limit
			for (let i = 0; i <= SIGNUP_IP_LIMIT; i++) {
				await checkSignupRateLimitByIP(testIP);
			}

			// Check error message mentions 1 hour
			const result = await checkSignupRateLimitByIP(testIP);
			expect(result.allowed).toBe(false);
			expect(result.message).toContain('1 heure');
		});
	});

	describe('Signup Rate Limiting by Email', () => {
		it('should allow first signup attempt for an email', async () => {
			const result = await checkSignupRateLimitByEmail('new@example.com');
			expect(result.allowed).toBe(true);
		});

		it('should block a single email after 3 attempts (survives IP rotation)', async () => {
			const email = 'spam@example.com';

			for (let i = 1; i <= 3; i++) {
				const result = await checkSignupRateLimitByEmail(email);
				expect(result.allowed).toBe(true);
			}

			const blocked = await checkSignupRateLimitByEmail(email);
			expect(blocked.allowed).toBe(false);
			expect(blocked.message).toContain('inscription');
			expect(blocked.message).toContain('email');
		});

		it('should track emails case-insensitively', async () => {
			// Fill the bucket with the lowercase form...
			for (let i = 0; i < 4; i++) {
				await checkSignupRateLimitByEmail('mixed@example.com');
			}
			// ...an uppercase variant hits the SAME bucket and is blocked.
			const result = await checkSignupRateLimitByEmail('MIXED@Example.com');
			expect(result.allowed).toBe(false);
		});

		it('should fail open on missing email', async () => {
			const result = await checkSignupRateLimitByEmail('');
			expect(result.allowed).toBe(true);
		});
	});

	describe('OAuth Rate Limiting by IP', () => {
		it('should allow first OAuth attempt', async () => {
			const testIP = '192.168.1.300';
			const result = await checkOAuthRateLimitByIP(testIP);
			expect(result.allowed).toBe(true);
		});

		it('should allow more attempts than login (100 vs 5)', async () => {
			const testIP = '192.168.1.301';

			// OAuth limit is intentionally high (100) for shared school networks
			// where many students authenticate through the same public IP.
			for (let i = 1; i <= 100; i++) {
				const result = await checkOAuthRateLimitByIP(testIP);
				expect(result.allowed).toBe(true);
			}

			// 101st attempt should be blocked
			const blocked = await checkOAuthRateLimitByIP(testIP);
			expect(blocked.allowed).toBe(false);
			expect(blocked.message).toContain('OAuth');
		});
	});

	describe('Edge Cases', () => {
		it('should handle concurrent requests for same IP', async () => {
			const testIP = '192.168.1.600';

			// Simulate concurrent requests
			const results = await Promise.all(
				Array.from({ length: 10 }, () => checkLoginRateLimitByIP(testIP))
			);

			// Should handle all requests correctly
			const allowed = results.filter((r) => r.allowed).length;
			const blocked = results.filter((r) => !r.allowed).length;

			// Due to race conditions in the mock, we just verify total count
			expect(allowed + blocked).toBe(10);
			expect(allowed).toBeGreaterThanOrEqual(5); // At least 5 allowed
		});

		it('should handle special characters in email', async () => {
			const specialEmail = 'test+alias@example.com';
			const result = await checkLoginRateLimitByEmail(specialEmail);
			expect(result.allowed).toBe(true);
		});

		it('should handle IPv6 addresses', async () => {
			const ipv6 = '2001:0db8:85a3:0000:0000:8a2e:0370:7334';
			const result = await checkLoginRateLimitByIP(ipv6);
			expect(result.allowed).toBe(true);
		});
	});

	// L152 : en IPv6, un abonné change d'adresse à volonté dans son /64. Compté par adresse
	// exacte, il contournait tous les plafonds par IP.
	describe('IPv6 : un abonné (/64) partage un seul compteur (L152)', () => {
		const PLAFONDS_PAR_IP = [
			['connexion', checkLoginRateLimitByIP],
			['connexion Google', checkOAuthRateLimitByIP],
			['élévation admin', checkElevationRateLimitByIP],
			['inscription', checkSignupRateLimitByIP],
			['lien d’inscription d’une classe', checkClassSignupLinkRateLimitByIP],
			['mot de passe oublié', checkPasswordResetRateLimitByIP]
		] as const;

		it.each(PLAFONDS_PAR_IP)('%s : deux adresses du même /64 → un compteur', async (_, check) => {
			await check('2001:db8:1:2:aaaa::1');
			await check('2001:DB8:1:2:bbbb:0:0:9');
			const compteurs64 = [...rateLimits.values()].filter((r) => !r.key.includes('/48:'));
			expect(compteurs64.map((r) => r.count)).toEqual([2]);
			expect(compteurs64[0].key).toMatch(/:2001:db8:1:2$/);
		});

		it.each(PLAFONDS_PAR_IP)('%s : un autre /64 → un autre compteur', async (_, check) => {
			await check('2001:db8:1:2::1');
			await check('2001:db8:1:3::1');
			expect([...rateLimits.keys()].filter((k) => !k.includes('/48:'))).toHaveLength(2);
		});

		it.each(PLAFONDS_PAR_IP)('%s : IPv4 inchangée', async (_, check) => {
			await check('203.0.113.7');
			await check('::ffff:203.0.113.7');
			expect([...rateLimits.keys()]).toHaveLength(1);
			expect([...rateLimits.keys()][0]).toMatch(/:203\.0\.113\.7$/);
		});

		it('le plafond de l’élévation bloque un abonné qui change d’adresse', async () => {
			for (let i = 1; i <= 5; i++) {
				expect((await checkElevationRateLimitByIP(`2001:db8:1:2::${i}`)).allowed).toBe(true);
			}
			expect((await checkElevationRateLimitByIP('2001:db8:1:2::99')).allowed).toBe(false);
		});
	});

	// L224 : un /48 IPv6 (tunnel gratuit) contient 65 536 blocs /64, donc autant de compteurs
	// /64. Un second compteur par /48, au seuil dix fois plus large, borne cette rotation.
	describe('IPv6 : un second compteur par /48, au seuil dix fois plus large (L224)', () => {
		const PLAFONDS_PAR_IP = [
			['connexion', checkLoginRateLimitByIP],
			['connexion Google', checkOAuthRateLimitByIP],
			['élévation admin', checkElevationRateLimitByIP],
			['inscription', checkSignupRateLimitByIP],
			['lien d’inscription d’une classe', checkClassSignupLinkRateLimitByIP],
			['mot de passe oublié', checkPasswordResetRateLimitByIP]
		] as const;
		const compteurs48 = () => [...rateLimits.values()].filter((r) => r.key.includes('/48:'));

		it.each(PLAFONDS_PAR_IP)('%s : deux /64 du même /48 → un compteur /48', async (_, check) => {
			await check('2001:db8:1:2::1');
			await check('2001:DB8:0001:9::5');
			expect(compteurs48().map((r) => r.count)).toEqual([2]);
			expect(compteurs48()[0].key).toMatch(/\/48:2001:db8:1$/);
		});

		it.each(PLAFONDS_PAR_IP)('%s : un autre /48 → un autre compteur /48', async (_, check) => {
			await check('2001:db8:1:2::1');
			await check('2001:db8:2:2::1');
			expect(compteurs48()).toHaveLength(2);
		});

		it.each(PLAFONDS_PAR_IP)('%s : IPv4 → aucun compteur /48', async (_, check) => {
			await check('203.0.113.7');
			await check('::ffff:203.0.113.7');
			expect(compteurs48()).toHaveLength(0);
			expect(rateLimits.size).toBe(1);
		});

		it('l’élévation (5 par /64) bloque le /48 au 51e essai, même depuis un /64 neuf', async () => {
			for (let i = 1; i <= 50; i++) {
				const result = await checkElevationRateLimitByIP(`2001:db8:1:${i.toString(16)}::1`);
				expect(result.allowed).toBe(true);
			}
			const bloque = await checkElevationRateLimitByIP('2001:db8:1:ffff::1');
			expect(bloque.allowed).toBe(false);
			expect(bloque.message).toBeTruthy();
			// Un autre /48 n'est pas touché
			expect((await checkElevationRateLimitByIP('2001:db8:2:1::1')).allowed).toBe(true);
		});

		it('l’inscription (100 par /64) bloque le /48 au 1 001e essai', async () => {
			for (let i = 0; i < SIGNUP_IP_LIMIT * 10; i++) {
				const result = await checkSignupRateLimitByIP(`2001:db8:1:${i.toString(16)}::1`);
				expect(result.allowed).toBe(true);
			}
			expect((await checkSignupRateLimitByIP('2001:db8:1:ffff::1')).allowed).toBe(false);
		});

		it('un essai refusé par le /64 ne compte pas dans le /48', async () => {
			for (let i = 0; i < 8; i++) await checkElevationRateLimitByIP('2001:db8:1:2::1');
			expect(compteurs48().map((r) => r.count)).toEqual([5]);
		});
	});

	describe('French Error Messages', () => {
		it('should return French error messages for login', async () => {
			const testIP = '192.168.1.800';

			// Exceed limit
			for (let i = 0; i <= LOGIN_IP_LIMIT; i++) {
				await checkLoginRateLimitByIP(testIP);
			}

			const result = await checkLoginRateLimitByIP(testIP);
			expect(result.message).toContain('Trop de tentatives');
			expect(result.message).toMatch(/minute/);
		});

		it('should return French error messages for signup', async () => {
			const testIP = '192.168.1.900';

			// Exceed limit
			for (let i = 0; i <= SIGNUP_IP_LIMIT; i++) {
				await checkSignupRateLimitByIP(testIP);
			}

			const result = await checkSignupRateLimitByIP(testIP);
			expect(result.message).toContain('inscriptions');
			expect(result.message).toContain('réseau');
		});
	});

	describe('Notification Rate Limits', () => {
		describe('checkNotificationCreateRateLimit', () => {
			describe('Teacher Rate Limit (10/hour)', () => {
				it('should allow teachers up to 10 notifications per hour', async () => {
					const userId = 'test-teacher-id-1';

					// First 10 requests should succeed
					for (let i = 0; i < 10; i++) {
						const result = await checkNotificationCreateRateLimit(userId, 'teacher');
						expect(result.allowed).toBe(true);
						expect(result.message).toBeUndefined();
						expect(result.retryAfter).toBeUndefined();
					}
				});

				it('should block teachers after 10 notifications per hour', async () => {
					const userId = 'test-teacher-id-2';

					// Exhaust limit (10 requests)
					for (let i = 0; i < 10; i++) {
						await checkNotificationCreateRateLimit(userId, 'teacher');
					}

					// 11th request should be blocked
					const result = await checkNotificationCreateRateLimit(userId, 'teacher');
					expect(result.allowed).toBe(false);
					expect(result.message).toContain('Limite de création de notifications');
					expect(result.retryAfter).toBeDefined();
					expect(result.retryAfter).toBeGreaterThan(0);
					expect(result.retryAfter).toBeLessThanOrEqual(3600);
				});

				it('should return correct French error message when limit exceeded', async () => {
					const userId = 'test-teacher-id-3';

					// Exhaust limit
					for (let i = 0; i < 10; i++) {
						await checkNotificationCreateRateLimit(userId, 'teacher');
					}

					const result = await checkNotificationCreateRateLimit(userId, 'teacher');
					expect(result.allowed).toBe(false);
					expect(result.message).toContain('Limite de création de notifications atteinte');
					expect(result.message).toContain('notifications');
				});

				it('should return retryAfter value when teacher limit exceeded', async () => {
					const userId = 'test-teacher-id-4';

					// Exhaust limit
					for (let i = 0; i < 10; i++) {
						await checkNotificationCreateRateLimit(userId, 'teacher');
					}

					const result = await checkNotificationCreateRateLimit(userId, 'teacher');
					expect(result.allowed).toBe(false);
					expect(result.retryAfter).toBeDefined();
					expect(typeof result.retryAfter).toBe('number');
					expect(result.retryAfter).toBeGreaterThan(0);
					// Should be at most 1 hour (3600 seconds)
					expect(result.retryAfter).toBeLessThanOrEqual(3600);
				});

				it('should reset after time window expires', async () => {
					const userId = 'test-teacher-id-5';

					// Exceed limit
					for (let i = 0; i < 10; i++) {
						await checkNotificationCreateRateLimit(userId, 'teacher');
					}

					// Verify blocked
					let result = await checkNotificationCreateRateLimit(userId, 'teacher');
					expect(result.allowed).toBe(false);

					// Manually expire the entry (simulates time passing)
					expireEntry(`notification_create:${userId}`);

					// Should be allowed again
					result = await checkNotificationCreateRateLimit(userId, 'teacher');
					expect(result.allowed).toBe(true);
				});
			});

			describe('Admin Rate Limit (50/hour)', () => {
				it('should allow admins up to 50 notifications per hour', async () => {
					const userId = 'test-admin-id-1';

					// First 50 requests should succeed
					for (let i = 0; i < 50; i++) {
						const result = await checkNotificationCreateRateLimit(userId, 'admin');
						expect(result.allowed).toBe(true);
					}
				});

				it('should block admins after 50 notifications per hour', async () => {
					const userId = 'test-admin-id-2';

					// Exhaust limit (50 requests)
					for (let i = 0; i < 50; i++) {
						await checkNotificationCreateRateLimit(userId, 'admin');
					}

					// 51st request should be blocked
					const result = await checkNotificationCreateRateLimit(userId, 'admin');
					expect(result.allowed).toBe(false);
					expect(result.message).toBeDefined();
					expect(result.retryAfter).toBeDefined();
					expect(result.retryAfter).toBeGreaterThan(0);
					expect(result.retryAfter).toBeLessThanOrEqual(3600);
				});

				it('should allow more requests for admins than teachers', async () => {
					const adminId = 'test-admin-id-3';
					const teacherId = 'test-teacher-id-6';

					// Teacher should be blocked after 10
					for (let i = 0; i < 10; i++) {
						await checkNotificationCreateRateLimit(teacherId, 'teacher');
					}
					const teacherResult = await checkNotificationCreateRateLimit(teacherId, 'teacher');
					expect(teacherResult.allowed).toBe(false);

					// Admin should still be allowed after 10 (up to 50)
					for (let i = 0; i < 25; i++) {
						const adminResult = await checkNotificationCreateRateLimit(adminId, 'admin');
						expect(adminResult.allowed).toBe(true);
					}
				});
			});

			describe('Role-Based Limits', () => {
				it('should apply different limits based on role', async () => {
					const userId = 'test-user-id-1';

					// As teacher: 10 requests allowed
					for (let i = 0; i < 10; i++) {
						const result = await checkNotificationCreateRateLimit(userId, 'teacher');
						expect(result.allowed).toBe(true);
					}

					// 11th request as teacher should fail
					const teacherResult = await checkNotificationCreateRateLimit(userId, 'teacher');
					expect(teacherResult.allowed).toBe(false);
				});

				it('should track limits independently for different users', async () => {
					const userA = 'test-user-a';
					const userB = 'test-user-b';

					// User A exhausts their limit
					for (let i = 0; i < 10; i++) {
						await checkNotificationCreateRateLimit(userA, 'teacher');
					}
					const userAResult = await checkNotificationCreateRateLimit(userA, 'teacher');
					expect(userAResult.allowed).toBe(false);

					// User B should still have their full quota
					const userBResult = await checkNotificationCreateRateLimit(userB, 'teacher');
					expect(userBResult.allowed).toBe(true);
				});

				it('should default to teacher limit for invalid roles', async () => {
					const userId = 'test-user-id-2';

					// Using 'student' role (not admin) should default to teacher limit (10)
					for (let i = 0; i < 10; i++) {
						const result = await checkNotificationCreateRateLimit(userId, 'student');
						expect(result.allowed).toBe(true);
					}

					// 11th request should be blocked (teacher limit applied)
					const result = await checkNotificationCreateRateLimit(userId, 'student');
					expect(result.allowed).toBe(false);
				});
			});

			describe('Edge Cases', () => {
				it('should handle missing userId gracefully (fail-open)', async () => {
					const result = await checkNotificationCreateRateLimit('', 'teacher');
					expect(result.allowed).toBe(true);
					expect(result.message).toBeUndefined();
				});

				it('should handle concurrent requests correctly', async () => {
					const userId = 'test-concurrent-create-1';

					// Simulate concurrent requests
					const results = await Promise.all(
						Array.from({ length: 15 }, () => checkNotificationCreateRateLimit(userId, 'teacher'))
					);

					// Should handle all requests
					const allowed = results.filter((r) => r.allowed).length;
					const blocked = results.filter((r) => !r.allowed).length;

					expect(allowed + blocked).toBe(15);
					// At least 10 should be allowed (the limit)
					expect(allowed).toBeGreaterThanOrEqual(10);
				});
			});
		});

		describe('checkNotificationMarkRateLimit', () => {
			describe('Mark-Read Rate Limit (30/15min)', () => {
				it('should allow up to 30 mark-read actions per 15 minutes', async () => {
					const userId = 'test-mark-user-1';

					// First 30 requests should succeed
					for (let i = 0; i < 30; i++) {
						const result = await checkNotificationMarkRateLimit(userId);
						expect(result.allowed).toBe(true);
						expect(result.message).toBeUndefined();
						expect(result.retryAfter).toBeUndefined();
					}
				});

				it('should block after 30 mark-read actions per 15 minutes', async () => {
					const userId = 'test-mark-user-2';

					// Exhaust limit (30 requests)
					for (let i = 0; i < 30; i++) {
						await checkNotificationMarkRateLimit(userId);
					}

					// 31st request should be blocked
					const result = await checkNotificationMarkRateLimit(userId);
					expect(result.allowed).toBe(false);
					expect(result.message).toContain('marquage');
					expect(result.retryAfter).toBeDefined();
					expect(result.retryAfter).toBeGreaterThan(0);
					expect(result.retryAfter).toBeLessThanOrEqual(900);
				});

				it('should return correct French error message when limit exceeded', async () => {
					const userId = 'test-mark-user-3';

					// Exhaust limit
					for (let i = 0; i < 30; i++) {
						await checkNotificationMarkRateLimit(userId);
					}

					const result = await checkNotificationMarkRateLimit(userId);
					expect(result.allowed).toBe(false);
					expect(result.message).toContain('Trop de requêtes de marquage');
					expect(result.message).toContain('Patienter');
				});

				it('should return retryAfter value when limit exceeded', async () => {
					const userId = 'test-mark-user-4';

					// Exhaust limit
					for (let i = 0; i < 30; i++) {
						await checkNotificationMarkRateLimit(userId);
					}

					const result = await checkNotificationMarkRateLimit(userId);
					expect(result.allowed).toBe(false);
					expect(result.retryAfter).toBeDefined();
					expect(typeof result.retryAfter).toBe('number');
					expect(result.retryAfter).toBeGreaterThan(0);
					// Should be at most 15 minutes (900 seconds)
					expect(result.retryAfter).toBeLessThanOrEqual(900);
				});

				it('should reset after time window expires', async () => {
					const userId = 'test-mark-user-5';

					// Exceed limit
					for (let i = 0; i < 30; i++) {
						await checkNotificationMarkRateLimit(userId);
					}

					// Verify blocked
					let result = await checkNotificationMarkRateLimit(userId);
					expect(result.allowed).toBe(false);

					// Manually expire the entry (simulates time passing)
					expireEntry(`notification_mark:${userId}`);

					// Should be allowed again
					result = await checkNotificationMarkRateLimit(userId);
					expect(result.allowed).toBe(true);
				});
			});

			describe('User Isolation', () => {
				it('should track limits independently for different users', async () => {
					const userA = 'test-mark-user-a';
					const userB = 'test-mark-user-b';

					// User A exhausts their limit
					for (let i = 0; i < 30; i++) {
						await checkNotificationMarkRateLimit(userA);
					}
					const userAResult = await checkNotificationMarkRateLimit(userA);
					expect(userAResult.allowed).toBe(false);

					// User B should still have their full quota
					const userBResult = await checkNotificationMarkRateLimit(userB);
					expect(userBResult.allowed).toBe(true);
				});

				it('should not share limits with notification creation', async () => {
					const userId = 'test-mark-user-6';

					// Exhaust mark-read limit
					for (let i = 0; i < 30; i++) {
						await checkNotificationMarkRateLimit(userId);
					}
					const markResult = await checkNotificationMarkRateLimit(userId);
					expect(markResult.allowed).toBe(false);

					// Notification creation should still work (different limit)
					const createResult = await checkNotificationCreateRateLimit(userId, 'teacher');
					expect(createResult.allowed).toBe(true);
				});
			});

			describe('Edge Cases', () => {
				it('should handle missing userId gracefully (fail-open)', async () => {
					const result = await checkNotificationMarkRateLimit('');
					expect(result.allowed).toBe(true);
					expect(result.message).toBeUndefined();
				});

				it('should handle concurrent requests correctly', async () => {
					const userId = 'test-concurrent-mark-1';

					// Simulate concurrent requests
					const results = await Promise.all(
						Array.from({ length: 35 }, () => checkNotificationMarkRateLimit(userId))
					);

					// Should handle all requests
					const allowed = results.filter((r) => r.allowed).length;
					const blocked = results.filter((r) => !r.allowed).length;

					expect(allowed + blocked).toBe(35);
					// At least 30 should be allowed (the limit)
					expect(allowed).toBeGreaterThanOrEqual(30);
				});
			});
		});

		describe('checkNotificationDeleteRateLimit', () => {
			describe('Teacher Rate Limit (20/hour)', () => {
				it('should allow teachers up to 20 deletions per hour', async () => {
					const userId = 'test-teacher-delete-1';

					// First 20 requests should succeed
					for (let i = 0; i < 20; i++) {
						const result = await checkNotificationDeleteRateLimit(userId, 'teacher');
						expect(result.allowed).toBe(true);
						expect(result.message).toBeUndefined();
						expect(result.retryAfter).toBeUndefined();
					}
				});

				it('should block teachers after 20 deletions per hour', async () => {
					const userId = 'test-teacher-delete-2';

					// Exhaust limit (20 requests)
					for (let i = 0; i < 20; i++) {
						await checkNotificationDeleteRateLimit(userId, 'teacher');
					}

					// 21st request should be blocked
					const result = await checkNotificationDeleteRateLimit(userId, 'teacher');
					expect(result.allowed).toBe(false);
					expect(result.message).toContain('Limite de suppression');
					expect(result.retryAfter).toBeDefined();
					expect(result.retryAfter).toBeGreaterThan(0);
					expect(result.retryAfter).toBeLessThanOrEqual(3600);
				});

				it('should have higher limit than create (20 vs 10)', async () => {
					const userId = 'test-teacher-delete-3';

					// Can create 10 notifications
					for (let i = 0; i < 10; i++) {
						const createResult = await checkNotificationCreateRateLimit(userId, 'teacher');
						expect(createResult.allowed).toBe(true);
					}

					// Create limit exhausted
					const createResult = await checkNotificationCreateRateLimit(userId, 'teacher');
					expect(createResult.allowed).toBe(false);

					// But can still delete 20 notifications
					for (let i = 0; i < 20; i++) {
						const deleteResult = await checkNotificationDeleteRateLimit(userId, 'teacher');
						expect(deleteResult.allowed).toBe(true);
					}

					// Delete limit exhausted after 20
					const deleteResult = await checkNotificationDeleteRateLimit(userId, 'teacher');
					expect(deleteResult.allowed).toBe(false);
				});

				it('should return retryAfter value when limit exceeded', async () => {
					const userId = 'test-teacher-delete-4';

					// Exhaust limit
					for (let i = 0; i < 20; i++) {
						await checkNotificationDeleteRateLimit(userId, 'teacher');
					}

					const result = await checkNotificationDeleteRateLimit(userId, 'teacher');
					expect(result.allowed).toBe(false);
					expect(result.retryAfter).toBeDefined();
					expect(typeof result.retryAfter).toBe('number');
					expect(result.retryAfter).toBeGreaterThan(0);
					// Should be at most 1 hour (3600 seconds)
					expect(result.retryAfter).toBeLessThanOrEqual(3600);
				});

				it('should return correct French error message when limit exceeded', async () => {
					const userId = 'test-teacher-delete-5';

					// Exhaust limit
					for (let i = 0; i < 20; i++) {
						await checkNotificationDeleteRateLimit(userId, 'teacher');
					}

					const result = await checkNotificationDeleteRateLimit(userId, 'teacher');
					expect(result.allowed).toBe(false);
					expect(result.message).toContain('Limite de suppression de notifications atteinte');
					expect(result.message).toContain('suppression');
				});

				it('should reset after time window expires', async () => {
					const userId = 'test-teacher-delete-6';

					// Exceed limit
					for (let i = 0; i < 20; i++) {
						await checkNotificationDeleteRateLimit(userId, 'teacher');
					}

					// Verify blocked
					let result = await checkNotificationDeleteRateLimit(userId, 'teacher');
					expect(result.allowed).toBe(false);

					// Manually expire the entry (simulates time passing)
					expireEntry(`notification_delete:${userId}`);

					// Should be allowed again
					result = await checkNotificationDeleteRateLimit(userId, 'teacher');
					expect(result.allowed).toBe(true);
				});
			});

			describe('Admin Rate Limit (100/hour)', () => {
				it('should allow admins up to 100 deletions per hour', async () => {
					const userId = 'test-admin-delete-1';

					// First 100 requests should succeed
					for (let i = 0; i < 100; i++) {
						const result = await checkNotificationDeleteRateLimit(userId, 'admin');
						expect(result.allowed).toBe(true);
					}
				});

				it('should block admins after 100 deletions per hour', async () => {
					const userId = 'test-admin-delete-2';

					// Exhaust limit (100 requests)
					for (let i = 0; i < 100; i++) {
						await checkNotificationDeleteRateLimit(userId, 'admin');
					}

					// 101st request should be blocked
					const result = await checkNotificationDeleteRateLimit(userId, 'admin');
					expect(result.allowed).toBe(false);
					expect(result.message).toBeDefined();
					expect(result.retryAfter).toBeDefined();
					expect(result.retryAfter).toBeGreaterThan(0);
					expect(result.retryAfter).toBeLessThanOrEqual(3600);
				});

				it('should allow more deletions for admins than teachers (100 vs 20)', async () => {
					const adminId = 'test-admin-delete-3';
					const teacherId = 'test-teacher-delete-7';

					// Teacher should be blocked after 20
					for (let i = 0; i < 20; i++) {
						await checkNotificationDeleteRateLimit(teacherId, 'teacher');
					}
					const teacherResult = await checkNotificationDeleteRateLimit(teacherId, 'teacher');
					expect(teacherResult.allowed).toBe(false);

					// Admin should still be allowed after 20 (up to 100)
					for (let i = 0; i < 50; i++) {
						const adminResult = await checkNotificationDeleteRateLimit(adminId, 'admin');
						expect(adminResult.allowed).toBe(true);
					}
				});

				it('should have higher limit than admin create (100 vs 50)', async () => {
					const userId = 'test-admin-delete-4';

					// Can create 50 notifications
					for (let i = 0; i < 50; i++) {
						const createResult = await checkNotificationCreateRateLimit(userId, 'admin');
						expect(createResult.allowed).toBe(true);
					}

					// Create limit exhausted
					const createResult = await checkNotificationCreateRateLimit(userId, 'admin');
					expect(createResult.allowed).toBe(false);

					// But can still delete 100 notifications
					for (let i = 0; i < 100; i++) {
						const deleteResult = await checkNotificationDeleteRateLimit(userId, 'admin');
						expect(deleteResult.allowed).toBe(true);
					}

					// Delete limit exhausted after 100
					const deleteResult = await checkNotificationDeleteRateLimit(userId, 'admin');
					expect(deleteResult.allowed).toBe(false);
				});
			});

			describe('Delete vs Create Isolation', () => {
				it('should track delete and create limits independently', async () => {
					const userId = 'test-isolation-1';

					// Exhaust delete limit
					for (let i = 0; i < 20; i++) {
						await checkNotificationDeleteRateLimit(userId, 'teacher');
					}
					const deleteResult = await checkNotificationDeleteRateLimit(userId, 'teacher');
					expect(deleteResult.allowed).toBe(false);

					// Create limit should still work (different quota)
					const createResult = await checkNotificationCreateRateLimit(userId, 'teacher');
					expect(createResult.allowed).toBe(true);
				});

				it('should not allow create/delete loops to bypass limits', async () => {
					const userId = 'test-isolation-2';

					// Use up create quota (10)
					for (let i = 0; i < 10; i++) {
						await checkNotificationCreateRateLimit(userId, 'teacher');
					}
					let createResult = await checkNotificationCreateRateLimit(userId, 'teacher');
					expect(createResult.allowed).toBe(false);

					// Use up delete quota (20)
					for (let i = 0; i < 20; i++) {
						await checkNotificationDeleteRateLimit(userId, 'teacher');
					}
					let deleteResult = await checkNotificationDeleteRateLimit(userId, 'teacher');
					expect(deleteResult.allowed).toBe(false);

					// Both should remain blocked (no quota sharing)
					createResult = await checkNotificationCreateRateLimit(userId, 'teacher');
					expect(createResult.allowed).toBe(false);
					deleteResult = await checkNotificationDeleteRateLimit(userId, 'teacher');
					expect(deleteResult.allowed).toBe(false);
				});
			});

			describe('Edge Cases', () => {
				it('should handle missing userId gracefully (fail-open)', async () => {
					const result = await checkNotificationDeleteRateLimit('', 'teacher');
					expect(result.allowed).toBe(true);
					expect(result.message).toBeUndefined();
				});

				it('should handle concurrent delete requests correctly', async () => {
					const userId = 'test-concurrent-delete-1';

					// Simulate concurrent requests
					const results = await Promise.all(
						Array.from({ length: 25 }, () => checkNotificationDeleteRateLimit(userId, 'teacher'))
					);

					// Should handle all requests
					const allowed = results.filter((r) => r.allowed).length;
					const blocked = results.filter((r) => !r.allowed).length;

					expect(allowed + blocked).toBe(25);
					// At least 20 should be allowed (the limit)
					expect(allowed).toBeGreaterThanOrEqual(20);
				});

				it('should reset after time window expires', async () => {
					const userId = 'test-delete-reset-1';

					// Exceed limit
					for (let i = 0; i < 20; i++) {
						await checkNotificationDeleteRateLimit(userId, 'teacher');
					}

					// Verify blocked
					let result = await checkNotificationDeleteRateLimit(userId, 'teacher');
					expect(result.allowed).toBe(false);

					// Manually expire the entry (simulates time passing)
					expireEntry(`notification_delete:${userId}`);

					// Should be allowed again
					result = await checkNotificationDeleteRateLimit(userId, 'teacher');
					expect(result.allowed).toBe(true);
				});

				it('should track limits independently for different users', async () => {
					const userA = 'test-delete-user-a';
					const userB = 'test-delete-user-b';

					// User A exhausts their limit
					for (let i = 0; i < 20; i++) {
						await checkNotificationDeleteRateLimit(userA, 'teacher');
					}
					const userAResult = await checkNotificationDeleteRateLimit(userA, 'teacher');
					expect(userAResult.allowed).toBe(false);

					// User B should still have their full quota
					const userBResult = await checkNotificationDeleteRateLimit(userB, 'teacher');
					expect(userBResult.allowed).toBe(true);
				});
			});

			describe('French Error Messages', () => {
				it('should return French error message when limit exceeded', async () => {
					const userId = 'test-delete-french-1';

					// Exhaust limit
					for (let i = 0; i < 20; i++) {
						await checkNotificationDeleteRateLimit(userId, 'teacher');
					}

					const result = await checkNotificationDeleteRateLimit(userId, 'teacher');
					expect(result.allowed).toBe(false);
					expect(result.message).toContain('suppression');
					expect(result.message).toContain('Limite');
				});
			});
		});
	});

	describe('Expired entry handling (regression: 23505 log spam)', () => {
		// Before the RPC refactor, an expired entry blocked re-inserts via the
		// unique key constraint, producing duplicate-key errors in Postgres logs
		// until the application's retry loop deleted it. The RPC's
		// ON CONFLICT DO UPDATE replaces expired entries in place, so no error
		// is ever raised.

		it('reuses an expired entry without colliding on its unique key', async () => {
			const userId = 'expired-reuse-1';
			const key = `notification_mark:${userId}`;

			// Fill up the bucket, then expire it (e.g., 15 min later).
			for (let i = 0; i < 30; i++) {
				await checkNotificationMarkRateLimit(userId);
			}
			expireEntry(key);

			// Next call must succeed and reset the counter, NOT collide.
			const result = await checkNotificationMarkRateLimit(userId);
			expect(result.allowed).toBe(true);

			const entry = rateLimits.get(key);
			expect(entry?.count).toBe(1);
			// And the unique key still holds exactly one row.
			expect([...rateLimits.keys()].filter((k) => k === key).length).toBe(1);
		});

		it('handles repeated expire/use cycles without orphan rows', async () => {
			const userId = 'expired-reuse-2';
			const key = `notification_mark:${userId}`;

			for (let cycle = 0; cycle < 3; cycle++) {
				const result = await checkNotificationMarkRateLimit(userId);
				expect(result.allowed).toBe(true);
				expireEntry(key);
			}

			// Still exactly one row for this key.
			expect([...rateLimits.keys()].filter((k) => k === key).length).toBe(1);
		});
	});

	describe('Race Condition Protection (Atomicity)', () => {
		/**
		 * NOTE ON TESTING ATOMICITY:
		 *
		 * These tests verify the atomic RPC implementation in the actual code,
		 * but they CANNOT perfectly simulate PostgreSQL's row-level locking in
		 * an in-memory JavaScript mock.
		 *
		 * What we CAN verify:
		 * 1. The code uses a single atomic RPC (no SELECT-then-INSERT races)
		 * 2. The mock correctly simulates ON CONFLICT DO UPDATE WHERE semantics
		 * 3. The final count doesn't exceed maxAttempts (atomicity prevents overflow)
		 * 4. Most requests are correctly blocked after limit is reached
		 *
		 * What we CANNOT verify in a mock:
		 * - Exact concurrency behavior (requires real database with row locking)
		 * - True serialization of concurrent calls (JavaScript is single-threaded)
		 *
		 * The REAL protection comes from PostgreSQL's atomic upsert in production.
		 * These tests validate the code pattern, not the database's atomicity guarantees.
		 */

		it('should use atomic UPDATE pattern with conditions', async () => {
			const testIP = '192.168.1.999';

			// First request should insert successfully
			const result1 = await checkLoginRateLimitByIP(testIP);
			expect(result1.allowed).toBe(true);

			// Subsequent requests should use UPDATE
			for (let i = 1; i < LOGIN_IP_LIMIT; i++) {
				const result = await checkLoginRateLimitByIP(testIP);
				expect(result.allowed).toBe(true);
			}

			// Next request should be blocked
			const blocked = await checkLoginRateLimitByIP(testIP);
			expect(blocked.allowed).toBe(false);

			// Final count should be exactly the limit (not higher due to race conditions)
			const entry = rateLimits.get(`ratelimit:login:ip:${testIP}`);
			expect(entry).toBeDefined();
			expect(entry?.count).toBe(LOGIN_IP_LIMIT);
		});

		it('should never exceed maxAttempts even with concurrent requests', async () => {
			const testIP = '192.168.1.1000';

			// Send many concurrent requests
			await Promise.all(
				Array.from({ length: LOGIN_IP_LIMIT * 2 }, () => checkLoginRateLimitByIP(testIP))
			);

			// CRITICAL: Final count must never exceed maxAttempts (LOGIN_IP_LIMIT)
			// This verifies the atomic UPDATE's .lt(maxAttempts) condition works
			const entry = rateLimits.get(`ratelimit:login:ip:${testIP}`);
			expect(entry?.count).toBeLessThanOrEqual(LOGIN_IP_LIMIT);
		});

		it('should isolate rate limits per key (different IPs)', async () => {
			const ips = ['192.168.1.2001', '192.168.1.2002', '192.168.1.2003'];

			// Each IP sends concurrent requests
			await Promise.all(
				ips.map((ip) =>
					Promise.all(
						Array.from({ length: LOGIN_IP_LIMIT + 10 }, () => checkLoginRateLimitByIP(ip))
					)
				)
			);

			// Verify each IP's count doesn't exceed limit
			for (const ip of ips) {
				const entry = rateLimits.get(`ratelimit:login:ip:${ip}`);
				expect(entry?.count).toBeLessThanOrEqual(LOGIN_IP_LIMIT);
			}
		});

		it('should enforce notification creation limits under concurrency', async () => {
			const userId = 'test-race-notification-1';

			// Send concurrent notification creation requests (limit is 10)
			await Promise.all(
				Array.from({ length: 30 }, () => checkNotificationCreateRateLimit(userId, 'teacher'))
			);

			// Final count must not exceed 10
			const entry = rateLimits.get(`notification_create:${userId}`);
			expect(entry?.count).toBeLessThanOrEqual(10);
		});

		it('should prevent count overflow with email rate limiting', async () => {
			const testEmail = 'race@example.com';

			// Send concurrent email login requests (limit is 3)
			await Promise.all(Array.from({ length: 10 }, () => checkLoginRateLimitByEmail(testEmail)));

			// CRITICAL: Final count must not exceed 3
			const entry = rateLimits.get(`ratelimit:login:email:${testEmail}`);
			expect(entry).toBeDefined();
			expect(entry?.count).toBeLessThanOrEqual(3);
		});

		it('should maintain independent counters for different keys', async () => {
			const testIP1 = '192.168.1.3001';
			const testIP2 = '192.168.1.3002';
			const testEmail1 = 'race1@example.com';
			const userId1 = 'race-user-1';

			// Run multiple operations concurrently
			await Promise.all([
				Promise.all(
					Array.from({ length: LOGIN_IP_LIMIT + 10 }, () => checkLoginRateLimitByIP(testIP1))
				),
				Promise.all(
					Array.from({ length: LOGIN_IP_LIMIT + 10 }, () => checkLoginRateLimitByIP(testIP2))
				),
				Promise.all(Array.from({ length: 6 }, () => checkLoginRateLimitByEmail(testEmail1))),
				Promise.all(
					Array.from({ length: 15 }, () => checkNotificationCreateRateLimit(userId1, 'teacher'))
				)
			]);

			// Verify each key's count doesn't exceed its limit
			expect(rateLimits.get(`ratelimit:login:ip:${testIP1}`)?.count).toBeLessThanOrEqual(
				LOGIN_IP_LIMIT
			);
			expect(rateLimits.get(`ratelimit:login:ip:${testIP2}`)?.count).toBeLessThanOrEqual(
				LOGIN_IP_LIMIT
			);
			expect(rateLimits.get(`ratelimit:login:email:${testEmail1}`)?.count).toBeLessThanOrEqual(3);
			expect(rateLimits.get(`notification_create:${userId1}`)?.count).toBeLessThanOrEqual(10);
		});
	});
	describe('Panne de la base (B8) : élévation fermée, connexion ouverte', () => {
		it.each(['error', 'throw'] as const)(
			'RPC en panne (%s) : l’élévation est refusée, par IP comme par e-mail',
			async (mode) => {
				rpcFailure = mode;
				expect((await checkElevationRateLimitByIP('192.0.2.10')).allowed).toBe(false);
				expect((await checkElevationRateLimitByEmail('admin@example.com')).allowed).toBe(false);
			}
		);

		it.each(['error', 'throw'] as const)(
			'RPC en panne (%s) : la connexion passe toujours',
			async (mode) => {
				rpcFailure = mode;
				expect((await checkLoginRateLimitByIP('192.0.2.10')).allowed).toBe(true);
				expect((await checkLoginRateLimitByEmail('eleve@example.com')).allowed).toBe(true);
			}
		);

		it('IP ou e-mail absent : l’élévation est refusée', async () => {
			expect((await checkElevationRateLimitByIP('')).allowed).toBe(false);
			expect((await checkElevationRateLimitByEmail('')).allowed).toBe(false);
		});

		it('base disponible : l’élévation passe sous la limite, puis bloque au-delà', async () => {
			for (let i = 0; i < 3; i++) {
				expect((await checkElevationRateLimitByEmail('admin@example.com')).allowed).toBe(true);
			}
			expect((await checkElevationRateLimitByEmail('admin@example.com')).allowed).toBe(false);
		});
	});

	// T8 : les gardes des endpoints (ex-limiteur en mémoire) comptent en base.
	describe('Gardes des endpoints (checkEndpointRateLimit)', () => {
		it('laisse passer jusqu’à la limite, puis refuse avec le délai restant', async () => {
			for (let i = 0; i < 3; i++) {
				expect((await checkEndpointRateLimit('search:eleve-1', 3, 60)).allowed).toBe(true);
			}
			const blocked = await checkEndpointRateLimit('search:eleve-1', 3, 60);
			expect(blocked.allowed).toBe(false);
			expect(blocked.message).toBe('Trop de requêtes.');
			expect(blocked.retryAfter).toBeGreaterThan(0);
			expect(blocked.retryAfter).toBeLessThanOrEqual(60);
			expect(rateLimits.get('search:eleve-1')?.count).toBe(3);
		});

		it('chaque clé a son propre seau', async () => {
			await checkEndpointRateLimit('search:eleve-1', 1, 60);
			expect((await checkEndpointRateLimit('search:eleve-2', 1, 60)).allowed).toBe(true);
		});

		it.each(['error', 'throw'] as const)('base en panne (%s) : laisse passer', async (mode) => {
			rpcFailure = mode;
			expect((await checkEndpointRateLimit('search:eleve-1', 1, 60)).allowed).toBe(true);
		});
	});

	// M1 bis : seau atomique par classe (audit de la PR #1597 : un comptage en base se vidait
	// quand l'enfant quittait la classe, et des inscriptions simultanées le dépassaient).
	describe('Plafond de classe des inscriptions par le parent (5 / 24 h)', () => {
		it('5 inscriptions passent, la 6e est refusée avec le message prévu', async () => {
			for (let i = 0; i < 5; i++) {
				expect((await checkChildSignupRateLimitByClass('classe-a')).allowed).toBe(true);
			}
			const blocked = await checkChildSignupRateLimitByClass('classe-a');
			expect(blocked.allowed).toBe(false);
			expect(blocked.message).toBe(
				"Trop d'inscriptions dans cette classe aujourd'hui. Réessayer demain ou prévenir le professeur."
			);
		});

		it('chaque classe a son propre seau', async () => {
			for (let i = 0; i < 5; i++) await checkChildSignupRateLimitByClass('classe-a');
			expect((await checkChildSignupRateLimitByClass('classe-b')).allowed).toBe(true);
		});

		it.each(['error', 'throw'] as const)('base en panne (%s) : refus', async (mode) => {
			rpcFailure = mode;
			expect((await checkChildSignupRateLimitByClass('classe-a')).allowed).toBe(false);
		});

		it('classe absente : refus', async () => {
			expect((await checkChildSignupRateLimitByClass('')).allowed).toBe(false);
		});
	});

	// Lien d'inscription d'une classe : la page montre le nom de la classe et de l'école,
	// donc rien sans comptage (fermé en panne, IP absente refusée).
	describe('Plafond du lien d’inscription d’une classe (200 / h par réseau)', () => {
		const message = 'Trop de tentatives depuis ce réseau. Réessayer dans 1 heure.';

		it('200 lectures passent, la 201e est refusée avec le message prévu', async () => {
			for (let i = 0; i < 200; i++) {
				expect((await checkClassSignupLinkRateLimitByIP('192.0.2.20')).allowed).toBe(true);
			}
			const blocked = await checkClassSignupLinkRateLimitByIP('192.0.2.20');
			expect(blocked.allowed).toBe(false);
			expect(blocked.message).toBe(message);
			expect(rateLimits.get('ratelimit:signup-link:192.0.2.20')?.count).toBe(200);
		});

		it.each(['error', 'throw'] as const)('base en panne (%s) : refus', async (mode) => {
			rpcFailure = mode;
			const result = await checkClassSignupLinkRateLimitByIP('192.0.2.20');
			expect(result.allowed).toBe(false);
			expect(result.message).toBe(message);
		});

		it('IP absente : refus, sans toucher la base', async () => {
			const result = await checkClassSignupLinkRateLimitByIP('');
			expect(result).toEqual({ allowed: false, message });
			expect(rateLimits.size).toBe(0);
		});
	});
});
