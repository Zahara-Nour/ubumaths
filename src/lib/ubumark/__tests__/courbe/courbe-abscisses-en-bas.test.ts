/**
 * Bloc ```courbe — nombres des abscisses sous le cadre (outil 116, point 2-367).
 *
 * Q4 tranchée par David le 2026-12-02 (`docs/wip/outil-courbe-axes-progress.md`) : automatique,
 * seulement pour les courbes de données. Dès qu'un bloc a `données:` et que l'axe des abscisses
 * n'est pas au bas du cadre, ses nombres s'écrivent sous le cadre ; l'axe reste tracé à y = 0.
 * Les courbes de fonctions ne changent pas.
 */
import { describe, it, expect } from 'vitest';
import { parseCourbeContent } from '../../parser/courbe-parser';
import { buildCourbeScene } from '../../utils/courbe-scene';
import { generateCourbeTypst } from '../../generators/courbe-typst';
import type { CourbeNode, CourbeSpec } from '../../types/courbe';

const block = (...lines: string[]) => parseCourbeContent(lines.join('\n'));

function spec(node: CourbeNode): CourbeSpec {
	expect(node.errors).toEqual([]);
	expect(node.spec).not.toBeNull();
	return node.spec!;
}

/** Températures d'une ville : la courbe passe sous 0, l'axe des abscisses coupe le cadre */
const BELOW_ZERO = [
	'x: 0 ; 12',
	'y: -10 ; 20',
	'grille: 1 ; 5',
	'données: (1 ; -4) ; (3 ; 6) ; (6 ; 18) ; (9 ; 10) ; (12 ; -6)'
];

describe('outil 116 — nombres des abscisses sous le cadre', () => {
	it('nominal : données sous 0 → nombres au bas du cadre, axe toujours à y = 0', () => {
		const scene = buildCourbeScene(spec(block(...BELOW_ZERO)));
		expect(scene.axes.xAxisY).toBe(0);
		expect(scene.axes.xLabelsY).toBe(-10);
	});

	it('nombres sous le cadre : le 0 des abscisses garde son nombre (le « O » reste à l’origine)', () => {
		const scene = buildCourbeScene(spec(block(...BELOW_ZERO)));
		expect(scene.originVisible).toBe(true);
		expect(scene.ticks.x.map((t) => t.label)).toContain('0');
		expect(scene.ticks.y.map((t) => t.label)).not.toContain('0');
	});

	it('limite : données toutes positives (axe au bas du cadre) → rien ne change', () => {
		const scene = buildCourbeScene(
			spec(block('x: 2016 ; 2024', 'y: 0 ; 50', 'données: (2016 ; 12) ; (2024 ; 45)'))
		);
		expect(scene.axes.xAxisY).toBe(0);
		expect(scene.axes.xLabelsY).toBe(0);
	});

	it('limite : courbe de fonction qui passe sous 0 → nombres sur l’axe, comme avant', () => {
		const scene = buildCourbeScene(spec(block('x: -3 ; 3', 'y: -5 ; 5', 'f(x) = x^2 - 2')));
		expect(scene.axes.xLabelsY).toBe(0);
		expect(scene.ticks.x.map((t) => t.label)).not.toContain('0');
	});

	it('limite : données toutes négatives (axe en haut du cadre) → nombres en bas', () => {
		const scene = buildCourbeScene(
			spec(block('x: 0 ; 4', 'y: -20 ; 0', 'données: (0 ; -3) ; (4 ; -15)'))
		);
		expect(scene.axes.xAxisY).toBe(0);
		expect(scene.axes.xLabelsY).toBe(-20);
	});

	it('Typst : nombres des abscisses sous le cadre, traits sur l’axe', () => {
		const typst = generateCourbeTypst(block(...BELOW_ZERO));
		const lines = typst.split('\n');
		// Première graduation x : son trait, et son nombre écrit plus loin, par-dessus les tracés
		const tick = lines[lines.findIndex((l) => l.includes('// graduations')) + 1];
		const label = lines[lines.findIndex((l) => l.includes('// nombres')) + 1];
		// Cadre de 30 unités en y, axe à 10 unités du bas : l'axe n'est pas à y = 0 du dessin
		expect(tick).not.toMatch(/, -0\.06\)/);
		expect(label).toMatch(/content\(\([\d.]+, -0\.1\), anchor: "north"/);
	});
});
