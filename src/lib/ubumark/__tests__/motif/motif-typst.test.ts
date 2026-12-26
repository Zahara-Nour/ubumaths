/**
 * Bloc ```motif → Typst : le texte produit, et une compilation RÉELLE par le compilateur
 * typst.ts (celui de la production, en WebAssembly).
 *
 * Fiche : les étapes données dessinées, puis « Étape N » et une grille vide (quadrillage pour
 * les jetons, grille de points pour les allumettes) ; corrigé (`solution: oui`) : l'étape
 * attendue dessinée dans la grille.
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
import { MOTIF_UNAVAILABLE } from '#lib/ubumark/types/motif.ts';

const bloc = (...lines: string[]) => ['```motif', ...lines, '```'].join('\n');

const JETONS = ['pieces: jetons', 'etape:', '  o o', 'etape:', '  o o o'];
const ALLUMETTES = [
	'pieces: allumettes',
	'etape:',
	'  +-+',
	'  | |',
	'  +-+',
	'etape:',
	'  +-+-+',
	'  | | |',
	'  +-+-+'
];

const CUBES = ['pieces: cubes', 'etape:', '  1', 'etape:', '  1 2'];

const jetons = (source: string) => source.match(/data-motif-jeton/g) ?? [];
const allumettes = (source: string) => source.match(/data-motif-allumette/g) ?? [];
const carreaux = (source: string) => source.match(/data-motif-carreau/g) ?? [];
const points = (source: string) => source.match(/data-motif-point/g) ?? [];

describe('motif → Typst', () => {
	it('jetons : l’étape donnée, puis « Étape 2 » et un quadrillage vide de 3 × 5', () => {
		const source = generateTypst(parseMarkdown(bloc(...JETONS, 'case: 0')));
		expect(source).toContain('Étape 1');
		expect(source).toContain('Étape 2');
		expect(jetons(source)).toHaveLength(2);
		expect(carreaux(source)).toHaveLength(15);
	});

	it('jetons, solution : les 3 jetons de l’étape attendue dans le quadrillage', () => {
		const source = generateTypst(parseMarkdown(bloc(...JETONS, 'solution: oui')));
		expect(jetons(source)).toHaveLength(5);
		expect(carreaux(source)).toHaveLength(15);
	});

	it('allumettes : l’étape donnée, puis une grille de 4 × 5 points', () => {
		const source = generateTypst(parseMarkdown(bloc(...ALLUMETTES)));
		expect(allumettes(source)).toHaveLength(4);
		// La grille vide : 2 × 3 points de l'étape, un de plus de chaque côté
		expect(points(source).length).toBeGreaterThanOrEqual(20);
		const solution = generateTypst(parseMarkdown(bloc(...ALLUMETTES, 'solution: oui')));
		expect(allumettes(solution)).toHaveLength(11);
	});

	it('cubes : l’étape donnée en perspective, puis une vue de dessus vide de 3 × 4, « devant »', () => {
		const source = generateTypst(parseMarkdown(bloc(...CUBES, 'case: 0')));
		expect(source.match(/data-motif-cubes/g)).toHaveLength(1);
		expect(carreaux(source)).toHaveLength(12);
		expect(source).toContain('devant');
		expect(source).not.toMatch(/align\(center \+ horizon\)\[\d\]/);
	});

	it('cubes, solution : les hauteurs écrites dans la vue de dessus', () => {
		const source = generateTypst(parseMarkdown(bloc(...CUBES, 'solution: oui')));
		expect(source).toContain('align(center + horizon)[1]');
		expect(source).toContain('align(center + horizon)[2]');
	});

	it('bloc mal écrit : le cadre neutre, jamais une erreur de compilation', () => {
		const source = generateTypst(parseMarkdown(bloc('pieces: jetons')));
		expect(source).toContain(MOTIF_UNAVAILABLE);
		expect(source).not.toContain('data-motif');
	});

	it('un document avec des blocs ```motif compile en PDF', async () => {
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
					'Continue le motif.',
					'',
					bloc(...JETONS, 'case: 0'),
					'',
					bloc(...JETONS, 'solution: oui'),
					'',
					bloc(...ALLUMETTES),
					'',
					bloc(...ALLUMETTES, 'solution: oui'),
					'',
					bloc(...CUBES, 'case: 0'),
					'',
					bloc(...CUBES, 'solution: oui'),
					'',
					bloc('pieces: jetons'),
					''
				].join('\n')
			)
		);
		const pdf = await $typst.pdf({ mainContent: source });
		expect(pdf?.length ?? 0).toBeGreaterThan(1000);

		await expect($typst.pdf({ mainContent: '#box(width: 1cm, ' })).rejects.toBeDefined();
		vi.unstubAllGlobals();
	}, 120_000);
});
