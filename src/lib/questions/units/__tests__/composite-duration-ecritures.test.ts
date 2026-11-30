/**
 * Durée composée : mots en majuscule et « et » (outil 109, décision de David du 2026-11-30)
 * =========================================================================================
 *
 * - « 3 Ans », « 2 Jours 5 Heures » : acceptés sans remarque ; mots entiers seulement :
 *   une lettre seule en majuscule (« 2 J 5 h », J = joule ; « 3 H », H = henry) reste refusée ;
 * - « 3 ans et 5 mois », « 2 h et 15 min » : acceptés sans remarque ; « et » seulement entre
 *   deux morceaux (« et 3 ans », « 3 ans et » restent refusés).
 */

import { describe, it, expect } from 'vitest';
import { validateQuantityAnswer } from '../validator';
import { compositeDurationFormIssue } from '../composite-duration';

describe('durée composée — mots en majuscule', () => {
	it.each([
		['3\\,Ans', '36\\unit{mois}'],
		['3\\,Ans', '3[an]'],
		['3\\,ANS', '3[an]'],
		['2\\,Jours\\,5\\,Heures', '{2[j]}{5[h]}'],
		['3\\,Ans\\,5\\,Mois', '{3[an]}{5[mois]}'],
		['6\\,Semaines\\,3\\,Jours', '{6[semaine]}{3[j]}'],
		['6\\,Sema\\in es\\,3\\,j', '{6[semaine]}{3[j]}'],
		['3\\,A\\capées\\,5\\,mois', '{3[an]}{5[mois]}'],
		['2\\,Années', '24[mois]'],
		['2\\,h\\,15\\,Minutes', '135[min]'],
		['2\\,Heures\\,15\\,Min', '135[min]'],
		['5\\,Minutes', '5[min]'],
		// Saisies mesurées au vrai clavier (2026-11-30) : « Min » arrive `M\\in`
		['4\\,Heures\\,8\\,M\\in utes', '248[min]'],
		['4\\,Heures\\,8\\,M\\in', '248[min]'],
		['4\\,Heures\\,et\\,8\\,M\\in utes', '248[min]']
	])('%s pour %s : juste', (answer, expected) => {
		const result = validateQuantityAnswer(answer, expected);
		expect(result.isCorrect).toBe(true);
	});

	it.each(['3\\,Ans\\,5\\,Mois', '2\\,Jours\\,5\\,Heures', '2\\,Heures\\,15\\,Min'])(
		'%s : aucune remarque',
		(answer) => {
			expect(compositeDurationFormIssue(answer)).toBeNull();
		}
	);

	// « MN » (méganewton) aussi : refusé avec le message sur l'abréviation (revue, 2026-11-30)
	it.each(['2\\,h\\,15\\,Mn', '2\\,h\\,15\\,MN'])('%s : même message que « mn »', (answer) => {
		expect(compositeDurationFormIssue(answer)?.feedback).toBe("L'abréviation de minute est min.");
	});

	it.each([
		['2\\,J\\,5\\,h', '{2[j]}{5[h]}'],
		['3\\,H', '3[h]']
	])('%s pour %s : une lettre seule en majuscule reste refusée', (answer, expected) => {
		expect(validateQuantityAnswer(answer, expected).isCorrect).toBe(false);
	});
});

describe('durée composée — « et » entre deux morceaux', () => {
	it.each([
		['3\\,ans\\,et\\,5\\,mois', '{3[an]}{5[mois]}'],
		['2\\,h\\,et\\,15\\,\\min', '135[min]'],
		['2\\,j\\,et\\,5\\,h', '53[h]'],
		['1\\,h\\,5\\,\\min\\,et\\,30\\,s', '3930[s]'],
		['6\\,sema\\in es\\,et\\,3\\,j', '{6[semaine]}{3[j]}'],
		['2\\,h\\,15\\,\\min utes\\,et\\,30\\,s', '8130[s]'],
		['3\\,Ans\\,Et\\,5\\,Mois', '{3[an]}{5[mois]}'],
		['2h\\,et\\,15\\min', '135[min]']
	])('%s pour %s : juste', (answer, expected) => {
		expect(validateQuantityAnswer(answer, expected).isCorrect).toBe(true);
	});

	it.each(['3\\,ans\\,et\\,5\\,mois', '2\\,h\\,et\\,15\\,\\min'])(
		'%s : aucune remarque',
		(answer) => {
			expect(compositeDurationFormIssue(answer)).toBeNull();
		}
	);

	it('2 h et 15 : unité oubliée, même remarque que « 2 h 15 »', () => {
		expect(compositeDurationFormIssue('2\\,h\\,et\\,15')).toEqual({
			severity: 'warning',
			feedback: "Précise l'unité : 2 h 15 min."
		});
	});

	it('3 ans et 4 mois pour 3 ans 5 mois : faux sur la valeur', () => {
		const result = validateQuantityAnswer('3\\,ans\\,et\\,4\\,mois', '{3[an]}{5[mois]}');
		expect(result.isCorrect).toBe(false);
		expect(result.errorType).toBe('wrong_value');
	});

	it.each([
		['3\\,ans\\,et', '3[an]'],
		['et\\,3\\,ans', '3[an]'],
		['3\\,ans\\,et\\,et\\,5\\,mois', '{3[an]}{5[mois]}'],
		['2\\,et\\,15\\,\\min', '135[min]']
	])('%s pour %s : refusé (« et » hors de deux morceaux)', (answer, expected) => {
		expect(validateQuantityAnswer(answer, expected).isCorrect).toBe(false);
	});
});
