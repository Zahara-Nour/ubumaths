/**
 * Caractères de contrôle et caractères hors latin-1 : interdits dans l'en-tête `Location`,
 * ou effacés par le navigateur (`/⇥/x` se lit `//x`). `redirect()` lève dessus : erreur 500
 * (V350). Encodés (`%0A`, `%E2%82%AC`), ils passent.
 */
const FORBIDDEN_IN_LOCATION = /[\p{Cc}\u{100}-\u{10FFFF}]/u;

/**
 * Validates redirect URLs to prevent open redirect attacks.
 *
 * Allows:
 * - relative paths starting with a single `/` (but NOT protocol-relative `//`)
 * - same-origin absolute URLs
 *
 * Everything else (external origins, malformed URLs, `javascript:` schemes,
 * characters forbidden in a `Location` header, …) returns `fallback`.
 *
 * Shared by the login page, the Google OAuth callback (`/auth/callback`) and the
 * email confirmation (`/auth/confirm`), so redirect validation stays consistent
 * across the entry points.
 */
export function validateRedirectUrl(url: string, origin: string, fallback: string): string {
	if (FORBIDDEN_IN_LOCATION.test(url)) return fallback;

	// Allow relative URLs, but reject protocol-relative ones like //evil.com.
	// SECURITY (finding L4): also reject any `\` — browsers normalize `\`→`/` in
	// Location, so `/\evil.com` resolves to `//evil.com` (open redirect).
	if (url.startsWith('/') && !url.startsWith('//') && !url.includes('\\')) {
		return url;
	}

	// Allow same-origin absolute URLs only
	try {
		const parsed = new URL(url);
		const originUrl = new URL(origin);
		// Protocole et hôte, comme SvelteKit : `origin` laisserait passer `blob:https://<site>/x`
		if (parsed.protocol === originUrl.protocol && parsed.host === originUrl.host) {
			return url;
		}
	} catch {
		// Invalid URL → fall through to the safe default
	}

	return fallback;
}
