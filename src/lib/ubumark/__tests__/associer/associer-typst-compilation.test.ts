/**
 * Bloc ```associer → Typst : compilation RÉELLE par le compilateur typst.ts
 * (celui de la production, en WebAssembly), pas seulement le texte produit.
 *
 * Témoin : un document cassé est refusé, sinon ce test ne prouverait rien.
 * Hors réseau : polices du dépôt, `fetch` en échec (comme `horloge-typst-compilation`).
 */
import { it, expect, vi } from 'vitest';
import { readFileSync } from 'node:fs';
import { resolve } from 'node:path';
import { loadFonts } from '@myriaddreamin/typst.ts/options.init';
import { parseMarkdown } from '#lib/ubumark/index.ts';
import { generateTypst } from '#lib/ubumark/generators/typst-generator.ts';

it('un document avec des blocs ```associer compile en PDF', async () => {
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
				'Associe chaque suite à sa nature.',
				'',
				'```associer',
				'case: 0',
				'- $u_{n+1} = u_n + 3$ ->',
				'- $u_{n+1} = 2u_n$ ->',
				'- $u_n = 5 + 2n$ ->',
				'- -> géométrique',
				"- -> ni l'une ni l'autre [#x]",
				'- -> *arithmétique*',
				'```',
				'',
				'```associer',
				"- $f'(x) > 0$ -> +",
				"- $f'(x) < 0$ -> -",
				'- -> > 0 "cité"',
				'- -> 1.',
				'```',
				'',
				'```associer',
				'- a -> 1',
				'- b -> 2',
				'- -> 3',
				'- -> 4',
				'```',
				'',
				// Outil 27 : des horloges dans les éléments, ramenées à 4,5 cm (mesure + réduction)
				'````associer',
				'- ```horloge',
				'  heure: 9 h 30',
				'  ```',
				'  -> 9 h 30',
				'- ```horloge',
				'  heure: 3 h 15',
				'  ```',
				'  -> 3 h 15',
				'- -> 6 h 45',
				'````',
				'',
				// Les autres blocs dessinés sans paquet @preview : chacun compile une fois réduit
				'````associer',
				'- ```collection',
				'  dizaines: 2',
				'  unités: 6',
				'  ```',
				'  -> 26',
				'- ```partage',
				'  forme: bande 8',
				'  gris: 3',
				'  ```',
				'  -> 3/8',
				'- ```monnaie',
				'  billets: 10',
				'  pièces: 2',
				'  ```',
				'  -> 12 €',
				'- ```cubes',
				'  hauteurs: 2 1 1 / 1 0 1',
				'  ```',
				'  -> 6 cubes',
				'- ```solide',
				'  forme: pave 4 2 3',
				'  ```',
				'  -> pavé',
				'- ```schema-barres',
				'  Or : 50 (4) ; 70 (2)',
				'  total : 320 €',
				'  ```',
				'  -> schéma',
				'- -> autre',
				'````'
			].join('\n')
		)
	);
	expect(source).toContain('2.5cm');
	expect(source).toContain('measure(body)');
	// Chaque bloc dessiné, aucun cadre « … indisponible(s) » à la place
	expect(source).not.toMatch(/indisponible/i);
	// Police des formules, posée par le gabarit des fiches (`correction-fonts.ts`)
	const pdf = await $typst.pdf({
		mainContent: `#show math.equation: set text(font: "Chiphre Math")\n${source}`
	});
	expect(pdf?.length ?? 0).toBeGreaterThan(1000);

	await expect($typst.pdf({ mainContent: '#place(dx: 1cm, rect(width: ' })).rejects.toBeDefined();
	vi.unstubAllGlobals();
}, 120_000);
