/**
 * Bloc ```collection dans une colonne étroite (V339, décision de David du 2026-12-21)
 * ===================================================================================
 *
 * Une fiche à deux colonnes n'offre qu'environ 8,5 cm par colonne. Une collection
 * plus large que la place qu'on lui donne rétrécit en entier (proportions gardées) ;
 * une collection qui tient garde sa taille. Mise en page RÉELLE par le compilateur
 * typst.ts de la production : on mesure le bloc posé dans une largeur donnée.
 */
import { beforeAll, describe, expect, it, vi } from 'vitest';
import { readFileSync } from 'node:fs';
import { resolve } from 'node:path';
import { createTypstCompiler } from '@myriaddreamin/typst.ts/compiler';
import { loadFonts } from '@myriaddreamin/typst.ts/options.init';
import { generateCollectionTypst } from '#lib/ubumark/generators/collection-typst.ts';
import { parseCollectionContent } from '#lib/ubumark/parser/collection-parser.ts';

type Compilateur = ReturnType<typeof createTypstCompiler>;

let compilateur: Compilateur;

beforeAll(async () => {
	const wasm = readFileSync(
		resolve('node_modules/@myriaddreamin/typst-ts-web-compiler/pkg/typst_ts_web_compiler_bg.wasm')
	);
	const fonts = ['ShantellSans-Light.ttf', 'ShantellSans-Bold.ttf', 'ChiphreMath.ttf'].map(
		(f) => new Uint8Array(readFileSync(resolve('static/fonts/chiphre-math-typst', f)))
	);
	// Hors réseau (cf. qr-typst-compilation.test.ts)
	vi.stubGlobal('fetch', () => Promise.reject(new Error('réseau interdit dans ce test')));
	compilateur = createTypstCompiler();
	await compilateur.init({
		getModule: () => wasm,
		beforeBuild: [loadFonts(fonts, { assets: false })]
	});
}, 120_000);

/** Mesures (cm) du bloc lues dans le document compilé */
interface Mesures {
	/** Largeur naturelle, sans limite de place */
	naturelle: number;
	/** Hauteur posée dans une colonne étroite */
	hauteurEtroite: number;
	/** Hauteur posée sur une largeur large (rien à réduire) */
	hauteurLarge: number;
}

const ETROITE_CM = 8;
const LARGE_CM = 40;

/**
 * Le bloc mesuré par Typst. `measure` borne la largeur à la place offerte (un dessin
 * qui déborde y paraît juste à sa taille) : on lit la HAUTEUR, qui ne triche pas. Un
 * dessin réduit pour tenir dans la colonne y est plus bas d'autant.
 */
async function mesurer(lignes: string[]): Promise<Mesures> {
	const bloc = generateCollectionTypst(parseCollectionContent(lignes.join('\n')));
	const source = [
		'#set page(paper: "a4")',
		`#let bloc = [${bloc}]`,
		'#context {',
		'  let naturelle = measure(bloc).width.cm()',
		`  let etroite = measure(width: ${ETROITE_CM}cm, bloc).height.cm()`,
		`  let large = measure(width: ${LARGE_CM}cm, bloc).height.cm()`,
		'  [#metadata((naturelle, etroite, large)) <mesure>]',
		'}'
	].join('\n');
	compilateur.addSource('/main.typ', source);
	const valeurs = await compilateur.runWithWorld({ mainFilePath: '/main.typ' }, async (monde) => {
		const { diagnostics } = await monde.compile({ diagnostics: 'full' });
		const signales = (diagnostics ?? []).filter(
			(d: { message: string }) => !d.message.startsWith('unknown font family')
		);
		expect(signales).toEqual([]);
		return monde.query({ selector: '<mesure>', field: 'value' }) as Promise<number[][]>;
	});
	expect(valeurs).toHaveLength(1);
	const [naturelle, hauteurEtroite, hauteurLarge] = valeurs[0];
	return { naturelle, hauteurEtroite, hauteurLarge };
}

const DEUX_COLLECTIONS = [
	'dizaines: 2 ; 3',
	'unités: 8 ; 1',
	'dessin: paquets',
	'légendes: Léa ; Tom'
];

describe('bloc ```collection dans une colonne étroite (V339)', () => {
	it.each([
		['deux collections côte à côte', DEUX_COLLECTIONS],
		['trois collections côte à côte', ['unités: 30 ; 40 ; 50']],
		['un bloc à construire (réserve et cadre)', ['construire: 1205']]
	])(
		'%s : réduit en entier pour tenir dans la colonne',
		async (_nom, lignes) => {
			const m = await mesurer(lignes);
			// Témoin : le dessin est bien plus large que la colonne
			expect(m.naturelle).toBeGreaterThan(ETROITE_CM + 0.5);
			// Réduit d'autant qu'il faut pour tenir : la hauteur suit, proportions gardées
			expect(m.hauteurEtroite / m.hauteurLarge).toBeCloseTo(ETROITE_CM / m.naturelle, 2);
		},
		60_000
	);

	it('dans une cellule de tableau : compile sans erreur ni avertissement', async () => {
		const bloc = generateCollectionTypst(parseCollectionContent(DEUX_COLLECTIONS.join('\n')));
		compilateur.addSource('/main.typ', `#table(columns: (4cm, 1fr), [${bloc}], [Texte])`);
		await compilateur.runWithWorld({ mainFilePath: '/main.typ' }, async (monde) => {
			const { diagnostics } = await monde.compile({ diagnostics: 'full' });
			const signales = (diagnostics ?? []).filter(
				(d: { message: string }) => !d.message.startsWith('unknown font family')
			);
			expect(signales).toEqual([]);
		});
	}, 60_000);

	it('une collection qui tient garde sa taille', async () => {
		const m = await mesurer(['dizaines: 3', 'unités: 7']);
		expect(m.naturelle).toBeLessThan(ETROITE_CM);
		expect(m.hauteurEtroite).toBeCloseTo(m.hauteurLarge, 3);
	}, 60_000);
});
