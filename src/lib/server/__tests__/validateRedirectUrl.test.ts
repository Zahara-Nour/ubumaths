import { describe, it, expect } from 'vitest';
import { validateRedirectUrl } from '../validateRedirectUrl';

const ORIGIN = 'https://app.example.com';
const FALLBACK = '/dashboard';

describe('validateRedirectUrl', () => {
	it('autorise les chemins relatifs (avec query string)', () => {
		expect(validateRedirectUrl('/dashboard', ORIGIN, FALLBACK)).toBe('/dashboard');
		expect(validateRedirectUrl('/auth/login?error=x', ORIGIN, FALLBACK)).toBe(
			'/auth/login?error=x'
		);
	});

	it('autorise les URLs absolues de meme origine', () => {
		expect(validateRedirectUrl('https://app.example.com/x', ORIGIN, FALLBACK)).toBe(
			'https://app.example.com/x'
		);
	});

	it('rejette les redirections protocol-relative (//evil.com) -> repli', () => {
		expect(validateRedirectUrl('//evil.com', ORIGIN, FALLBACK)).toBe(FALLBACK);
		expect(validateRedirectUrl('//evil.com/path', ORIGIN, FALLBACK)).toBe(FALLBACK);
	});

	it('rejette les origines externes (et les sous-domaines pieges) -> repli', () => {
		expect(validateRedirectUrl('https://evil.com/phish', ORIGIN, FALLBACK)).toBe(FALLBACK);
		expect(validateRedirectUrl('https://app.example.com.evil.com', ORIGIN, FALLBACK)).toBe(
			FALLBACK
		);
	});

	it('rejette les schemes/URLs malformes -> repli', () => {
		expect(validateRedirectUrl('javascript:alert(1)', ORIGIN, FALLBACK)).toBe(FALLBACK);
		expect(validateRedirectUrl('not a url', ORIGIN, FALLBACK)).toBe(FALLBACK);
		// `origin` d'une adresse blob: = celle du site, mais `redirect()` la refuse (500)
		expect(validateRedirectUrl('blob:https://app.example.com/x', ORIGIN, FALLBACK)).toBe(FALLBACK);
	});

	it('rejette les backslashes (finding L4 : /\\evil.com -> //evil.com) -> repli', () => {
		expect(validateRedirectUrl('/\\evil.com', ORIGIN, FALLBACK)).toBe(FALLBACK);
		expect(validateRedirectUrl('/\\/evil.com', ORIGIN, FALLBACK)).toBe(FALLBACK);
		expect(validateRedirectUrl('/path\\..\\x', ORIGIN, FALLBACK)).toBe(FALLBACK);
	});

	// V350 : SvelteKit refuse ces adresses (`redirect()` lève), l'élève voyait une erreur 500.
	it.each([
		['tabulation', '/\t/x'],
		['tabulation dans le chemin', '/a\tb'],
		['tabulation puis autre site', '/\t/evil.com'],
		['saut de ligne', '/\n/x'],
		['retour chariot', '/a\rb'],
		['octet nul', '/a\u0000'],
		['caractère hors latin-1 non encodé', '/€'],
		['adresse absolue du site avec saut de ligne', 'https://app.example.com/a\nb']
	])('rejette un caractère interdit dans Location (%s) -> repli', (_label, url) => {
		expect(validateRedirectUrl(url, ORIGIN, FALLBACK)).toBe(FALLBACK);
	});

	it('garde les accents et les caractères encodés', () => {
		expect(validateRedirectUrl('/élève', ORIGIN, FALLBACK)).toBe('/élève');
		expect(validateRedirectUrl('/x?q=%E2%82%AC%0A', ORIGIN, FALLBACK)).toBe('/x?q=%E2%82%AC%0A');
	});
});
