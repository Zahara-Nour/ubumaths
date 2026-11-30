/**
 * Durée composée en jours, semaines, mois, années (outil 69, décisions de David du 2026-11-30)
 * =============================================================================================
 *
 * - deux familles : années-mois (1 an = 12 mois) et semaines-jours-heures-minutes-secondes ;
 *   une réponse qui mêle les deux est refusée ;
 * - écritures : j, jour(s), semaine(s), sem, mois, an(s), année(s) ;
 * - une réponse dans une seule unité est jugée comme aujourd'hui (135 min pour 2 h 15 min) ;
 * - touches j, semaine, mois, an seulement quand l'attendu les écrit.
 */

import { describe, it, expect } from 'vitest';
import { validateQuantityAnswer } from '../validator';
import { compositeDurationFormIssue, singleExpectedDuration } from '../composite-duration';
import { unitKeysFor } from '../keyboard-units';
import { expectedInRequiredUnit } from '../required-unit';

const MIX_FEEDBACK_YEARS =
	"Une année n'a pas toujours le même nombre de semaines : on ne mélange pas années et semaines.";
const MIX_FEEDBACK =
	"Un mois n'a pas toujours le même nombre de jours : on ne mélange pas mois et jours.";

describe('durée longue — valeur', () => {
	it.each([
		['2\\,j\\,5\\,h', '53\\unit{h}'],
		['2\\,j\\,5\\,h', '{2[j]}{5[h]}'],
		['2j5h', '{2[j]}{5[h]}'],
		['2\\,jours\\,5\\,heures', '{2[j]}{5[h]}'],
		['2\\,\\mathrm{j}\\,5\\,\\mathrm{h}', '{2[j]}{5[h]}'],
		['6\\,semaines\\,3\\,j', '45\\unit{j}'],
		['6\\,sem\\,3\\,j', '{6[semaine]}{3[j]}'],
		['1\\,semaine\\,2\\,j\\,3\\,h', '219\\unit{h}'],
		['45\\,j', '{6[semaine]}{3[j]}'],
		['53\\,h', '{2[j]}{5[h]}'],
		['3\\,ans\\,5\\,mois', '41\\unit{mois}'],
		['3\\,ans\\,5\\,mois', '{3[an]}{5[mois]}'],
		['3\\,années\\,5\\,mois', '{3[an]}{5[mois]}'],
		['41\\,mois', '{3[an]}{5[mois]}'],
		['3\\,ans', '36\\unit{mois}'],
		['36\\,mois', '3\\unit{an}'],
		['2\\,années', '24[mois]'],
		// Inchangé : hors des années-mois, 1 an reste 365 jours
		['1\\,an', '365\\unit{j}']
	])('%s pour %s : juste', (answer, expected) => {
		expect(validateQuantityAnswer(answer, expected).isCorrect).toBe(true);
	});

	it.each([
		['5\\,j\\,3\\,h', '53\\unit{h}'],
		['3\\,ans\\,4\\,mois', '{3[an]}{5[mois]}'],
		['35\\,mois', '3\\unit{an}']
	])('%s pour %s : faux sur la valeur', (answer, expected) => {
		const result = validateQuantityAnswer(answer, expected);
		expect(result.isCorrect).toBe(false);
		expect(result.errorType).toBe('wrong_value');
	});

	it.each([
		['1\\,mois\\,3\\,j', '33\\unit{j}', MIX_FEEDBACK],
		['1\\,an\\,2\\,semaines', '379\\unit{j}', MIX_FEEDBACK_YEARS],
		[
			'2\\,mois\\,5\\,h',
			'1445\\unit{h}',
			"Un mois n'a pas toujours le même nombre d'heures : on ne mélange pas mois et heures."
		]
	])('%s : refusé, familles mêlées', (answer, expected, feedback) => {
		const result = validateQuantityAnswer(answer, expected);
		expect(result.isCorrect).toBe(false);
		expect(result.errorType).toBe('invalid_input');
		expect(result.durationWritingAtFault).toBe(true);
		expect(result.feedback).toBe(feedback);
	});

	// Au tirage, l'attendu est réécrit dans l'unité imposée (`expectedInRequiredUnit`) :
	// 1 an = 12 mois, pas 365 j / 30 j (revue du 2026-11-30)
	it.each([
		['3[an]', 'mois', '36[mois]'],
		['6[an]', 'mois', '72[mois]'],
		['1.5[an]', 'mois', '18[mois]'],
		['{3[an]}{5[mois]}', 'mois', '41[mois]'],
		['36[mois]', 'an', '3[an]'],
		['18[mois]', 'an', '1.5[an]'],
		['73[mois]', 'an', '73[mois]']
	])('attendu %s, unité imposée %s → %s', (expected, required, rewritten) => {
		expect(expectedInRequiredUnit(expected, required)).toBe(rewritten);
	});

	it.each([
		['36\\,mois', '3[an]', 'mois', true],
		['72\\,mois', '6[an]', 'mois', true],
		['73\\,mois', '6[an]', 'mois', false],
		['6\\,ans', '73[mois]', 'an', false]
	])(
		'tirage puis correction : %s pour %s (imposé %s) → %s',
		(answer, expected, required, correct) => {
			const drawn = expectedInRequiredUnit(expected, required);
			expect(validateQuantityAnswer(answer, drawn, undefined, required).isCorrect).toBe(correct);
		}
	);

	it('unité imposée (mois) : 3 ans refusé, 36 mois accepté', () => {
		expect(validateQuantityAnswer('3\\,ans', '36\\unit{mois}', undefined, 'mois').isCorrect).toBe(
			false
		);
		expect(validateQuantityAnswer('36\\,mois', '3\\unit{an}', undefined, 'mois').isCorrect).toBe(
			true
		);
	});

	it('unité imposée (h) : 2 j 5 h refusé', () => {
		const result = validateQuantityAnswer('2\\,j\\,5\\,h', '53\\unit{h}', undefined, 'h');
		expect(result.isCorrect).toBe(false);
		expect(result.errorType).toBe('wrong_unit');
	});
});

// Saisies mesurées au vrai clavier (aperçu admin, 2026-11-30) : les raccourcis de MathLive
// changent « in » en ∈, « nn » en ∩, « ee » en e, « sec » en sécante
describe('durée longue — saisies du vrai clavier', () => {
	it.each([
		['6\\,sema\\in es\\,3\\,j', '{6[semaine]}{3[j]}'],
		['1\\,sema\\in e\\,2\\,j', '9\\unit{j}'],
		['6\\,sema\\in es', '42\\unit{j}'],
		['3\\,a\\capées\\,5\\,mois', '{3[an]}{5[mois]}'],
		['3\\,a\\cap\\exponentialE s\\,5\\,mois', '{3[an]}{5[mois]}'],
		['2\\,a\\capées', '24[mois]'],
		['1\\,h\\,5\\,\\min utes\\,30\\,\\sec ondes', '3930\\unit{s}']
	])('%s pour %s : juste', (answer, expected) => {
		expect(validateQuantityAnswer(answer, expected).isCorrect).toBe(true);
	});

	// « minutes » : `\\min` (remis en lettres par le nettoyage) suivi de « utes »
	it.each([
		['2\\,h\\,15\\,\\min utes', '135[min]'],
		['3\\,heures\\,20\\,\\min utes', '200[min]'],
		['5\\,\\min utes', '5[min]']
	])('%s pour %s : juste', (answer, expected) => {
		expect(validateQuantityAnswer(answer, expected).isCorrect).toBe(true);
	});

	it('2 h 15 min reste sans remarque (rien à recoller)', () => {
		expect(compositeDurationFormIssue('2\\,h\\,15\\,\\min')).toBeNull();
	});

	it('6 sema∈es 3 j : aucune remarque de forme', () => {
		expect(compositeDurationFormIssue('6\\,sema\\in es\\,3\\,j')).toBeNull();
	});
});

describe('durée longue — forme', () => {
	it.each([
		'2\\,j\\,5\\,h',
		'6\\,semaines\\,3\\,j',
		'6\\,sem\\,3\\,j',
		'3\\,ans\\,5\\,mois',
		'1\\,semaine\\,6\\,j\\,23\\,h'
	])('%s : aucune remarque', (answer) => {
		expect(compositeDurationFormIssue(answer)).toBeNull();
	});

	it.each([
		['1\\,j\\,29\\,h', 'Écris plutôt 2 j 5 h.'],
		['6\\,semaines\\,10\\,j', 'Écris plutôt 7 semaines 3 j.'],
		['2\\,ans\\,14\\,mois', 'Écris plutôt 3 ans 2 mois.'],
		['1\\,semaine\\,30\\,h', 'Écris plutôt 1 semaine 1 j 6 h.']
	])('%s : perfectible, « %s »', (answer, feedback) => {
		expect(compositeDurationFormIssue(answer)).toEqual({ severity: 'warning', feedback });
	});

	it.each([
		['2\\,j\\,5', "Précise l'unité : 2 j 5 h."],
		['6\\,semaines\\,3', "Précise l'unité : 6 semaines 3 j."],
		['3\\,ans\\,5', "Précise l'unité : 3 ans 5 mois."]
	])('%s : perfectible, « %s »', (answer, feedback) => {
		expect(compositeDurationFormIssue(answer)).toEqual({ severity: 'warning', feedback });
	});

	it.each(['5\\,h\\,2\\,j', '5\\,mois\\,3\\,ans', '3\\,j\\,1\\,semaine'])(
		'%s : mauvaise forme (ordre)',
		(answer) => {
			expect(compositeDurationFormIssue(answer)?.severity).toBe('error');
		}
	);

	it('3 mois 5 (aucune unité sous le mois) : pas une durée composée', () => {
		expect(validateQuantityAnswer('3\\,mois\\,5', '95\\unit{j}').isCorrect).toBe(false);
	});
});

describe('attendu en durée longue ({{eval}} ou auteur)', () => {
	it.each([
		['{2[j]}{5[h]}', '53[h]'],
		['{6[semaine]}{3[j]}', '45[j]'],
		['{3[an]}{5[mois]}', '41[mois]'],
		['{1[semaine]}{2[j]}{3[h]}', '219[h]'],
		// Familles mêlées : rendu tel quel (attendu d'auteur à corriger)
		['{1[mois]}{3[j]}', '{1[mois]}{3[j]}']
	])('%s → %s', (expected, single) => {
		expect(singleExpectedDuration(expected)).toBe(single);
	});
});

describe('touches d’unité', () => {
	it('j et semaine quand l’attendu les écrit', () => {
		const keys = unitKeysFor(['{2[j]}{5[h]}'], [undefined]);
		expect(keys).toEqual(expect.arrayContaining(['h', 'j', 'semaine']));
		expect(keys).not.toContain('mois');
	});

	it('mois et an quand l’attendu les écrit', () => {
		const keys = unitKeysFor(['{3[an]}{5[mois]}'], [undefined]);
		expect(keys).toEqual(expect.arrayContaining(['mois', 'an']));
		expect(keys).not.toContain('j');
	});

	it('aucune touche longue pour une durée en h-min', () => {
		const keys = unitKeysFor(['{2[h]}{15[min]}'], [undefined]);
		for (const long of ['j', 'semaine', 'mois', 'an']) expect(keys).not.toContain(long);
	});
});
