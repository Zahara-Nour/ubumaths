/**
 * Bloc ```tri → Typst : le texte produit, et une compilation RÉELLE par le compilateur
 * typst.ts (celui de la production). Dans le PDF, les barres sont dans l'ordre de départ.
 * Témoin : un document cassé est refusé. Hors réseau : polices du dépôt.
 */
import { describe, it, expect, vi } from 'vitest';
import { readFileSync } from 'node:fs';
import { resolve } from 'node:path';
import { loadFonts } from '@myriaddreamin/typst.ts/options.init';
import { parseMarkdown } from '#lib/ubumark/index.ts';
import { generateTypst } from '#lib/ubumark/generators/typst-generator.ts';
import { TRI_UNAVAILABLE } from '#lib/ubumark/types/tri.ts';

const bloc = (...lines: string[]) => ['```tri', ...lines, '```'].join('\n');

describe('tri → Typst', () => {
	it('les barres dans l’ordre de départ, hauteurs proportionnelles, et la légende', () => {
		const source = generateTypst(
			parseMarkdown(bloc('valeurs: 40 ; 10 ; 20', 'légende: Trois Palotins'))
		);
		const bars = [...source.matchAll(/\[(\d+)\], rect\(width: [\d.]+cm, height: ([\d.]+)cm/g)];
		expect(bars.map((b) => b[1])).toEqual(['40', '10', '20']);
		const heights = bars.map((b) => Number(b[2]));
		expect(heights[0] / heights[1]).toBeCloseTo(4, 2);
		expect(heights[2] / heights[1]).toBeCloseTo(2, 2);
		expect(source).toContain('Trois Palotins');
	});

	it('bloc mal écrit : le cadre neutre', () => {
		const source = generateTypst(parseMarkdown(bloc('valeurs: 12')));
		expect(source).toContain(TRI_UNAVAILABLE);
		expect(source).not.toContain('rect(');
	});

	it('un document avec des blocs ```tri compile en PDF', async () => {
		const { $typst } = await import('@myriaddreamin/typst.ts/dist/esm/contrib/snippet.mjs');
		const wasm = readFileSync(
			resolve('node_modules/@myriaddreamin/typst-ts-web-compiler/pkg/typst_ts_web_compiler_bg.wasm')
		);
		const fonts = ['ShantellSans-Light.ttf', 'ShantellSans-Bold.ttf', 'ChiphreMath.ttf'].map(
			(f) => new Uint8Array(readFileSync(resolve('static/fonts/chiphre-math-typst', f)))
		);
		vi.stubGlobal('fetch', () => Promise.reject(new Error('réseau interdit dans ce test')));
		$typst.setCompilerInitOptions({
			getModule: () => wasm,
			beforeBuild: [loadFonts(fonts, { assets: false })]
		});
		const source = generateTypst(
			parseMarkdown(
				[
					'Trie ces barres.',
					'',
					bloc('valeurs: 5 ; 2 ; 4 ; 1 ; 3'),
					'',
					bloc(
						'valeurs: 100 ; 1 ; 2 ; 3 ; 4 ; 5 ; 6 ; 7 ; 8 ; 9 ; 10 ; 11',
						'légende: L’"une" \\autre #trois [x] $y$'
					),
					'',
					bloc('valeurs: 3')
				].join('\n')
			)
		);
		const pdf = await $typst.pdf({
			mainContent: `#show math.equation: set text(font: "Chiphre Math")\n${source}`
		});
		expect(pdf?.length).toBeGreaterThan(1000);
		await expect($typst.pdf({ mainContent: `${source}\n#broken(` })).rejects.toBeTruthy();
		vi.unstubAllGlobals();
	}, 60_000);
});
