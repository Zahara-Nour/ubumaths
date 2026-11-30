/**
 * Bloc ```schema-barres → Typst : compilation RÉELLE par le compilateur typst.ts
 * (celui de la production, en WebAssembly), pas seulement le texte produit.
 *
 * Témoin : un document cassé est refusé, sinon ce test ne prouverait rien.
 * Hors réseau : polices du dépôt, `fetch` en échec (comme `qr-typst-compilation`).
 */
import { it, expect, vi } from 'vitest';
import { readFileSync } from 'node:fs';
import { resolve } from 'node:path';
import { loadFonts } from '@myriaddreamin/typst.ts/options.init';
import { parseMarkdown } from '#lib/ubumark/index.ts';
import { generateTypst } from '#lib/ubumark/generators/typst-generator.ts';

it('un document avec des blocs ```schema-barres compile en PDF', async () => {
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
				'Combien pèse chaque prime ?',
				'',
				'```schema-barres',
				'Or : ? (4) ; 70 € (2)',
				'Argent : ? (4)',
				'Bronze : ? (2,5) ; -80 € (1,5)',
				'total : 320 €',
				'```',
				'',
				'```schema-barres',
				': ? ; ? ; ? ; 7 (0,6)',
				'total : 100',
				'```',
				'',
				'1. Dans une liste :',
				'',
				'   ```schema-barres',
				'   Pastèques : P (3) ; P (3) ; A (2) = 9 €',
				'   Ananas : P (3) ; A (2) = 6 €',
				'   ```',
				'',
				'```schema-barres',
				'sans deux-points',
				'```',
				'',
				'```schema-barres',
				'Tom : ?',
				'Léa : ? ; ?12 = ?48 €',
				'total : ?84 billes',
				'```',
				'',
				'```schema-barres',
				'Tom : ?',
				'Léa : ? ; ?12',
				'total : ?84',
				'solution: oui',
				'```'
			].join('\n')
		)
	);
	const pdf = await $typst.pdf({ mainContent: source });
	expect(pdf?.length ?? 0).toBeGreaterThan(1000);

	await expect($typst.pdf({ mainContent: '#place(dx: 1cm, rect(width: ' })).rejects.toBeDefined();
	vi.unstubAllGlobals();
}, 120_000);
