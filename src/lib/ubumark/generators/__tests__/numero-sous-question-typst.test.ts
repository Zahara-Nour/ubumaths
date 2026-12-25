/**
 * Au PDF, une question qui commence par sa sous-question (« 3) a) … ») a ses deux
 * numéros sur la même ligne, même quand la première ligne de a) porte une fraction
 * (V387, validé par David le 2026-12-25). Avant, « 3) » était posé en haut du bloc
 * et « a) » suivait la ligne de base, descendue par la fraction.
 *
 * Mise en page réelle, par le compilateur typst.ts de la production : hauteur de
 * chaque texte lue dans le PDF par pdfjs.
 */
import { beforeAll, describe, expect, it, vi } from 'vitest';
import { readFileSync } from 'node:fs';
import { resolve } from 'node:path';
import { loadFonts } from '@myriaddreamin/typst.ts/options.init';
import { parseMarkdown } from '#lib/ubumark/index.ts';
import { generateTypst } from '../typst-generator';

const FRACTION = '$\\dfrac{1}{1+\\dfrac{1}{x}}$ TEXTE';

// Seule police mathématique chargée hors réseau
const POLICE_MATHS = '#show math.equation: set text(font: "Chiphre Math")\n';

interface Morceau {
	texte: string;
	x: number;
	/** Bord droit */
	fin: number;
	y: number;
}

beforeAll(async () => {
	const wasm = readFileSync(
		resolve('node_modules/@myriaddreamin/typst-ts-web-compiler/pkg/typst_ts_web_compiler_bg.wasm')
	);
	const fonts = ['ShantellSans-Light.ttf', 'ShantellSans-Bold.ttf', 'ChiphreMath.ttf'].map(
		(f) => new Uint8Array(readFileSync(resolve('static/fonts/chiphre-math-typst', f)))
	);
	vi.stubGlobal('fetch', () => Promise.reject(new Error('réseau interdit dans ce test')));
	const { $typst } = await import('@myriaddreamin/typst.ts/dist/esm/contrib/snippet.mjs');
	$typst.setCompilerInitOptions({
		getModule: () => wasm,
		beforeBuild: [loadFonts(fonts, { assets: false })]
	});
}, 120_000);

/** Morceaux de texte de la page 1, avec leur ligne de base (`y`) et leur bord gauche */
async function morceaux(markdown: string): Promise<Morceau[]> {
	const { $typst } = await import('@myriaddreamin/typst.ts/dist/esm/contrib/snippet.mjs');
	const pdf = await $typst.pdf({
		mainContent: POLICE_MATHS + generateTypst(parseMarkdown(markdown))
	});
	const { getDocument } = await import('pdfjs-dist/legacy/build/pdf.mjs');
	const doc = await getDocument({ data: new Uint8Array(pdf!) }).promise;
	const { items } = await (await doc.getPage(1)).getTextContent();
	return items.flatMap((item) =>
		'str' in item && item.str.trim()
			? [
					{
						texte: item.str,
						x: item.transform[4],
						fin: item.transform[4] + item.width,
						y: item.transform[5]
					}
				]
			: []
	);
}

/** Le premier morceau qui contient `texte` (pdfjs peut réunir « 3) a) » en un seul) */
function trouver(tous: Morceau[], texte: string): Morceau {
	const morceau = tous.find((m) => m.texte.includes(texte));
	if (!morceau) throw new Error(`« ${texte} » absent : ${tous.map((m) => m.texte).join(' | ')}`);
	return morceau;
}

describe('question qui commence par sa sous-question : numéros sur la même ligne', () => {
	it.each([
		[
			'une fraction en première ligne de a)',
			`1. UN\n2.\n   1. ${FRACTION}\n   2. AUTRE`,
			['2)', 'a)']
		],
		[
			'a) collée à la formule centrée qui la suit',
			`1. UN\n2.\n   1. ${FRACTION} :\n\n      $$x^2=4$$\n\n   2. AUTRE`,
			['2)', 'a)']
		],
		['trois niveaux', `1. UN\n2.\n   1.\n      1. ${FRACTION}\n      2. AUTRE`, ['2)', 'a)', 'i)']],
		[
			'sous-questions en colonnes',
			`1. UN\n2.\n   :colonnes 2\n   1. ${FRACTION}\n   2. AUTRE`,
			['2)', 'a)']
		]
	])(
		'%s',
		async (_nom, markdown, numeros) => {
			const tous = await morceaux(markdown);
			const ligne = trouver(tous, 'TEXTE').y;
			for (const numero of numeros) {
				expect(trouver(tous, numero).y, numero).toBeCloseTo(ligne, 1);
			}
		},
		120_000
	);

	it('le numéro garde sa place à gauche', async () => {
		const tous = await morceaux(`1. UN\n2.\n   1. ${FRACTION}\n   2. AUTRE\n3. TROIS`);
		const temoin = await morceaux('1. UN\n2. DEUX\n3. TROIS');
		for (const numero of ['1)', '2)', '3)']) {
			expect(trouver(tous, numero).x, numero).toBeCloseTo(trouver(temoin, numero).x, 1);
		}
	}, 120_000);

	it('trois niveaux : chaque numéro à la place qu’il a sur sa propre ligne', async () => {
		const seuls = await morceaux('1. UN\n   1. DEUX\n      1. TROIS');
		const reunis = await morceaux(`1.\n   1.\n      1. TROIS`);
		expect(trouver(reunis, '1)').x).toBeCloseTo(trouver(seuls, '1)').x, 1);
		expect(trouver(reunis, 'TROIS').fin).toBeCloseTo(trouver(seuls, 'TROIS').fin, 1);
	}, 120_000);
});

describe('ce qui ne change pas', () => {
	it('a) qui commence par une formule centrée : les deux numéros en haut du bloc', () => {
		const typst = generateTypst(parseMarkdown('1.\n   1. $$x^2=4$$\n   2. AUTRE'));
		expect(typst).toContain(
			'#ubu-item-bloc(numbering("1)", 1), w: "1)")[#ubu-item-bloc(numbering("a)", 1), w: "a)")['
		);
	});

	it('question qui commence par une phrase : son numéro reste le sien', () => {
		const typst = generateTypst(parseMarkdown('1. PHRASE\n   1. a\n   2. b'));
		expect(typst).not.toContain('avant: ((');
	});
});
