/**
 * Bloc ```echiquier → Typst : le texte produit, et une compilation RÉELLE par le compilateur
 * typst.ts (celui de la production, en WebAssembly).
 *
 * Tableau de l'auteur en lecture ; à construire : un tableau vide d'une ligne et d'une
 * colonne de plus, et les listes dessous ; `solution: oui` : le tableau de l'auteur.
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
import { ECHIQUIER_UNAVAILABLE } from '#lib/ubumark/types/echiquier.ts';

const bloc = (...lines: string[]) => ['```echiquier', ...lines, '```'].join('\n');

const CORPS = [
	'lignes: prix unitaire ; masse totale ; prix total',
	'colonnes: pommes',
	'cases: 3 €/kg ; 5 kg ; ?',
	'autres lignes: durée',
	'autres colonnes: total'
];
const TABLEAU = bloc(...CORPS);
const QUESTION = bloc(...CORPS, 'construire: oui');
const SOLUTION = bloc(...CORPS, 'construire: oui', 'solution: oui');

/** Nombre de cellules du tableau Typst */
const cellules = (source: string) =>
	(source.match(/#table\(columns: \(([^)]*)\)/)?.[1] ?? '').split(',').length;

describe('echiquier → Typst', () => {
	it('tableau de l’auteur : en-têtes en gras, données écrites', () => {
		const source = generateTypst(parseMarkdown(TABLEAU));
		expect(cellules(source)).toBe(2);
		expect(source).toContain('*prix unitaire*');
		expect(source).toContain('[3 €/\u2060kg]');
		expect(source).not.toContain('Grandeurs');
	});

	it('à construire : tableau vide 4 × 2 (une ligne et une colonne de plus), listes dessous', () => {
		const source = generateTypst(parseMarkdown(QUESTION));
		// 1 colonne d'en-têtes + 2 colonnes vides
		expect(cellules(source)).toBe(3);
		expect(source).not.toContain('*prix unitaire*');
		expect(source).toContain('*Grandeurs :* durée ; masse totale ; prix total ; prix unitaire');
		expect(source).toContain('*Objets :* pommes ; total');
		expect(source).toContain('*Données :* ? ; 3 €/\u2060kg ; 5 kg');
	});

	it('solution : le tableau de l’auteur', () => {
		const source = generateTypst(parseMarkdown(SOLUTION));
		expect(source).toContain('*prix unitaire*');
		expect(source).not.toContain('Grandeurs');
	});

	it('bloc mal écrit : le cadre neutre, jamais une erreur de compilation', () => {
		const source = generateTypst(parseMarkdown(bloc('lignes: a')));
		expect(source).toContain(ECHIQUIER_UNAVAILABLE);
		expect(source).not.toContain('#table(');
	});

	it('un document avec des blocs ```echiquier compile en PDF', async () => {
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
					'Construis l’échiquier.',
					'',
					TABLEAU,
					'',
					QUESTION,
					'',
					SOLUTION,
					'',
					// Caractères spéciaux de Typst dans les données
					bloc('lignes: prix #1 ; masse [kg]', 'colonnes: a_b ; c*d', 'cases: $3 | 4 ; | ?'),
					'',
					bloc('lignes: a'),
					'',
					// Griser (PR 2) : hachures du tableau montré, consigne du tableau à construire
					bloc(...CORPS.slice(0, 3), 'griser: masse totale'),
					'',
					bloc(...CORPS, 'construire: oui', 'griser: masse totale'),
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
