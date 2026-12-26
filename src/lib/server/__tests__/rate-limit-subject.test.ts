/**
 * Ce qui compte pour un visiteur dans un plafond par adresse (L152) : l'IPv4 entière, le
 * préfixe /64 d'une IPv6 (un abonné dispose de tout un /64 et en change à volonté).
 */
import { describe, it, expect } from 'vitest';
import { rateLimitSubject, wideRateLimitSubject } from '../rate-limit-subject.ts';

describe('rateLimitSubject', () => {
	it('garde une adresse IPv4 entière, même sous sa forme IPv6', () => {
		expect(rateLimitSubject('203.0.113.7')).toBe('203.0.113.7');
		expect(rateLimitSubject('::ffff:203.0.113.7')).toBe('203.0.113.7');
		expect(rateLimitSubject('::FFFF:203.0.113.7')).toBe('203.0.113.7');
		// Même IPv4 en notation hexadécimale : jamais repliée sur le préfixe 0:0:0:0 de tous
		expect(rateLimitSubject('::ffff:cb00:7107')).toBe('203.0.113.7');
		expect(rateLimitSubject('::ffff:a:1')).toBe('0.10.0.1');
	});

	it('réduit une adresse IPv6 à son préfixe /64, quelle que soit son écriture', () => {
		expect(rateLimitSubject('2001:db8:12:34:aaaa:bbbb:cccc:dddd')).toBe('2001:db8:12:34');
		expect(rateLimitSubject('2001:0DB8:0012:0034::1')).toBe('2001:db8:12:34');
		expect(rateLimitSubject('2001:db8::1')).toBe('2001:db8:0:0');
		expect(rateLimitSubject('::1')).toBe('0:0:0:0');
	});

	it('deux adresses du même abonné ont le même sujet, un autre /64 non', () => {
		expect(rateLimitSubject('2001:db8:1:2:aaaa::1')).toBe(rateLimitSubject('2001:db8:1:2:bbbb::9'));
		expect(rateLimitSubject('2001:db8:1:2::1')).not.toBe(rateLimitSubject('2001:db8:1:3::1'));
	});

	it('laisse telle quelle (en minuscules) une valeur qui n’est pas une adresse', () => {
		expect(rateLimitSubject('')).toBe('');
		expect(rateLimitSubject('unknown')).toBe('unknown');
	});
});

// L224 : second compteur par /48 pour les plafonds par adresse
describe('wideRateLimitSubject', () => {
	it('réduit un sujet IPv6 /64 à son préfixe /48', () => {
		expect(wideRateLimitSubject(rateLimitSubject('2001:db8:1:2::5'))).toBe('2001:db8:1');
		expect(wideRateLimitSubject(rateLimitSubject('2001:DB8:0001:9::5'))).toBe('2001:db8:1');
		expect(wideRateLimitSubject(rateLimitSubject('::1'))).toBe('0:0:0');
	});

	it('rend null pour une IPv4 ou une valeur qui n’est pas une adresse', () => {
		expect(wideRateLimitSubject(rateLimitSubject('203.0.113.7'))).toBeNull();
		expect(wideRateLimitSubject(rateLimitSubject('::ffff:203.0.113.7'))).toBeNull();
		expect(wideRateLimitSubject('unknown')).toBeNull();
		expect(wideRateLimitSubject('')).toBeNull();
	});
});
