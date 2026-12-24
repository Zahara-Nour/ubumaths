/** Nom de fichier d'une annale → sujet d'examen et numéro d'exercice */
import { describe, expect, it } from 'vitest';
import { lireBase } from '../lecture';

describe('lireBase', () => {
	it('lit un groupe des centres étrangers comme une précision du sujet', () => {
		expect(lireBase('2023-03-centres-etrangers-j2-groupe-1-ex3')).toEqual({
			sujet: { year: 2023, month: 3, centre: 'Centres étrangers', day: 2, variant: 'groupe-1' },
			numero: 3
		});
	});

	it('distingue les deux groupes', () => {
		expect(lireBase('2023-03-centres-etrangers-j1-groupe-2-ex1').sujet.variant).toBe('groupe-2');
	});

	it('connaît le centre La Réunion', () => {
		expect(lireBase('2023-03-reunion-j1-ex1').sujet).toMatchObject({
			centre: 'La Réunion',
			variant: null
		});
	});

	it('refuse un groupe inconnu et un centre inconnu', () => {
		expect(() => lireBase('2023-03-centres-etrangers-j1-groupe-3-ex1')).toThrow('inattendu');
		expect(() => lireBase('2023-03-atlantide-j1-ex1')).toThrow('inconnu');
	});
});
