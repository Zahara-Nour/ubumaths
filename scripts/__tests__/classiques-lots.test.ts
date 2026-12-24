/**
 * `pnpm classiques` : réserver un chapitre et ouvrir sa session
 * =============================================================
 *
 * La lecture du tableau, le choix et la réservation sont ceux de `scripts/lots/tableau.ts`,
 * éprouvés aussi par `outils.test.ts`. Gardé ici : trois sessions au plus, un chapitre dont la
 * liste n'est pas validée ne part pas.
 */

import { describe, expect, it } from 'vitest';
import {
	MAX_EN_COURS,
	choisir,
	commandeDeSession,
	lireLots,
	messageDeCommit,
	reserver
} from '../classiques/logique.ts';

function fichier(lignes: string[]): string {
	return [
		'---',
		'status: 51 chapitres ; aucun en cours',
		'---',
		'| Lot | Niveau | Chapitre | Pris par | Notes |',
		'| --- | --- | --- | --- | --- |',
		...lignes
	].join('\n');
}

describe('pnpm classiques', () => {
	it('trois sessions à la fois au plus (David, 2026-12-24)', () => {
		expect(MAX_EN_COURS).toBe(3);
		const lots = lireLots(
			fichier([
				'| `a` | 1_SPE | A | classiques-a (2026-12-25) |  |',
				'| `b` | 1_SPE | B |  | attend la liste de 1re spé |',
				'| `c` | 1_SPE | C |  |  |',
				'| `d` | 1_SPE | D |  |  |',
				'| `e` | 1_SPE | E |  |  |'
			])
		);
		const { pris, refus } = choisir(lots, []);
		expect(pris.map((l) => l.nom)).toEqual(['c', 'd']);
		expect(refus).toEqual([{ nom: 'b', raison: 'attend : attend la liste de 1re spé' }]);
		expect(choisir(lots, ['b']).pris).toEqual([]);
	});

	it('réserve au nom du chantier et le dit dans le commit', () => {
		const texte = fichier(['| `1spe-derivation` | 1_SPE | Dérivation |  |  |']);
		const lots = lireLots(texte);
		const apres = reserver(texte, lots, '2026-12-25');
		expect(lireLots(apres)[0].prisPar).toBe('classiques-1spe-derivation (2026-12-25)');
		expect(apres).toContain('status: 51 chapitres ; en cours : 1spe-derivation');
		expect(messageDeCommit(lots)).toBe('docs(wip): classiques-lots, lot 1spe-derivation pris');
	});

	it('refuse la réservation d’un autre chantier dans « Pris par »', () => {
		expect(() => lireLots(fichier(['| `a` | 1_SPE | A | outil-a (2026-12-25) |  |']))).toThrow(
			/illisible/
		);
	});

	it('la session commence par la skill, sur le chapitre', () => {
		expect(commandeDeSession('1spe-derivation', '/d/u', '/d/wt')).toContain(
			"exec claude '/classiques-chapitre 1spe-derivation' -n 'classiques-1spe-derivation'"
		);
	});
});
