import { describe, it, expect } from 'vitest';
import { classSignupPath } from '../class-signup-link.ts';

describe('classSignupPath', () => {
	it('met le code de la classe dans l’adresse de l’inscription', () => {
		expect(classSignupPath('8B237F')).toBe('/auth/register?code=8B237F');
	});

	it('échappe un code choisi à la main qui contient des caractères de l’adresse', () => {
		expect(classSignupPath('1SPE&A B')).toBe('/auth/register?code=1SPE%26A%20B');
	});
});
