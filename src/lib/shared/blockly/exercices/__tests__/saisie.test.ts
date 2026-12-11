import { describe, expect, it } from 'vitest';

import type { ValeurDeDepart } from '../configuration';

import {
	ecrireAffichages,
	ecrireValeur,
	exigencesEnPhrases,
	lireAffichages,
	lireValeur,
	resumeDesValeurs
} from '../saisie';

describe('lireValeur — ce que le prof tape pour une valeur de départ', () => {
	it('lit un nombre, virgule ou point décimal', () => {
		expect(lireValeur('4')).toEqual({ ok: true, valeur: 4 });
		expect(lireValeur(' -2,5 ')).toEqual({ ok: true, valeur: -2.5 });
		expect(lireValeur('0.75')).toEqual({ ok: true, valeur: 0.75 });
	});

	it('lit vrai et faux', () => {
		expect(lireValeur('vrai')).toEqual({ ok: true, valeur: true });
		expect(lireValeur('Faux')).toEqual({ ok: true, valeur: false });
	});

	it('lit un texte tel quel, ou entre guillemets pour garder « 4 » en texte', () => {
		expect(lireValeur('bonjour')).toEqual({ ok: true, valeur: 'bonjour' });
		expect(lireValeur('"4"')).toEqual({ ok: true, valeur: '4' });
		expect(lireValeur('""')).toEqual({ ok: true, valeur: '' });
		expect(lireValeur('« vrai »')).toEqual({ ok: true, valeur: 'vrai' });
	});

	it('lit une liste entre crochets, séparée par des points-virgules', () => {
		expect(lireValeur('[1; 2,5; 3]')).toEqual({ ok: true, valeur: [1, 2.5, 3] });
		expect(lireValeur('[chat; "7"; vrai]')).toEqual({ ok: true, valeur: ['chat', '7', true] });
		expect(lireValeur('[]')).toEqual({ ok: true, valeur: [] });
	});

	it('sans point-virgule, la virgule sépare les éléments (point décimal alors)', () => {
		expect(lireValeur('[1, 2, 3.5]')).toEqual({ ok: true, valeur: [1, 2, 3.5] });
	});

	it('refuse une valeur vide et une liste dans une liste', () => {
		expect(lireValeur('  ')).toMatchObject({ ok: false });
		expect(lireValeur('[1; [2]]')).toMatchObject({ ok: false });
	});

	it('refuse un nombre trop grand pour être écrit', () => {
		expect(lireValeur('1' + '0'.repeat(400))).toMatchObject({ ok: false });
	});
});

describe('ecrireValeur — la valeur réécrite pour le formulaire', () => {
	const VALEURS: ValeurDeDepart[] = [
		4,
		-2.5,
		true,
		false,
		'bonjour',
		'4',
		'',
		'vrai',
		[1, 2.5, 'a', true],
		[],
		// Revue PR 2c : liste d'un seul élément à virgule, séparateurs et espaces dans un texte
		[2.5],
		['bonjour, toi'],
		['a,b'],
		['a;b'],
		[' a'],
		' a',
		'"cité"',
		['"cité"', 'x']
	];

	it.each(VALEURS)('se relit à l’identique : %j', (valeur) => {
		expect(lireValeur(ecrireValeur(valeur))).toEqual({ ok: true, valeur });
	});

	it('écrit les décimaux avec une virgule et les listes avec des points-virgules', () => {
		expect(ecrireValeur([1, 2.5])).toBe('[1; 2,5]');
	});
});

describe('affichages attendus', () => {
	it('une ligne par affichage ; le saut de ligne final ne compte pas', () => {
		expect(lireAffichages('1\n2\n3\n')).toEqual(['1', '2', '3']);
		expect(lireAffichages('a\r\n\r\nb')).toEqual(['a', '', 'b']);
		expect(lireAffichages('')).toEqual([]);
	});

	it('se réécrit à l’identique', () => {
		expect(lireAffichages(ecrireAffichages(['x', '', 'y']))).toEqual(['x', '', 'y']);
	});
});

describe('resumeDesValeurs', () => {
	it('résume les valeurs d’un cas pour un menu ou un verdict', () => {
		expect(resumeDesValeurs({ n: 4, mot: 'chat', l: [1, 2] })).toBe(
			'n = 4, mot = « chat », l = [1; 2]'
		);
		expect(resumeDesValeurs({})).toBe('sans valeur de départ');
	});
});

describe('exigencesEnPhrases', () => {
	it('dit à l’élève ce que son programme doit respecter', () => {
		expect(
			exigencesEnPhrases({
				boucle: true,
				condition: false,
				fonction: false,
				blocsMax: 8,
				blocsInterdits: ['controls_repeat_ext', 'controls_repeat', 'text_print']
			})
		).toEqual([
			'Utilise une boucle.',
			'Au plus 8 blocs.',
			'Sans les blocs : « répéter … fois », « afficher ».'
		]);
		expect(
			exigencesEnPhrases({
				boucle: false,
				condition: false,
				fonction: false,
				blocsMax: null,
				blocsInterdits: []
			})
		).toEqual([]);
		expect(
			exigencesEnPhrases({
				boucle: false,
				condition: false,
				fonction: true,
				blocsMax: null,
				blocsInterdits: []
			})
		).toEqual(['Définis une fonction et sers-t’en.']);
	});
});
