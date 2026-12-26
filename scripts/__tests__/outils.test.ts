/**
 * `pnpm outils` : réserver les lots d'outils manquants et ouvrir leurs sessions
 * ============================================================================
 *
 * Gardé ici :
 * - seules les lignes du tableau dont la 1re cellule est un nom de lot sont lues ;
 * - au plus MAX_EN_COURS lots en cours, un seul lot mathAST ;
 * - un lot nommé pris, en cours, fait ou qui attend est refusé, jamais remplacé ;
 * - sans nom : les premiers lots libres dans l'ordre du fichier ;
 * - la réservation remplit « Pris par » et la ligne `status:`, rien d'autre ;
 * - la commande de session ne laisse rien interpréter au shell ;
 * - un outil du § 1 d'outils-manquants.md qu'aucun lot ne cite prend un lot neuf,
 *   nommé par son numéro, après le dernier lot ; un outil déjà cité n'en prend pas.
 */

import { describe, expect, it } from 'vitest';
import {
	MAX_EN_COURS,
	OutilsError,
	choisir,
	commandeDeSession,
	lireLots,
	lireOutilsAFaire,
	messageDeCommit,
	outilsSansLot,
	parseArgs,
	rangerOutils,
	reserver
} from '../outils/logique';

function fichier(lignes: string[]): string {
	return [
		'---',
		'title: Lots',
		'status: lots écrits le 2026-11-28 ; aucun en cours',
		'---',
		'',
		'| Lot | Outils | Module | Pris par | Notes |',
		'| --- | --- | --- | --- | --- |',
		...lignes
	].join('\n');
}

const LIBRES = fichier([
	'| `a` | 1 | figure |  |  |',
	'| `b` | 2 | mathAST (équivalence) |  |  |',
	'| `c` | 3 | mathAST |  |  |',
	'| `d` | 4 | bloc |  | attend la fin de x |',
	'| `e` | 5 | bloc |  |  |',
	'| `f` | 6 | bloc |  |  |',
	'| `g` | 7 | bloc |  |  |',
	'| `h` | 8 | bloc |  |  |'
]);

describe('lireLots', () => {
	it('lit les lots, leur état, mathAST et « attend »', () => {
		const lots = lireLots(
			fichier([
				'| `a` | 1 | figure |  |  |',
				'| `b` | 2 | mathAST | outil-b (2026-11-28) |  |',
				'| `c` | 3 | bloc | fait (#12, 2026-11-29) | attend la PR 12 |',
				'| `d` | 4 | bloc |  | n’attend rien |'
			])
		);
		expect(lots.map((l) => [l.nom, l.etat, l.mathast])).toEqual([
			['a', 'libre', false],
			['b', 'en-cours', true],
			['c', 'fait', false],
			['d', 'libre', false]
		]);
		expect(lots[2].attend).toBe(true);
		expect(lots[3].attend).toBe(false);
	});

	it("ignore l'en-tête et le séparateur", () => {
		expect(lireLots(LIBRES)).toHaveLength(8);
	});

	it('une ligne de lot mal formée est une erreur, jamais un lot perdu en silence', () => {
		expect(() => lireLots(fichier(['| `a` | 1 | x \\| y |  |  |']))).toThrow(/6 cellules/);
		expect(() => lireLots(fichier(['| `a` | 1 | x | abandonné |  |']))).toThrow(/illisible/);
	});

	it('un fichier sans lot est une erreur', () => {
		expect(() => lireLots('rien')).toThrow(OutilsError);
	});
});

describe('choisir', () => {
	it('dix lots en cours au plus (David, 2026-11-30)', () => {
		expect(MAX_EN_COURS).toBe(10);
	});

	it(`sans nom : les premiers libres, ${MAX_EN_COURS} au plus, un seul mathAST, sans « attend »`, () => {
		// a, b (mathAST), c (second mathAST), d (attend), puis assez de lots pour dépasser la limite
		const blocs = Array.from({ length: MAX_EN_COURS }, (_, i) => `l${i}`);
		const lots = lireLots(
			fichier([
				'| `a` | 1 | figure |  |  |',
				'| `b` | 2 | mathAST (équivalence) |  |  |',
				'| `c` | 3 | mathAST |  |  |',
				'| `d` | 4 | bloc |  | attend la fin de x |',
				...blocs.map((nom, i) => `| \`${nom}\` | ${i + 5} | bloc |  |  |`)
			])
		);
		const { pris, refus } = choisir(lots, []);
		expect(pris.map((l) => l.nom)).toEqual(['a', 'b', ...blocs.slice(0, MAX_EN_COURS - 2)]);
		expect(refus.map((r) => r.nom)).toEqual(['c', 'd']);
	});

	it('compte les lots déjà en cours', () => {
		const enCours = Array.from(
			{ length: MAX_EN_COURS - 1 },
			(_, i) => `| \`c${i}\` | ${i} | x | outil-c${i} (2026-11-28) |  |`
		);
		const lots = lireLots(
			fichier([...enCours, '| `e` | 90 | x |  |  |', '| `f` | 91 | x |  |  |'])
		);
		expect(choisir(lots, []).pris.map((l) => l.nom)).toEqual(['e']);
	});

	it('un mathAST en cours bloque les autres', () => {
		const lots = lireLots(
			fichier(['| `a` | 1 | mathAST | outil-a (2026-11-28) |  |', '| `b` | 2 | mathAST |  |  |'])
		);
		expect(choisir(lots, ['b']).refus).toEqual([
			{ nom: 'b', raison: 'un autre lot mathAST est en cours' }
		]);
	});

	it('un lot nommé refusé ne se remplace pas', () => {
		const { pris, refus } = choisir(lireLots(LIBRES), ['d', 'zz', 'e']);
		expect(pris.map((l) => l.nom)).toEqual(['e']);
		expect(refus.map((r) => r.nom)).toEqual(['d', 'zz']);
	});
});

describe('reserver', () => {
	it('remplit « Pris par » et la ligne status:', () => {
		const lots = lireLots(LIBRES);
		const apres = reserver(LIBRES, [lots[0], lots[4]], '2026-11-30');
		const relus = lireLots(apres);
		expect(relus[0].prisPar).toBe('outil-a (2026-11-30)');
		expect(relus[4].prisPar).toBe('outil-e (2026-11-30)');
		expect(relus.filter((l) => l.etat === 'en-cours')).toHaveLength(2);
		expect(apres).toContain('status: lots écrits le 2026-11-28 ; en cours : a, e');
		expect(relus[3].notes).toBe('attend la fin de x');
	});

	it('message de commit', () => {
		const lots = lireLots(LIBRES);
		expect(messageDeCommit([lots[0]])).toBe('docs(wip): outils-lots, lot a pris');
		expect(messageDeCommit([lots[0], lots[1]])).toBe('docs(wip): outils-lots, lots a, b pris');
	});
});

const MANQUANTS = [
	'# Outils manquants',
	'',
	'## 1. À faire',
	'',
	'| #   | Outil / geste | Points | Où | État |',
	'| --- | --- | --- | --- | --- |',
	'| 3 | Déjà dans le lot c | — | x | à faire |',
	'| 121 | Ranger une série en **Préparation** (Tle spé) | — | x | à faire (2026-12-12) |',
	'| 121 | doublon | — | x | à faire |',
	'| 122 | écarté | — | x | non prévu |',
	'',
	'## 2. Transformations géométriques',
	'',
	'| 9 | hors du § 1 | — | x | à faire |'
].join('\n');

describe('outils sans lot', () => {
	it('lit seulement les lignes numérotées du § 1', () => {
		expect(lireOutilsAFaire(MANQUANTS).map((o) => o.numero)).toEqual(['3', '121']);
	});

	it('garde les outils qu’aucun lot ne cite, « 63, puis 59 » compris', () => {
		const lots = lireLots(fichier(['| `a` | 63, puis 3 | figure |  |  |']));
		expect(outilsSansLot(lireOutilsAFaire(MANQUANTS), lots).map((o) => o.numero)).toEqual(['121']);
	});

	it('range chaque outil sans lot dans un lot neuf libre, après le dernier lot', () => {
		const texte = fichier(['| `a` | 1 | figure | fait (#1, 2026-11-28) |  |']) + '\n\nFin.';
		const outils = outilsSansLot(lireOutilsAFaire(MANQUANTS), lireLots(texte));
		const apres = rangerOutils(texte, outils, '2026-12-12');
		const lots = lireLots(apres);
		expect(lots.map((l) => [l.nom, l.outils, l.etat, l.attend])).toEqual([
			['a', '1', 'fait', false],
			['3', '3', 'libre', false],
			['121', '121', 'libre', false]
		]);
		expect(lots[2].notes).toContain('rangé par `pnpm outils` le 2026-12-12');
		expect(lots[2].notes).toContain('Ranger une série en **Préparation** (Tle spé)');
		expect(apres.endsWith('\n\nFin.')).toBe(true);
		expect(choisir(lots, ['121']).pris.map((l) => l.nom)).toEqual(['121']);
	});

	it('ne touche à rien quand tout outil a son lot', () => {
		const texte = fichier(['| `a` | 3, 121 | figure |  |  |']);
		expect(outilsSansLot(lireOutilsAFaire(MANQUANTS), lireLots(texte))).toEqual([]);
		expect(rangerOutils(texte, [], '2026-12-12')).toBe(texte);
	});

	it('refuse un lot neuf dont le nom existe déjà', () => {
		const texte = fichier(['| `121` | 7 | figure |  |  |']);
		expect(() => rangerOutils(texte, [{ numero: '121', description: 'x' }], '2026-12-12')).toThrow(
			OutilsError
		);
	});

	it('dit dans le commit les lots ajoutés et les lots pris', () => {
		const lots = lireLots(fichier(['| `121` | 121 | x |  |  |']));
		expect(messageDeCommit(lots, [{ numero: '121', description: 'x' }])).toBe(
			'docs(wip): outils-lots, lot 121 ajouté, lot 121 pris'
		);
		expect(messageDeCommit([], [{ numero: '121', description: 'x' }])).toBe(
			'docs(wip): outils-lots, lot 121 ajouté'
		);
	});
});

describe('parseArgs', () => {
	it('liste, lancer, reserver', () => {
		expect(parseArgs([])).toEqual({ action: 'liste' });
		expect(parseArgs(['lancer', 'a', 'b', '--essai'])).toEqual({
			action: 'lancer',
			lots: ['a', 'b'],
			essai: true
		});
		expect(parseArgs(['reserver', 'a'])).toEqual({ action: 'reserver', lot: 'a', essai: false });
	});

	it('refuse le reste', () => {
		expect(() => parseArgs(['lancer', 'A;rm'])).toThrow(/invalide/);
		expect(() => parseArgs(['reserver'])).toThrow(/un seul lot/);
		expect(() => parseArgs(['lancer', '--force'])).toThrow(/inconnue/);
		expect(() => parseArgs(['partir'])).toThrow(/inconnu/);
		expect(() => parseArgs(['lancer', 'a', 'a'])).toThrow(/deux fois/);
	});
});

describe('commandeDeSession', () => {
	it('installe dans le worktree, lance Claude depuis le dépôt principal, chemins cités', () => {
		expect(commandeDeSession('equerre-uni', "/d/ubu's", '/d/wt')).toBe(
			"cd '/d/wt' && pnpm install --prefer-offline && cd '/d/ubu'\\''s' && " +
				"exec claude '/prendre-outil equerre-uni' -n 'outil-equerre-uni' --remote-control 'outil-equerre-uni'; " +
				"echo '⛔ lancement de outil-equerre-uni raté'; exec zsh -l"
		);
	});
});
