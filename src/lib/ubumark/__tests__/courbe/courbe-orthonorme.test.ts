/**
 * Bloc ```courbe — `repere: orthonormé` (écart D63)
 *
 * La fenêtre écrite par l'auteur reste telle quelle : c'est le cadre qui change
 * de forme, pour qu'une unité ait la même longueur sur les deux axes.
 */
import { describe, it, expect } from 'vitest';
import { findCourbeBlocks, parseCourbeContent } from '../../parser/courbe-parser';
import { buildCourbeScene, courbeFrame, courbeGridSteps } from '../../utils/courbe-scene';
import { generateCourbeTypst } from '../../generators/courbe-typst';

function specOf(...lines: string[]) {
	const node = parseCourbeContent(lines.join('\n'));
	expect(node.errors).toEqual([]);
	return node.spec!;
}

function errorsOf(...lines: string[]): string[] {
	return parseCourbeContent(lines.join('\n')).errors.map((e) => e.message);
}

/** Longueur d'une unité sur chaque axe, à l'écran */
function unitPx(...lines: string[]) {
	const scene = buildCourbeScene(specOf(...lines));
	const w = scene.window;
	return {
		x: scene.pixelSize.width / (w.xMax - w.xMin),
		y: scene.pixelSize.height / (w.yMax - w.yMin)
	};
}

/** Largeur et hauteur de la grille du PDF, en cm */
function typstFrame(...lines: string[]) {
	const node = parseCourbeContent(lines.join('\n'));
	const typst = generateCourbeTypst(node);
	const grid = typst.slice(typst.indexOf('// grille'), typst.indexOf('// axes'));
	const ends = [...grid.matchAll(/line\(\(([\d.]+), ([\d.]+)\), \(([\d.]+), ([\d.]+)\)/g)];
	return {
		width: Math.max(...ends.map((m) => Number(m[3]))),
		height: Math.max(...ends.map((m) => Number(m[4])))
	};
}

const SQUARE = ['x: 0 ; 4', 'y: 0 ; 4', 'f(x) = x^2'];

describe('repere: orthonormé — forme du cadre', () => {
	it('sans la ligne, rien ne change : cadre 4:3', () => {
		const spec = specOf(...SQUARE);
		expect(spec).not.toHaveProperty('orthonormal');
		expect(buildCourbeScene(spec).pixelSize).toEqual({ width: 400, height: 300 });
	});

	it('fenêtre carrée : dessin carré, fenêtre gardée', () => {
		const spec = specOf(...SQUARE, 'repere: orthonormé');
		const scene = buildCourbeScene(spec);
		expect(scene.window).toEqual({ xMin: 0, xMax: 4, yMin: 0, yMax: 4 });
		expect(scene.pixelSize).toEqual({ width: 400, height: 400 });
	});

	it.each([
		['large', 'x: -5 ; 5', 'y: -1 ; 3'],
		['haute', 'x: -1 ; 3', 'y: -5 ; 5'],
		['presque carrée', 'x: -2 ; 5', 'y: -3 ; 5']
	])('fenêtre %s : même unité sur les deux axes', (_name, x, y) => {
		const unit = unitPx(x, y, 'f(x) = x', 'repere: orthonormé');
		expect(unit.x).toBeCloseTo(unit.y, 9);
	});

	it('la figure ne dépasse jamais la largeur de sa taille, ni en largeur ni en hauteur', () => {
		const high = courbeFrame(specOf('x: 0 ; 2', 'y: 0 ; 6', 'f(x) = x', 'repere: orthonormé'));
		expect(high.height).toBe(400);
		expect(high.width).toBeCloseTo(400 / 3, 9);
		const wide = courbeFrame(
			specOf('x: 0 ; 6', 'y: 0 ; 2', 'f(x) = x', 'repere: orthonormé', 'taille: petite')
		);
		expect(wide.width).toBe(280);
		expect(wide.height).toBeCloseTo(280 / 3, 9);
	});

	it('grille automatique : le même pas sur les deux axes', () => {
		const steps = courbeGridSteps(
			specOf('x: -8 ; 8', 'y: -3 ; 9', 'f(x) = x', 'repere: orthonormé')
		);
		expect(steps.x).toBe(steps.y);
	});

	it('PDF : même forme que l’écran', () => {
		const lines = ['x: 0 ; 4', 'y: 0 ; 4', 'grille: 1', 'f(x) = x'];
		expect(typstFrame(...lines)).toEqual({ width: 6.5, height: 4.875 });
		expect(typstFrame(...lines, 'repere: orthonormé')).toEqual({ width: 6.5, height: 6.5 });
		const high = typstFrame('x: 0 ; 2', 'y: 0 ; 4', 'grille: 1', 'f(x) = x', 'repere: orthonormé');
		expect(high).toEqual({ width: 3.25, height: 6.5 });
	});
});

describe('repere: orthonormé — écriture', () => {
	it.each([
		'repere: orthonormé',
		'repère: orthonormé',
		'Repère : Orthonormé',
		'repere: orthonorme'
	])('« %s » est accepté', (line) => {
		expect(specOf(...SQUARE, line).orthonormal).toBe(true);
	});

	it('autre valeur : refusée, avec la valeur attendue', () => {
		expect(errorsOf(...SQUARE, 'repere: carré')).toEqual([
			'Ligne 4 : repere « carré » inconnu (seule valeur possible : orthonormé)'
		]);
	});

	it('clé répétée, avec ou sans accent : refusée', () => {
		expect(errorsOf(...SQUARE, 'repere: orthonormé', 'repère: orthonormé')).toEqual([
			'Ligne 5 : clé « repere » répétée'
		]);
	});

	it('fenêtre trop allongée : refusée à la ligne du repère', () => {
		const [message, ...rest] = errorsOf('x: 0 ; 100', 'y: 0 ; 2', 'f(x) = 1', 'repere: orthonormé');
		expect(rest).toEqual([]);
		expect(message).toMatch(/^Ligne 4 : repere : fenêtre trop allongée/);
		expect(errorsOf('x: 0 ; 2', 'y: 0 ; 100', 'f(x) = 1', 'repere: orthonormé')).toHaveLength(1);
		// Un rapport de 4 passe encore, et la même fenêtre sans la ligne reste permise
		expect(errorsOf('x: 0 ; 8', 'y: 0 ; 2', 'f(x) = 1', 'repere: orthonormé')).toEqual([]);
		expect(errorsOf('x: 0 ; 100', 'y: 0 ; 2', 'f(x) = 1')).toEqual([]);
	});

	it('bloc non fermé : la ligne en fait partie, une phrase « Repère : … » non', () => {
		const end = (last: string) => findCourbeBlocks(['```courbe', ...SQUARE, last])[0].endIndex;
		expect(end('repere: orthonormé')).toBe(4);
		expect(end('Repère : voir la figure du livre')).toBe(3);
	});
});

describe('repere: orthonormé — repères à compléter', () => {
	it('un point à placer se vérifie sur la grille du cadre orthonormé', () => {
		// Pas automatiques : 2 en y dans le cadre 4:3, 1 dans le cadre carré
		const lines = ['x: 0 ; 12', 'y: 0 ; 12', 'placer: A=(1 ; 1)'];
		expect(courbeGridSteps(specOf('x: 0 ; 12', 'y: 0 ; 12', 'f(x) = x'))).toEqual({ x: 1, y: 2 });
		expect(errorsOf(...lines)).toHaveLength(1);
		expect(errorsOf(...lines, 'repere: orthonormé')).toEqual([]);
	});
});
