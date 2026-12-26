/**
 * Bloc ```courbe — second axe vertical (outil 115) : deux courbes de données, chacune lue sur
 * son axe (gauche : `y:`, droite : `droite:`).
 *
 * Phase 0 validée par David le 2026-12-02 (`docs/wip/outil-courbe-axes-progress.md`) : dans
 * ```courbe seulement (Q1), graduations de droite en face des lignes de la grille de gauche (Q2),
 * mots `droite:` et `données droite:` (Q3). Débouchés : 1re statistiques 5-096, 5-143 (S01-12).
 */
import { describe, it, expect } from 'vitest';
import { findCourbeBlocks, parseCourbeContent } from '../../parser/courbe-parser';
import { buildCourbeScene } from '../../utils/courbe-scene';
import { generateCourbeTypst } from '../../generators/courbe-typst';
import type { CourbeNode, CourbeSpec } from '../../types/courbe';

const WINDOW = ['x: 2016 ; 2024', 'y: 0 ; 50', 'grille: 1 ; 10'];
const RIGHT = 'droite: 0 ; 1000';
const LEFT_DATA = 'données: (2016 ; 12) ; (2018 ; 20) ; (2020 ; 31) ; (2022 ; 38) ; (2024 ; 45)';
const RIGHT_DATA =
	'données droite: (2016 ; 900) ; (2018 ; 700) ; (2020 ; 640) ; (2022 ; 500) ; (2024 ; 420)';
const TWO_SERIES = [...WINDOW, RIGHT, LEFT_DATA, RIGHT_DATA];

const block = (...lines: string[]) => parseCourbeContent(lines.join('\n'));

function spec(node: CourbeNode): CourbeSpec {
	expect(node.errors).toEqual([]);
	expect(node.spec).not.toBeNull();
	return node.spec!;
}

function errorsOf(node: CourbeNode): string {
	expect(node.spec).toBeNull();
	return node.errors.map((e) => e.message).join(' | ');
}

describe('second axe — analyse', () => {
	it('lit la fenêtre de droite et la série de droite', () => {
		const s = spec(block(...TWO_SERIES));
		expect(s.droite).toEqual({ min: 0, max: 1000, line: 4 });
		expect(s.donneesDroite?.points[0]).toEqual({ x: 2016, y: 900 });
		expect(s.donneesDroite?.points).toHaveLength(5);
	});

	it('couleurs par défaut : bleu à gauche, rouge à droite', () => {
		const scene = buildCourbeScene(spec(block(...TWO_SERIES)));
		expect(scene.dataColor).toBe('bleu');
		expect(scene.rightAxis?.color).toBe('rouge');
	});

	it('couleur en fin de ligne, pour chaque série', () => {
		const s = spec(block(...WINDOW, RIGHT, `${LEFT_DATA}   vert`, `${RIGHT_DATA}   orange`));
		expect(s.donnees?.color).toBe('vert');
		expect(s.donneesDroite?.color).toBe('orange');
	});

	it('une couleur aussi sur une série seule', () => {
		const s = spec(block(...WINDOW, `${LEFT_DATA} violet`));
		expect(s.donnees?.color).toBe('violet');
		expect(s.donnees?.points).toHaveLength(5);
	});

	it('lit « donnees droite » sans accent', () => {
		const s = spec(block(...WINDOW, RIGHT, LEFT_DATA, RIGHT_DATA.replace('données', 'donnees')));
		expect(s.donneesDroite?.points).toHaveLength(5);
	});

	it('titre de l’axe de droite dans axes:', () => {
		const s = spec(
			block(...TWO_SERIES, 'axes: x = Année ; y = Abonnés (milliers) ; droite = Recettes (k€)')
		);
		expect(s.axisTitles).toEqual({
			x: 'Année',
			y: 'Abonnés (milliers)',
			droite: 'Recettes (k€)'
		});
	});

	it('sans droite:, le bloc d’aujourd’hui', () => {
		const s = spec(block(...WINDOW, LEFT_DATA));
		expect(s.droite).toBeUndefined();
		expect(s.donneesDroite).toBeUndefined();
	});

	it('refuse données droite: sans droite:', () => {
		expect(errorsOf(block(...WINDOW, LEFT_DATA, RIGHT_DATA))).toMatch(/droite:/);
	});

	it('refuse droite: sans données droite:', () => {
		expect(errorsOf(block(...WINDOW, RIGHT, LEFT_DATA))).toMatch(/données droite/);
	});

	it('refuse données droite: sans données: à gauche', () => {
		expect(errorsOf(block(...WINDOW, RIGHT, RIGHT_DATA))).toMatch(/données:/);
	});

	it('refuse deux séries de la même couleur', () => {
		expect(errorsOf(block(...WINDOW, RIGHT, `${LEFT_DATA} rouge`, RIGHT_DATA))).toMatch(
			/même couleur/
		);
	});

	it('refuse une fenêtre de droite à l’envers', () => {
		expect(errorsOf(block(...WINDOW, 'droite: 1000 ; 0', LEFT_DATA, RIGHT_DATA))).toMatch(/droite/);
	});

	it('refuse un titre droite sans axe de droite', () => {
		expect(errorsOf(block(...WINDOW, LEFT_DATA, 'axes: droite = Recettes'))).toMatch(/droite/);
	});

	it('refuse des graduations de droite qui ne tombent pas sur des nombres simples', () => {
		// 7 intervalles à gauche (0 à 70 de 10 en 10) : 1 000 / 7 = 142,857…
		const node = block(
			'x: 2016 ; 2024',
			'y: 0 ; 70',
			'grille: 1 ; 10',
			RIGHT,
			LEFT_DATA,
			RIGHT_DATA
		);
		expect(errorsOf(node)).toMatch(/nombres simples/);
	});

	it('bloc non fermé : « Droite : … » en prose n’est pas avalé', () => {
		const lines = ['```courbe', ...TWO_SERIES, '', 'Droite : voir la figure 2.'];
		const [range] = findCourbeBlocks(lines);
		expect(range.closed).toBe(false);
		expect(range.endIndex).toBe(TWO_SERIES.length);
	});

	it('refuse la série de droite avec un geste', () => {
		expect(errorsOf(block(...TWO_SERIES, 'placer: A=(2018 ; 10)'))).toMatch(/ne vont pas ensemble/);
	});
});

describe('second axe — scène', () => {
	it('graduations de droite en face des lignes de la grille de gauche', () => {
		const scene = buildCourbeScene(spec(block(...TWO_SERIES)));
		expect(scene.rightAxis).not.toBeNull();
		expect(scene.rightAxis?.ticks).toEqual([
			{ value: 0, label: '0' },
			{ value: 10, label: '200' },
			{ value: 20, label: '400' },
			{ value: 30, label: '600' },
			{ value: 40, label: '800' },
			{ value: 50, label: '1000' }
		]);
	});

	it('chaque axe prend la couleur de sa série', () => {
		const scene = buildCourbeScene(spec(block(...TWO_SERIES)));
		expect(scene.dataColor).toBe('bleu');
		expect(scene.rightAxis?.color).toBe('rouge');
	});

	it('la série de droite se dessine à l’échelle de droite', () => {
		const scene = buildCourbeScene(spec(block(...TWO_SERIES)));
		// 900 sur 0 à 1 000 = 45 sur 0 à 50
		expect(scene.rightAxis?.marks[0]).toEqual({ x: 2016, y: 45 });
		expect(scene.rightAxis?.polylines).toHaveLength(1);
		expect(scene.rightAxis?.marks).toHaveLength(5);
	});

	it('point de droite hors de sa fenêtre : avertissement', () => {
		const node = block(...WINDOW, RIGHT, LEFT_DATA, 'données droite: (2016 ; 900) ; (2018 ; 1200)');
		const scene = buildCourbeScene(spec(node));
		expect(scene.rightAxis?.marks).toHaveLength(1);
		expect(scene.warnings.map((w) => w.message).join(' | ')).toMatch(/hors de la fenêtre/);
	});

	it('sans droite:, pas d’axe de droite', () => {
		const scene = buildCourbeScene(spec(block(...WINDOW, LEFT_DATA)));
		expect(scene.rightAxis).toBeNull();
		expect(scene.dataColor).toBe('bleu');
	});

	it('description accessible : les deux séries, l’axe de droite nommé', () => {
		const scene = buildCourbeScene(spec(block(...TWO_SERIES)));
		expect(scene.ariaLabel).toMatch(/axe de droite, de 0 à 1000/);
		expect(scene.ariaLabel).toMatch(/\(2016 ; 900\)/);
	});
});

describe('second axe — PDF', () => {
	it('l’axe de droite, ses graduations, la série de droite en rouge', () => {
		const typst = generateCourbeTypst(
			block(...TWO_SERIES, 'axes: x = Année ; y = Abonnés ; droite = Recettes')
		);
		expect(typst).toMatch(/\/\/ axe de droite$/m);
		expect(typst).toMatch(/\[800\]/);
		expect(typst.match(/\/\/ données de droite$/gm)).toHaveLength(1);
		expect(typst.match(/\/\/ point de données de droite$/gm)).toHaveLength(5);
		expect(typst).toMatch(/"Recettes"/);
		// Nombres de droite au-delà de la flèche de l'axe des abscisses (0,35 cm après le cadre)
		const arrowEnd = Number(
			/line\(\(0, [\d.]+\), \(([\d.]+), [\d.]+\), stroke: 0\.6pt, mark/.exec(typst)![1]
		);
		const labelX = Number(
			/content\(\(([\d.]+), [\d.]+\), anchor: "west"[^\n]*\[0\]\)/.exec(typst)![1]
		);
		expect(labelX).toBeGreaterThan(arrowEnd);
	});
});
