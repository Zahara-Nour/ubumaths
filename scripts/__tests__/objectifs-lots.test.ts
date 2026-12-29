/**
 * `pnpm objectifs` : réserver le prochain chapitre d'un niveau et ouvrir sa session
 * =================================================================================
 *
 * La lecture du tableau et la réservation sont celles de `scripts/lots/tableau.ts`. Gardé ici : le
 * choix par niveau, la limite commune à tous les niveaux.
 */

import { describe, expect, it } from 'vitest';
import {
	choisir,
	commandeDeSession,
	lireLots,
	messageDeCommit,
	parseArgs,
	reserver
} from '../objectifs/logique.ts';

function fichier(lignes: string[]): string {
	return [
		'---',
		'status: 111 chapitres ; aucun en cours',
		'---',
		'| Lot | Niveau | Chapitre | Pris par | Notes |',
		'| --- | --- | --- | --- | --- |',
		...lignes
	].join('\n');
}

const ANNEE = [
	'| `1spe-second-degre` | 1_SPE | A | fait (#4739, 2026-12-27) |  |',
	'| `1spe-suites` | 1_SPE | B |  |  |',
	'| `1spe-derivation` | 1_SPE | C |  |  |',
	'| `1spe-trigonometrie` | 1_SPE | D |  |  |',
	'| `1spe-produit-scalaire` | 1_SPE | E |  |  |',
	'| `1spe-exponentielle` | 1_SPE | H |  |  |',
	'| `1spe-variables-aleatoires` | 1_SPE | I |  |  |',
	'| `1spe-geometrie-reperee` | 1_SPE | J |  |  |',
	'| `4e-relatifs` | 4 | F |  |  |'
];
const noms = (texte: string, ...args: string[]) =>
	choisir(lireLots(texte), parseArgs(args)).pris.map((l) => l.nom);

describe('choix par niveau', () => {
	it('reserver <niveau> : le prochain chapitre libre, un seul', () => {
		expect(noms(fichier(ANNEE), 'reserver', '1spe')).toEqual(['1spe-suites']);
		expect(noms(fichier(ANNEE), 'reserver', '4e')).toEqual(['4e-relatifs']);
	});

	it('deux sessions à la suite prennent deux chapitres différents', () => {
		const lots = lireLots(fichier(ANNEE));
		const { pris } = choisir(lots, parseArgs(['reserver', '1spe']));
		const apres = reserver(fichier(ANNEE), pris, '2026-12-28');
		expect(noms(apres, 'reserver', '1spe')).toEqual(['1spe-derivation']);
	});

	it('lancer <niveau> : six chapitres au plus (David, 2026-12-29), sans déborder sur un autre niveau', () => {
		expect(noms(fichier(ANNEE), 'lancer', '1spe')).toEqual([
			'1spe-suites',
			'1spe-derivation',
			'1spe-trigonometrie',
			'1spe-produit-scalaire',
			'1spe-exponentielle',
			'1spe-variables-aleatoires'
		]);
		expect(noms(fichier(ANNEE), 'lancer', '4e')).toEqual(['4e-relatifs']);
	});

	it('la limite compte les sessions des autres niveaux', () => {
		const pris = (n: number) =>
			fichier([
				...ANNEE,
				...Array.from(
					{ length: n },
					(_, i) => `| \`3e-c${i}\` | 3 | G | objectifs-3e-c${i} (2026-12-28) |  |`
				)
			]);
		expect(noms(pris(5), 'lancer', '1spe')).toEqual(['1spe-suites']);
		const plein = choisir(lireLots(pris(6)), parseArgs(['reserver', '1spe']));
		expect(plein.pris).toEqual([]);
		expect(plein.refus[0].raison).toContain('6 en cours (3e-c0');
	});

	it('dit quand un niveau est fini', () => {
		const { pris, refus } = choisir(lireLots(fichier([ANNEE[0]])), parseArgs(['lancer', '1spe']));
		expect(pris).toEqual([]);
		expect(refus).toEqual([{ nom: '1spe', raison: 'plus aucun chapitre libre' }]);
	});

	it('un chapitre nommé : pris, ou refusé avec la raison, jamais remplacé', () => {
		expect(noms(fichier(ANNEE), 'lancer', '1spe-derivation', '4e-relatifs')).toEqual([
			'1spe-derivation',
			'4e-relatifs'
		]);
		const fait = choisir(lireLots(fichier(ANNEE)), parseArgs(['reserver', '1spe-second-degre']));
		expect(fait.pris).toEqual([]);
		expect(fait.refus[0].raison).toContain('déjà fait');
	});
});

describe('parseArgs', () => {
	it('un niveau seul montre ce niveau', () => {
		expect(parseArgs(['1spe'])).toEqual({ action: 'liste', niveau: '1spe' });
		expect(parseArgs([])).toEqual({ action: 'liste' });
	});
	it('refuse lancer sans rien, deux niveaux, ou un niveau avec un lot', () => {
		expect(() => parseArgs(['lancer'])).toThrow(/niveau ou des lots/);
		expect(() => parseArgs(['lancer', '1spe', '4e'])).toThrow(/Un seul niveau/);
		expect(() => parseArgs(['lancer', '1spe', '4e-relatifs'])).toThrow(/Un seul niveau/);
	});
});

it('refuse un lot dont le niveau est inconnu', () => {
	expect(() => lireLots(fichier(['| `cm2-aires` | CM2 | A |  |  |']))).toThrow(/niveau inconnu/);
});

it('la session commence par la skill, sur le chapitre', () => {
	expect(commandeDeSession('1spe-derivation', '/d/u', '/d/wt')).toContain(
		"exec claude '/objectifs-chapitre 1spe-derivation' -n 'objectifs-1spe-derivation'"
	);
	expect(messageDeCommit(lireLots(fichier([ANNEE[1]])))).toBe(
		'docs(wip): objectifs-lots, lot 1spe-suites pris'
	);
});
