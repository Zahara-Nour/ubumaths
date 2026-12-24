/**
 * Rate Limiter for Authentication and Notification Endpoints (Database-backed)
 *
 * SECURITY: Prevents brute force attacks and spam
 *
 * FEATURES:
 * - Database-backed rate limiting (replaces Redis)
 * - Dual tracking: by IP address AND email (double protection for auth)
 * - Transactional guarantees from Supabase Postgres
 * - Automatic cleanup via database function
 * - Fail-open on database errors (prevents DoS from DB issues)
 *
 * CONFIGURATION:
 * - Login attempts: 100 per 15 minutes per IP (shared school networks)
 * - Login attempts: 3 per 15 minutes per email (stricter), reset on success
 * - Signup attempts: 3 per hour per IP
 * - OAuth attempts: 100 per 15 minutes per IP (high limit for shared school networks)
 * - Chatbot requests: 5 per 15 minutes per user
 * - Notification creation (teachers): 10 per hour per user
 * - Notification creation (admins): 50 per hour per user
 * - Notification deletion (teachers): 20 per hour per user
 * - Notification deletion (admins): 100 per hour per user
 * - Notification mark-read: 30 per 15 minutes per user
 *
 * MIGRATION FROM REDIS:
 * - Previous implementation used Redis atomic counters
 * - New implementation uses Supabase rate_limits table
 * - More reliable for single-instance deployments
 * - No external dependencies (Redis) required
 */

import { createClient } from '@supabase/supabase-js';
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import { createServerLogger } from '#lib/utils/logger.ts';
import { rateLimitSubject, wideRateLimitSubject } from '#lib/server/rate-limit-subject.ts';
import { config } from 'dotenv';

// Load environment variables from .env file
// This ensures variables are available even before SvelteKit's env module initializes
config();

const logger = createServerLogger('rateLimiter');

// ============================================================================
// SERVICE ROLE CLIENT (REQUIRED FOR RATE LIMITING)
// ============================================================================

/**
 * Singleton service role client for rate limiting
 *
 * **Why Singleton?**
 * - Reuses the same HTTP client across all rate limit checks
 * - Prevents connection pool exhaustion from creating new clients
 * - Improves performance by maintaining persistent connections
 * - Critical fix for timeout issues (was creating client per request)
 *
 * **Why Service Role?**
 * - The `rate_limits` table has RLS enabled; its policies are `TO service_role` only
 *   and anon/authenticated have no grant (20260902095000_security_rate_limits_table.sql)
 * - Using the anon client (from `locals.supabase`) causes permission errors
 * - Service role bypasses RLS and has full table access
 *
 * **Security**:
 * - Rate limiting is a server-side system operation (not user-initiated)
 * - rate_limits keys contain personal data: IP addresses and emails
 *   (e.g. `ratelimit:login:ip:<ip>`, `ratelimit:login:email:<email>`), next to a counter
 *   and an expiry date
 * - Table is never exposed to client-side code
 *
 * **Performance**:
 * - No session management needed (autoRefreshToken: false)
 * - No persistence needed (persistSession: false)
 *
 * **HMR Safety**:
 * - Uses `globalThis` to persist client across Hot Module Replacement (HMR) reloads
 * - Without this, Vite's HMR would reset the instance to null on every file change
 * - This caused "TypeError: fetch failed" errors due to connection pool exhaustion
 */
const globalForSupabase = globalThis as unknown as {
	supabaseServiceRoleClient: SupabaseClient<Database> | undefined;
};

let serviceRoleClientInstance: SupabaseClient<Database> | null =
	globalForSupabase.supabaseServiceRoleClient || null;

function getServiceRoleClient(): SupabaseClient<Database> {
	// Return existing instance if already created
	if (serviceRoleClientInstance) {
		return serviceRoleClientInstance;
	}

	// Get environment variables from process.env (loaded by dotenv)
	const SUPABASE_URL = process.env.PUBLIC_SUPABASE_URL;
	const SERVICE_ROLE_KEY = process.env.SUPABASE_SERVICE_ROLE_KEY;

	if (!SUPABASE_URL || !SERVICE_ROLE_KEY) {
		logger.error('Missing Supabase environment variables for rate limiter', {
			hasUrl: !!SUPABASE_URL,
			hasKey: !!SERVICE_ROLE_KEY
		});
		throw new Error('Missing Supabase environment variables for rate limiter');
	}

	// Create new instance and cache it
	serviceRoleClientInstance = createClient<Database>(SUPABASE_URL, SERVICE_ROLE_KEY, {
		auth: {
			autoRefreshToken: false,
			persistSession: false
		}
	});

	// Store in globalThis to persist across HMR reloads
	globalForSupabase.supabaseServiceRoleClient = serviceRoleClientInstance;

	logger.trace('Rate limiter service role client initialized');
	return serviceRoleClientInstance;
}

// ============================================================================
// TYPES
// ============================================================================

interface RateLimitConfig {
	key: string;
	maxAttempts: number;
	windowSeconds: number;
	/**
	 * En cas de panne (erreur RPC, réponse vide, exception) : refuser au lieu de laisser
	 * passer. Réservé à l'élévation admin (B8) : une panne ne doit pas ouvrir le forçage
	 * du mot de passe admin, alors qu'elle ne doit pas bloquer la connexion des élèves.
	 */
	failClosed?: boolean;
}

export interface RateLimitResult {
	allowed: boolean;
	message?: string;
	retryAfter?: number;
}

type UserRole = Database['public']['Enums']['user_role'];

// ============================================================================
// CONSTANTS
// ============================================================================

const ELEVATION_UNAVAILABLE_MESSAGE = 'Élévation indisponible. Réessayer plus tard.';

/** Seuil du compteur /48 d'un plafond par adresse : dix fois celui du /64 (L224, David, 2026-12-19). */
const WIDE_PREFIX_FACTOR = 10;

// ============================================================================
// CORE RATE LIMITING LOGIC
// ============================================================================

/**
 * Check rate limit using database (ATOMIC implementation via RPC).
 *
 * Delegates the whole decision (no entry / expired / under max / at max) to a
 * single PL/pgSQL function that uses `INSERT ... ON CONFLICT DO UPDATE WHERE`.
 * One round-trip, no application-level retry, no spurious unique-constraint
 * violations in Postgres logs.
 *
 * **Fail-Open Strategy**: Database errors return `limited: false` (allows
 * request) to prevent DoS attacks where an attacker crashes the database to
 * block legitimate users. Exception : `failClosed` (élévation admin) refuse en
 * cas de panne, pendant toute la fenêtre.
 *
 * **Nullability note**: the generated Database type marks `current_count` and
 * `expires_at` as non-null, but the SQL function's blocked branch re-fetches
 * them without a lock and would yield NULL if a concurrent cleanup removed the
 * row. The code below treats `expires_at` defensively (`row.expires_at ? ...`).
 */
async function checkRateLimit(
	config: RateLimitConfig
): Promise<{ limited: boolean; expiresAt: Date | null }> {
	const { key, maxAttempts, windowSeconds, failClosed = false } = config;
	const supabase = getServiceRoleClient();
	const onFailure = () =>
		failClosed
			? { limited: true, expiresAt: new Date(Date.now() + windowSeconds * 1000) }
			: { limited: false, expiresAt: null };

	try {
		const { data, error } = await supabase.rpc('check_and_increment_rate_limit', {
			p_key: key,
			p_max_count: maxAttempts,
			p_window_seconds: windowSeconds
		});

		if (error) {
			logger.error('Rate limit RPC error:', error);
			return onFailure();
		}

		const row = data?.[0];
		if (!row) {
			logger.error('Rate limit RPC returned no data', { key: maskKey(key) });
			return onFailure();
		}

		if (row.allowed) {
			logger.trace('Rate limit incremented', {
				key: maskKey(key),
				count: row.current_count
			});
			return { limited: false, expiresAt: null };
		}

		logger.trace('Rate limit exceeded', {
			key: maskKey(key),
			count: row.current_count
		});
		return {
			limited: true,
			expiresAt: row.expires_at ? new Date(row.expires_at) : null
		};
	} catch (error) {
		logger.error('Rate limit error:', error);
		return onFailure();
	}
}

/**
 * Wrapper for checkRateLimit that returns RateLimitResult with user-friendly message
 *
 * @param key - Unique identifier for rate limit bucket
 * @param maxAttempts - Maximum allowed attempts within window
 * @param windowSeconds - Time window in seconds
 * @param message - User-friendly French error message to return if rate limited
 * @param failClosed - Refuser en cas de panne (voir {@link RateLimitConfig.failClosed})
 * @returns RateLimitResult with allowed flag, message, and retryAfter
 */
async function checkRateLimitWithMessage(
	key: string,
	maxAttempts: number,
	windowSeconds: number,
	message: string,
	failClosed = false
): Promise<RateLimitResult> {
	const result = await checkRateLimit({ key, maxAttempts, windowSeconds, failClosed });

	if (result.limited && result.expiresAt) {
		const retryAfter = Math.ceil((result.expiresAt.getTime() - Date.now()) / 1000);
		return {
			allowed: false,
			message,
			retryAfter: Math.max(retryAfter, 0)
		};
	}

	return { allowed: true };
}

/**
 * Plafond par adresse (L152, L224). Un compteur par sujet ({@link rateLimitSubject} : IPv4
 * entière, IPv6 par /64) ; en IPv6, un second compteur par /48, au seuil
 * {@link WIDE_PREFIX_FACTOR} fois plus large : un /48 (tunnel gratuit) contient 65 536 blocs
 * /64, donc autant de compteurs /64. Large, car un opérateur mobile range beaucoup d'abonnés
 * différents dans un même /48.
 *
 * Le /48 n'est compté que si le /64 a laissé passer : un essai déjà refusé ne l'use pas. En
 * cas de panne, le /48 suit la conduite du /64 (`failClosed`).
 *
 * @param prefix - Début de la clé (`ratelimit:login:ip`) ; clé /48 : `<prefix>/48:<préfixe>`
 * @returns La clé /64 (pour les journaux) et le résultat
 */
async function checkAddressRateLimit(
	prefix: string,
	ip: string,
	maxAttempts: number,
	windowSeconds: number,
	message: string,
	failClosed = false
): Promise<{ key: string; result: RateLimitResult }> {
	const subject = rateLimitSubject(ip);
	const key = `${prefix}:${subject}`;
	const result = await checkRateLimitWithMessage(
		key,
		maxAttempts,
		windowSeconds,
		message,
		failClosed
	);
	const wide = wideRateLimitSubject(subject);
	if (!result.allowed || wide === null) return { key, result };

	const wideKey = `${prefix}/48:${wide}`;
	const wideResult = await checkRateLimitWithMessage(
		wideKey,
		maxAttempts * WIDE_PREFIX_FACTOR,
		windowSeconds,
		message,
		failClosed
	);
	if (!wideResult.allowed) {
		// `maskKey` ne garde que le dernier groupe : dire ici que le refus vient du /48
		logger.warn('Address rate limit exceeded by /48 prefix', { prefix });
	}
	return { key: wideResult.allowed ? key : wideKey, result: wideResult };
}

// ============================================================================
// UTILITY FUNCTIONS
// ============================================================================

/**
 * Mask sensitive keys for logging
 *
 * Protects PII (Personally Identifiable Information) in logs by redacting
 * parts of IP addresses, email addresses, and UUIDs.
 *
 * **Masking Strategy**:
 * - **Email**: Shows first 2 characters + full domain (e.g., "us***@example.com")
 * - **IP Address**: Shows first and last octet (e.g., "192.***.***1")
 * - **UUID/Other**: Shows first 4 characters (e.g., "a1b2***")
 *
 * @param key - Rate limit key containing sensitive data (format: "prefix:type:identifier:value")
 * @returns Masked key safe for logging
 *
 * @example Email masking
 * ```typescript
 * maskKey('ratelimit:login:email:user@example.com')
 * // Returns: 'us***@example.com'
 * ```
 *
 * @example IP masking
 * ```typescript
 * maskKey('ratelimit:login:ip:192.168.1.100')
 * // Returns: '192.***.***100'
 * ```
 */
function maskKey(key: string): string {
	// Extract the actual value from the key (e.g., "ratelimit:login:ip:192.168.1.1" -> "192.168.1.1")
	const parts = key.split(':');
	const value = parts[parts.length - 1];

	if (value.includes('@')) {
		// Email - show first 2 chars and domain
		const [local, domain] = value.split('@');
		return `${local.substring(0, 2)}***@${domain}`;
	}

	// IP - show first and last octet
	const ipParts = value.split('.');
	if (ipParts.length === 4) {
		return `${ipParts[0]}.***.***${ipParts[3]}`;
	}

	// UUID or other - show first 4 chars
	return `${value.substring(0, 4)}***`;
}

// ============================================================================
// PUBLIC API
// ============================================================================

/** Connexions par IP et par 15 minutes : une classe entière se connecte depuis le réseau de l'établissement. */
export const LOGIN_IP_LIMIT = 100;

/**
 * Check login rate limit by IP address
 *
 * Prevents brute force attacks by limiting login attempts from a single IP address.
 * This is the first line of defense - checked before email-based rate limiting.
 *
 * **Rate Limit**: 100 attempts per 15 minutes per IP
 *
 * **Security Considerations**:
 * - Shared IPs (schools, offices): a whole class, its teacher and the class next door log in
 *   from ONE school IP. The former cap (5) locked out a teacher in front of a class
 *   (2026-12-11). 100 lets two classes through; guessing a password stays bounded by the
 *   per-email limit (3 per 15 min, {@link checkLoginRateLimitByEmail}).
 * - VPN/Proxy: Attackers can bypass by rotating IPs, hence email-based limit is also used
 * - Fail-open: If database is unavailable, allows requests (prevents DoS)
 *
 * **Use Case**: Call this in `/auth/login/+page.server.ts` before credential validation
 *
 * @param ip - Client IP address from `event.getClientAddress()` or `X-Forwarded-For` header
 * @returns Rate limit result object
 * @returns result.allowed - `true` if request should be allowed, `false` if rate limited
 * @returns result.message - User-friendly French error message (only if `allowed: false`)
 *
 * @example In login form action
 * ```typescript
 * export const actions = {
 *   default: async ({ request, getClientAddress }) => {
 *     const ip = getClientAddress();
 *
 *     // Check IP-based rate limit
 *     const ipLimit = await checkLoginRateLimitByIP(ip);
 *     if (!ipLimit.allowed) {
 *       return fail(429, { error: ipLimit.message });
 *     }
 *
 *     // Proceed with authentication...
 *   }
 * };
 * ```
 *
 * @example Error handling
 * ```typescript
 * const result = await checkLoginRateLimitByIP('192.168.1.1');
 * if (!result.allowed) {
 *   // Display to user: "Trop de tentatives de connexion. Réessayer dans 15 minutes."
 *   return json({ error: result.message }, { status: 429 });
 * }
 * ```
 */
export async function checkLoginRateLimitByIP(ip: string): Promise<RateLimitResult> {
	if (!ip) {
		logger.warn('Missing IP address for rate limit check');
		return { allowed: true }; // Fail open rather than blocking legitimate users
	}

	const { key, result } = await checkAddressRateLimit(
		'ratelimit:login:ip',
		ip,
		LOGIN_IP_LIMIT,
		900, // 15 minutes
		'Trop de tentatives de connexion. Réessayer dans 15 minutes.'
	);

	if (!result.allowed) {
		logger.warn('Login rate limit exceeded by IP', { ip: maskKey(key) });
	}

	return result;
}

/**
 * Check login rate limit by email address
 *
 * Prevents credential stuffing attacks by limiting login attempts for a specific email.
 * This is the second line of defense - checked after IP rate limiting passes.
 *
 * **Rate Limit**: 3 attempts per 15 minutes per email (stricter than IP limit)
 *
 * **Why Stricter?**
 * - Email-specific limits can't be bypassed by IP rotation
 * - Protects individual accounts even if attacker uses multiple IPs
 * - Lower threshold (3 vs 5) provides stronger account protection
 *
 * **Email Normalization**: Automatically converts email to lowercase and trims whitespace
 * to prevent bypasses via case variations (User@example.com vs user@example.com)
 *
 * **Security Considerations**:
 * - Fail-open: Allows requests if database is unavailable
 * - No account enumeration: Rate limit applies even if account doesn't exist
 * - Works with both email/password and OAuth flows
 *
 * @param email - User email address from login form (will be normalized to lowercase)
 * @returns Rate limit result object
 * @returns result.allowed - `true` if request should be allowed, `false` if rate limited
 * @returns result.message - User-friendly French error message (only if `allowed: false`)
 *
 * @example In login form action
 * ```typescript
 * export const actions = {
 *   default: async ({ request }) => {
 *     const formData = await request.formData();
 *     const email = String(formData.get('email'));
 *
 *     // Check email-based rate limit (after IP check passes)
 *     const emailLimit = await checkLoginRateLimitByEmail(email);
 *     if (!emailLimit.allowed) {
 *       return fail(429, { error: emailLimit.message });
 *     }
 *
 *     // Proceed with authentication...
 *   }
 * };
 * ```
 *
 * @example Dual protection pattern
 * ```typescript
 * // Check both IP and email rate limits
 * const ipLimit = await checkLoginRateLimitByIP(ip);
 * if (!ipLimit.allowed) return fail(429, { error: ipLimit.message });
 *
 * const emailLimit = await checkLoginRateLimitByEmail(email);
 * if (!emailLimit.allowed) return fail(429, { error: emailLimit.message });
 *
 * // Both checks passed - safe to attempt authentication
 * ```
 */
export async function checkLoginRateLimitByEmail(email: string): Promise<RateLimitResult> {
	if (!email) {
		logger.warn('Missing email for rate limit check');
		return { allowed: true }; // Fail open
	}

	// Normalize email to lowercase for consistent tracking
	const normalizedEmail = email.toLowerCase().trim();
	const key = `ratelimit:login:email:${normalizedEmail}`;

	const result = await checkRateLimitWithMessage(
		key,
		3,
		900, // 15 minutes
		'Trop de tentatives de connexion pour cet email. Réessayer dans 15 minutes.'
	);

	if (!result.allowed) {
		logger.warn('Login rate limit exceeded by email', { email: maskKey(key) });
	}

	return result;
}

/**
 * Remet à zéro le compteur de connexion d'une adresse, après une connexion réussie.
 *
 * Ainsi seuls les échecs CONSÉCUTIFS comptent : un élève qui se connecte plusieurs fois sans
 * se tromper n'est jamais bloqué (2026-12-11 : des élèves l'étaient au 4e essai en 15 min).
 * Trois échecs de suite bloquent toujours l'adresse 15 min. Le compteur par IP n'est pas
 * touché. Ne lève jamais : la connexion a déjà réussi, une panne ne doit pas la faire échouer.
 */
export async function clearLoginRateLimitByEmail(email: string): Promise<void> {
	if (!email) return;
	await clearRateLimit(`ratelimit:login:email:${email.toLowerCase().trim()}`);
}

/** Efface le compteur d'une clé. Ne lève jamais : une panne laisse le compteur tel quel. */
async function clearRateLimit(key: string): Promise<void> {
	try {
		const { error } = await getServiceRoleClient()
			.from('rate_limits')
			.delete()
			.eq('key', key)
			.select('key');
		if (error) logger.error('Rate limit reset failed', { key: maskKey(key) });
	} catch (error) {
		logger.error('Rate limit reset error:', error);
	}
}

/**
 * Check admin-elevation rate limit by IP address
 *
 * Mirrors {@link checkLoginRateLimitByIP} (threshold kept at 5 / 15 min) but uses a
 * DISTINCT bucket (`ratelimit:elevate:ip:*`) so that failed admin-elevation
 * attempts never consume the `/auth/login` budget. Sharing the login bucket
 * would let a fat-fingered admin password lock the admin out of the real login
 * page, and would be a targeted-lockout vector against the login flow.
 *
 * **Rate Limit**: 5 attempts per 15 minutes per IP
 *
 * **Use Case**: Call this in `/api/admin/elevate/+server.ts` before verifying
 * the admin credentials.
 *
 * @param ip - Client IP address from `event.getClientAddress()`
 * @returns Rate limit result object
 * @returns result.allowed - `true` if request should be allowed, `false` if rate limited
 * @returns result.message - User-friendly French error message (only if `allowed: false`)
 */
export async function checkElevationRateLimitByIP(ip: string): Promise<RateLimitResult> {
	if (!ip) {
		logger.warn('Missing IP address for elevation rate limit check');
		return { allowed: false, message: ELEVATION_UNAVAILABLE_MESSAGE }; // Fermé (B8)
	}

	const { key, result } = await checkAddressRateLimit(
		'ratelimit:elevate:ip',
		ip,
		5,
		900, // 15 minutes
		'Trop de tentatives. Réessayer dans 15 minutes.',
		true // Fermé en cas de panne (B8)
	);

	if (!result.allowed) {
		logger.warn('Elevation rate limit exceeded by IP', { ip: maskKey(key) });
	}

	return result;
}

/**
 * Check admin-elevation rate limit by email address
 *
 * Mirrors {@link checkLoginRateLimitByEmail} (same stricter 3 / 15 min threshold)
 * but uses a DISTINCT bucket (`ratelimit:elevate:email:*`) so failed
 * admin-elevation attempts never consume the `/auth/login` budget for that email
 * (see {@link checkElevationRateLimitByIP} for the lockout rationale).
 *
 * **Rate Limit**: 3 attempts per 15 minutes per email (stricter than IP)
 *
 * **Email Normalization**: lowercased + trimmed to prevent case-variation bypass.
 *
 * @param email - Admin email from the elevation form (normalized to lowercase)
 * @returns Rate limit result object
 * @returns result.allowed - `true` if request should be allowed, `false` if rate limited
 * @returns result.message - User-friendly French error message (only if `allowed: false`)
 */
export async function checkElevationRateLimitByEmail(email: string): Promise<RateLimitResult> {
	if (!email) {
		logger.warn('Missing email for elevation rate limit check');
		return { allowed: false, message: ELEVATION_UNAVAILABLE_MESSAGE }; // Fermé (B8)
	}

	// Normalize email to lowercase for consistent tracking
	const normalizedEmail = email.toLowerCase().trim();
	const key = `ratelimit:elevate:email:${normalizedEmail}`;

	const result = await checkRateLimitWithMessage(
		key,
		3,
		900, // 15 minutes
		'Trop de tentatives pour cet email. Réessayer dans 15 minutes.',
		true // Fermé en cas de panne (B8)
	);

	if (!result.allowed) {
		logger.warn('Elevation rate limit exceeded by email', { email: maskKey(key) });
	}

	return result;
}

/** Inscriptions permises par adresse IP et par heure (classe de 35 élèves et ses essais ratés). */
export const SIGNUP_IP_LIMIT = 100;

/**
 * Check signup rate limit by IP address
 *
 * Prevents spam account creation by limiting signups from a single IP address.
 * Stricter than login limits to prevent abuse scenarios like:
 * - Mass account creation for spam/abuse
 * - Database pollution with fake accounts
 * - Resource exhaustion attacks
 *
 * **Rate Limit**: 3 attempts per hour per IP
 *
 * **Why Stricter?**
 * - Account creation is less frequent than login (legitimate users sign up once)
 * - Longer window (1 hour vs 15 minutes) provides better spam protection
 * - Lower threshold prevents automated account creation scripts
 *
 * **Legitimate Use Cases**:
 * - School computer labs: May hit this limit during teacher onboarding
 * - Shared networks: Multiple users signing up simultaneously
 * - Workaround: Admins can manually create accounts or use different networks
 *
 * @param ip - Client IP address from `event.getClientAddress()` or `X-Forwarded-For` header
 * @param supabase - Supabase client instance from `event.locals.supabase`
 * @returns Rate limit result object
 * @returns result.allowed - `true` if signup should be allowed, `false` if rate limited
 * @returns result.message - User-friendly French error message (only if `allowed: false`)
 *
 * @example In signup form action
 * ```typescript
 * export const actions = {
 *   default: async ({ request, getClientAddress }) => {
 *     const ip = getClientAddress();
 *
 *     // Check signup rate limit
 *     const signupLimit = await checkSignupRateLimitByIP(ip);
 *     if (!signupLimit.allowed) {
 *       return fail(429, { error: signupLimit.message });
 *     }
 *
 *     // Proceed with account creation...
 *   }
 * };
 * ```
 */
export async function checkSignupRateLimitByIP(ip: string): Promise<RateLimitResult> {
	if (!ip) {
		logger.warn('Missing IP address for signup rate limit check');
		return { allowed: true }; // Fail open
	}

	// Toute une classe (jusqu'à 35 élèves) s'inscrit en même temps depuis UNE adresse IP
	// d'établissement, avec des envois ratés (code de classe mal tapé, nouvel essai) : la
	// limite par IP est large. L'abus reste borné par la limite par adresse
	// (checkSignupRateLimitByEmail) et par celle de GoTrue.
	const { key, result } = await checkAddressRateLimit(
		'ratelimit:signup',
		ip,
		SIGNUP_IP_LIMIT,
		3600, // 1 hour
		"Trop d'inscriptions depuis ce réseau. Réessayer dans 1 heure."
	);

	if (!result.allowed) {
		logger.warn('Signup rate limit exceeded by IP', { ip: maskKey(key) });
	}

	return result;
}

/**
 * Check signup rate limit by email address
 *
 * Mirrors {@link checkLoginRateLimitByEmail}: a DISTINCT per-email bucket so a single
 * email cannot be used for repeated signup attempts (spam / enumeration probing), even
 * when the attacker rotates IPs to dodge {@link checkSignupRateLimitByIP}.
 *
 * @param email - Email address attempting to sign up
 * @returns Rate limit result object (fails open on missing email)
 */
export async function checkSignupRateLimitByEmail(email: string): Promise<RateLimitResult> {
	if (!email) {
		logger.warn('Missing email for signup rate limit check');
		return { allowed: true }; // Fail open
	}

	// Normalize email to lowercase for consistent tracking (matches login limiter).
	const normalizedEmail = email.toLowerCase().trim();
	const key = `ratelimit:signup:email:${normalizedEmail}`;

	const result = await checkRateLimitWithMessage(
		key,
		3,
		3600, // 1 hour
		"Trop de tentatives d'inscription pour cet email. Réessayer dans 1 heure."
	);

	if (!result.allowed) {
		logger.warn('Signup rate limit exceeded by email', { email: maskKey(key) });
	}

	return result;
}

/**
 * Une boîte aux lettres, une clé : `Victime+1@gmail.com` et `v.i.c.t.i.m.e@googlemail.com`
 * arrivent dans la même boîte et ne doivent pas avoir chacun leur compteur (audit PR 2, M1).
 * Retire le `+tag` partout, et les points chez Gmail.
 */
export function mailboxKey(email: string): string {
	const [local = '', domain = ''] = email.trim().toLowerCase().split('@');
	const untagged = local.split('+')[0];
	const isGmail = domain === 'gmail.com' || domain === 'googlemail.com';
	return `${isGmail ? untagged.replace(/\./g, '') : untagged}@${isGmail ? 'gmail.com' : domain}`;
}

/**
 * Comptes d'enfants créés par un même parent (écran « J'inscris mon enfant »).
 *
 * Plafond décidé par David (Q5, 2026-10-21) : 5 comptes par adresse de parent et par
 * 24 h — une fratrie passe, une création en masse non. S'ajoute à la limite par IP
 * ({@link checkSignupRateLimitByIP}).
 */
export async function checkChildSignupRateLimitByParentEmail(
	parentEmail: string
): Promise<RateLimitResult> {
	if (!parentEmail) {
		logger.warn('Missing parent email for child signup rate limit check');
		return { allowed: true }; // Fail open
	}

	const key = `ratelimit:signup:parent:${mailboxKey(parentEmail)}`;

	// Fermé en cas de panne : la limite protège une création de compte ET un envoi de
	// courriel vers une adresse que personne n'a vérifiée.
	const result = await checkRateLimitWithMessage(
		key,
		5,
		86400, // 24 heures
		"Trop d'inscriptions pour cette adresse aujourd'hui. Réessayer demain.",
		true
	);

	if (!result.allowed) {
		logger.warn('Child signup rate limit exceeded by parent email', { email: maskKey(key) });
	}

	return result;
}

/**
 * Invitations de cours particulier : « Inviter » et « Renvoyer » de la page admin (décision 9
 * de David, 2026-11-25). Au plus 20 envois par heure et par admin : le quota de Brevo
 * (300 courriels par jour) sert aussi aux consentements et au carnet. Fermé en cas de panne :
 * chaque essai envoie un courriel.
 */
export async function checkPrivateLessonInvitationRateLimit(
	adminUserId: string
): Promise<RateLimitResult> {
	const message = 'Trop d’invitations envoyées cette heure-ci. Réessayez plus tard.';
	if (!adminUserId) return { allowed: false, message };
	return checkRateLimitWithMessage(
		`ratelimit:private-lesson-invitation:${adminUserId}`,
		20,
		3600,
		message,
		true
	);
}

/**
 * Lien d'inscription d'une classe (`/auth/register?code=…`) : lectures par réseau.
 *
 * Ouvrir le lien affiche le nom de la classe et celui de l'école (décision de David du
 * 2026-12-08) : sans plafond, la page servirait à essayer des codes au hasard. Une classe
 * entière ouvre le lien depuis le même réseau du lycée, parfois deux classes dans l'heure, et
 * sans JavaScript la page se relit après chaque envoi raté (avec JavaScript, `enhance` ne
 * relit pas la page après un refus) : 200 par heure. Fermé en cas de panne : on ne montre
 * rien qu'on n'a pas pu compter.
 */
export async function checkClassSignupLinkRateLimitByIP(ip: string): Promise<RateLimitResult> {
	const message = 'Trop de tentatives depuis ce réseau. Réessayer dans 1 heure.';
	if (!ip) {
		logger.warn('Missing IP address for class signup link rate limit check');
		return { allowed: false, message };
	}

	const { key, result } = await checkAddressRateLimit(
		'ratelimit:signup-link',
		ip,
		200,
		3600,
		message,
		true
	);

	if (!result.allowed) {
		logger.warn('Class signup link rate limit exceeded by IP', { ip: maskKey(key) });
	}

	return result;
}

/**
 * « J'inscris mon enfant » : plafond par classe (M1 bis, David, 2026-10-21).
 *
 * Au plus 5 inscriptions par classe et par 24 h : un code de classe qui circule n'ouvre pas une
 * création en masse. Pensé pour les petits groupes d'Akadada ; à relever si une école donne le
 * code à toute une classe le même soir. Un seau atomique, pris juste avant la création, et non
 * un comptage des comptes en base (audit de la PR #1597) : un enfant qui quitte sa classe
 * effaçait sa ligne de `class_members`, et des inscriptions simultanées lisaient toutes le
 * même compte. Fermé en cas de panne.
 */
export async function checkChildSignupRateLimitByClass(classId: string): Promise<RateLimitResult> {
	const message =
		"Trop d'inscriptions dans cette classe aujourd'hui. Réessayer demain ou prévenir le professeur.";
	if (!classId) {
		logger.warn('Missing class id for child signup rate limit check');
		return { allowed: false, message }; // Fermé : jamais de création sans classe
	}

	const key = `ratelimit:signup:class:${classId}`;
	const result = await checkRateLimitWithMessage(key, 5, 86400, message, true);

	if (!result.allowed) {
		logger.warn('Child signup rate limit exceeded by class', { classId });
	}

	return result;
}

/**
 * « Changer mon mot de passe » : essais de l'ancien mot de passe, par compte.
 *
 * Seau distinct de la connexion (revue de la PR 3, n° 5) : des essais ratés ici ne doivent
 * pas bloquer `/auth/login`, ni l'inverse. 5 essais par 15 minutes ; fermé en cas de panne,
 * la vérification de l'ancien mot de passe étant un oracle.
 */
export async function checkPasswordChangeRateLimitByUser(userId: string): Promise<RateLimitResult> {
	const key = `ratelimit:pwchange:user:${userId}`;
	const result = await checkRateLimitWithMessage(
		key,
		5,
		900, // 15 minutes
		'Trop d’essais du mot de passe actuel. Réessayer dans 15 minutes.',
		true
	);
	if (!result.allowed) {
		logger.warn('Password change rate limit exceeded', { key: maskKey(key) });
	}
	return result;
}

/**
 * Check password-reset rate limit by email (finding H7).
 *
 * Prevents email-bombing a specific address and exhausting the Brevo quota
 * (which would break real signups). 3 requests per hour per email.
 */
export async function checkPasswordResetRateLimitByEmail(email: string): Promise<RateLimitResult> {
	if (!email) {
		return { allowed: true }; // Fail open
	}
	const key = `ratelimit:pwreset:email:${email.toLowerCase().trim()}`;
	const result = await checkRateLimitWithMessage(
		key,
		3,
		3600,
		'Trop de demandes de réinitialisation pour cet email. Réessayer dans 1 heure.'
	);
	if (!result.allowed) {
		logger.warn('Password-reset rate limit exceeded by email', { email: maskKey(key) });
	}
	return result;
}

/**
 * Check password-reset rate limit by IP (finding H7). 20 per hour per IP —
 * generous for shared school NAT, still blocks bulk mailbombing from one host.
 */
export async function checkPasswordResetRateLimitByIP(ip: string): Promise<RateLimitResult> {
	if (!ip) {
		return { allowed: true }; // Fail open
	}
	const { key, result } = await checkAddressRateLimit(
		'ratelimit:pwreset:ip',
		ip,
		20,
		3600,
		'Trop de demandes de réinitialisation. Réessayer plus tard.'
	);
	if (!result.allowed) {
		logger.warn('Password-reset rate limit exceeded by IP', { ip: maskKey(key) });
	}
	return result;
}

/**
 * Check OAuth rate limit by IP address
 *
 * Prevents OAuth flow abuse while allowing legitimate retries for OAuth-specific issues:
 * - OAuth redirect failures (user cancels, network errors)
 * - Multiple social login attempts (Google, GitHub, etc.)
 * - Browser compatibility issues requiring retries
 *
 * **Rate Limit**: 100 attempts per 15 minutes per IP (very high for shared networks)
 *
 * **Why Such a High Limit?**
 * - School networks: All students share the same public IP address
 * - During class login sessions, dozens of students may authenticate simultaneously
 * - OAuth flows naturally require more redirects (initiate → callback → complete)
 * - Legitimate failures are common (cancelled consent, expired tokens, retry attempts)
 * - OAuth providers (Google) have their own rate limiting and security measures
 * - Previous limit of 10 caused silent failures for entire schools
 *
 * **Security Notes**:
 * - Still prevents automated abuse (100 attempts per IP is reasonable for shared networks)
 * - OAuth providers (Google, GitHub) enforce their own security measures
 * - Fail-open: Allows requests if database is unavailable
 *
 * @param ip - Client IP address from `event.getClientAddress()` or `X-Forwarded-For` header
 * @param supabase - Supabase client instance from `event.locals.supabase`
 * @returns Rate limit result object
 * @returns result.allowed - `true` if OAuth attempt should be allowed, `false` if rate limited
 * @returns result.message - User-friendly French error message (only if `allowed: false`)
 *
 * @example In OAuth callback handler
 * ```typescript
 * export const GET: RequestHandler = async ({ url, getClientAddress }) => {
 *   const ip = getClientAddress();
 *
 *   // Check OAuth rate limit
 *   const oauthLimit = await checkOAuthRateLimitByIP(ip);
 *   if (!oauthLimit.allowed) {
 *     throw error(429, oauthLimit.message);
 *   }
 *
 *   // Handle OAuth callback...
 * };
 * ```
 *
 * @example In OAuth initiation
 * ```typescript
 * // Check before redirecting to OAuth provider
 * const oauthLimit = await checkOAuthRateLimitByIP(ip);
 * if (!oauthLimit.allowed) {
 *   return fail(429, { error: oauthLimit.message });
 * }
 *
 * // Redirect to Google OAuth
 * const { data, error } = await supabase.auth.signInWithOAuth({
 *   provider: 'google'
 * });
 * ```
 */
export async function checkOAuthRateLimitByIP(ip: string): Promise<RateLimitResult> {
	if (!ip) {
		logger.warn('Missing IP address for OAuth rate limit check');
		return { allowed: true }; // Fail open
	}

	const { key, result } = await checkAddressRateLimit(
		'ratelimit:oauth',
		ip,
		100, // High limit for shared school networks
		900, // 15 minutes
		'Trop de tentatives OAuth. Réessayer dans 15 minutes.'
	);

	if (!result.allowed) {
		logger.warn('OAuth rate limit exceeded by IP', { ip: maskKey(key) });
	}

	return result;
}

/**
 * Check chatbot rate limit by user ID
 *
 * Prevents AI API abuse and controls costs by limiting chatbot interactions per user.
 * Protects against:
 * - Excessive API calls to Groq (Llama model API costs)
 * - Automated bot spam to the chatbot
 * - Resource exhaustion on the backend
 *
 * **Rate Limit**: 5 requests per 15 minutes per authenticated user
 *
 * **Why This Limit?**
 * - AI API calls are expensive (tokens cost money)
 * - 5 requests = ~5 questions/answers = sufficient for homework help
 * - 15-minute window allows users to have a short conversation
 * - Users can return after window expires for more questions
 *
 * **Implementation Notes**:
 * - Uses user ID (not IP) because chatbot requires authentication
 * - Rate limit is per-user, not global (each user gets 5 requests)
 * - Fail-open: Allows requests if database is unavailable
 *
 * **Cost Control**:
 * - With 1000 active users, max cost = 1000 × 5 requests/15min = ~5000 API calls/15min
 * - At $0.002/request, this caps costs at ~$10/15min = $40/hour max
 *
 * @param userId - Authenticated user ID from `event.locals.user.id`
 * @param supabase - Supabase client instance from `event.locals.supabase`
 * @returns Rate limit result object
 * @returns result.allowed - `true` if chatbot request allowed, `false` if rate limited
 * @returns result.message - User-friendly French error message (only if `allowed: false`)
 *
 * @example In chatbot API endpoint
 * ```typescript
 * export const POST: RequestHandler = async ({ request, locals: { user } }) => {
 *   if (!user) {
 *     throw error(401, 'Authentication requise');
 *   }
 *
 *   // Check chatbot rate limit
 *   const chatLimit = await checkChatbotRateLimit(user.id);
 *   if (!chatLimit.allowed) {
 *     return json({ error: chatLimit.message }, { status: 429 });
 *   }
 *
 *   // Process chatbot request with Groq API...
 * };
 * ```
 *
 * @example With user feedback
 * ```typescript
 * const chatLimit = await checkChatbotRateLimit(userId);
 * if (!chatLimit.allowed) {
 *   // Show remaining time to user
 *   return json({
 *     error: chatLimit.message,
 *     retryAfter: 900 // seconds until window resets
 *   }, { status: 429 });
 * }
 * ```
 */
export async function checkChatbotRateLimit(userId: string): Promise<RateLimitResult> {
	if (!userId) {
		logger.warn('Missing user ID for chatbot rate limit check');
		return { allowed: true }; // Fail open
	}

	const key = `ratelimit:chat:${userId}`;
	const result = await checkRateLimitWithMessage(
		key,
		5,
		900, // 15 minutes
		'Trop de requêtes au chatbot. Réessayer dans 15 minutes.'
	);

	if (!result.allowed) {
		logger.warn('Chatbot rate limit exceeded', { userId: maskKey(key) });
	}

	return result;
}

/**
 * Check notification creation rate limit by user ID and role
 *
 * Prevents notification spam by limiting how many notifications a user can create.
 * Different limits apply based on user role:
 * - Teachers: Can create 10 notifications per hour (for class announcements)
 * - Admins: Can create 50 notifications per hour (for system-wide announcements)
 *
 * **Rate Limits**:
 * - Teachers: 10 notifications per hour
 * - Admins: 50 notifications per hour
 *
 * **Why Role-Based Limits?**
 * - Teachers typically send notifications to their classes (smaller audience)
 * - Admins may need to send system-wide notifications (larger audience, more urgent)
 * - Higher admin limit accommodates emergency situations and system maintenance
 *
 * **Security Considerations**:
 * - Prevents notification spam to students
 * - Protects database from excessive notification records
 * - Fail-open: Allows requests if database is unavailable
 *
 * @param userId - User ID from authenticated session
 * @param role - User role ('teacher' or 'admin')
 * @returns Rate limit result object
 * @returns result.allowed - `true` if notification creation allowed, `false` if rate limited
 * @returns result.message - User-friendly French error message (only if `allowed: false`)
 * @returns result.retryAfter - Seconds until rate limit resets (only if `allowed: false`)
 *
 * @example In notification creation action (teacher)
 * ```typescript
 * export const actions = {
 *   create: async ({ locals: { user } }) => {
 *     // Get user role from database
 *     const { data: profile } = await supabase
 *       .from('profiles')
 *       .select('role')
 *       .eq('id', user.id)
 *       .single();
 *
 *     // Check rate limit
 *     const rateLimit = await checkNotificationCreateRateLimit(user.id, profile.role);
 *     if (!rateLimit.allowed) {
 *       return fail(429, { error: rateLimit.message });
 *     }
 *
 *     // Create notification...
 *   }
 * };
 * ```
 *
 * @example In API endpoint with retry header
 * ```typescript
 * const rateLimit = await checkNotificationCreateRateLimit(userId, 'teacher');
 * if (!rateLimit.allowed) {
 *   return json(
 *     { error: rateLimit.message },
 *     {
 *       status: 429,
 *       headers: {
 *         'Retry-After': rateLimit.retryAfter?.toString() || '3600'
 *       }
 *     }
 *   );
 * }
 * ```
 */
export async function checkNotificationCreateRateLimit(
	userId: string,
	role: UserRole
): Promise<RateLimitResult> {
	if (!userId) {
		logger.warn('Missing user ID for notification create rate limit check');
		return { allowed: true }; // Fail open
	}

	const maxAttempts = role === 'admin' ? 50 : 10; // Teachers default to 10
	const windowSeconds = 3600; // 1 hour

	const key = `notification_create:${userId}`;
	const result = await checkRateLimitWithMessage(
		key,
		maxAttempts,
		windowSeconds,
		'Limite de création de notifications atteinte. Réessayer plus tard.'
	);

	if (!result.allowed) {
		logger.warn('Notification creation rate limit exceeded', {
			userId: maskKey(key),
			role,
			maxAttempts
		});
	}

	return result;
}

/**
 * Check notification deletion rate limit by user ID and role
 *
 * Prevents spam deletion by limiting deletes per user.
 * Higher limits than creation to allow bulk cleanup and testing.
 *
 * Rate Limits:
 * - Teachers: 20 deletions per hour
 * - Admins: 100 deletions per hour
 *
 * **Why Higher Than Creation Limits?**
 * - Bulk cleanup operations may require deleting many notifications
 * - Testing and development workflows need more deletions
 * - Deletes are less risky than creates (no spam impact)
 *
 * **Security Considerations**:
 * - Prevents automated deletion spam
 * - Protects database from excessive write operations
 * - Fail-open: Allows requests if database is unavailable
 *
 * @param userId - User ID from authenticated session
 * @param role - User role ('teacher' or 'admin')
 * @returns Rate limit result object
 * @returns result.allowed - `true` if deletion allowed, `false` if rate limited
 * @returns result.message - User-friendly French error message (only if `allowed: false`)
 * @returns result.retryAfter - Seconds until rate limit resets (only if `allowed: false`)
 *
 * @example In notification deletion action (teacher)
 * ```typescript
 * export const actions = {
 *   delete: async ({ locals: { user } }) => {
 *     // Check rate limit
 *     const rateLimit = await checkNotificationDeleteRateLimit(user.id, 'teacher');
 *     if (!rateLimit.allowed) {
 *       return fail(429, { error: rateLimit.message });
 *     }
 *
 *     // Delete notification...
 *   }
 * };
 * ```
 *
 * @example In API endpoint with retry header
 * ```typescript
 * const rateLimit = await checkNotificationDeleteRateLimit(userId, 'admin');
 * if (!rateLimit.allowed) {
 *   return json(
 *     { error: rateLimit.message },
 *     {
 *       status: 429,
 *       headers: {
 *         'Retry-After': rateLimit.retryAfter?.toString() || '3600'
 *       }
 *     }
 *   );
 * }
 * ```
 */
export async function checkNotificationDeleteRateLimit(
	userId: string,
	role: UserRole
): Promise<RateLimitResult> {
	if (!userId) {
		logger.warn('Missing user ID for notification delete rate limit check');
		return { allowed: true }; // Fail open
	}

	const maxAttempts = role === 'admin' ? 100 : 20; // 2x higher than create
	const windowSeconds = 3600; // 1 hour

	const key = `notification_delete:${userId}`;
	const result = await checkRateLimitWithMessage(
		key,
		maxAttempts,
		windowSeconds,
		'Limite de suppression de notifications atteinte. Réessayer plus tard.'
	);

	if (!result.allowed) {
		logger.warn('Notification deletion rate limit exceeded', {
			userId: maskKey(key),
			role,
			maxAttempts
		});
	}

	return result;
}

/**
 * Check notification mark-read rate limit by user ID
 *
 * Prevents abuse of the mark-read endpoint by limiting how often users can
 * mark notifications as read. This protects against:
 * - Automated scripts spamming the mark-read endpoint
 * - Accidental infinite loops in client code
 * - Database write overload from excessive updates
 *
 * **Rate Limit**: 30 mark-read actions per 15 minutes per user
 *
 * **Why This Limit?**
 * - 30 actions = sufficient for normal usage (marking multiple notifications)
 * - 15-minute window = short enough to not impact legitimate users
 * - Prevents automated abuse while allowing batch marking
 *
 * **Implementation Notes**:
 * - Applies to both single mark-read and mark-all-read operations
 * - Uses user ID (requires authentication)
 * - Fail-open: Allows requests if database is unavailable
 *
 * @param userId - Authenticated user ID from session
 * @returns Rate limit result object
 * @returns result.allowed - `true` if mark-read action allowed, `false` if rate limited
 * @returns result.message - User-friendly French error message (only if `allowed: false`)
 * @returns result.retryAfter - Seconds until rate limit resets (only if `allowed: false`)
 *
 * @example In mark-read API endpoint
 * ```typescript
 * export const POST: RequestHandler = async ({ request, locals: { user } }) => {
 *   // Check rate limit
 *   const rateLimit = await checkNotificationMarkRateLimit(user.id);
 *   if (!rateLimit.allowed) {
 *     return json(
 *       { error: rateLimit.message },
 *       {
 *         status: 429,
 *         headers: {
 *           'Retry-After': rateLimit.retryAfter?.toString() || '900'
 *         }
 *       }
 *     );
 *   }
 *
 *   // Mark notification as read...
 * };
 * ```
 *
 * @example In mark-all-read endpoint
 * ```typescript
 * const rateLimit = await checkNotificationMarkRateLimit(user.id);
 * if (!rateLimit.allowed) {
 *   return json({ error: rateLimit.message }, { status: 429 });
 * }
 * // Mark all notifications as read...
 * ```
 */
export async function checkNotificationMarkRateLimit(userId: string): Promise<RateLimitResult> {
	if (!userId) {
		logger.warn('Missing user ID for notification mark rate limit check');
		return { allowed: true }; // Fail open
	}

	const key = `notification_mark:${userId}`;
	const result = await checkRateLimitWithMessage(
		key,
		30,
		900, // 15 minutes
		'Trop de requêtes de marquage. Patienter quelques instants.'
	);

	if (!result.allowed) {
		logger.warn('Notification mark rate limit exceeded', { userId: maskKey(key) });
	}

	return result;
}

// ============================================================================
// KANBAN RATE LIMITS
// ============================================================================
// Three tiers reflecting how often each entity is mutated in normal use:
//
// - **Boards** are scaffolding. A teacher creates a handful per class per year;
//   a student maybe a few personal ones. 20 / hour is generous.
// - **Columns** are also scaffolding. A typical board has 3–6 columns and
//   they're rarely restructured. 60 / hour covers heavy reorgs.
// - **Cards / drag-drops** are the high-frequency operation. Each move (drag,
//   rename inline, edit) hits PATCH; create-card is also fast. 240 / hour
//   (~4 / minute on average) protects free-tier Supabase + Realtime from
//   accidental spam without ever being noticeable to a real user.
//
// All three fail open on missing userId — the kanban endpoints all run
// `requireAuth` so userId is in practice always present.

/**
 * Rate limit for creating a Kanban board.
 *
 * Boards are top-level containers and rarely created in bulk — a low limit
 * is fine. Helps prevent accidental spam during dev or automated abuse.
 */
export async function checkKanbanBoardCreateRateLimit(userId: string): Promise<RateLimitResult> {
	if (!userId) {
		logger.warn('Missing user ID for kanban board create rate limit check');
		return { allowed: true };
	}

	const key = `kanban_board_create:${userId}`;
	const result = await checkRateLimitWithMessage(
		key,
		20,
		3600, // 1 hour
		'Trop de tableaux créés récemment. Patienter quelques minutes.'
	);

	if (!result.allowed) {
		logger.warn('Kanban board create rate limit exceeded', { userId: maskKey(key) });
	}

	return result;
}

/**
 * Rate limit for mutating Kanban columns (create / patch / delete combined).
 *
 * Columns are reorganized infrequently — 60 / hour is well above realistic
 * usage and only catches scripted abuse.
 */
export async function checkKanbanColumnMutationRateLimit(userId: string): Promise<RateLimitResult> {
	if (!userId) {
		logger.warn('Missing user ID for kanban column mutation rate limit check');
		return { allowed: true };
	}

	const key = `kanban_column_mutation:${userId}`;
	const result = await checkRateLimitWithMessage(
		key,
		60,
		3600, // 1 hour
		'Trop de modifications de colonnes. Patienter quelques minutes.'
	);

	if (!result.allowed) {
		logger.warn('Kanban column mutation rate limit exceeded', { userId: maskKey(key) });
	}

	return result;
}

/**
 * Rate limit for mutating Kanban cards (create / patch / delete combined).
 *
 * Cards are the hot path — drags, renames, description edits all hit PATCH.
 * 240 / hour (~4 / minute) leaves comfortable headroom for the most active
 * power user while catching scripted spam.
 */
export async function checkKanbanCardMutationRateLimit(userId: string): Promise<RateLimitResult> {
	if (!userId) {
		logger.warn('Missing user ID for kanban card mutation rate limit check');
		return { allowed: true };
	}

	const key = `kanban_card_mutation:${userId}`;
	const result = await checkRateLimitWithMessage(
		key,
		240,
		3600, // 1 hour
		'Trop de modifications de cartes. Patienter quelques minutes.'
	);

	if (!result.allowed) {
		logger.warn('Kanban card mutation rate limit exceeded', { userId: maskKey(key) });
	}

	return result;
}

// ============================================================================
// GARDES DES ENDPOINTS (ex-limiteur en mémoire, T8)
// ============================================================================

/**
 * Limite générique d'un endpoint : `maxRequests` appels par fenêtre de `windowSeconds`
 * pour une clé (`search:<userId>`, `error-log:<ip>`…). Compte en base, donc tient entre
 * instances Vercel et démarrages à froid. Échoue **ouvert** (panne de la base → passe).
 *
 * Appelée par `rateLimit()` (`middleware/rateLimit.ts`), qui lève le 429, et par le
 * déclencheur manuel des tâches cron.
 */
export async function checkEndpointRateLimit(
	key: string,
	maxRequests: number,
	windowSeconds: number
): Promise<RateLimitResult> {
	return checkRateLimitWithMessage(key, maxRequests, windowSeconds, 'Trop de requêtes.');
}

/** Efface le compteur d'un endpoint (`checkEndpointRateLimit`). Ne lève jamais. */
export async function clearEndpointRateLimit(key: string): Promise<void> {
	await clearRateLimit(key);
}
