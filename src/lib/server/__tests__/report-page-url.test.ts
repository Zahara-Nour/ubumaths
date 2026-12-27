/**
 * Paramètres d'une adresse avant le journal des erreurs ou un signalement : liste blanche.
 */
import { describe, expect, it } from 'vitest';
import { maskedSearchParams, reportPageUrl } from '../report-page-url';

describe('maskedSearchParams', () => {
	it('masque le code de classe et les jetons, garde les réglages d’affichage (L280)', () => {
		const params = new URLSearchParams('code=8B237F&t=abc123&page=2');
		expect(Object.fromEntries(maskedSearchParams(params))).toEqual({
			code: 'masque',
			t: 'masque',
			page: '2'
		});
	});
});

describe('reportPageUrl', () => {
	it('masque le code de classe de l’adresse d’un signalement', () => {
		expect(reportPageUrl('https://chiph.re/auth/register?code=8B237F&page=2')).toBe(
			'https://chiph.re/auth/register?code=masque&page=2'
		);
	});
});
