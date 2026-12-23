/**
 * Bloc ```courbe — aire entre deux courbes (`aire: f ; g ; a ; b`), hachures (`… hachures`) et
 * nom d'une courbe montante. Besoin : figures des annales du bac (calcul intégral).
 */
import { describe, it, expect, vi } from 'vitest';
import { readFileSync } from 'node:fs';
import { resolve } from 'node:path';
import { loadFonts } from '@myriaddreamin/typst.ts/options.init';
import { parseCourbeContent } from '../../parser/courbe-parser';
import { buildCourbeScene } from '../../utils/courbe-scene';
import { generateCourbeTypst } from '../../generators/courbe-typst';

const BASE = 'x: 0 ; 4\ny: 0 ; 9\nf(x) = x^2\ng(x) = x';
const node = (line: string, base = BASE) => parseCourbeContent(`${base}\n${line}`);
const scene = (line: string, base = BASE) => {
	const n = node(line, base);
	expect(n.errors).toEqual([]);
	return buildCourbeScene(n.spec!);
};
/** Aire signée du polygone (formule des lacets), en valeur absolue */
const shoelace = (p: { x: number; y: number }[]) =>
	Math.abs(
		p.reduce((sum, a, i) => {
			const b = p[(i + 1) % p.length];
			return sum + a.x * b.y - b.x * a.y;
		}, 0) / 2
	);

describe('aire entre deux courbes', () => {
	it('le polygone va de f à g : son aire est l’intégrale de f − g', () => {
		const [area] = scene('aire: f ; g ; 1 ; 2').areas;
		// ∫₁² (x² − x) dx = 7/3 − 3/2 = 5/6
		expect(shoelace(area.polygon)).toBeCloseTo(5 / 6, 3);
	});

	it('avec une seule fonction, l’aire reste celle sous la courbe', () => {
		const [area] = scene('aire: f ; 1 ; 2').areas;
		expect(shoelace(area.polygon)).toBeCloseTo(7 / 3, 3);
		expect(area.hatched).toBeUndefined();
	});

	it('se restreint au domaine des deux fonctions, avec un avertissement', () => {
		const s = scene('aire: f ; h ; 0 ; 3', `${BASE}\nh(x) = 1 sur [1 ; 2]`);
		const xs = s.areas[0].polygon.map((p) => p.x);
		expect([Math.min(...xs), Math.max(...xs)]).toEqual([1, 2]);
		expect(s.warnings.some((w) => /domaine de f et h/.test(w.message))).toBe(true);
	});

	it('`hachures` pose le motif, à l’écran (scène) et au PDF', () => {
		const n = node('aire: f ; g ; 1 ; 2 hachures');
		expect(buildCourbeScene(n.spec!).areas[0].hatched).toBe(true);
		const typst = generateCourbeTypst(n);
		expect(typst).toContain('tiling(');
		expect(typst).toContain('std.line(');
		expect(generateCourbeTypst(node('aire: f ; g ; 1 ; 2'))).not.toContain('tiling(');
	});

	it('le motif du PDF compile, même quand `line` est masqué comme dans le canevas cetz', async () => {
		const typst = generateCourbeTypst(node('aire: f ; g ; 1 ; 2 hachures'));
		const fill = /fill: (tiling\(.*\)\])\)/.exec(typst)?.[1];
		expect(fill).toBeDefined();
		const { $typst } = await import('@myriaddreamin/typst.ts/dist/esm/contrib/snippet.mjs');
		const wasm = readFileSync(
			resolve('node_modules/@myriaddreamin/typst-ts-web-compiler/pkg/typst_ts_web_compiler_bg.wasm')
		);
		vi.stubGlobal('fetch', () => Promise.reject(new Error('réseau interdit dans ce test')));
		$typst.setCompilerInitOptions({
			getModule: () => wasm,
			beforeBuild: [loadFonts([], { assets: false })]
		});
		const pdf = (motif: string) =>
			$typst.pdf({ mainContent: `#let line(..x) = panic("cetz")\n#rect(fill: ${motif})` });
		expect((await pdf(fill!))?.length).toBeGreaterThan(500);
		// Témoin : sans `std.`, c'est la fonction masquée qui est appelée
		await expect(pdf(fill!.replace('std.line', 'line'))).rejects.toBeDefined();
		vi.unstubAllGlobals();
	}, 60_000);

	it.each([
		['aire: f ; k ; 1 ; 2', /« k » inconnue/],
		['aire: f ; f ; 1 ; 2', /deux fois/],
		['aire: f ; g ; 2 ; 1', /doit être inférieure/],
		['aire: f ; g ; 1', /« g » n'est pas un nombre/]
	])('refuse « %s »', (line, message) => {
		const n = node(line);
		expect(n.spec).toBeNull();
		expect(n.errors.map((e) => e.message).join(' | ')).toMatch(message);
	});
});

describe('nom d’une courbe', () => {
	const labels = (body: string) =>
		buildCourbeScene(parseCourbeContent(`x: 0 ; 10\ny: 0 ; 10\n${body}`).spec!).curveLabels;

	it('passe sous une courbe montante, reste au-dessus sinon', () => {
		expect(labels('f(x) = x nom=C_f')[0].below).toBe(true);
		expect(labels('f(x) = 10-x nom=C_f')[0].below).toBe(false);
		expect(labels('f(x) = 5 nom=C_f')[0].below).toBe(false);
	});

	it('évite une autre courbe quand une position le permet', () => {
		// À x = 8 et x = 9, g passe juste au-dessus de f, là où s'écrirait le nom
		const [name] = labels('f(x) = 5 nom=C_f\ng(x) = 5.4+0*sqrt(x-7) sur [7 ; 10]');
		expect(name.x).toBeLessThan(7);
	});
});
