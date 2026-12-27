import { describe, expect, it } from 'vitest';
import {
	CAMPAGNES,
	NOMBRE_GRILLES,
	estApprentissage,
	grilleDe,
	jugerPeages,
	valeurDe,
	type Campagne,
	type GrillePeages,
	type Partie
} from './peages.ts';
import { codeCase, estControle, rangDeCase } from '#lib/ubumark/utils/traverser-moteur.ts';

const grilles = (campagne: Campagne): Partie[] =>
	Array.from({ length: NOMBRE_GRILLES[campagne] }, (_, i) => ({
		kind: 'grille',
		campagne,
		numero: i + 1
	}));
const tirer = (p: Partie) => grilleDe(p) as GrillePeages;

describe('campagnes des Péages', () => {
	it('12 Péages et 9 Écluses, toutes tirées, toutes différentes', () => {
		expect(NOMBRE_GRILLES).toEqual({ peages: 12, ecluses: 9 });
		const codes = CAMPAGNES.flatMap(grilles).map((p) => {
			const g = tirer(p);
			expect(g).not.toBeNull();
			return [g.depart, g.cible, ...g.cases.map(codeCase)].join(' ');
		});
		expect(new Set(codes).size).toBe(21);
	});

	it('tailles et contrôles validés par David (Q20)', () => {
		const taille = (p: Partie) => `${tirer(p).colonnes}x${tirer(p).lignes}`;
		expect(grilles('peages').map(taille)).toEqual(
			'3x3 3x3 4x3 4x3 4x3 4x4 3x3 4x3 4x3 4x3 4x4 4x4'.split(' ')
		);
		expect(grilles('ecluses').map(taille)).toEqual(
			'3x3 3x3 3x3 4x3 4x3 4x3 4x3 4x4 4x4'.split(' ')
		);
		const controles = (c: Campagne) =>
			grilles(c).map((p) => tirer(p).cases.find(estControle)?.kind ?? null);
		const sans = [null, null, null];
		const comparer = ['comparer', 'comparer', 'comparer'];
		expect(controles('peages')).toEqual([...sans, ...comparer, ...sans, ...comparer]);
		expect(new Set(controles('ecluses'))).toEqual(new Set(['distance']));
	});

	it('le bon chemin de chaque grille passe chez le juge', () => {
		for (const p of CAMPAGNES.flatMap(grilles)) {
			expect(jugerPeages(tirer(p), tirer(p).chemin)).toEqual({ juste: true });
		}
	});

	it('apprentissage : les deux premières de chaque campagne, sans valeur', () => {
		for (const p of CAMPAGNES.flatMap(grilles)) {
			const debut = p.kind === 'grille' && p.numero <= 2;
			expect(estApprentissage(p)).toBe(debut);
			expect(valeurDe(p) === 0).toBe(debut);
		}
	});

	it('valeurs validées par David (Q19, Q20)', () => {
		expect(grilles('peages').map(valeurDe)).toEqual([0, 0, 1, 2, 2, 2, 3, 3, 3, 4, 4, 4]);
		expect(grilles('ecluses').map(valeurDe)).toEqual([0, 0, 4, 4, 4, 6, 6, 6, 6]);
		expect(valeurDe({ kind: 'libre', campagne: 'peages', graine: 5 })).toBe(4);
		expect(valeurDe({ kind: 'libre', campagne: 'ecluses', graine: 5 })).toBe(6);
		expect(valeurDe({ kind: 'jour', campagne: 'peages', date: '2026-12-27' })).toBe(4);
		expect(valeurDe({ kind: 'jour', campagne: 'ecluses', date: '2026-12-27' })).toBe(4);
	});
});

describe('grilles du jour et grille libre', () => {
	it('un an de grilles du jour : toutes tirées, 4 × 3, la même à chaque tirage', () => {
		for (let j = 0; j < 366; j++) {
			const date = new Date(Date.UTC(2027, 0, 1 + j)).toISOString().slice(0, 10);
			for (const campagne of CAMPAGNES) {
				const g = tirer({ kind: 'jour', campagne, date });
				expect(g).toMatchObject({ colonnes: 4, lignes: 3 });
			}
		}
		const p: Partie = { kind: 'jour', campagne: 'ecluses', date: '2027-03-01' };
		expect(grilleDe(p)).toEqual(grilleDe(p));
	});

	it('parties inconnues : null', () => {
		expect(grilleDe({ kind: 'grille', campagne: 'ecluses', numero: 10 })).toBeNull();
		expect(grilleDe({ kind: 'jour', campagne: 'peages', date: '2026-02-30' })).toBeNull();
		expect(grilleDe({ kind: 'libre', campagne: 'peages', graine: 0 })).toBeNull();
	});
});

describe('le juge', () => {
	it('un chemin faux : le message du bloc et la case où il casse', () => {
		const g = tirer({ kind: 'grille', campagne: 'peages', numero: 1 });
		const direct = [
			{ ligne: 1, col: 1 },
			{ ligne: 1, col: 2 },
			{ ligne: 1, col: 3 },
			{ ligne: 2, col: 3 },
			{ ligne: 3, col: 3 }
		];
		const v = jugerPeages(g, direct);
		expect(v.juste).toBe(g.chemin.every((c, i) => rangDeCase(c, 3) === rangDeCase(direct[i], 3)));
		if (!v.juste) expect(v.message).toMatch(/^Tu sors avec/);
	});
});
