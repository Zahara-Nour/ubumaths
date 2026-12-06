/**
 * `probabilités:` pour une loi donnée par un tableau (K12c du chantier
 * calculatrice, phase 0 validée par David le 2026-12-06) : le bloc ```loi
 * calcule lui-même P(X ⩾ 2), somme exacte des probabilités des valeurs voulues,
 * écrite comme E(X) (`P(X ⩾ 2) = 1/2 = 0,5`). Un seul calcul : fiches, Atelier,
 * `pnpm math` et calculatrice passent par lui.
 */

import { describe, expect, it } from 'vitest';
import { parseStatChartContent } from '../../parser/stat-chart-parser';
import { buildStatChartScene, type LawScene } from '../../utils/stat-chart-scene';

// Constantes

const LAW = 'X = 0 ; 1 ; 2 ; 3\nP = 0,1 ; 0,4 ; 0,3 ; 0,2';
const TABLE_FORMS =
	'probabilités : pour une loi donnée par un tableau, écrire P(X = a), P(X ⩽ a), P(X ⩾ a) ou P(a ⩽ X ⩽ b)';

// Fonctions

function lawOf(source: string, locale: 'fr' | 'en' = 'fr'): LawScene {
	const node = parseStatChartContent('loi', source);
	if (node.spec === null) throw new Error(`erreurs inattendues : ${JSON.stringify(node.errors)}`);
	return buildStatChartScene(node.spec, { locale }) as LawScene;
}

function linesOf(queries: string, law = LAW): string[] {
	return lawOf(`${law}\nprobabilités: ${queries}`).indicators;
}

function errorOf(source: string): string {
	const node = parseStatChartContent('loi', source);
	expect(node.spec, 'le bloc devait être en erreur').toBeNull();
	return node.errors[0].message;
}

describe('probabilités d’une loi donnée par un tableau — nominal', () => {
	it.each([
		['P(X ⩾ 2)', 'P(X ⩾ 2) = 1/2 = 0,5'],
		['P(X >= 2)', 'P(X ⩾ 2) = 1/2 = 0,5'],
		['P(X = 1)', 'P(X = 1) = 2/5 = 0,4'],
		['P(X < 2)', 'P(X < 2) = 1/2 = 0,5'],
		['P(X > 0)', 'P(X > 0) = 9/10 = 0,9'],
		['P(X ⩽ 1)', 'P(X ⩽ 1) = 1/2 = 0,5'],
		['P(1 ⩽ X ⩽ 2)', 'P(1 ⩽ X ⩽ 2) = 7/10 = 0,7'],
		['P(0 < X < 3)', 'P(0 < X < 3) = 7/10 = 0,7'],
		['P(X ⩽ 1,5)', 'P(X ⩽ 1,5) = 1/2 = 0,5']
	])('%s → %s', (query, line) => {
		expect(linesOf(query)).toEqual([line]);
	});

	it('plusieurs probabilités, après E(X), dans l’ordre écrit', () => {
		const scene = lawOf(`${LAW}\nindicateurs: espérance\nprobabilités: P(X ⩾ 2) ; P(X = 1)`);
		expect(scene.indicators).toEqual([
			'E(X) = 8/5 = 1,6',
			'P(X ⩾ 2) = 1/2 = 0,5',
			'P(X = 1) = 2/5 = 0,4'
		]);
		// Les valeurs sans arrondi, ligne pour ligne (la calculatrice les écrit à 7 chiffres)
		expect(scene.indicatorValues).toEqual([
			{ fraction: '8/5', float: 1.6 },
			{ fraction: '1/2', float: 0.5 },
			{ fraction: '2/5', float: 0.4 }
		]);
	});

	it('des fractions et un négatif : `≈` quand le décimal ne tombe pas juste', () => {
		const law = 'X = -1 ; 1\nP = 1/3 ; 2/3';
		expect(linesOf('P(X > 0)', law)).toEqual(['P(X > 0) = 2/3 ≈ 0,67']);
		expect(linesOf('P(X ⩽ -1)', law)).toEqual(['P(X ⩽ −1) = 1/3 ≈ 0,33']);
	});

	it('en anglais : le point décimal', () => {
		expect(lawOf(`${LAW}\nprobabilités: P(X ⩾ 2)`, 'en').indicators).toEqual([
			'P(X ⩾ 2) = 1/2 = 0.5'
		]);
	});
});

describe('probabilités d’une loi donnée par un tableau — limites', () => {
	it('une valeur hors du tableau : 0', () => {
		expect(linesOf('P(X = 5)')).toEqual(['P(X = 5) = 0']);
		expect(linesOf('P(X = 0,5)')).toEqual(['P(X = 0,5) = 0']);
	});

	it('un événement qui prend tout : 1', () => {
		expect(linesOf('P(X ⩾ 0)')).toEqual(['P(X ⩾ 0) = 1']);
		expect(linesOf('P(-5 ⩽ X ⩽ 10)')).toEqual(['P(−5 ⩽ X ⩽ 10) = 1']);
	});

	// Revue de L1e : l'arrondi des grands dénominateurs vaut pour la loi d'une
	// somme calculée, jamais pour la loi écrite par l'auteur
	it('une loi d’auteur de dénominateur > 10 000 reste exacte', () => {
		const law = 'X = 0 ; 1\nP = 0,00001 ; 0,99999';
		expect(linesOf('P(X = 0)', law)).toEqual(['P(X = 0) = 1/100000 = 0,00001']);
	});
});

describe('probabilités d’une loi donnée par un tableau — erreurs', () => {
	it.each([['P(X > 1 | X > 0)'], ['P(|X - 1| ⩽ 1)'], ['P(2X ⩽ 3)']])(
		'%s : refus qui dit les formes prises en charge',
		(query) => {
			expect(errorOf(`${LAW}\nprobabilités: ${query}`)).toBe(`Ligne 3 : ${TABLE_FORMS}`);
		}
	);

	it('une autre variable', () => {
		expect(errorOf(`${LAW}\nprobabilités: P(Y = 1)`)).toBe(
			'Ligne 3 : probabilités : « P(Y = 1) » parle de Y, la variable est X'
		);
	});

	it('des bornes dans le désordre', () => {
		expect(errorOf(`${LAW}\nprobabilités: P(3 ⩽ X ⩽ 1)`)).toBe(
			'Ligne 3 : probabilités : « P(3 ⩽ X ⩽ 1) » : les bornes dans l’ordre (la plus petite d’abord)'
		);
	});

	it('une probabilité « ? » : rien ne se calcule', () => {
		expect(errorOf('X = 0 ; 1\nP = 1/2 ; ?\nprobabilités: P(X = 1)')).toBe(
			'Ligne 3 : probabilités impossibles avec une probabilité « ? » : sa valeur est inconnue'
		);
	});

	it('une borne en fraction : le dire (revue)', () => {
		expect(errorOf(`${LAW}\nprobabilités: P(X ⩽ 1/2)`)).toBe(
			'Ligne 3 : probabilités : « P(X ⩽ 1/2) » : écrire la borne en décimal (0,5), pas en fraction'
		);
	});

	it('une borne trop longue : refusée, jamais lue comme absente (revue)', () => {
		expect(errorOf(`${LAW}\nprobabilités: P(X = 99999999999999999999)`)).toBe(
			'Ligne 3 : probabilités : « P(X = 99999999999999999999) » : une borne a trop de chiffres'
		);
	});

	it('une ligne `probabilités:` vide avec « ? » : rien à refuser (revue)', () => {
		const node = parseStatChartContent('loi', 'X = 0 ; 1\nP = 1/2 ; ?\nprobabilités:');
		expect(node.errors[0]?.message ?? '').not.toContain('probabilités impossibles');
	});
});
