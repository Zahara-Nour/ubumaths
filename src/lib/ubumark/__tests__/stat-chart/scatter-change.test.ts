/**
 * Bloc ```nuage : changement de variable (manche 15, PR b) — `ajustement:
 * z = ln(y)` et les sept autres formes, relation retrouvée, courbe, `nuage: z`.
 *
 * Valeurs de référence (Python) : `docs/archive/wip/nuage-changement-variable-progress.md`.
 */

import { describe, it, expect } from 'vitest';
import { parseStatChartContent } from '../../parser/stat-chart-parser';
import { buildStatChartScene, type ScatterScene } from '../../utils/stat-chart-scene';
import { generateStatChartTypst } from '../../generators/stat-chart-typst';

// =============================================================================
// Helpers
// =============================================================================

const DATA = 'x: 0 ; 1 ; 2 ; 3 ; 4 ; 5\ny: 2,1 ; 3 ; 4,6 ; 6,9 ; 10,2 ; 15,4';
const REF = `${DATA}\najustement: z = ln(y)\nindicateurs: point moyen ; r\nprévoir: x = 7 ; y = 50`;

function sceneOf(source: string, locale: 'fr' | 'en' = 'fr'): ScatterScene {
	const node = parseStatChartContent('nuage', source);
	expect(node.errors).toEqual([]);
	return buildStatChartScene(node.spec!, { locale }) as ScatterScene;
}

function errorsOf(source: string): string[] {
	const node = parseStatChartContent('nuage', source);
	expect(node.spec).toBeNull();
	return node.errors.map((e) => e.message);
}

const count = (text: string, marker: string) => text.split(marker).length - 1;

// =============================================================================
// Analyse
// =============================================================================

describe('changement de variable — analyse', () => {
	it.each([
		['z = ln(y)', { variable: 'z', on: 'y', fn: 'ln' }],
		['z = y²', { variable: 'z', on: 'y', fn: 'square' }],
		['z = y^2', { variable: 'z', on: 'y', fn: 'square' }],
		['z = √y', { variable: 'z', on: 'y', fn: 'sqrt' }],
		['z = sqrt(y)', { variable: 'z', on: 'y', fn: 'sqrt' }],
		['z = 1/y', { variable: 'z', on: 'y', fn: 'inverse' }],
		['t = ln(x)', { variable: 't', on: 'x', fn: 'ln' }],
		['t = x²', { variable: 't', on: 'x', fn: 'square' }],
		['t = √x', { variable: 't', on: 'x', fn: 'sqrt' }],
		['t = 1/x', { variable: 't', on: 'x', fn: 'inverse' }],
		['z = log(y)', { variable: 'z', on: 'y', fn: 'log' }],
		['t = LOG(x)', { variable: 't', on: 'x', fn: 'log' }],
		['z = 1/√y', { variable: 'z', on: 'y', fn: 'invsqrt' }],
		['z = 1/√(y)', { variable: 'z', on: 'y', fn: 'invsqrt' }],
		['t = 1/sqrt(x)', { variable: 't', on: 'x', fn: 'invsqrt' }],
		['t=1/√x', { variable: 't', on: 'x', fn: 'invsqrt' }]
	])('ajustement: %s', (written, change) => {
		const source = 'x: 1 ; 2 ; 3\ny: 1 ; 2 ; 4';
		const spec = parseStatChartContent('nuage', `${source}\najustement: ${written}`).spec!;
		expect(spec.scatter!.change).toEqual(change);
		expect(spec.scatter!.fit).toBe(true);
	});

	it('affine : pas de changement ; nuage: z', () => {
		expect(
			parseStatChartContent('nuage', `${DATA}\najustement: affine`).spec!.scatter!.change
		).toBeNull();
		expect(
			parseStatChartContent('nuage', `${DATA}\najustement: z = ln(y)\nnuage: z`).spec!.scatter!
				.transformedCloud
		).toBe(true);
	});
});

describe('changement de variable — erreurs situées', () => {
	it('forme hors liste : la liste', () => {
		expect(errorsOf(`${DATA}\najustement: z = exp(y)`)).toEqual([
			'Ligne 3 : ajustement : écrire « affine » ou une des formes z = ln(y), z = log(y), z = y², z = √y, z = 1/y, z = 1/√y, t = ln(x), t = log(x), t = x², t = √x, t = 1/x, t = 1/√x'
		]);
		// La variable ne correspond pas : z change y, t change x
		expect(errorsOf(`${DATA}\najustement: z = ln(x)`)[0]).toMatch(/^Ligne 3 : ajustement : écrire/);
	});

	it('valeur interdite, avec le point', () => {
		expect(errorsOf('x: 1 ; 2 ; 3\ny: 1 ; 4 ; −2\najustement: z = ln(y)')).toEqual([
			'Ligne 2 : ln(y) : y = −2 au point 3 n’est pas strictement positif'
		]);
		expect(errorsOf('x: 0 ; 2 ; 3\ny: 1 ; 4 ; 2\najustement: t = ln(x)')).toEqual([
			'Ligne 1 : ln(x) : x = 0 au point 1 n’est pas strictement positif'
		]);
		expect(errorsOf('x: 1 ; 2 ; 3\ny: 1 ; -0,5 ; 2\najustement: z = √y')).toEqual([
			'Ligne 2 : √y : y = -0,5 au point 2 est négatif'
		]);
		expect(errorsOf('x: 1 ; 0 ; 3\ny: 1 ; 4 ; 2\najustement: t = 1/x')).toEqual([
			'Ligne 1 : 1/x : x = 0 au point 2 est nul'
		]);
		expect(errorsOf('x: 1 ; 2 ; 3\ny: 1 ; 0 ; 2\najustement: z = log(y)')).toEqual([
			'Ligne 2 : log(y) : y = 0 au point 2 n’est pas strictement positif'
		]);
		expect(errorsOf('x: 1 ; 2 ; 3\ny: 1 ; 4 ; −2\najustement: z = 1/√y')).toEqual([
			'Ligne 2 : 1/√y : y = −2 au point 3 n’est pas strictement positif'
		]);
		expect(errorsOf('x: 0 ; 2 ; 3\ny: 1 ; 4 ; 2\najustement: t = 1/√x')).toEqual([
			'Ligne 1 : 1/√x : x = 0 au point 1 n’est pas strictement positif'
		]);
		expect(errorsOf('x: -1 ; 2 ; 3\ny: 1 ; 4 ; 2\najustement: t = x²')).toEqual([
			'Ligne 1 : x² : x change de signe au point 2 (une seule branche de √ possible)'
		]);
	});

	it('t constant : toutes les valeurs de t égales', () => {
		expect(errorsOf('x: -2 ; -2 ; -2\ny: 1 ; 4 ; 2\najustement: t = x²')[0]).toMatch(
			/abscisses sont égales/
		);
		expect(errorsOf('x: 1 ; 1 ; 1\ny: 1 ; 4 ; 2\najustement: t = x²')[0]).toMatch(/égales/);
	});

	it('nuage: z sans changement, ou avec la mauvaise variable', () => {
		expect(errorsOf(`${DATA}\najustement: affine\nnuage: z`)).toEqual([
			'Ligne 4 : nuage : seulement avec un changement de variable (ajustement: z = … ou t = …)'
		]);
		expect(errorsOf(`${DATA}\najustement: z = ln(y)\nnuage: t`)).toEqual([
			'Ligne 4 : nuage : écrire « nuage: z » (la variable de l’ajustement)'
		]);
	});
});

// =============================================================================
// Scène
// =============================================================================

describe('changement de variable — valeurs de référence', () => {
	it('français : droite en z, relation retrouvée, G et r du nuage transformé, prévisions', () => {
		expect(sceneOf(REF).indicators).toEqual([
			'Droite des moindres carrés : z = 0,401x + 0,723',
			'Relation entre x et y : y = e^(0,723) × e^(0,401x) ≈ 2,061 × e^(0,401x)',
			'Point moyen du nuage (x ; z) : G(2,5 ; 1,726)',
			'Coefficient de corrélation : r ≈ 1,000',
			'Pour x = 7 : y ≈ 34,152 (extrapolation)',
			'Pour y = 50 : x ≈ 7,950 (extrapolation)'
		]);
	});

	it('anglais', () => {
		expect(sceneOf(REF, 'en').indicators).toEqual([
			'Least squares line: z = 0.401x + 0.723',
			'Relation between x and y: y = e^(0.723) × e^(0.401x) ≈ 2.061 × e^(0.401x)',
			'Mean point of the (x, z) scatter plot: G(2.5, 1.726)',
			'Correlation coefficient: r ≈ 1.000',
			'For x = 7: y ≈ 34.152 (extrapolation)',
			'For y = 50: x ≈ 7.950 (extrapolation)'
		]);
	});

	it('vrais exposants : découpage texte / exposant, lecture « puissance »', () => {
		const scene = sceneOf(REF);
		expect(scene.indicatorParts).toHaveLength(scene.indicators.length);
		const relation = scene.indicatorParts![1];
		expect(relation.segments.filter((s) => s.exponent).map((s) => s.text)).toEqual([
			'0,723',
			'0,401x',
			'0,401x'
		]);
		expect(relation.spoken).toContain('puissance 0,723');
		expect(scene.indicatorParts![0].segments).toEqual([
			{ text: 'Droite des moindres carrés : z = 0,401x + 0,723', exponent: false }
		]);
	});

	it('formes naturelles des sept autres relations', () => {
		const line = (written: string, ys = '1 ; 2 ; 4') =>
			sceneOf(`x: 1 ; 2 ; 3\ny: ${ys}\najustement: ${written}`).indicators[1];
		expect(line('z = √y')).toMatch(/^Relation entre x et y : y = \(.+x [+−] .+\)²$/);
		expect(line('z = y²')).toMatch(/^Relation entre x et y : y = √\(.+x [+−] .+\)$/);
		expect(line('z = y²', '−1 ; −2 ; −4')).toMatch(/^Relation entre x et y : y = −√\(/);
		expect(line('z = 1/y')).toMatch(/^Relation entre x et y : y = 1\/\(.+x [+−] .+\)$/);
		expect(line('t = ln(x)')).toMatch(/^Relation entre x et y : y = .+ ln\(x\) [+−] .+$/);
		expect(line('t = x²')).toMatch(/^Relation entre x et y : y = .+x² [+−] .+$/);
		expect(line('t = √x')).toMatch(/^Relation entre x et y : y = .+√x [+−] .+$/);
		expect(line('t = 1/x', '4 ; 2 ; 1')).toMatch(/^Relation entre x et y : y = .+\/x [+−] .+$/);
		expect(sceneOf('x: 1 ; 2 ; 3\ny: 1 ; 2 ; 4\najustement: t = x²').indicators[0]).toMatch(
			/^Droite des moindres carrés : y = .+t [+−] .+$/
		);
	});

	it('courbe : ≈ 60 points dans le cadre, la relation, pas de droite', () => {
		const scene = sceneOf(REF);
		expect(scene.line).toBeNull();
		const points = scene.curve!.flat();
		expect(points.length).toBeGreaterThanOrEqual(40);
		for (const p of points) {
			expect(p.x).toBeGreaterThanOrEqual(scene.xMin - 1e-9);
			expect(p.x).toBeLessThanOrEqual(scene.xMax + 1e-9);
			expect(p.y).toBeGreaterThanOrEqual(scene.yMin - 1e-9);
			expect(p.y).toBeLessThanOrEqual(scene.yMax + 1e-9);
		}
		// Sur la relation retrouvée, pleine précision
		const inside = points.find((p) => p.x > 1 && p.x < 2)!;
		expect(inside.y).toBeCloseTo(Math.exp(0.7230321754324351 + 0.4011126350407298 * inside.x), 6);
		// Les pointillés partent de la courbe
		expect(scene.predictions[0]).toEqual({ x: 7, y: expect.closeTo(34.1519819425406, 6) });
		expect(scene.predictions[1].y).toBe(50);
		// G n'est pas placé sur le nuage d'origine (il est celui de (x ; z))
		expect(scene.mean).toBeNull();
	});

	it('1/x : la courbe est coupée au pôle, jamais tracée en x = 0', () => {
		const scene = sceneOf(
			'x: 0,5 ; 1 ; 2 ; 4\ny: 9 ; 5 ; 3 ; 2\najustement: t = 1/x\norigine: oui'
		);
		expect(scene.xMin).toBe(0);
		for (const segment of scene.curve!) {
			for (const p of segment) expect(p.x).toBeGreaterThan(0);
		}
		// Une branche qui part à l'infini n'écrase pas le nuage : cadre borné
		expect(scene.yMax).toBeLessThan(20);
	});

	it('ln(x) : rien pour x ⩽ 0', () => {
		const scene = sceneOf(
			'x: 1 ; 2 ; 4 ; 8\ny: 1 ; 1,7 ; 2,4 ; 3,1\najustement: t = ln(x)\norigine: oui'
		);
		for (const p of scene.curve!.flat()) expect(p.x).toBeGreaterThan(0);
		expect(scene.curve!.flat().length).toBeGreaterThan(30);
	});

	it('prévisions hors de l’image : aucune solution ; hors du domaine : non définie', () => {
		const scene = sceneOf(`${DATA}\najustement: z = ln(y)\nprévoir: y = −3`);
		expect(scene.indicators[2]).toBe('Pour y = −3 : aucune solution');
		const ln = sceneOf('x: 1 ; 2 ; 4\ny: 1 ; 2 ; 3\najustement: t = ln(x)\nprévoir: x = -1');
		expect(ln.indicators[2]).toBe('Pour x = −1 : relation non définie');
		expect(ln.predictions).toEqual([]);
	});

	it('nuage: z : le nuage (x ; z), la droite z = ax + b, G placé', () => {
		const scene = sceneOf(`${REF}\nnuage: z`);
		expect(scene.points[0].y).toBeCloseTo(Math.log(2.1), 12);
		expect(scene.line).not.toBeNull();
		expect(scene.curve).toBeNull();
		expect(scene.mean!.y).toBeCloseTo(1.7258137630342596, 9);
		expect(scene.axisTitles.y).toBe('z = ln(y)');
		// La prévision suit, dans le repère (x ; z)
		expect(scene.predictions[0].y).toBeCloseTo(Math.log(34.1519819425406), 6);
	});

	it('description : le changement de variable et la relation', () => {
		const description = sceneOf(REF).description;
		expect(description).toContain('6 points');
		expect(description).toContain('z = ln(y)');
		expect(description).toContain('puissance');
	});
});

describe('log décimal et 1/√ (outil 42)', () => {
	it('z = log(y) : relation en puissances de 10, vrais exposants', () => {
		const scene = sceneOf(
			'x: 0 ; 1 ; 2 ; 3 ; 4\ny: 100 ; 200 ; 400 ; 800 ; 1600\najustement: z = log(y)\nprévoir: x = 5'
		);
		expect(scene.indicators).toEqual([
			'Droite des moindres carrés : z = 0,301x + 2',
			'Relation entre x et y : y = 10^(2) × 10^(0,301x) = 100 × 10^(0,301x)',
			'Pour x = 5 : y ≈ 3200,000 (extrapolation)'
		]);
		const relation = scene.indicatorParts![1];
		expect(relation.segments.filter((s) => s.exponent).map((s) => s.text)).toEqual([
			'2',
			'0,301x',
			'0,301x'
		]);
		expect(relation.segments[0].text).toBe('Relation entre x et y : y = 10');
		expect(relation.spoken).toContain('10 puissance 2');
		// La courbe suit la relation, pleine précision
		const inside = scene.curve!.flat().find((p) => p.x > 1 && p.x < 2)!;
		expect(inside.y).toBeCloseTo(100 * 2 ** inside.x, 6);
	});

	it('z = log(y), nuage: z : le nuage (x ; log y), titre d’axe', () => {
		const scene = sceneOf(
			'x: 0 ; 1 ; 2 ; 3\ny: 10 ; 100 ; 1000 ; 10000\najustement: z = log(y)\nnuage: z'
		);
		expect(scene.points.map((p) => p.y)).toEqual([1, 2, 3, 4].map((v) => expect.closeTo(v, 12)));
		expect(scene.axisTitles.y).toBe('z = log(y)');
		expect(scene.line).not.toBeNull();
	});

	it('t = log(x) : y = a log(x) + b', () => {
		const scene = sceneOf('x: 1 ; 10 ; 100\ny: 1 ; 3 ; 5\najustement: t = log(x)');
		expect(scene.indicators[0]).toBe('Droite des moindres carrés : y = 2t + 1');
		expect(scene.indicators[1]).toBe('Relation entre x et y : y = 2 log(x) + 1');
	});

	it('t = 1/√x : y = a/√x + b, courbe seulement pour x > 0, prévisions', () => {
		const scene = sceneOf(
			'x: 1 ; 4 ; 16\ny: 5 ; 3 ; 2\najustement: t = 1/√x\norigine: oui\nprévoir: x = 100 ; y = 9'
		);
		expect(scene.indicators).toEqual([
			'Droite des moindres carrés : y = 4t + 1',
			'Relation entre x et y : y = 4/√x + 1',
			'Pour x = 100 : y = 1,4 (extrapolation)',
			'Pour y = 9 : x = 0,25 (extrapolation)'
		]);
		expect(scene.indicatorParts).toBeUndefined();
		for (const p of scene.curve!.flat()) expect(p.x).toBeGreaterThan(0);
		expect(scene.curve!.flat().length).toBeGreaterThan(20);
	});

	it('z = 1/√y : y = 1/(ax + b)², rien à gauche du pôle', () => {
		const scene = sceneOf(
			'x: 1 ; 3 ; 9\ny: 0,25 ; 0,0625 ; 0,01\najustement: z = 1/√y\nprévoir: x = 0'
		);
		expect(scene.indicators[0]).toBe('Droite des moindres carrés : z = x + 1');
		expect(scene.indicators[1]).toBe('Relation entre x et y : y = 1/(x + 1)²');
		expect(scene.indicators[2]).toBe('Pour x = 0 : y = 1 (extrapolation)');
		for (const p of scene.curve!.flat()) expect(p.x).toBeGreaterThan(-1);
	});

	it('Typst : 10#super[…], jamais « 10^( » imprimé', () => {
		const node = parseStatChartContent(
			'nuage',
			'x: 0 ; 1 ; 2\ny: 100 ; 200 ; 400\najustement: z = log(y)'
		);
		const typst = generateStatChartTypst(node);
		expect(typst).not.toContain('^(');
		expect(typst).toContain('#super[');
	});
});

describe('changement de variable — revue', () => {
	const scan = (scene: ScatterScene, typst: string) => {
		expect(JSON.stringify(scene)).not.toMatch(/NaN|Infinity|null,"y"|"x":null/);
		expect(typst).not.toMatch(/NaN|Infinity|e\+\d/);
	};

	it('t = ln(x), y = 2000 : « valeur trop grande », rien de non fini', () => {
		const source = 'x: 1 ; 2 ; 4\ny: 1 ; 2 ; 3\najustement: t = ln(x)\nprévoir: y = 2000';
		const scene = sceneOf(source);
		expect(scene.indicators[2]).toBe('Pour y = 2000 : valeur trop grande pour être calculée');
		expect(scene.predictions).toEqual([]);
		scan(scene, generateStatChartTypst(parseStatChartContent('nuage', source)));
		expect(sceneOf(source, 'en').indicators[2]).toBe('For y = 2000: value too large to compute');
	});

	it('z = ln(y), x = 2000 : « valeur trop grande », pas « non définie »', () => {
		const source = `${DATA}\najustement: z = ln(y)\nprévoir: x = 2000`;
		const scene = sceneOf(source);
		expect(scene.indicators[2]).toBe('Pour x = 2000 : valeur trop grande pour être calculée');
		scan(scene, generateStatChartTypst(parseStatChartContent('nuage', source)));
	});

	it('pente nulle et y hors du domaine : « aucune solution », sans « (pente nulle) »', () => {
		const scene = sceneOf('x: 1 ; 2 ; 3\ny: 2 ; 2 ; 2\najustement: z = ln(y)\nprévoir: y = -1');
		expect(scene.indicators[2]).toBe('Pour y = −1 : aucune solution');
	});

	it('arrondi décimal juste : 1,005 → 1,01 ; jamais de notation e', () => {
		// ȳ = 1,005 : 1,005 × 100 vaut 100,49999… en flottant, Math.round donnait 1
		const mean = sceneOf(
			'x: 1 ; 2\ny: 1,005 ; 1,005\najustement: t = ln(x)\nindicateurs: point moyen\narrondi: 2'
		);
		expect(mean.indicators[2]).toBe('Point moyen du nuage (t ; y) : G(0,35 ; 1,01)');
		// t = x² pour x ≈ 10^14 : t̄ ≈ 2,5 × 10^28, écrit en entier groupé
		const big = sceneOf(
			'x: 100000000000000 ; 200000000000000\ny: 1 ; 2\najustement: t = x²\nindicateurs: point moyen'
		);
		expect(big.indicators.join(' ')).not.toMatch(/e\+|e-/);
		expect(big.indicators[2]).toContain('25\u00a0000\u00a0000\u00a0000');
	});

	it('1/x : deux morceaux exactement, chacun d’un côté du pôle, qui rejoignent le bord', () => {
		const scene = sceneOf('x: -2 ; -1 ; 1 ; 2\ny: -1 ; -3 ; 3 ; 1\najustement: t = 1/x');
		expect(scene.curve).toHaveLength(2);
		const [left, right] = scene.curve!;
		expect(left.every((p) => p.x < 0)).toBe(true);
		expect(right.every((p) => p.x > 0)).toBe(true);
		const bound = (y: number) => Math.abs(y - scene.yMin) < 1e-6 || Math.abs(y - scene.yMax) < 1e-6;
		expect(bound(left[left.length - 1].y)).toBe(true);
		expect(bound(right[0].y)).toBe(true);
	});

	it('z = 1/y : pôle en x = −b/a, deux morceaux de part et d’autre', () => {
		// z = 1/y = x − 2 exactement : pôle en x = 2
		const scene = sceneOf('x: 0 ; 1 ; 3 ; 4\ny: -0,5 ; -1 ; 1 ; 0,5\najustement: z = 1/y');
		expect(scene.curve).toHaveLength(2);
		const [left, right] = scene.curve!;
		expect(left.every((p) => p.x < 2)).toBe(true);
		expect(right.every((p) => p.x > 2)).toBe(true);
		// Chaque branche sort du cadre par le haut ou le bas, sur le bord même
		const bound = (y: number) => Math.abs(y - scene.yMin) < 1e-6 || Math.abs(y - scene.yMax) < 1e-6;
		expect(bound(left[left.length - 1].y)).toBe(true);
		expect(bound(right[0].y)).toBe(true);
	});

	it('vue d’origine avec t : « Point moyen du nuage (t ; y) »', () => {
		expect(
			sceneOf('x: 1 ; 2 ; 4\ny: 1 ; 2 ; 3\najustement: t = ln(x)\nindicateurs: point moyen')
				.indicators[2]
		).toMatch(/^Point moyen du nuage \(t ; y\) : G\(/);
		// Le nuage transformé est affiché : « Point moyen » tout court
		expect(sceneOf(`${REF}\nnuage: z`).indicators[2]).toMatch(/^Point moyen : G\(/);
	});
});

// =============================================================================
// Typst
// =============================================================================

describe('changement de variable → Typst', () => {
	it('la courbe (un tracé par morceau), vrais exposants', () => {
		const typst = generateStatChartTypst(parseStatChartContent('nuage', REF));
		expect(count(typst, '// courbe')).toBe(1);
		expect(typst).not.toContain('// droite');
		expect(count(typst, '// prévision')).toBe(2);
		expect(typst).toContain('#super[#"0,723"]');
		expect(typst).not.toContain('e^(');
		expect(typst).not.toMatch(/NaN|Infinity/);
	});

	it('1/x : deux morceaux au plus, jamais NaN', () => {
		const typst = generateStatChartTypst(
			parseStatChartContent('nuage', 'x: -2 ; -1 ; 1 ; 2\ny: -1 ; -3 ; 3 ; 1\najustement: t = 1/x')
		);
		expect(count(typst, '// courbe')).toBeGreaterThanOrEqual(1);
		expect(typst).not.toMatch(/NaN|Infinity/);
	});
});
