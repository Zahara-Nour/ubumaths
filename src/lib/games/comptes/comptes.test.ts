import { describe, expect, it } from 'vitest';
import {
	NOMBRE_REGISTRES,
	REGISTRES,
	dateDuJour,
	graineDuJour,
	grilleDe,
	jugerComptes,
	valeurDe,
	type GrilleComptes,
	type Partie
} from './comptes.ts';
import { casesRayees } from '#lib/ubumark/utils/rayer-answer.ts';
import { colonnesSurTelephone } from '#lib/ubumark/utils/rayer-moteur.ts';

function solution(grille: GrilleComptes) {
	return casesRayees(grille.rayees);
}

describe('campagne', () => {
	it('15 registres, chacun avec une grille', () => {
		expect(NOMBRE_REGISTRES).toBe(15);
		for (const r of REGISTRES) {
			expect(
				grilleDe({ kind: 'registre', numero: r.numero }),
				`registre ${r.numero}`
			).not.toBeNull();
		}
	});

	it('un registre donne toujours la même grille', () => {
		const a = grilleDe({ kind: 'registre', numero: 7 });
		const b = grilleDe({ kind: 'registre', numero: 7 });
		expect(a).toEqual(b);
	});

	it('les paliers : 3 × 3, 4 × 4, 5 × 5 de 1 à 20, décimaux, relatifs', () => {
		const forme = (n: number) => {
			const g = grilleDe({ kind: 'registre', numero: n });
			return g && { lignes: g.valeurs.length, colonnes: g.valeurs[0].length, echelle: g.echelle };
		};
		expect(forme(1)).toEqual({ lignes: 3, colonnes: 3, echelle: 1 });
		expect(forme(4)).toEqual({ lignes: 4, colonnes: 4, echelle: 1 });
		expect(forme(7)).toEqual({ lignes: 5, colonnes: 5, echelle: 1 });
		expect(forme(10)).toEqual({ lignes: 4, colonnes: 4, echelle: 10 });
		expect(forme(13)).toEqual({ lignes: 5, colonnes: 5, echelle: 1 });
		const relatifs = grilleDe({ kind: 'registre', numero: 13 });
		expect(relatifs?.valeurs.flat().some((v) => v < 0)).toBe(true);
	});

	it('toutes les grilles tiennent sur un téléphone', () => {
		for (const r of REGISTRES) {
			expect(r.colonnes).toBeLessThanOrEqual(colonnesSurTelephone(r.nombres, r.colonnes, r.lignes));
		}
	});

	it('registre inconnu : pas de grille, valeur 0', () => {
		expect(grilleDe({ kind: 'registre', numero: 0 })).toBeNull();
		expect(grilleDe({ kind: 'registre', numero: 16 })).toBeNull();
		expect(valeurDe({ kind: 'registre', numero: 16 })).toBe(0);
	});

	it('valeurs pour la semaine : 1, 2, 4, 5, 6 par palier', () => {
		expect([1, 4, 7, 10, 13].map((numero) => valeurDe({ kind: 'registre', numero }))).toEqual([
			1, 2, 4, 5, 6
		]);
	});
});

describe('registre libre', () => {
	it('une graine, une grille 5 × 5 de relatifs, valeur 6', () => {
		const partie: Partie = { kind: 'libre', graine: 123456 };
		const g = grilleDe(partie);
		expect(g?.valeurs.length).toBe(5);
		expect(grilleDe(partie)).toEqual(g);
		expect(valeurDe(partie)).toBe(6);
	});

	it('graine hors bornes : pas de grille', () => {
		expect(grilleDe({ kind: 'libre', graine: 0 })).toBeNull();
		expect(grilleDe({ kind: 'libre', graine: 1.5 })).toBeNull();
		expect(grilleDe({ kind: 'libre', graine: 2 ** 31 })).toBeNull();
	});

	it('la plus grande graine admise donne une grille', () => {
		expect(grilleDe({ kind: 'libre', graine: 2_147_483_647 })).not.toBeNull();
	});
});

describe('Compte du jour', () => {
	it('la même grille pour une même date, une autre le lendemain', () => {
		const a = grilleDe({ kind: 'jour', date: '2026-12-19' });
		expect(a?.valeurs.length).toBe(5);
		expect(grilleDe({ kind: 'jour', date: '2026-12-19' })).toEqual(a);
		expect(grilleDe({ kind: 'jour', date: '2026-12-20' })).not.toEqual(a);
		expect(valeurDe({ kind: 'jour', date: '2026-12-19' })).toBe(4);
	});

	it('date impossible : pas de grille', () => {
		expect(graineDuJour('2026-02-30')).toBeNull();
		expect(graineDuJour('19/12/2026')).toBeNull();
		expect(grilleDe({ kind: 'jour', date: '2026-13-01' })).toBeNull();
	});

	it('la date du jour est celle de Paris', () => {
		// 23 h 30 UTC le 31 décembre = 0 h 30 le 1er janvier à Paris
		expect(dateDuJour(new Date('2026-12-31T23:30:00Z'))).toBe('2027-01-01');
		expect(dateDuJour(new Date('2026-07-14T21:30:00Z'))).toBe('2026-07-14');
		expect(dateDuJour(new Date('2026-07-14T22:30:00Z'))).toBe('2026-07-15');
		// Changements d'heure : 29 mars et 25 octobre 2026
		expect(dateDuJour(new Date('2026-03-28T23:30:00Z'))).toBe('2026-03-29');
		expect(dateDuJour(new Date('2026-03-29T21:30:00Z'))).toBe('2026-03-29');
		expect(dateDuJour(new Date('2026-03-29T22:30:00Z'))).toBe('2026-03-30');
		expect(dateDuJour(new Date('2026-10-24T22:30:00Z'))).toBe('2026-10-25');
		expect(dateDuJour(new Date('2026-10-25T22:30:00Z'))).toBe('2026-10-25');
		expect(dateDuJour(new Date('2026-10-25T23:30:00Z'))).toBe('2026-10-26');
	});
});

describe('juge', () => {
	const grille = grilleDe({ kind: 'registre', numero: 4 }) as GrilleComptes;

	it('la solution est juste', () => {
		expect(jugerComptes(grille, solution(grille)).juste).toBe(true);
	});

	it('rien de rayé : faux', () => {
		expect(jugerComptes(grille, []).juste).toBe(false);
	});

	it('une case de moins : faux, avec le message du bloc', () => {
		const verdict = jugerComptes(grille, solution(grille).slice(1));
		expect(verdict.juste).toBe(false);
		expect(verdict.message).toMatch(/ne donnen?t pas (son|leur) total/);
	});

	it('une case hors de la grille : faux', () => {
		expect(jugerComptes(grille, [...solution(grille), { ligne: 9, col: 1 }]).juste).toBe(false);
	});
});
