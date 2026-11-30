/**
 * Bloc ```tableur : le parseur (chantier `outil-formule-tableur`)
 */

import { describe, it, expect } from 'vitest';
import {
	findTableurBlocks,
	findTableursARemplir,
	hasTableurARemplir,
	parseTableurContent
} from '#lib/ubumark/parser/tableur-parser.ts';
import { parseMarkdown } from '#lib/ubumark/parser/index.ts';

const DOUBLE = [
	'  | A      | B',
	'1 | Nombre | Double',
	'2 | 7      | ?',
	'attendu B2: =A2*2'
].join('\n');

const erreurs = (source: string) => parseTableurContent(source).errors.map((e) => e.message);

describe('lecture', () => {
	it('lit les colonnes, les lignes, les cellules, la case et la formule', () => {
		const node = parseTableurContent(DOUBLE);
		expect(node.errors).toEqual([]);
		expect(node.spec).toEqual({
			colonnes: ['A', 'B'],
			lignes: [1, 2],
			cellules: { A1: 'Nombre', B1: 'Double', A2: '7' },
			cases: ['B2'],
			attendus: { B2: '=A2*2' },
			solution: false
		});
	});

	it('formule de l’auteur normalisée (minuscules, ×), cellules vides, | final', () => {
		const node = parseTableurContent(
			['| A | B | C |', '1 | 3 |  | ? |', 'attendu c1: =a1×2', 'solution: oui'].join('\n')
		);
		expect(node.errors).toEqual([]);
		expect(node.spec?.cellules).toEqual({ A1: '3' });
		expect(node.spec?.attendus).toEqual({ C1: '=A1*2' });
		expect(node.spec?.solution).toBe(true);
	});

	it('plusieurs cellules ?, ordre de lecture', () => {
		const node = parseTableurContent(
			['  | A | B | C', '1 | 5 | ? | ?', 'attendu C1: =B1*3', 'attendu B1: =A1+4'].join('\n')
		);
		expect(node.spec?.cases).toEqual(['B1', 'C1']);
	});

	it('énoncé masqué : attendu B2: ? → formule null, sans vérification', () => {
		const node = parseTableurContent(DOUBLE.replace('=A2*2', '?'));
		expect(node.errors).toEqual([]);
		expect(node.spec?.attendus).toEqual({ B2: null });
	});

	it('case: N posée par le générateur', () => {
		expect(parseTableurContent(`${DOUBLE}\ncase: 3`).caseIndex).toBe(3);
	});
});

describe('refus', () => {
	it('aucune cellule ?', () => {
		expect(erreurs('  | A | B\n1 | 7 | 14')).toEqual([
			'Ligne 1 : aucune cellule ? : mettre ? dans la cellule où l’élève tape sa formule'
		]);
	});

	it('cellule ? sans attendu, attendu sans cellule ?', () => {
		expect(erreurs('  | A | B\n1 | 7 | ?')[0]).toMatch(/il manque la ligne attendu B1:/);
		expect(erreurs(`${DOUBLE}\nattendu A2: =3`)[0]).toMatch(/A2 n’est pas une cellule \?/);
	});

	it('attendu sans = ; attendu: sans cellule ; en double', () => {
		expect(erreurs(DOUBLE.replace('=A2*2', 'A2*2'))[0]).toMatch(/une formule commence par =/);
		expect(erreurs(DOUBLE.replace('attendu B2:', 'attendu:'))[0]).toMatch(/sans cellule/);
		expect(erreurs(`${DOUBLE}\nattendu B2: =2*A2`)[0]).toMatch(/déjà donné ligne 4/);
	});

	it('formule de l’auteur qui ne se calcule pas, ou constante', () => {
		expect(erreurs(DOUBLE.replace('=A2*2', '=A2**2'))[0]).toBe(
			'Ligne 4 : attendu B2: Je n’ai pas su lire cette formule.'
		);
		expect(erreurs(DOUBLE.replace('=A2*2', '=14'))[0]).toMatch(
			/la formule donne toujours 14, même quand les nombres changent/
		);
		expect(erreurs(DOUBLE.replace('=A2*2', '=C2*2'))[0]).toMatch(/ne donne rien.*C2 est vide/);
	});

	it('colonnes dans le désordre, trop de cellules, lignes non croissantes', () => {
		expect(erreurs('  | A | C\n1 | 7 | ?\nattendu C1: =A1')[0]).toMatch(/A, B, C… dans l’ordre/);
		expect(erreurs('  | A | B\n1 | 7 | ? | 3\nattendu B1: =A1')[0]).toMatch(
			/3 cellules pour 2 colonnes/
		);
		expect(erreurs('  | A | B\n2 | 7 | ?\n1 | 3 | 4\nattendu B2: =A2')[0]).toMatch(
			/vont en croissant/
		);
	});

	it('formule écrite dans une cellule de la grille', () => {
		expect(erreurs('  | A | B\n1 | 7 | =A1*2')[0]).toMatch(
			/cellule B1 : une formule s’écrit sur une ligne attendu B1:/
		);
	});

	it('clé inconnue, ligne non comprise, en-tête absent', () => {
		expect(erreurs(`${DOUBLE}\ncouleur: rouge`)[0]).toMatch(/clé « couleur » inconnue/);
		expect(erreurs(`${DOUBLE}\nbonjour`)[0]).toMatch(/ligne « bonjour » non comprise/);
		expect(erreurs('1 | 7 | ?\nattendu B1: =A1')[0]).toMatch(/il manque l’en-tête/);
	});
});

describe('dans un énoncé', () => {
	const ENONCE = ['Quelle formule taper en B2 ?', '', '```tableur', DOUBLE, '```', '', 'Fin.'].join(
		'\n'
	);

	it('repéré comme bloc et comme feuille à remplir ; texte après le bloc intact', () => {
		expect(findTableurBlocks(ENONCE.split('\n'))).toEqual([{ startIndex: 2, endIndex: 7 }]);
		expect(hasTableurARemplir(ENONCE)).toBe(true);
		expect(findTableursARemplir(ENONCE)[0].body.map((l) => l.trim())).toEqual(
			DOUBLE.split('\n').map((l) => l.trim())
		);
		const ast = parseMarkdown(ENONCE);
		const types = ast.children.map((c) => c.type);
		expect(types).toContain('tableur');
		expect(types[types.length - 1]).toBe('paragraph');
	});

	it('en retrait (liste) : nested', () => {
		const md = [
			'1. Formule :',
			'',
			'   ```tableur',
			...DOUBLE.split('\n').map((l) => `   ${l}`),
			'   ```'
		].join('\n');
		expect(findTableursARemplir(md)[0]?.nested).toBe(true);
	});
});
