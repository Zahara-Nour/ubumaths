import { describe, expect, it } from 'vitest';
import { splitPrimes } from '../label-primes.ts';

describe('splitPrimes', () => {
	it('nom sans prime : inchangé', () => {
		expect(splitPrimes('M')).toEqual({ base: 'M', primes: '' });
		expect(splitPrimes('AB')).toEqual({ base: 'AB', primes: '' });
	});

	it('apostrophe droite de fin → vrai prime « ′ »', () => {
		expect(splitPrimes("d'")).toEqual({ base: 'd', primes: '′' });
		expect(splitPrimes("A''")).toEqual({ base: 'A', primes: '′′' });
	});

	it('apostrophe typographique, prime et double prime reconnus', () => {
		expect(splitPrimes('M’')).toEqual({ base: 'M', primes: '′' });
		expect(splitPrimes('M′')).toEqual({ base: 'M', primes: '′' });
		expect(splitPrimes('M″')).toEqual({ base: 'M', primes: '′′' });
		expect(splitPrimes("M′'")).toEqual({ base: 'M', primes: '′′' });
	});

	it('apostrophe au milieu du nom : laissée en place', () => {
		expect(splitPrimes("d'1")).toEqual({ base: "d'1", primes: '' });
	});

	it('nom fait seulement de primes, ou trop de primes : inchangé', () => {
		expect(splitPrimes("'")).toEqual({ base: "'", primes: '' });
		expect(splitPrimes("A'''''")).toEqual({ base: "A'''''", primes: '' });
		expect(splitPrimes('')).toEqual({ base: '', primes: '' });
	});
});
