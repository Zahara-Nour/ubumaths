import { describe, expect, it } from 'vitest';
import { defaultClassName } from '../private-lesson-class-name';

describe('defaultClassName', () => {
	it('prénom et niveau court, majuscule au prénom', () => {
		expect(defaultClassName(' jade ', '4')).toBe('Jade 4e');
		expect(defaultClassName('Éloïse', '1_SPE')).toBe('Éloïse 1ère Spé');
	});

	it('niveau pas choisi : le prénom ; prénom vide : rien', () => {
		expect(defaultClassName('Jade', null)).toBe('Jade');
		expect(defaultClassName('  ', '4')).toBe('');
	});
});
