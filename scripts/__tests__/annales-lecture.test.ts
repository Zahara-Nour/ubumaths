/**
 * Annales du bac : lecture des fichiers et nœuds déduits des points (`scripts/annales/`).
 * Lit aussi les vraies annales de `data/annales-bac/` : un `.json` mal formé, un fichier
 * manquant ou deux titres identiques se voient ici, avant l'import.
 */
import { describe, it, expect } from 'vitest';
import { existsSync, readdirSync } from 'node:fs';
import { resolve } from 'node:path';
import { classementSchema, lireAnnales, lireBase } from '../annales/lecture';
import { cleSujet, noeudsDesPoints } from '../annales/import';

const RACINE = resolve(import.meta.dirname, '../../data/annales-bac');

describe('nom de fichier', () => {
	it('dit le sujet et le numéro', () => {
		expect(lireBase('2025-05-amerique-du-nord-j2-secours-ex3')).toEqual({
			sujet: { year: 2025, month: 5, centre: 'Amérique du Nord', day: 2, variant: 'secours' },
			numero: 3
		});
		expect(lireBase('2025-06-asie-j1-ex2').sujet.variant).toBeNull();
	});

	it('connaît le sujet dévoilé et le sujet zéro (ni centre ni jour)', () => {
		expect(lireBase('2024-06-metropole-j1-devoile-ex4')).toEqual({
			sujet: { year: 2024, month: 6, centre: 'Métropole', day: 1, variant: 'devoile' },
			numero: 4
		});
		expect(lireBase('2024-01-sujet-zero-ex8')).toEqual({
			sujet: { year: 2024, month: 1, centre: null, day: null, variant: 'sujet-zero' },
			numero: 8
		});
	});

	it('connaît la Suède', () => {
		expect(lireBase('2024-06-suede-j1-ex2').sujet.centre).toBe('Suède');
	});

	it('lit les groupes des centres étrangers comme une précision du sujet', () => {
		expect(lireBase('2023-03-centres-etrangers-j2-groupe-1-ex3')).toEqual({
			sujet: { year: 2023, month: 3, centre: 'Centres étrangers', day: 2, variant: 'groupe-1' },
			numero: 3
		});
		expect(lireBase('2023-03-centres-etrangers-j1-groupe-2-ex1').sujet.variant).toBe('groupe-2');
		expect(() => lireBase('2023-03-centres-etrangers-j1-groupe-3-ex1')).toThrow();
	});

	it('connaît La Réunion', () => {
		expect(lireBase('2023-03-reunion-j1-ex1').sujet.centre).toBe('La Réunion');
	});

	it('connaît les Antilles', () => {
		expect(lireBase('2026-06-antilles-j2-ex4').sujet.centre).toBe('Antilles');
	});

	it('distingue un sujet dévoilé du sujet du même jour', () => {
		const cle = (base: string) => cleSujet(lireBase(base).sujet);
		expect(cle('2024-06-metropole-j1-devoile-ex1')).not.toBe(cle('2024-06-metropole-j1-ex1'));
	});

	it('lit les sujets de 2021 sans centre (mars) ou sans jour (une seule épreuve)', () => {
		expect(lireBase('2021-03-j2-ex2')).toEqual({
			sujet: { year: 2021, month: 3, centre: null, day: 2, variant: null },
			numero: 2
		});
		expect(lireBase('2021-05-amerique-du-nord-ex4')).toEqual({
			sujet: { year: 2021, month: 5, centre: 'Amérique du Nord', day: null, variant: null },
			numero: 4
		});
		expect(lireBase('2021-06-polynesie-ex5').sujet).toMatchObject({ month: 6, day: null });
		expect(lireBase('2021-06-asie-j2-ex5').sujet).toMatchObject({ centre: 'Asie', day: 2 });
		expect(lireBase('2021-01-sujet-zero-ex1').sujet.variant).toBe('sujet-zero');
	});

	it.each([
		'2025-06-sujet-zero-j1-ex2',
		'2025-06-asie-ex2',
		'2025-03-j1-ex1',
		'2021-03-ex1',
		'2021-06-j1-ex1',
		'2021-06-asie-ex1',
		'2021-06-asie-j4-ex1',
		'2021-06-atlantide-ex1',
		'2025-06-atlantide-j1-ex1',
		'2025-06-asie-j4-ex1'
	])('refuse « %s »', (base) => expect(() => lireBase(base)).toThrow(base));
});

describe('classement', () => {
	const juste = {
		title: 'Un titre',
		category: 'application',
		format: 'classic',
		themes: ['suites'],
		points: ['TSPE-386'],
		tags: [],
		official: null,
		notes: []
	};
	it('accepte un classement complet', () => {
		expect(classementSchema.safeParse(juste).success).toBe(true);
	});
	it.each([
		['aucun point', { points: [] }],
		['un point en double', { points: ['TSPE-386', 'TSPE-386'] }],
		['un tag inconnu', { tags: ['scratch'] }],
		['un champ en trop', { source: 'x' }],
		['un titre de plus de 60 caractères', { title: 'x'.repeat(61) }]
	])('refuse %s', (_quoi, faux) => {
		expect(classementSchema.safeParse({ ...juste, ...faux }).success).toBe(false);
	});
});

describe('nœuds déduits des points', () => {
	const point = (code: string, nodeId: string, parentId: string | null = null) => ({
		id: code,
		code,
		nodeId,
		parentId
	});
	it('garde l’ordre des points, sans doublon', () => {
		expect(noeudsDesPoints([point('a', 'n2'), point('b', 'n1'), point('c', 'n2')])).toEqual([
			'n2',
			'n1'
		]);
	});
	it('n’ajoute pas une notion dont une sous-notion est posée, où qu’elle soit dans la liste', () => {
		expect(noeudsDesPoints([point('a', 'notion'), point('b', 'sous', 'notion')])).toEqual(['sous']);
	});
});

describe('annales du dépôt', () => {
	const annees = existsSync(RACINE) ? readdirSync(RACINE).filter((d) => /^\d{4}$/.test(d)) : [];
	it('au moins une année', () => expect(annees.length).toBeGreaterThan(0));
	it.each(annees)('%s : chaque annale a ses trois fichiers, bien formés', (annee) => {
		const annales = lireAnnales(resolve(RACINE, annee));
		expect(annales.length).toBeGreaterThan(0);
		for (const a of annales) expect(String(a.sujet.year)).toBe(annee);
	});
});
