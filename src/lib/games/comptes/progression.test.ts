import { describe, expect, it } from 'vitest';
import {
	CLE_PROGRESSION,
	estOuvert,
	libreOuvert,
	lireReussis,
	noterReussi,
	type Stockage
} from './progression.ts';

function faux(initial?: string): Stockage & { valeur: () => string | null } {
	let v: string | null = initial ?? null;
	return {
		getItem: () => v,
		setItem: (_cle: string, nouvelle: string) => {
			v = nouvelle;
		},
		valeur: () => v
	};
}

describe('avancement de la campagne', () => {
	it('rien de gardé : seul le registre 1 est ouvert', () => {
		const reussis = lireReussis(faux());
		expect(reussis.size).toBe(0);
		expect(estOuvert(reussis, 1)).toBe(true);
		expect(estOuvert(reussis, 2)).toBe(false);
		expect(libreOuvert(reussis)).toBe(false);
	});

	it('un registre réussi ouvre le suivant, et se garde', () => {
		const s = faux();
		noterReussi(s, 1);
		const reussis = lireReussis(s);
		expect(estOuvert(reussis, 2)).toBe(true);
		expect(estOuvert(reussis, 3)).toBe(false);
		expect(s.valeur()).toBe('[1]');
	});

	it('le registre 15 réussi ouvre le registre libre', () => {
		expect(libreOuvert(noterReussi(faux(), 15))).toBe(true);
	});

	it('valeur illisible ou trafiquée : seuls les numéros valides restent', () => {
		expect(lireReussis(faux('pas du json')).size).toBe(0);
		expect([...lireReussis(faux('[1, 2, 99, "3", 1.5, -1]'))]).toEqual([1, 2]);
		expect(lireReussis(faux('{"a":1}')).size).toBe(0);
	});

	it('stockage refusé : la partie continue', () => {
		const refuse: Stockage = {
			getItem: () => null,
			setItem: () => {
				throw new Error('QuotaExceededError');
			}
		};
		expect([...noterReussi(refuse, 1)]).toEqual([1]);
		expect(lireReussis(null).size).toBe(0);
	});

	it('une seule clé', () => {
		expect(CLE_PROGRESSION).toBe('chiphre:comptes-mere-ubu:registres');
	});
});
