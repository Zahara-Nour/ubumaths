import { describe, expect, it } from 'vitest';
import {
	estOuverte,
	libreOuverte,
	lireReussies,
	noterReussie,
	type Stockage
} from './progression.ts';

function faux(initial: Record<string, string> = {}): Stockage {
	const garde = new Map(Object.entries(initial));
	return { getItem: (c) => garde.get(c) ?? null, setItem: (c, v) => void garde.set(c, v) };
}

describe('avancement des Péages', () => {
	it('réussir une grille ouvre la suivante, dans sa campagne seulement', () => {
		const s = faux();
		noterReussie(s, 'peages', 1);
		expect(estOuverte(lireReussies(s, 'peages'), 2)).toBe(true);
		expect(estOuverte(lireReussies(s, 'peages'), 3)).toBe(false);
		expect(estOuverte(lireReussies(s, 'ecluses'), 1)).toBe(true);
		expect(estOuverte(lireReussies(s, 'ecluses'), 2)).toBe(false);
	});

	it('la dernière ouvre la grille libre', () => {
		const s = faux();
		expect(libreOuverte(noterReussie(s, 'ecluses', 8), 'ecluses')).toBe(false);
		expect(libreOuverte(noterReussie(s, 'ecluses', 9), 'ecluses')).toBe(true);
		expect(libreOuverte(noterReussie(s, 'peages', 9), 'peages')).toBe(false);
	});

	it('valeur trafiquée ou stockage refusé : rien ne casse', () => {
		const cle = 'chiphre:peages:ecluses';
		expect([...lireReussies(faux({ [cle]: '[1, 10, "2", 1.5]' }), 'ecluses')]).toEqual([1]);
		expect(lireReussies(faux({ [cle]: '{' }), 'ecluses').size).toBe(0);
		expect(lireReussies(null, 'peages').size).toBe(0);
		const refuse: Stockage = {
			getItem: () => null,
			setItem: () => {
				throw new Error('plein');
			}
		};
		expect([...noterReussie(refuse, 'peages', 1)]).toEqual([1]);
	});
});
