import { describe, expect, it } from 'vitest';
import {
	AVANCEMENT_VIDE,
	CLE_PROGRESSION,
	avancer,
	estOuverte,
	garderAvancement,
	lireAvancement,
	type Stockage
} from './progression.ts';

function faux(initial: string | null = null): Stockage & { valeur: () => string | null } {
	let v = initial;
	return {
		getItem: () => v,
		setItem: (_cle, nouvelle) => {
			v = nouvelle;
		},
		valeur: () => v
	};
}

describe('avancement des Épures', () => {
	it('rien de gardé : seule l’épure 1 est ouverte', () => {
		const a = lireAvancement(faux());
		expect(estOuverte(a, 1)).toBe(true);
		expect(estOuverte(a, 2)).toBe(false);
	});

	it('gagnée : la suivante s’ouvre, pas celle d’après', () => {
		const a = avancer(AVANCEMENT_VIDE, 1, 'gagnee');
		expect(a.gagnees.has(1)).toBe(true);
		expect(estOuverte(a, 2)).toBe(true);
		expect(estOuverte(a, 3)).toBe(false);
	});

	it('juste mais trop longue : pas gagnée, la suivante s’ouvre quand même', () => {
		const a = avancer(AVANCEMENT_VIDE, 1, 'trop_longue');
		expect(a.gagnees.size).toBe(0);
		expect(estOuverte(a, 2)).toBe(true);
	});

	it('fausse : rien ne change', () => {
		expect(avancer(AVANCEMENT_VIDE, 1, 'fausse')).toBe(AVANCEMENT_VIDE);
	});

	it('gagnée puis rejouée trop longue : elle reste gagnée', () => {
		const a = avancer(avancer(AVANCEMENT_VIDE, 1, 'gagnee'), 1, 'trop_longue');
		expect([...a.gagnees]).toEqual([1]);
		expect(a.justes.size).toBe(0);
	});

	it('trop longue puis gagnée : elle passe aux gagnées', () => {
		const a = avancer(avancer(AVANCEMENT_VIDE, 1, 'trop_longue'), 1, 'gagnee');
		expect([...a.gagnees]).toEqual([1]);
		expect(a.justes.size).toBe(0);
	});

	it('épures indisponibles : elles ne bloquent pas la suivante', () => {
		const a = avancer(AVANCEMENT_VIDE, 1, 'gagnee');
		expect(estOuverte(a, 4, new Set([2, 3]))).toBe(true);
		expect(estOuverte(AVANCEMENT_VIDE, 4, new Set([2, 3]))).toBe(false);
		expect(estOuverte(AVANCEMENT_VIDE, 3, new Set([1, 2]))).toBe(true);
	});

	it('écrit puis relu ; valeur trafiquée : seuls les numéros valides restent', () => {
		const s = faux();
		garderAvancement(s, { gagnees: new Set([3, 1]), justes: new Set([2]) });
		expect(s.valeur()).toBe('{"gagnees":[1,3],"justes":[2]}');
		expect(lireAvancement(s)).toEqual({ gagnees: new Set([1, 3]), justes: new Set([2]) });
		expect(lireAvancement(faux('{"gagnees":[0,2,21,"3",1.5],"justes":7}'))).toEqual({
			gagnees: new Set([2]),
			justes: new Set()
		});
		for (const illisible of ['pas du json', '[1,2]', '3', 'null']) {
			expect(lireAvancement(faux(illisible)).gagnees.size).toBe(0);
		}
	});

	it('stockage refusé ou absent : rien ne casse', () => {
		const refuse: Stockage = {
			getItem: () => {
				throw new Error('refusé');
			},
			setItem: () => {
				throw new Error('plein');
			}
		};
		expect(lireAvancement(refuse).gagnees.size).toBe(0);
		expect(() => garderAvancement(refuse, AVANCEMENT_VIDE)).not.toThrow();
		expect(lireAvancement(null).gagnees.size).toBe(0);
		expect(CLE_PROGRESSION).toContain('epures');
	});
});
