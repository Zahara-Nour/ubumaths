/**
 * Verdict relu (réponse du serveur, essai en base) : forme vérifiée, résumé de l'historique.
 */
import { describe, expect, it } from 'vitest';

import { estVerdict, resumeVerdict } from '../verdict-lu.ts';

describe('estVerdict', () => {
	it('accepte les quatre formes du verdict', () => {
		expect(estVerdict({ reussi: false, etape: 'programme', message: 'Illisible' })).toBe(true);
		expect(estVerdict({ reussi: false, etape: 'figes', message: 'Figé' })).toBe(true);
		expect(estVerdict({ reussi: false, etape: 'exigences', messages: ['Une boucle'] })).toBe(true);
		expect(
			estVerdict({
				reussi: true,
				etape: 'cas',
				cas: [
					{ reussi: true, cache: false, valeurs: { n: 2 }, attendu: ['2'], obtenu: ['2'] },
					{ reussi: true, cache: true }
				]
			})
		).toBe(true);
	});

	it('refuse une forme inconnue ou abîmée', () => {
		expect(estVerdict(null)).toBe(false);
		expect(estVerdict('Réussi')).toBe(false);
		expect(estVerdict({ reussi: true, etape: 'programme', message: 'x' })).toBe(false);
		expect(estVerdict({ reussi: false, etape: 'exigences', messages: [1] })).toBe(false);
		expect(estVerdict({ reussi: false, etape: 'cas', cas: [{ reussi: false }] })).toBe(false);
		expect(
			estVerdict({
				reussi: false,
				etape: 'cas',
				cas: [{ reussi: false, cache: false, obtenu: 'x' }]
			})
		).toBe(false);
		expect(estVerdict({ reussi: false, etape: 'autre' })).toBe(false);
		// Valeur non montrable : le rendu (`resumeDesValeurs`) lèverait
		for (const n of [null, { a: 1 }, [[1]], Number.NaN]) {
			expect(
				estVerdict({
					reussi: false,
					etape: 'cas',
					cas: [{ reussi: false, cache: false, valeurs: { n } }]
				})
			).toBe(false);
		}
		expect(
			estVerdict({
				reussi: false,
				etape: 'cas',
				cas: [{ reussi: false, cache: false, valeurs: { l: [1, 'a', true], v: false } }]
			})
		).toBe(true);
	});
});

describe('resumeVerdict', () => {
	it('résume chaque forme en une phrase', () => {
		expect(
			resumeVerdict({
				reussi: true,
				etape: 'cas',
				cas: [
					{ reussi: true, cache: false },
					{ reussi: true, cache: true }
				]
			})
		).toBe('Réussi : 2 cas sur 2');
		expect(
			resumeVerdict({
				reussi: false,
				etape: 'cas',
				cas: [
					{ reussi: true, cache: false },
					{ reussi: false, cache: true }
				]
			})
		).toBe('Pas encore : 1 cas sur 2');
		expect(
			resumeVerdict({
				reussi: false,
				etape: 'programme',
				message: 'Ajoute des blocs pour écrire ton programme.'
			})
		).toBe('Pas encore : Ajoute des blocs pour écrire ton programme.');
		expect(resumeVerdict({ reussi: false, etape: 'figes', message: 'Bloc figé touché.' })).toBe(
			'Pas encore : Bloc figé touché.'
		);
		expect(resumeVerdict({ reussi: false, etape: 'exigences', messages: [] })).toBe(
			'Pas encore : exigences non respectées'
		);
	});

	it('dit « Verdict illisible » sans lever', () => {
		expect(resumeVerdict({ etape: 'cas' })).toBe('Verdict illisible');
	});
});
