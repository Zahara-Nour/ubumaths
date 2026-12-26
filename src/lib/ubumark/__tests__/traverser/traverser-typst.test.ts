/**
 * Bloc ```traverser → Typst : le texte produit, et une compilation RÉELLE par le compilateur
 * typst.ts (celui de la production, en WebAssembly). Comme `rayer-typst`.
 */
import { describe, it, expect, vi } from 'vitest';
import { readFileSync } from 'node:fs';
import { resolve } from 'node:path';
import { loadFonts } from '@myriaddreamin/typst.ts/options.init';
import { parseMarkdown } from '#lib/ubumark/index.ts';
import { generateTypst } from '#lib/ubumark/generators/typst-generator.ts';
import { parseTraverserContent } from '#lib/ubumark/parser/traverser-parser.ts';
import { cheminDit } from '#lib/ubumark/utils/traverser-answer.ts';
import { TRAVERSER_UNAVAILABLE } from '#lib/ubumark/types/traverser.ts';

const bloc = (...lines: string[]) => ['```traverser', ...lines, '```'].join('\n');
const TOUT = [
	'grille: 4 x 4',
	'opérations: +, −, ×, carré',
	'contrôles: comparaison, distance, multiple'
];
const typst = (...lines: string[]) => generateTypst(parseMarkdown(bloc(...lines)));
const cases = (source: string) => source.match(/box\(width: 2\.1cm, height: /g) ?? [];
const teintees = (source: string) => source.match(/fill: luma\(225\)/g) ?? [];

describe('traverser → Typst', () => {
	it('à traverser : 16 cases, le départ et la sortie, aucun chemin', () => {
		const source = typst(...TOUT, 'traverser: oui', 'graine: 5', 'case: 0');
		expect(cases(source)).toHaveLength(16);
		expect(source).toContain('Départ : ');
		expect(source).toContain('Sortie : ');
		expect(teintees(source)).toHaveLength(0);
		expect(source).not.toContain('→');
	});

	it('solution : le bon chemin teinté et son calcul, même grille que la question', () => {
		const spec = parseTraverserContent([...TOUT, 'graine: 5'].join('\n')).spec!;
		const source = typst(...TOUT, 'solution: oui', 'graine: 5');
		expect(teintees(source)).toHaveLength(spec.chemin.length);
		expect(source).toContain(cheminDit(spec));
	});

	it('4 colonnes tiennent dans une colonne de fiche (8,8 cm)', () => {
		expect(Number(/#box\(width: ([\d.]+)cm\)/.exec(typst(...TOUT))?.[1])).toBeLessThanOrEqual(8.8);
	});

	it('bloc mal écrit : le cadre neutre, jamais une erreur de compilation', () => {
		const source = typst('grille: 20 x 5');
		expect(source).toContain(TRAVERSER_UNAVAILABLE);
		expect(source).not.toContain('#grid(');
	});

	it('un document avec des blocs ```traverser compile en PDF', async () => {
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
		const corps = [
			typst(...TOUT, 'traverser: oui', 'graine: 5', 'case: 0'),
			...[1, 2, 3, 4, 5, 6].map((g) => typst(...TOUT, 'solution: oui', `graine: ${g}`)),
			typst('grille: 99')
		].join('\n\n');
		const pdf = await $typst.pdf({ mainContent: corps });
		expect(new TextDecoder().decode(pdf!.slice(0, 5))).toBe('%PDF-');
		if (process.env.TRAVERSER_PDF) {
			const { writeFileSync } = await import('node:fs');
			writeFileSync(process.env.TRAVERSER_PDF, pdf!);
		}
		// Témoin : un document cassé est refusé, sinon ce test ne prouverait rien
		await expect($typst.pdf({ mainContent: '#grid(columns: 2, box(' })).rejects.toBeDefined();
		vi.unstubAllGlobals();
	}, 60_000);
});
