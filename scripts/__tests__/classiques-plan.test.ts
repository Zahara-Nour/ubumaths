/**
 * Dossier d'un chapitre de grands classiques (`data/fiches/classiques-<lot>/`)
 * ===========================================================================
 *
 * Gardé ici, sans base :
 * - `chapitre.json` et les `plan.json` mal remplis sont refusés avec le nom du champ ;
 * - un exercice porte des points OU une note (hors programme), jamais les deux ni aucun ;
 * - un nœud, une section ou une clé de fonctions inconnus sont refusés ;
 * - une fiche peut manquer, pas les deux ; un titre ne sert qu'une fois ;
 * - niveaux : les points d'un grand classique tiennent dans le programme du niveau ou d'avant ;
 *   ceux de « Pour aller plus loin » en sortent ;
 * - le dossier du pilote (« Suites », 1re spé) se lit en entier.
 */

import { mkdirSync, mkdtempSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { afterEach, describe, expect, it } from 'vitest';
import {
	chargerChapitre,
	donneesExercice,
	niveauxDesPoints,
	refusDeNiveau,
	type Fiche
} from '../classiques/plan.ts';

const NOEUD = '11111111-1111-4111-8111-111111111111';
const dossiers: string[] = [];

afterEach(() => {
	for (const d of dossiers.splice(0)) rmSync(d, { recursive: true, force: true });
});

type Objet = Record<string, unknown>;

function exercice(cle: string, plus: Objet = {}): Objet {
	return {
		key: cle,
		section: 'S1',
		title: `Exercice ${cle}`,
		en_title: `Exercise ${cle}`,
		category: 'application',
		noeuds: ['suites'],
		themes: ['Suites'],
		points: ['1SPE-1'],
		...plus
	};
}

function plan(exercices: Objet[]): Objet {
	return {
		fiche: 'Suites · Grands classiques',
		fiche_en: 'Sequences · Great classics',
		sections: [{ id: 'S1', title: 'Compter', position: 1, en: 'Counting' }],
		exercises: exercices
	};
}

function creer(fiches: Record<string, Objet>, chapitre: Objet = {}, generic = ''): string {
	const racine = mkdtempSync(join(tmpdir(), 'classiques-'));
	dossiers.push(racine);
	writeFileSync(
		join(racine, 'chapitre.json'),
		JSON.stringify({
			grade: '1_SPE',
			noeuds: { suites: { id: NOEUD, nom: 'Suites géométriques' } },
			notions: ['suites'],
			deja_en_base: [],
			...chapitre
		})
	);
	for (const [nom, contenu] of Object.entries(fiches)) {
		writeFileSync(join(mkdirp(racine, nom), 'plan.json'), JSON.stringify(contenu));
		writeFileSync(join(racine, nom, 'generic.txt'), generic);
		for (const langue of ['md', 'sol', 'en', 'sol-en']) {
			const dossier = mkdirp(racine, nom, langue);
			for (const e of contenu.exercises as { key: string }[])
				writeFileSync(join(dossier, `${e.key}-guided.md`), `${langue} ${e.key}`);
		}
	}
	return racine;
}

function mkdirp(...morceaux: string[]): string {
	const chemin = join(...morceaux);
	mkdirSync(chemin, { recursive: true });
	return chemin;
}

describe('chargerChapitre', () => {
	it('lit les deux fiches, leur catégorie et leurs variantes', () => {
		const racine = creer({
			classiques: plan([exercice('C01')]),
			'plus-loin': plan([exercice('P01', { points: undefined, note: 'Programme de 2012' })])
		});
		writeFileSync(join(racine, 'classiques/md/C01-autonomous.md'), 'a');
		writeFileSync(join(racine, 'classiques/sol/C01-autonomous.md'), 'b');
		writeFileSync(join(racine, 'classiques/en/C01-autonomous.md'), 'c');
		writeFileSync(join(racine, 'classiques/sol-en/C01-autonomous.md'), 'd');
		const { fiches } = chargerChapitre(racine);
		expect(fiches.map((f) => f.categorie)).toEqual(['classics', 'going_further']);
		expect(fiches[0].exercices[0].variations.map((v) => v.label)).toEqual(['guided', 'autonomous']);
		expect(fiches[0].exercices[0].variations[0]).toMatchObject({
			statement_md: 'md C01',
			solution_md: 'sol C01',
			translations: { en: { statement_md: 'en C01', solution_md: 'sol-en C01' } }
		});
		expect(fiches[1].exercices[0].placement).toMatchObject({ note: 'Programme de 2012' });
	});

	it('accepte une seule fiche, refuse un dossier sans fiche', () => {
		expect(
			chargerChapitre(creer({ 'plus-loin': plan([exercice('P01', { explique: 'x' })]) })).fiches
		).toHaveLength(1);
		expect(() => chargerChapitre(creer({}))).toThrow(/aucune fiche/);
	});

	it.each([
		['points et note ensemble', { note: 'x' }, /C01.*points.*note/],
		['ni points ni note', { points: undefined }, /C01.*points.*note/],
		['aucun thème', { themes: [] }, /themes/],
		['clé en trop', { niveau: 'x' }, /niveau|Unrecognized/],
		['clé qui sort du dossier', { key: '../x' }, /key/],
		['nœud inconnu', { noeuds: ['autre'] }, /C01.*nœud « autre »/],
		['nœud en double', { noeuds: ['suites', 'suites'] }, /C01.*double/],
		['section inconnue', { section: 'S9' }, /C01.*section « S9 »/],
		['guillemet droit dans un titre', { title: 'Le "jeu"' }, /title/]
	])('refuse : %s', (_, plus, message) => {
		const racine = creer({ classiques: plan([exercice('C01')]) });
		writeFileSync(
			join(racine, 'classiques/plan.json'),
			JSON.stringify(plan([exercice('C01', plus)]))
		);
		expect(() => chargerChapitre(racine)).toThrow(message);
	});

	it('refuse un corrigé absent, une section vide, une notion inconnue', () => {
		const racine = creer({ classiques: plan([exercice('C01')]) });
		rmSync(join(racine, 'classiques/sol-en/C01-guided.md'));
		expect(() => chargerChapitre(racine)).toThrow(/sol-en\/C01-guided\.md/);

		const vide = plan([exercice('C01')]);
		(vide.sections as Objet[]).push({ id: 'S2', title: 'Vide', position: 2, en: 'Empty' });
		expect(() => chargerChapitre(creer({ classiques: vide }))).toThrow(/« Vide ».*sans exercice/);

		expect(() =>
			chargerChapitre(creer({ classiques: plan([exercice('C01')]) }, { notions: ['autre'] }))
		).toThrow(/notion « autre »/);
	});

	it('refuse une variante autonome écrite dans une seule langue', () => {
		const racine = creer({ classiques: plan([exercice('C01')]) });
		writeFileSync(join(racine, 'classiques/en/C01-autonomous.md'), 'c');
		expect(() => chargerChapitre(racine)).toThrow(/md\/C01-autonomous\.md/);
	});

	it('refuse deux exercices de même titre ou de même clé, fiches confondues', () => {
		const deux = (b: Objet) =>
			creer({
				classiques: plan([exercice('C01')]),
				'plus-loin': plan([exercice('P01', { explique: 'x', ...b })])
			});
		expect(() => chargerChapitre(deux({ title: 'Exercice C01' }))).toThrow(/Titre en double/);
		expect(() =>
			chargerChapitre(
				creer({
					classiques: plan([exercice('C01')]),
					'plus-loin': plan([exercice('c01', { explique: 'x' })])
				})
			)
		).toThrow(/Clé en double/);
	});

	it('lit les lettres déclarées comme fonctions, refuse une clé absente du plan', () => {
		const p = { classiques: plan([exercice('C01')]) };
		expect(chargerChapitre(creer(p, {}, 'C01: A, B')).fiches[0].exercices[0].lettres).toEqual([
			'A',
			'B'
		]);
		expect(() => chargerChapitre(creer(p, {}, 'C09: A'))).toThrow(/generic\.txt.*C09/);
	});

	// Règle de David (2026-12-24) : une fiche ne contient que ce qu'un élève du niveau peut faire seul
	it('« Pour aller plus loin » avec des points : dit quelle notion l’énoncé explique', () => {
		const lire = (plus: Objet) =>
			chargerChapitre(creer({ 'plus-loin': plan([exercice('P01', plus)]) }));
		expect(() => lire({})).toThrow(/P01.*explique/);
		expect(() => lire({ explique: ' ' })).toThrow(/explique/);
		expect(lire({ explique: 'la récurrence' }).fiches[0].exercices[0].placement).toEqual({
			points: ['1SPE-1'],
			explique: 'la récurrence'
		});
	});

	it('`explique` refusé ailleurs : grand classique, exercice hors programme', () => {
		expect(() =>
			chargerChapitre(creer({ classiques: plan([exercice('C01', { explique: 'x' })]) }))
		).toThrow(/C01.*explique/);
		const hors = exercice('P01', { points: undefined, note: 'n', explique: 'x' });
		expect(() => chargerChapitre(creer({ 'plus-loin': plan([hors]) }))).toThrow(/P01.*explique/);
	});

	it('lit le dossier du pilote : 10 grands classiques, 7 exercices plus loin', () => {
		const chapitre = chargerChapitre(
			join(import.meta.dirname, '../../data/fiches/classiques-1spe-suites')
		);
		expect(chapitre.fiches.map((f) => [f.titre, f.exercices.length])).toEqual([
			['Suites · Grands classiques', 10],
			['Suites · Pour aller plus loin', 7]
		]);
	});
});

/** 1re spé vient de 2de ; Tle spé vient de 1re spé */
const PREDECESSEURS = [
	{ grade: '2', previous_grade: '3' },
	{ grade: '1_SPE', previous_grade: '2' },
	{ grade: 'T_SPE', previous_grade: '1_SPE' },
	{ grade: 'T_COMP', previous_grade: '1_SPE' }
];

describe('niveaux', () => {
	it('niveau calculé : le plus tardif, plusieurs s’ils ne se suivent pas', () => {
		expect(niveauxDesPoints(['2', '1_SPE'], PREDECESSEURS)).toEqual(['1_SPE']);
		expect(niveauxDesPoints(['3', 'T_SPE'], PREDECESSEURS)).toEqual(['T_SPE']);
		expect(niveauxDesPoints(['T_COMP', 'T_SPE', '2'], PREDECESSEURS)).toEqual(['T_SPE', 'T_COMP']);
	});

	const refus = (categorie: Fiche['categorie'], points: string[]) =>
		refusDeNiveau(categorie, '1_SPE', points, PREDECESSEURS);

	it('un grand classique reste dans le programme du niveau ou d’avant', () => {
		expect(refus('classics', ['1_SPE', '2'])).toBeNull();
		expect(refus('classics', ['1_SPE', 'T_SPE'])).toMatch(/T_SPE.*dépasse/);
	});

	it('un exercice « Pour aller plus loin » rattaché à des points en sort', () => {
		expect(refus('going_further', ['1_SPE', 'T_SPE'])).toBeNull();
		expect(refus('going_further', ['1_SPE', '2'])).toMatch(/au programme/);
	});
});

describe('donneesExercice', () => {
	const lire = (dossier: string, plus: Objet) =>
		chargerChapitre(creer({ [dossier]: plan([exercice('P01', plus)]) }));

	it('grand classique : niveau calculé seul', () => {
		const c = lire('classiques', {});
		expect(donneesExercice(c, c.fiches[0].exercices[0])).toMatchObject({
			title: 'Exercice P01',
			translations: { en: { title: 'Exercise P01' } },
			extra_grades: [],
			off_programme: false,
			off_programme_note: null,
			tags: ['grand classique'],
			is_public: false
		});
	});

	it('année suivante, notion expliquée : « possible aussi » au niveau du chapitre', () => {
		const c = lire('plus-loin', { explique: 'la récurrence' });
		expect(donneesExercice(c, c.fiches[0].exercices[0])).toMatchObject({
			extra_grades: ['1_SPE'],
			off_programme: false,
			off_programme_note: null
		});
	});

	it('hors programme : niveau du chapitre choisi à la main, avec la note', () => {
		const c = lire('plus-loin', { points: undefined, note: 'Ancien programme' });
		expect(donneesExercice(c, c.fiches[0].exercices[0])).toMatchObject({
			extra_grades: ['1_SPE'],
			off_programme: true,
			off_programme_note: 'Ancien programme'
		});
	});
});
