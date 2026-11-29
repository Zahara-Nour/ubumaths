/**
 * Bloc ```figure-a-completer au PDF : la figure de départ seule (décision de
 * David du 2026-10-25, `docs/archive/wip/geometrie-validation-progress.md` § 4) — le
 * même dessin que le bloc ```figure sans les lignes `outils:` / `verifier:`.
 */
import { describe, it, expect } from 'vitest';
import { parseMarkdown, resolvedMarkdown } from '#lib/ubumark/index.ts';
import { generateFigureTypst } from '#lib/ubumark/generators/figure-typst.ts';
import type { FigureNode } from '#lib/ubumark/types/figure.ts';

const SCRIPT = ['---', 'A = point(1, 2)', 'B = point(7, 2)', 'C = point(4, 5)', '```'];

function figureNode(lines: string[]): FigureNode {
	const doc = parseMarkdown(resolvedMarkdown(lines.join('\n')));
	return doc.children[0] as FigureNode;
}

describe('figure à compléter → Typst', () => {
	it('la figure de départ, comme le bloc ```figure équivalent', () => {
		const completer = figureNode([
			'```figure-a-completer',
			'fenetre: 0 ; 10 ; 0 ; 6',
			'outils: droite',
			'verifier: droite_par A ; B',
			'case: 0',
			...SCRIPT
		]);
		const plain = figureNode(['```figure', 'fenetre: 0 ; 10 ; 0 ; 6', ...SCRIPT]);
		expect(completer.construction).toBeDefined();
		expect(completer.errors).toEqual([]);
		const typst = generateFigureTypst(completer);
		expect(typst).toBe(generateFigureTypst(plain));
		expect(typst).not.toContain('indisponible');
	});

	it('figure de travail : la figure de départ aussi (lot 2 de figure-et-choix)', () => {
		const work = figureNode([
			'```figure-de-travail',
			'fenetre: 0 ; 10 ; 0 ; 6',
			'outils: droite',
			'case: 0',
			...SCRIPT
		]);
		const plain = figureNode(['```figure', 'fenetre: 0 ; 10 ; 0 ; 6', ...SCRIPT]);
		expect(work.construction?.work).toBe(true);
		expect(work.errors).toEqual([]);
		expect(generateFigureTypst(work)).toBe(generateFigureTypst(plain));
	});

	it('arcs de cercle (outil n° 84) : la figure de départ seule, rien de l’élève', () => {
		const script = ['---', 'O = point(4, 4)', 'A = point(6, 4)', 'B = point(4, 6)', '```'];
		const completer = figureNode([
			'```figure-a-completer',
			'fenetre: 0 ; 10 ; 0 ; 8',
			'grille: 1',
			'verifier: arc(A, O, B)',
			'case: 0',
			...script
		]);
		const plain = figureNode(['```figure', 'fenetre: 0 ; 10 ; 0 ; 8', 'grille: 1', ...script]);
		expect(completer.errors).toEqual([]);
		expect(generateFigureTypst(completer)).toBe(generateFigureTypst(plain));
	});

	it('région à colorier (outil n° 82) : la figure de départ seule, rien de l’élève', () => {
		const script = ['---', 'O = point(4, 4)', 'A = point(6, 4)', '```'];
		const completer = figureNode([
			'```figure-a-completer',
			'fenetre: 0 ; 10 ; 0 ; 8',
			'verifier: colorier disque(O, passant=A)',
			'case: 0',
			...script
		]);
		const plain = figureNode(['```figure', 'fenetre: 0 ; 10 ; 0 ; 8', ...script]);
		expect(completer.errors).toEqual([]);
		expect(generateFigureTypst(completer)).toBe(generateFigureTypst(plain));
	});

	it('codes et noms (outil n° 86) : sans l’outil noms, les noms ; avec, ni noms ni codes', () => {
		const script = [
			'---',
			'A = point(5, 6)',
			'B = point(2, 1)',
			'C = point(8, 1)',
			'polygone(A, B, C)',
			'```'
		];
		const header = (tools: string) => [
			'```figure-a-completer',
			'fenetre: 0 ; 10 ; 0 ; 7',
			`outils: ${tools}`,
			'verifier: codes AB = AC',
			'case: 0',
			...script
		];
		// Chantier etiquettes-codes : chaque nom hors des coins (A en haut, B en bas à gauche, C en
		// bas à droite), comme si l'auteur avait écrit `etiquette=`
		const plain = figureNode([
			'```figure',
			'fenetre: 0 ; 10 ; 0 ; 7',
			'---',
			'A = point(5, 6, etiquette="haut")',
			'B = point(2, 1, etiquette="bas-gauche")',
			'C = point(8, 1, etiquette="bas-droite")',
			'polygone(A, B, C)',
			'```'
		]);
		const codes = figureNode(header('codes'));
		expect(codes.errors).toEqual([]);
		expect(generateFigureTypst(codes)).toBe(generateFigureTypst(plain));
		const names = generateFigureTypst(figureNode(header('noms, codes')));
		expect(generateFigureTypst(plain)).toContain('"A"');
		expect(names).not.toContain('"A"');
		expect(names).not.toContain('"B"');
	});

	it('codes : un nom placé par l’auteur (`etiquette=`) garde sa place', () => {
		const source = (b: string) => [
			'---',
			'A = point(5, 6)',
			`B = point(2, 1, etiquette="${b}")`,
			'C = point(8, 1)',
			'polygone(A, B, C)',
			'```'
		];
		const codes = figureNode([
			'```figure-a-completer',
			'fenetre: 0 ; 10 ; 0 ; 7',
			'outils: codes',
			'verifier: codes AB = AC',
			'case: 0',
			...source('haut')
		]);
		const plain = figureNode([
			'```figure',
			'fenetre: 0 ; 10 ; 0 ; 7',
			'---',
			'A = point(5, 6, etiquette="haut")',
			'B = point(2, 1, etiquette="haut")',
			'C = point(8, 1, etiquette="bas-droite")',
			'polygone(A, B, C)',
			'```'
		]);
		expect(generateFigureTypst(codes)).toBe(generateFigureTypst(plain));
	});
});
