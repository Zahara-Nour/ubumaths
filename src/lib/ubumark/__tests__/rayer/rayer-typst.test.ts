/**
 * Bloc ```rayer → Typst : le texte produit, et une compilation RÉELLE par le compilateur
 * typst.ts (celui de la production, en WebAssembly).
 *
 * Phase 0 (`docs/archive/wip/comptes-mere-ubu-progress.md`) : la grille et ses totaux ; l'élève barre au
 * crayon ; le corrigé imprimé (`solution: oui`) barre les bonnes cases.
 *
 * Témoin : un document cassé est refusé, sinon ce test ne prouverait rien.
 * Hors réseau : polices du dépôt, `fetch` en échec (comme `labyrinthe-typst`).
 */
import { describe, it, expect, vi } from 'vitest';
import { readFileSync } from 'node:fs';
import { resolve } from 'node:path';
import { loadFonts } from '@myriaddreamin/typst.ts/options.init';
import { parseMarkdown } from '#lib/ubumark/index.ts';
import { generateTypst } from '#lib/ubumark/generators/typst-generator.ts';
import { parseRayerContent } from '#lib/ubumark/parser/rayer-parser.ts';
import { ecrireValeur } from '#lib/ubumark/utils/rayer-moteur.ts';
import { RAYER_UNAVAILABLE } from '#lib/ubumark/types/rayer.ts';

const bloc = (...lines: string[]) => ['```rayer', ...lines, '```'].join('\n');
const corps = (source: string) => source.split('\n').slice(1, -1).join('\n');

const A_RAYER = bloc(
	'grille: 4 x 3',
	'nombres: relatifs de -9 à 9',
	'rayer: oui',
	'graine: 5',
	'case: 0'
);
const SOLUTION = bloc('grille: 4 x 3', 'nombres: relatifs de -9 à 9', 'solution: oui', 'graine: 5');

const cases = (source: string) => source.match(/box\(width: [\d.]+cm, height: /g) ?? [];
const barrees = (source: string) => source.match(/#place\(line\(/g) ?? [];

describe('rayer → Typst', () => {
	it('à rayer : 12 cases, 7 totaux, rien de barré', () => {
		const source = generateTypst(parseMarkdown(A_RAYER));
		expect(cases(source)).toHaveLength(12);
		expect(source.match(/text\(weight: "bold"\)/g)).toHaveLength(7);
		expect(barrees(source)).toHaveLength(0);
	});

	it('solution : les bonnes cases barrées, même grille que la question', () => {
		const source = generateTypst(parseMarkdown(SOLUTION));
		const spec = parseRayerContent(corps(SOLUTION)).spec!;
		expect(barrees(source)).toHaveLength(spec.rayees.flat().filter(Boolean).length);
		const question = generateTypst(parseMarkdown(A_RAYER));
		for (const v of spec.valeurs.flat()) expect(question).toContain(`[${ecrireValeur(v, 1)}]`);
		for (const t of spec.totauxLignes) expect(question).toContain(ecrireValeur(t, 1));
	});

	it('les grilles les plus larges acceptées tiennent dans 8,5 cm', () => {
		for (const [colonnes, nombres] of [
			[6, 'relatifs'],
			[4, 'décimaux'],
			[3, 'entiers de 100 à 999']
		] as const) {
			const node = parseMarkdown(bloc(`grille: ${colonnes} x 6`, `nombres: ${nombres}`));
			const source = generateTypst(node);
			if (nombres.startsWith('entiers de 100')) {
				// Hors bornes (99 au plus) : le cadre neutre
				expect(source).toContain(RAYER_UNAVAILABLE);
				continue;
			}
			expect(source).not.toContain(RAYER_UNAVAILABLE);
			const largeur = Number(/box\(width: ([\d.]+)cm/.exec(source)?.[1]);
			expect((colonnes + 1) * largeur).toBeLessThanOrEqual(8.5 + 1e-9);
		}
	});

	it('bloc mal écrit : le cadre neutre, jamais une erreur de compilation', () => {
		const source = generateTypst(parseMarkdown(bloc('grille: 20 x 5')));
		expect(source).toContain(RAYER_UNAVAILABLE);
		expect(source).not.toContain('#grid(');
	});

	it('un document avec des blocs ```rayer compile en PDF', async () => {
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
					'Raye des nombres pour que chaque ligne et chaque colonne donne son total.',
					'',
					A_RAYER,
					'',
					SOLUTION,
					'',
					bloc('grille: 4 x 6', 'nombres: décimaux', 'solution: oui'),
					'',
					bloc('grille: 6 x 6', 'nombres: entiers')
				].join('\n')
			)
		);
		const pdf = await $typst.pdf({
			mainContent: `#show math.equation: set text(font: "Chiphre Math")\n${source}`
		});
		expect(pdf?.length ?? 0).toBeGreaterThan(1000);

		await expect($typst.pdf({ mainContent: '#grid(columns: (1cm, ' })).rejects.toBeDefined();
		vi.unstubAllGlobals();
	}, 120_000);
});
