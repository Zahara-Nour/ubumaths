/**
 * Bloc ```tableur → Typst : le texte produit, et une compilation RÉELLE par le compilateur
 * typst.ts (celui de la production, en WebAssembly).
 *
 * La feuille en `#table` : en-têtes A, B… et 1, 2… grisés, cellules écrites, cellule `?` vide
 * au trait épais ; `solution: oui` y écrit la formule de l'auteur.
 *
 * Témoin : un document cassé est refusé, sinon ce test ne prouverait rien.
 * Hors réseau : polices du dépôt, `fetch` en échec (comme `yohaku-typst`).
 */
import { describe, it, expect, vi } from 'vitest';
import { readFileSync } from 'node:fs';
import { resolve } from 'node:path';
import { loadFonts } from '@myriaddreamin/typst.ts/options.init';
import { parseMarkdown } from '#lib/ubumark/index.ts';
import { generateTypst } from '#lib/ubumark/generators/typst-generator.ts';
import { TABLEUR_UNAVAILABLE } from '#lib/ubumark/types/tableur.ts';

const bloc = (...lines: string[]) => ['```tableur', ...lines, '```'].join('\n');

const CORPS = [
	'  | A        | B',
	'1 | Prix (€) | Double',
	'2 | 7        | ?',
	'attendu B2: =A2*2'
];
const QUESTION = bloc(...CORPS, 'case: 0');
const SOLUTION = bloc(...CORPS, 'solution: oui');

const casesEpaisses = (source: string) => source.match(/stroke: 1\.5pt/g) ?? [];

describe('tableur → Typst', () => {
	it('question : en-têtes, cellules écrites, la cellule ? vide au trait épais', () => {
		const source = generateTypst(parseMarkdown(QUESTION));
		expect(source).toContain('#table(columns: (auto, 2.4cm, 2.4cm)');
		expect(source).toContain('[*A*]');
		expect(source).toContain('[*2*]');
		expect(source).toContain('[#"Prix (€)"]');
		expect(source).toContain('[#"7"]');
		expect(casesEpaisses(source)).toHaveLength(1);
		expect(source).toContain('stroke: 1.5pt + luma(40))[]');
		expect(source).not.toContain('A2');
	});

	it('solution : la formule de l’auteur dans la cellule', () => {
		const source = generateTypst(parseMarkdown(SOLUTION));
		expect(source).toContain('stroke: 1.5pt + luma(40))[#"=A2*2"]');
	});

	it('bloc mal écrit : le cadre neutre, jamais une erreur de compilation', () => {
		const source = generateTypst(parseMarkdown(bloc('  | A', '1 | 7')));
		expect(source).toContain(TABLEUR_UNAVAILABLE);
		expect(source).not.toContain('#table(');
	});

	it('un document avec des blocs ```tableur compile en PDF', async () => {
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
					'Quelle formule taper en B2 ?',
					'',
					QUESTION,
					'',
					SOLUTION,
					'',
					bloc('  | A | B | C', '1 | 5 | ? | ?', 'attendu B1: =A1+4', 'attendu C1: =B1*3'),
					'',
					bloc('  | A', '1 | 7'),
					''
				].join('\n')
			)
		);
		const pdf = await $typst.pdf({
			mainContent: `#show math.equation: set text(font: "Chiphre Math")\n${source}`
		});
		expect(pdf?.length ?? 0).toBeGreaterThan(1000);

		await expect($typst.pdf({ mainContent: '#table(columns: (1cm, ' })).rejects.toBeDefined();
		vi.unstubAllGlobals();
	}, 120_000);
});
