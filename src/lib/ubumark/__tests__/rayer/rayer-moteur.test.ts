/**
 * Bloc ```rayer : nombres, tirage de la grille, solution unique (chantier `comptes-mere-ubu`)
 */

import { describe, it, expect } from 'vitest';
import {
	compterSolutions,
	ecrireValeur,
	lireNombres,
	plusLongTexte,
	tirerGrille
} from '#lib/ubumark/utils/rayer-moteur.ts';
import { RAYER_MAX, RAYER_MIN, type Nombres } from '#lib/ubumark/types/rayer.ts';

const ENTIERS: Nombres = { kind: 'entiers', min: 1, max: 9, echelle: 1 };
const RELATIFS: Nombres = { kind: 'relatifs', min: -9, max: 9, echelle: 1 };
const DECIMAUX: Nombres = { kind: 'decimaux', min: 1, max: 99, echelle: 10 };

describe('lireNombres', () => {
	it('les trois sortes, bornes par défaut', () => {
		expect(lireNombres('entiers')).toEqual({ ok: true, nombres: ENTIERS });
		expect(lireNombres('relatifs')).toEqual({ ok: true, nombres: RELATIFS });
		expect(lireNombres('décimaux')).toEqual({ ok: true, nombres: DECIMAUX });
		expect(lireNombres('decimaux')).toEqual({ ok: true, nombres: DECIMAUX });
	});

	it('bornes au choix ; signe moins des deux sortes ; virgule ou point', () => {
		expect(lireNombres('entiers de 10 à 30')).toEqual({
			ok: true,
			nombres: { kind: 'entiers', min: 10, max: 30, echelle: 1 }
		});
		expect(lireNombres('relatifs de -9 à 9')).toEqual({ ok: true, nombres: RELATIFS });
		expect(lireNombres('Relatifs de −12 a 5')).toEqual({
			ok: true,
			nombres: { kind: 'relatifs', min: -12, max: 5, echelle: 1 }
		});
		expect(lireNombres('décimaux de 0,5 à 4.5')).toEqual({
			ok: true,
			nombres: { kind: 'decimaux', min: 5, max: 45, echelle: 10 }
		});
	});

	it('refuse une sorte inconnue, des bornes à l’envers, hors limites ou trop proches', () => {
		expect(lireNombres('fractions')).toMatchObject({ ok: false, message: /inconnu/ });
		expect(lireNombres('entiers de 9 à 1')).toMatchObject({ ok: false, message: /à l’envers/ });
		expect(lireNombres('entiers de 0 à 9')).toMatchObject({ ok: false, message: /de 1 à 99/ });
		expect(lireNombres('entiers de 1 à 120')).toMatchObject({ ok: false, message: /de 1 à 99/ });
		expect(lireNombres('entiers de 2,5 à 9')).toMatchObject({ ok: false, message: /entiers/ });
		expect(lireNombres('relatifs de 1 à 9')).toMatchObject({
			ok: false,
			message: /un nombre négatif et un nombre positif/
		});
		expect(lireNombres('relatifs de -100 à 9')).toMatchObject({ ok: false, message: /-99 à 99/ });
		expect(lireNombres('décimaux de 0,25 à 3')).toMatchObject({
			ok: false,
			message: /un chiffre après la virgule/
		});
		expect(lireNombres('décimaux de 0 à 3')).toMatchObject({ ok: false, message: /0,1 à 99,9/ });
		expect(lireNombres('entiers de 1 à 4')).toMatchObject({
			ok: false,
			message: /au moins 5 nombres/
		});
		// −2 à 2 : 4 nombres (0 n'est jamais tiré)
		expect(lireNombres('relatifs de -2 à 2')).toMatchObject({
			ok: false,
			message: /au moins 5 nombres/
		});
	});
});

describe('ecrireValeur', () => {
	it('signe moins typographique, virgule, sans « ,0 »', () => {
		expect(ecrireValeur(7, 1)).toBe('7');
		expect(ecrireValeur(-3, 1)).toBe('−3');
		expect(ecrireValeur(45, 10)).toBe('4,5');
		expect(ecrireValeur(120, 10)).toBe('12');
		expect(ecrireValeur(-5, 10)).toBe('−0,5');
	});
});

describe('compterSolutions', () => {
	it('compte les façons de rayer, jusqu’à la limite', () => {
		const valeurs = [
			[1, 2],
			[2, 1]
		];
		// Rien de rayé
		expect(compterSolutions(valeurs, [3, 3], [3, 3])).toBe(1);
		// Les deux 1 gardés, les deux 2 rayés
		expect(compterSolutions(valeurs, [1, 1], [1, 1])).toBe(1);
		// Les deux 2 gardés
		expect(compterSolutions(valeurs, [2, 2], [2, 2])).toBe(1);
		const carres = [
			[1, 1],
			[1, 1]
		];
		// Que des 1, un seul par ligne et par colonne : les deux diagonales
		expect(compterSolutions(carres, [1, 1], [1, 1])).toBe(2);
		expect(compterSolutions(carres, [1, 1], [1, 1], 5)).toBe(2);
	});

	it('une ligne toute rayée compte si son total est 0', () => {
		const valeurs = [
			[3, -3],
			[2, 5]
		];
		// Ligne 1 de total 0 : garder 3 et −3, ou tout rayer ; les colonnes tranchent
		expect(compterSolutions(valeurs, [0, 7], [5, 2])).toBe(1);
		expect(compterSolutions(valeurs, [0, 7], [2, 5])).toBe(1);
	});
});

describe('tirerGrille', () => {
	const sortes: Nombres[] = [
		ENTIERS,
		RELATIFS,
		DECIMAUX,
		{ kind: 'entiers', min: 1, max: 5, echelle: 1 },
		{ kind: 'relatifs', min: -3, max: 3, echelle: 1 },
		{ kind: 'decimaux', min: 1, max: 9, echelle: 10 }
	];

	it('même graine, même grille ; autre graine, autre grille', () => {
		const a = tirerGrille(4, 4, RELATIFS, 12);
		expect(tirerGrille(4, 4, RELATIFS, 12)).toEqual(a);
		expect(tirerGrille(4, 4, RELATIFS, 13)).not.toEqual(a);
	});

	it('toutes tailles, toutes sortes : solution unique, entre un quart et la moitié à rayer', () => {
		for (let colonnes = RAYER_MIN; colonnes <= RAYER_MAX; colonnes++) {
			for (let lignes = RAYER_MIN; lignes <= RAYER_MAX; lignes++) {
				for (const nombres of sortes) {
					for (let graine = 0; graine < 5; graine++) {
						const g = tirerGrille(colonnes, lignes, nombres, graine);
						expect(g, `${colonnes}x${lignes} ${nombres.kind} ${graine}`).not.toBeNull();
						if (g === null) continue;
						const { valeurs, rayees, totauxLignes, totauxColonnes } = g;
						expect(valeurs).toHaveLength(lignes);
						const toutes = valeurs.flat();
						expect(toutes).toHaveLength(colonnes * lignes);
						// Jamais 0 ; dans les bornes ; décimaux jamais entiers
						for (const v of toutes) {
							expect(v).not.toBe(0);
							expect(v).toBeGreaterThanOrEqual(nombres.min);
							expect(v).toBeLessThanOrEqual(nombres.max);
							if (nombres.echelle === 10) expect(v % 10).not.toBe(0);
						}
						const n = rayees.flat().filter(Boolean).length;
						expect(n).toBeGreaterThanOrEqual(Math.ceil((colonnes * lignes) / 4));
						expect(n).toBeLessThanOrEqual(Math.floor((colonnes * lignes) / 2));
						// Chaque ligne et chaque colonne garde au moins une case
						rayees.forEach((ligne) => expect(ligne.some((r) => !r)).toBe(true));
						for (let c = 0; c < colonnes; c++) {
							expect(rayees.some((ligne) => !ligne[c])).toBe(true);
						}
						// Les totaux sont ceux de la solution
						valeurs.forEach((ligne, l) =>
							expect(ligne.reduce((s, v, c) => s + (rayees[l][c] ? 0 : v), 0)).toBe(totauxLignes[l])
						);
						for (let c = 0; c < colonnes; c++) {
							expect(valeurs.reduce((s, ligne, l) => s + (rayees[l][c] ? 0 : ligne[c]), 0)).toBe(
								totauxColonnes[c]
							);
						}
						expect(compterSolutions(valeurs, totauxLignes, totauxColonnes)).toBe(1);
					}
				}
			}
		}
	});
});

describe('plusLongTexte', () => {
	it('le plus long des nombres et des totaux possibles, écrit comme dans la grille', () => {
		expect(plusLongTexte(ENTIERS, 6, 6)).toBe('54');
		expect(plusLongTexte(RELATIFS, 6, 4)).toBe('−54');
		expect(plusLongTexte(DECIMAUX, 4, 3)).toBe('39,6');
		expect(plusLongTexte({ kind: 'entiers', min: 10, max: 99, echelle: 1 }, 5, 3)).toBe('495');
	});
});

describe('tirerGrille : tirage figé (« golden »)', () => {
	// Seule la graine est gardée dans l'énoncé d'une instance ; le juge lit la grille écrite dans la
	// réponse attendue. Si ce test rougit, le tirage a changé : les copies existantes montreraient
	// une autre grille que celle du juge. Ne pas « mettre à jour les valeurs » sans le décider.
	const rayees = (g: { rayees: boolean[][] }) =>
		g.rayees.map((ligne) => ligne.map((r) => (r ? 'x' : '.')).join('')).join('/');

	it('entiers, 4 × 3, graine 101', () => {
		const g = tirerGrille(4, 3, ENTIERS, 101)!;
		expect(g.valeurs).toEqual([
			[2, 7, 5, 6],
			[4, 7, 6, 9],
			[3, 1, 4, 8]
		]);
		expect(rayees(g)).toBe('..x./x.x./...x');
	});

	it('relatifs, 3 × 3, graine 202', () => {
		const g = tirerGrille(3, 3, RELATIFS, 202)!;
		expect(g.valeurs).toEqual([
			[-7, 9, -6],
			[-1, -3, -4],
			[-1, -3, -5]
		]);
		expect(rayees(g)).toBe('x../x../.x.');
	});

	it('décimaux, 4 × 4, graine 303', () => {
		const g = tirerGrille(4, 4, DECIMAUX, 303)!;
		expect(g.valeurs).toEqual([
			[93, 81, 35, 52],
			[36, 66, 32, 36],
			[17, 46, 58, 49],
			[66, 49, 23, 93]
		]);
		expect(rayees(g)).toBe('.x.x/..../..x./.x..');
	});
});
