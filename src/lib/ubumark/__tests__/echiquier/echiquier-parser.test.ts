/**
 * Bloc ```echiquier — parseur (outil n° 67, chantier `outil-echiquier`)
 */

import { describe, it, expect } from 'vitest';
import {
	findEchiquiersAConstruire,
	parseEchiquierContent,
	choixEcrits,
	trierChoix
} from '../../parser/echiquier-parser';
import { parseMarkdown } from '../../parser/markdown-parser';

const POMMES = [
	'lignes: prix unitaire ; masse totale ; prix total',
	'colonnes: pommes',
	'cases: 3 €/kg ; 5 kg ; ?',
	'autres lignes: nombre de fruits ; durée',
	'autres colonnes: oranges ; total',
	'construire: oui'
];

const erreurs = (...body: string[]) =>
	parseEchiquierContent(body.join('\n')).errors.map((e) => e.message);

describe('parseEchiquierContent — nominal', () => {
	it('lit lignes, colonnes, cases et les choix triés', () => {
		const node = parseEchiquierContent(POMMES.join('\n'));
		expect(node.errors).toEqual([]);
		expect(node.spec).toEqual({
			lignes: ['prix unitaire', 'masse totale', 'prix total'],
			colonnes: ['pommes'],
			cases: [['3 €/kg'], ['5 kg'], ['?']],
			choixLignes: ['durée', 'masse totale', 'nombre de fruits', 'prix total', 'prix unitaire'],
			choixColonnes: ['oranges', 'pommes', 'total'],
			donnees: ['?', '3 €/kg', '5 kg'],
			construire: true,
			griser: false,
			lignesGrises: [],
			colonnesGrises: [],
			solution: false,
			masque: false
		});
	});

	it('plusieurs colonnes : `|` sépare les cases, une case vide reste vide', () => {
		const node = parseEchiquierContent(
			[
				'lignes: masse ; prix',
				'colonnes: livre ; trousse ; total',
				'cases: 450 g | 120 g | ? ; 12 € | | '
			].join('\n')
		);
		expect(node.errors).toEqual([]);
		expect(node.spec?.cases).toEqual([
			['450 g', '120 g', '?'],
			['12 €', '', '']
		]);
		expect(node.spec?.construire).toBe(false);
		expect(node.spec?.donnees).toEqual(['?', '12 €', '120 g', '450 g']);
	});

	it('`donnees:` sans accent et `case:` lus', () => {
		const node = parseEchiquierContent(
			[
				'case: 2',
				'choix lignes: masse ; prix',
				'choix colonnes: pommes',
				'donnees: 5 kg ; ?',
				'construire: oui'
			].join('\n')
		);
		expect(node.errors).toEqual([]);
		expect(node.caseIndex).toBe(2);
		expect(node.spec?.masque).toBe(true);
		expect(node.spec?.lignes).toEqual([]);
		expect(node.spec?.donnees).toEqual(['?', '5 kg']);
	});

	it('choixEcrits redonne un énoncé masqué lisible, mêmes choix', () => {
		const spec = parseEchiquierContent(POMMES.join('\n')).spec!;
		const masque = parseEchiquierContent([...choixEcrits(spec), 'construire: oui'].join('\n'));
		expect(masque.errors).toEqual([]);
		expect(masque.spec?.choixLignes).toEqual(spec.choixLignes);
		expect(masque.spec?.choixColonnes).toEqual(spec.choixColonnes);
		expect(masque.spec?.donnees).toEqual(spec.donnees);
	});

	it('trierChoix : ordre alphabétique, doublons retirés sans la casse', () => {
		expect(trierChoix(['total', 'Pommes', 'pommes', 'école'])).toEqual([
			'école',
			'Pommes',
			'total'
		]);
	});
});

describe('parseEchiquierContent — erreurs d’auteur', () => {
	it('clé manquante', () => {
		expect(erreurs('lignes: masse', 'colonnes: pommes').join(' ')).toMatch(
			/il manque la ligne cases:/
		);
	});

	it('trop de lignes', () => {
		expect(
			erreurs('lignes: a ; b ; c ; d ; e ; f', 'colonnes: x', 'cases: 1 ; 2 ; 3 ; 4 ; 5 ; 6').join(
				' '
			)
		).toMatch(/5 lignes au plus/);
	});

	it('cases qui ne tombent pas juste', () => {
		expect(erreurs('lignes: a ; b', 'colonnes: x', 'cases: 1').join(' ')).toMatch(
			/2 lignes attendues/
		);
		expect(erreurs('lignes: a', 'colonnes: x ; y', 'cases: 1').join(' ')).toMatch(
			/2 cases attendues/
		);
	});

	it('un « autre » en-tête déjà attendu', () => {
		expect(
			erreurs('lignes: masse', 'colonnes: x', 'cases: 1', 'autres lignes: Masse').join(' ')
		).toMatch(/« Masse » est déjà une ligne/);
	});

	it('en-tête en double, vide, trop long', () => {
		expect(erreurs('lignes: a ; a', 'colonnes: x', 'cases: 1 ; 2').join(' ')).toMatch(
			/écrit deux fois/
		);
		expect(erreurs('lignes: a ; ', 'colonnes: x', 'cases: 1 ; 2').join(' ')).toMatch(
			/en-tête vide/
		);
		expect(erreurs(`lignes: ${'a'.repeat(41)}`, 'colonnes: x', 'cases: 1').join(' ')).toMatch(
			/trop long/
		);
	});

	it('aucune donnée', () => {
		expect(erreurs('lignes: a', 'colonnes: x', 'cases: ').join(' ')).toMatch(/aucune donnée/);
	});

	it('énoncé masqué mêlé au tableau attendu', () => {
		expect(
			erreurs(
				'lignes: a',
				'choix lignes: a',
				'choix colonnes: x',
				'données: 1',
				'construire: oui'
			).join(' ')
		).toMatch(/ne se mêle pas/);
	});

	it('énoncé masqué : 8 en-têtes proposés au plus, comme le bloc complet', () => {
		const neuf = Array.from({ length: 9 }, (_, i) => `g${i}`).join(' ; ');
		expect(
			erreurs(`choix lignes: ${neuf}`, 'choix colonnes: x', 'données: 1', 'construire: oui').join(
				' '
			)
		).toMatch(/8 en-têtes proposés au plus \(choix lignes:\)/);
	});

	it('clé inconnue, clé en double', () => {
		expect(erreurs('lignes: a', 'colonnes: x', 'cases: 1', 'colorier: a').join(' ')).toMatch(
			/clé « colorier » inconnue/
		);
		expect(erreurs('lignes: a', 'lignes: b', 'colonnes: x', 'cases: 1').join(' ')).toMatch(
			/déjà donnée ligne 1/
		);
	});
});

describe('findEchiquiersAConstruire', () => {
	it('un bloc avec `construire: oui` seulement', () => {
		const md = [
			'```echiquier',
			...POMMES,
			'```',
			'',
			'```echiquier',
			'lignes: a',
			'colonnes: x',
			'cases: 1',
			'```'
		].join('\n');
		const found = findEchiquiersAConstruire(md);
		expect(found).toHaveLength(1);
		expect(found[0]).toMatchObject({ startIndex: 0, closed: true, nested: false });
	});
});

describe('parseMarkdown', () => {
	it('un bloc ```echiquier devient un nœud echiquier', () => {
		const doc = parseMarkdown(['Énoncé.', '', '```echiquier', ...POMMES, '```'].join('\n'));
		const node = doc.children.find((n) => n.type === 'echiquier');
		expect(node?.type).toBe('echiquier');
	});

	it('bloc non fermé : en erreur', () => {
		const doc = parseMarkdown(['```echiquier', 'lignes: a', 'colonnes: x', 'cases: 1'].join('\n'));
		const node = doc.children.find((n) => n.type === 'echiquier');
		expect(node && 'errors' in node ? node.errors.map((e) => e.message).join(' ') : '').toMatch(
			/bloc non fermé/
		);
	});
});
