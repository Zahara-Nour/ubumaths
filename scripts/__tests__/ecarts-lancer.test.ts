/**
 * `pnpm ecarts lancer` : ranger, réserver des lots d'écarts, ouvrir leurs sessions
 * ================================================================================
 *
 * Gardé ici (règles de la skill `prendre-lot`, décisions de David du 2026-12-05) :
 * - seules les lignes d'un tableau dont la 1re cellule est un nom de lot sont lues ;
 *   le tableau sous « Lots mathAST » donne des lots mathAST ;
 * - une note qui commence par « attend » fait sauter le lot (le mot plus loin dans
 *   la note ne compte pas) ; une note qui contient « mathAST » le fait compter comme
 *   lot mathAST ;
 * - au plus MAX_EN_COURS lots en cours, un seul lot mathAST ;
 * - `formatdate` n'est pris que lorsqu'aucun autre lot n'est en cours ou libre ;
 * - un lot nommé pris, fait ou qui attend est refusé, jamais remplacé ;
 * - écarts à ranger : ouverts au registre, cités nulle part dans la liste des lots ;
 * - la réservation remplit « Pris par » et la ligne `status:`, rien d'autre ;
 * - les commandes de session ne laissent rien interpréter au shell.
 */

import { describe, expect, it } from 'vitest';
import {
	LancerError,
	MAX_EN_COURS,
	choisir,
	commandeDeRangement,
	commandeDeSession,
	ecartsARanger,
	lireLots,
	messageDeCommit,
	parseArgs,
	reserver
} from '../ecarts/lancer/logique.ts';

function fichier(lots: string[], mathast: string[] = []): string {
	return [
		'---',
		'title: Écarts ouverts',
		'status: 1 lot en cours (b)',
		'---',
		'',
		'## Lots',
		'',
		'| Lot | Écarts | Pris par | Notes |',
		'| --- | --- | --- | --- |',
		...lots,
		'',
		'### Lots mathAST (un seul à la fois, dans cet ordre)',
		'',
		'| Lot | Écarts | Pris par | Notes |',
		'| --- | --- | --- | --- |',
		...mathast,
		'',
		'## Portés par un chantier',
		'',
		'| Écarts | Chantier | Où |',
		'| --- | --- | --- |',
		'| V194 | `registre-reference` | PR C10b |'
	].join('\n');
}

const NOMS = (lots: { nom: string }[]) => lots.map((l) => l.nom);

describe('lireLots', () => {
	it('lit les lots des deux tableaux, leur état, mathAST et « attend »', () => {
		const lots = lireLots(
			fichier(
				[
					'| `a` | V1 |  |  |',
					'| `b` | V2 | ecarts-b (2026-12-04) |  |',
					'| `c` | V3 | fait (#12, 2026-12-04) |  |',
					'| `d` | V4 |  | **attend la fin de C10b** |',
					'| `e` | V5 |  | V5 passe par mathAST : pas en même temps qu’un lot mathAST. |'
				],
				['| `mathast-x` | V6 |  |  |']
			)
		);
		expect(lots.map((l) => [l.nom, l.etat, l.mathast, l.attend])).toEqual([
			['a', 'libre', false, false],
			['b', 'en-cours', false, false],
			['c', 'fait', false, false],
			['d', 'libre', false, true],
			['e', 'libre', true, false],
			['mathast-x', 'libre', true, false]
		]);
	});

	it('« attend » ailleurs qu’en tête de la note ne retient pas le lot', () => {
		const lots = lireLots(
			fichier([
				'| `a` | V1 |  | `e2e/verifs/x.spec.ts` attend ce texte, à changer avec |',
				'| `b` | V2 |  | Solution de référence : valeur attendue lisible |',
				'| `c` | V3 |  | Attendu faux dans le corrigé |',
				'| `d` | V4 |  | Bandeau. D60 (hors lot) attend David |',
				'| `e` | V5 |  | Attend David : durée à fixer |',
				'| `f` | V6 |  | **Attendre** la fin de C10b |'
			])
		);
		expect(NOMS(lots.filter((l) => l.attend))).toEqual(['e', 'f']);
		expect(NOMS(choisir(lots, []).pris)).toEqual(['a', 'b', 'c', 'd']);
	});

	it('ignore les tableaux sans nom de lot (« Portés par un chantier »)', () => {
		expect(NOMS(lireLots(fichier(['| `a` | V1 |  |  |'])))).toEqual(['a']);
	});

	it('une barre échappée dans une note n’est pas un séparateur', () => {
		const texte = fichier([], ["| `mathast-y` | V204 |  | `g'(3)` sur \\|x − 2\\| refusé |"]);
		const [lot] = lireLots(texte);
		expect(lot.notes).toBe("`g'(3)` sur \\|x − 2\\| refusé");
		expect(reserver(texte, [lot], '2026-12-05')).toContain(
			"| `mathast-y` | V204 | ecarts-mathast-y (2026-12-05) | `g'(3)` sur \\|x − 2\\| refusé |"
		);
	});

	it('refuse un « Pris par » illisible et une ligne mal découpée', () => {
		expect(() => lireLots(fichier(['| `a` | V1 | quelqu’un |  |']))).toThrow(LancerError);
		expect(() => lireLots(fichier(['| `a` | V1 | | x | y |']))).toThrow(/5 cellules/);
	});
});

describe('ecartsARanger', () => {
	const registre = [
		'- V1 · bug visible · a · constat · preuve : à la main · à faire',
		'- ~~V2 · bug visible · a · constat~~ · clos le 2026-12-01',
		'- L10 · bug latent · b · constat · preuve : à la main · à faire',
		'- V12 bis · bug visible · c · constat · preuve : à la main · à faire',
		'- E100 · vérification à l’écran · d · constat · preuve : à la main · à faire'
	].join('\n');

	it('rend les écarts ouverts que la liste ne cite pas, sans confondre V1 et V12', () => {
		expect(ecartsARanger(registre, '| `a` | V12 bis, L10 |  |  |')).toEqual(['V1', 'E100']);
	});

	it('un écart cité n’importe où dans la liste est rangé', () => {
		expect(ecartsARanger(registre, 'V1 · L10 · V12 bis · E100 (attend David)')).toEqual([]);
	});

	it('ne prend pas E10 pour E100', () => {
		expect(ecartsARanger('- E100 · x · y · z · preuve : à la main · à faire', 'E10')).toEqual([
			'E100'
		]);
	});
});

describe('parseArgs', () => {
	it('lit les lots nommés et --essai', () => {
		expect(parseArgs(['lancer', 'a', '--essai', 'b'])).toEqual({
			action: 'lancer',
			lots: ['a', 'b'],
			essai: true
		});
	});

	it('refuse une option inconnue, un nom invalide, un doublon', () => {
		expect(() => parseArgs(['lancer', '--vite'])).toThrow(/Option inconnue/);
		expect(() => parseArgs(['lancer', 'A;rm'])).toThrow(/invalide/);
		expect(() => parseArgs(['lancer', 'a', 'a'])).toThrow(/deux fois/);
	});
});

describe('choisir', () => {
	it('sans nom : les premiers lots libres, jusqu’à MAX_EN_COURS en cours', () => {
		const lots = lireLots(
			fichier([
				'| `b` | V2 | ecarts-b (2026-12-04) |  |',
				'| `c` | V3 |  |  |',
				'| `d` | V4 |  | attend la fin de C10b |',
				'| `e` | V5 |  |  |',
				'| `f` | V6 |  |  |',
				'| `g` | V7 |  |  |'
			])
		);
		const { pris, refus } = choisir(lots, []);
		expect(MAX_EN_COURS).toBe(6);
		expect(NOMS(pris)).toEqual(['c', 'e', 'f', 'g']);
		expect(refus).toEqual([{ nom: 'd', raison: 'attend : attend la fin de C10b' }]);
	});

	it('un seul lot mathAST : celui des notes compte comme celui du tableau', () => {
		const lots = lireLots(
			fichier(
				['| `q` | V156 |  | V156 passe par mathAST |', '| `r` | V8 |  |  |'],
				['| `mathast-x` | V6 |  |  |']
			)
		);
		const { pris, refus } = choisir(lots, []);
		expect(NOMS(pris)).toEqual(['q', 'r']);
		expect(refus).toEqual([{ nom: 'mathast-x', raison: 'un autre lot mathAST est en cours' }]);
	});

	it('formatdate attend que tous les autres lots soient faits', () => {
		const avec = (autre: string) =>
			lireLots(fichier([autre, '| `formatdate` | M55 |  | seul, en dernier |']));
		expect(NOMS(choisir(avec('| `a` | V1 |  |  |'), []).pris)).toEqual(['a']);
		expect(NOMS(choisir(avec('| `a` | V1 | ecarts-a (2026-12-04) |  |'), []).pris)).toEqual([]);
		expect(NOMS(choisir(avec('| `a` | V1 |  | attend David |'), []).pris)).toEqual([]);
		expect(NOMS(choisir(avec('| `a` | V1 | fait (#1, 2026-12-01) |  |'), []).pris)).toEqual([
			'formatdate'
		]);
		expect(choisir(avec('| `a` | V1 |  |  |'), ['formatdate']).refus[0].raison).toMatch(
			/seul et en dernier/
		);
	});

	it('lots nommés : pris ou refusés avec la raison, jamais remplacés', () => {
		const lots = lireLots(
			fichier([
				'| `b` | V2 | ecarts-b (2026-12-04) |  |',
				'| `c` | V3 | fait (#3, 2026-12-04) |  |',
				'| `e` | V5 |  |  |'
			])
		);
		const { pris, refus } = choisir(lots, ['b', 'c', 'zz', 'e']);
		expect(NOMS(pris)).toEqual(['e']);
		expect(refus.map((r) => r.nom)).toEqual(['b', 'c', 'zz']);
		expect(refus[2].raison).toBe('lot inconnu');
	});

	it('six lots en cours : rien de plus (décision de David, 2026-12-05)', () => {
		const lots = lireLots(
			fichier([
				'| `a` | V1 | ecarts-a (2026-12-04) |  |',
				'| `b` | V2 | ecarts-b (2026-12-04) |  |',
				'| `c` | V3 | ecarts-c (2026-12-04) |  |',
				'| `d` | V4 | ecarts-d (2026-12-04) |  |',
				'| `e` | V5 | ecarts-e (2026-12-04) |  |',
				'| `f` | V6 | ecarts-f (2026-12-04) |  |',
				'| `g` | V7 |  |  |'
			])
		);
		expect(choisir(lots, []).pris).toEqual([]);
	});
});

describe('reserver', () => {
	it('remplit « Pris par » et la ligne status, rien d’autre', () => {
		const texte = fichier([
			'| `b` | V2 | ecarts-b (2026-12-04) |  |',
			'| `c` | V3 |  | une note |',
			'| `e` | V5 |  |  |'
		]);
		const lots = lireLots(texte);
		const apres = reserver(texte, [lots[1]], '2026-12-05');
		expect(apres).toContain('| `c` | V3 | ecarts-c (2026-12-05) | une note |');
		expect(apres).toContain('status: 2 lots en cours (b, c)');
		const avant = texte.split('\n');
		const diff = apres.split('\n').filter((l, i) => l !== avant[i]);
		expect(diff).toHaveLength(2);
	});

	it('message de commit au singulier et au pluriel', () => {
		const lots = lireLots(fichier(['| `a` | V1 |  |  |', '| `b` | V2 |  |  |']));
		expect(messageDeCommit([lots[0]])).toBe('docs(wip): ecarts-lots, lot a pris');
		expect(messageDeCommit(lots)).toBe('docs(wip): ecarts-lots, lots a, b pris');
	});
});

describe('commandes de session', () => {
	it('session de lot : dépendances dans le worktree, Claude depuis le dépôt principal', () => {
		const c = commandeDeSession('divers', '/d/ubumaths', '/d/ubumaths-wt-ecarts-divers');
		expect(c).toBe(
			"cd '/d/ubumaths-wt-ecarts-divers' && pnpm install --prefer-offline && cd '/d/ubumaths' && " +
				"exec claude '/prendre-lot divers' -n 'ecarts-divers' --remote-control 'ecarts-divers'" +
				"; echo '⛔ lancement de ecarts-divers raté'; exec zsh -l"
		);
	});

	it('session de rangement : /prendre-lot --ranger', () => {
		expect(commandeDeRangement('/d/ubumaths')).toContain(
			"exec claude '/prendre-lot --ranger' -n 'ecarts-rangement' --remote-control 'ecarts-rangement'"
		);
	});

	it('un chemin avec une apostrophe ne sort pas des guillemets', () => {
		expect(commandeDeSession('a', "/d/l'x", '/w')).toContain("cd '/d/l'\\''x'");
	});
});
