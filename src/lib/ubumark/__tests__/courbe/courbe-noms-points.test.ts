/**
 * Bloc ```courbe — noms de points et graduations lisibles (V379, David, 2026-12-25)
 *
 * Un nom de point imprimé sur une courbe se décale dans le premier coin libre ; une
 * graduation ne bouge pas, mais passe au-dessus des courbes avec un contour couleur du fond.
 */
import { describe, it, expect } from 'vitest';
import { parseCourbeContent } from '../../parser/courbe-parser';
import { buildCourbeScene } from '../../utils/courbe-scene';
import { generateCourbeTypst } from '../../generators/courbe-typst';

const parse = (source: string) => {
	const node = parseCourbeContent(source);
	expect(node.errors).toEqual([]);
	return node;
};
const names = (source: string) =>
	buildCourbeScene(parse(source).spec!).points.map((p) => [p.name, p.corner, p.halo]);

const WINDOW = 'x: -4 ; 4\ny: -3 ; 3\n';
const CUBIC = `x: -3 ; 3
y: -12 ; 8
grille: 1 ; 2
f(x) = x^3   bleu   nom=\\mathcal{C}
g(x) = 3*x-2   orange pointillé   nom=d
points: A(-2 ; -8), B(1 ; 1)
taille: moyenne`;
const PARABOLAS = `x: -5 ; 7
y: -5 ; 9
grille: 1
f(x) = x^2+4*x   gris
g(x) = x^2+2   gris
h(x) = x^2-2*x+3   gris
k(x) = x^2-6*x+5   gris
points: A(0.5 ; 2.25)`;

describe('noms de points : premier coin libre', () => {
	it('aucune courbe à côté : en haut à droite, comme avant', () => {
		expect(names(`${WINDOW}points: A(2 ; 1.5)`)).toEqual([['A', 'top-right', false]]);
	});

	it('« Une équation du troisième degré » : A et B passent en haut à gauche', () => {
		expect(names(CUBIC)).toEqual([
			['A', 'top-left', false],
			['B', 'top-left', false]
		]);
	});

	it('courbe montante : en haut à gauche ; descendante : reste en haut à droite', () => {
		expect(names(`${WINDOW}f(x) = x-0.5\npoints: A(2 ; 1.5)`)[0][1]).toBe('top-left');
		expect(names(`${WINDOW}f(x) = 3.5-x\npoints: A(2 ; 1.5)`)[0][1]).toBe('top-right');
	});

	it('les deux coins du haut pris : en bas à droite', () => {
		const source = `${WINDOW}f(x) = 1.5+abs(x-2)\npoints: A(2 ; 1.5)`;
		expect(names(source)).toEqual([['A', 'bottom-right', false]]);
	});

	it('trois coins pris : en bas à gauche', () => {
		const source = `${WINDOW}f(x) = 3.5-x\ng(x) = x-0.5 sur [2 ; 4]\npoints: A(2 ; 1.5)`;
		expect(names(source)).toEqual([['A', 'bottom-left', false]]);
	});

	it('aucun coin libre : en haut à droite, avec un contour', () => {
		const source = `${WINDOW}f(x) = x-0.5\ng(x) = 3.5-x\npoints: A(2 ; 1.5)`;
		expect(names(source)).toEqual([['A', 'top-right', true]]);
	});

	it('un nom décalé ne va pas sur une graduation', () => {
		// A(1 ; 0), courbe montante, haut gauche barré par l'asymptote : en bas, le « 1 »
		const source = `${WINDOW}grille: 1\nf(x) = x-1\nasymptotes: x=0.8\npoints: A(1 ; 0)`;
		expect(names(source)).toEqual([['A', 'top-right', true]]);
	});

	it('un nom ne va ni sur le « O » ni sur un nom de courbe', () => {
		expect(names(`${WINDOW}grille: 1\npoints: A(-0.5 ; -0.5)`)[0][1]).not.toBe('top-right');
		const source = `${WINDOW}f(x) = -x/2   nom=\\mathcal{C}\npoints: A(2.5 ; -0.5)`;
		expect(names(source)[0][1]).not.toBe('bottom-right');
	});

	it('deux points voisins : les noms ne se recouvrent pas', () => {
		const [a, b] = names(`${WINDOW}points: A(2 ; 1.5), B(2.05 ; 1.5)`);
		expect(a[1]).not.toBe(b[1]);
	});
});

describe('PDF', () => {
	it('le nom décalé prend l’ancre opposée à son coin', () => {
		const typst = generateCourbeTypst(parse(CUBIC));
		expect(typst).toMatch(/anchor: "south-east", text\(size: 8pt, style: "italic"\)\[A\]/);
		const down = generateCourbeTypst(parse(`${WINDOW}f(x) = 1.5+abs(x-2)\npoints: A(2 ; 1.5)`));
		expect(down).toMatch(/anchor: "north-west", text\(size: 8pt, style: "italic"\)\[A\]/);
	});

	it('nom sans coin libre : contour blanc sous le nom', () => {
		const typst = generateCourbeTypst(
			parse(`${WINDOW}f(x) = x-0.5\ng(x) = 3.5-x\npoints: A(2 ; 1.5)`)
		);
		expect(typst).toMatch(/style: "italic", stroke: 2\.2pt \+ white\)\[A\]/);
		expect(typst).toMatch(/style: "italic"\)\[A\]/);
	});

	it('graduations : à la même place, après les courbes, contour blanc puis nombre', () => {
		const lines = generateCourbeTypst(parse(PARABOLAS)).split('\n');
		const lastTrace = lines.findLastIndex((l) => l.includes('// trace '));
		const halo = lines.findIndex((l) => l.endsWith('stroke: 2.2pt + white)[−4])'));
		const text = lines.findIndex((l) => l.endsWith('text(size: 6.5pt)[−4])'));
		expect(halo).toBeGreaterThan(lastTrace);
		expect(text).toBe(halo + 1);
		const at = (l: string) => /content\((\([^)]*\))/.exec(l)![1];
		expect(at(lines[halo])).toBe(at(lines[text]));
	});

	it('les disques (bornes, contacts, données, u₀) passent au-dessus des nombres', () => {
		const sources = [
			[`${WINDOW}grille: 1\nf(x) = x-2.25 sur [2 ; 4]`, '// borne'],
			[`${WINDOW}f(x) = x^2/4\ntangente: f ; 1`, '// contact f'],
			['x: 0 ; 4\ny: -3 ; 3\ndonnées: (0 ; -1) ; (4 ; 2)', '// point de données']
		];
		for (const [source, comment] of sources) {
			const typst = generateCourbeTypst(parse(source));
			expect(typst).toContain(comment);
			expect(typst.indexOf(comment)).toBeGreaterThan(typst.indexOf('// nombres'));
		}
	});
});
