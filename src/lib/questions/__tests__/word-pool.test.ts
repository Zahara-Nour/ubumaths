/**
 * Mots proposés dans une case de texte (`pool`, chantier `mots-proposes`)
 * Phase 0 validée par David (2026-12-28, `docs/wip/mots-proposes-progress.md`).
 */

import { describe, it, expect } from 'vitest';
import { buildWordPool, hasEnoughWords, suggestWords } from '../word-pool';

const SOLIDS = ['boule', 'cône', 'cube', 'cylindre', 'pavé droit', 'prisme droit', 'pyramide'];

describe('suggestWords — mots montrés pendant la frappe', () => {
	it.each([
		['cy', ['cylindre']],
		['co', ['cône']],
		['CÔ', ['cône']],
		['  cy ', ['cylindre']],
		// Début de n'importe quel mot de l'expression
		['dr', ['pavé droit', 'prisme droit']],
		['prisme d', ['prisme droit']]
	])('« %s » montre %j', (typed, expected) => {
		expect(suggestWords(typed, SOLIDS)).toEqual(expected);
	});

	it.each([[''], ['c'], [' c '], ['zz'], ['lindre']])('« %s » ne montre rien', (typed) => {
		expect(suggestWords(typed, SOLIDS)).toEqual([]);
	});

	it('mot déjà écrit en entier et seul restant : rien', () => {
		expect(suggestWords('cylindre', SOLIDS)).toEqual([]);
		expect(suggestWords('Cone', SOLIDS)).toEqual([]);
	});

	it('mot écrit en entier qui en commence un autre : les deux restent', () => {
		expect(suggestWords('prisme', ['prisme', 'prisme droit', 'cube'])).toEqual([
			'prisme',
			'prisme droit'
		]);
	});

	it('apostrophe, trait d’union et œ', () => {
		const words = ['l’axe', 'demi-droite', 'nœud'];
		expect(suggestWords('ax', words)).toEqual(['l’axe']);
		expect(suggestWords("l'a", words)).toEqual(['l’axe']);
		expect(suggestWords('droi', words)).toEqual(['demi-droite']);
		expect(suggestWords('noe', words)).toEqual(['nœud']);
	});
});

describe('buildWordPool — liste d’un tirage', () => {
	it('ajoute la bonne réponse, par ordre alphabétique français', () => {
		expect(buildWordPool(['pyramide', 'cube', 'cône'], 'cylindre')).toEqual([
			'cône',
			'cube',
			'cylindre',
			'pyramide'
		]);
	});

	it('une seule fois si le prof l’a écrite, avec l’écriture du prof (sinon la casse la désigne)', () => {
		expect(buildWordPool(['Cône', 'Cube', 'CUBE', ' Boule '], 'cône')).toEqual([
			'Boule',
			'Cône',
			'Cube'
		]);
	});

	it('entrées vides retirées', () => {
		expect(buildWordPool(['', '  ', 'cube'], 'boule')).toEqual(['boule', 'cube']);
	});
});

describe('hasEnoughWords — 3 mots différents, bonne réponse comprise', () => {
	it.each([
		[['cône', 'cube'], 'boule', true],
		[['cône'], 'boule', false],
		[['cône', 'boule'], 'boule', false],
		[['cône', 'Cone'], 'boule', false]
	])('%j et « %s » : %s', (pool, answer, expected) => {
		expect(hasEnoughWords(pool, answer)).toBe(expected);
	});

	it('les mots jugés justes comptent pour un seul', () => {
		expect(hasEnoughWords(['pavé', 'cube'], 'pavé droit', ['pavé'])).toBe(false);
		expect(hasEnoughWords(['pavé', 'cube', 'cône'], 'pavé droit', ['pavé'])).toBe(true);
		expect(hasEnoughWords(['cylindres', 'cube'], 'cylindre')).toBe(false);
	});

	it('textes à tirer presque pareils : deux mots différents avant tirage', () => {
		expect(hasEnoughWords(['{{if:s==1|a|b}}', '{{if:s==2|a|b}}'], '{{if:s==3|a|b}}')).toBe(true);
	});
});
