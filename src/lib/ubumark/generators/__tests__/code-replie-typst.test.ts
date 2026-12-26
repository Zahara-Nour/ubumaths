/**
 * Ligne de code plus large que la colonne, dans le PDF (V382)
 * ===========================================================
 *
 * Typst repliait la ligne au bord gauche du bloc : la suite se lisait comme une
 * nouvelle instruction, hors de la fonction. Décision de David (2026-12-25) : la
 * suite reste en retrait sous sa ligne, précédée d'une flèche grise « ↪ ».
 *
 * PDF RÉEL, par le compilateur typst.ts de la production et avec la vraie police du
 * code (les largeurs mesurées en dépendent) ; les lignes imprimées sont lues par pdfjs.
 */
import { beforeAll, describe, expect, it, vi } from 'vitest';
import { readFileSync } from 'node:fs';
import { resolve } from 'node:path';
import { createTypstCompiler } from '@myriaddreamin/typst.ts/compiler';
import { loadFonts } from '@myriaddreamin/typst.ts/options.init';
import { getDocument, OPS } from 'pdfjs-dist/legacy/build/pdf.mjs';
import { parseMarkdown } from '#lib/ubumark/index.ts';
import { generateTypst } from '#lib/ubumark/generators/typst-generator.ts';
import {
	DEFAULT_NOTEBOOK_EXPORT_OPTIONS,
	generateNotebookTypst
} from '#lib/typst/generators/notebook-generator.ts';
import type { NotebookCell, PythonNotebook } from '#lib/types/notebook.ts';

const PAGE_A4 = '#set page(paper: "a4")';
const FIN_EN_TETE = '// ubumark: fin de l’en-tête\n';
const PT_PAR_CM = 28.3465;
const MARGE_CM = 1;
/** Format PDF de `compile` */
const PDF = 1;

/** Une ligne imprimée : sa page, sa hauteur, ses deux bords (points) et son texte */
interface Ligne {
	page: number;
	y: number;
	gauche: number;
	droite: number;
	texte: string;
}

let compilateur: ReturnType<typeof createTypstCompiler>;

beforeAll(async () => {
	const wasm = readFileSync(
		resolve('node_modules/@myriaddreamin/typst-ts-web-compiler/pkg/typst_ts_web_compiler_bg.wasm')
	);
	const police = new Uint8Array(
		readFileSync(resolve('static/typst/fonts/v0.13.1/DejaVuSansMono.ttf'))
	);
	// Hors réseau (cf. coupures-colonnes.test.ts)
	vi.stubGlobal('fetch', () => Promise.reject(new Error('réseau interdit dans ce test')));
	compilateur = createTypstCompiler();
	await compilateur.init({
		getModule: () => wasm,
		beforeBuild: [loadFonts([police], { assets: false })]
	});
}, 120_000);

/** Compile sans erreur ni avertissement, puis ouvre le PDF */
async function compiler(source: string) {
	compilateur.addSource('/main.typ', source);
	const { result, diagnostics } = await compilateur.compile({
		mainFilePath: '/main.typ',
		format: PDF,
		diagnostics: 'full'
	});
	const signales = (diagnostics ?? []).filter((d) => !d.message.startsWith('unknown font family'));
	expect(signales).toEqual([]);
	return getDocument({ data: new Uint8Array(result!) }).promise;
}

/** Couleur de chaque morceau de texte imprimé (1re page), espaces retirées */
async function couleurs(source: string): Promise<{ texte: string; couleur: string }[]> {
	const { fnArray, argsArray } = await (
		await (await compiler(source)).getPage(1)
	).getOperatorList();
	let couleur = '';
	const morceaux: { texte: string; couleur: string }[] = [];
	fnArray.forEach((op, i) => {
		if (op === OPS.setFillRGBColor) couleur = String(argsArray[i]);
		if (op !== OPS.showText) return;
		const glyphes = argsArray[i][0] as (number | { unicode: string })[];
		const texte = glyphes.map((g) => (typeof g === 'number' ? '' : g.unicode)).join('');
		morceaux.push({ texte: serrer(texte), couleur });
	});
	return morceaux.filter((m) => m.texte !== '');
}

/** Les lignes imprimées, de haut en bas */
async function imprimer(source: string): Promise<Ligne[]> {
	const doc = await compiler(source);
	const lignes: Ligne[] = [];
	for (let page = 1; page <= doc.numPages; page++) {
		const { items } = await (await doc.getPage(page)).getTextContent();
		for (const item of items) {
			if (!('str' in item) || item.str.trim() === '') continue;
			const [x, y] = [item.transform[4], item.transform[5]];
			const ligne = lignes.find((l) => l.page === page && Math.abs(l.y - y) < 1);
			if (ligne) {
				ligne.texte += ' ' + item.str.trim();
				ligne.gauche = Math.min(ligne.gauche, x);
				ligne.droite = Math.max(ligne.droite, x + item.width);
			} else {
				lignes.push({ page, y, gauche: x, droite: x + item.width, texte: item.str.trim() });
			}
		}
	}
	const centieme = (v: number) => Math.round(v * 100) / 100;
	return lignes
		.map((l) => ({
			...l,
			y: centieme(l.y),
			gauche: centieme(l.gauche),
			droite: centieme(l.droite)
		}))
		.sort((a, b) => a.page - b.page || b.y - a.y);
}

/** Typst d'un markdown, sur une page dont le texte fait `largeur` cm de large */
function typst(markdown: string, largeur: number, hauteur = 29): string {
	const source = generateTypst(parseMarkdown(markdown));
	expect(source).toContain(PAGE_A4);
	return source.replace(
		PAGE_A4,
		`#set page(width: ${largeur + 2 * MARGE_CM}cm, height: ${hauteur}cm, margin: ${MARGE_CM}cm)`
	);
}

/** Le même document, blocs de code nus : le rendu de Typst sans `ubu-code` */
function sansRepli(source: string): string {
	const nu = source.replace(/#ubu-code\((```[\s\S]*?```)\)/g, '$1');
	expect(nu).not.toBe(source);
	return nu;
}

const bloc = (...code: string[]) => ['```python', ...code, '```'].join('\n');
const serrer = (texte: string) => texte.replace(/[\s↪]/g, '');

const LONGUE = '        if sqrt((x - xA)**2 + (y - yA)**2) < mini and x > 0:';
const COURT = ['def f(x):', '    return x'];

describe('ligne de code trop large', () => {
	it.each([5, 7, 9])(
		'colonne de %i cm : suites fléchées, en retrait sous leur ligne, sans débord',
		async (largeur) => {
			const code = [...COURT, LONGUE, '    y = 1'];
			const lignes = await imprimer(typst(bloc(...code), largeur));
			const [def, , debut, ...reste] = lignes;
			const fin = reste.pop()!;
			expect(fin.texte).toBe('y = 1');
			expect(reste.length).toBeGreaterThan(0);
			for (const suite of reste) {
				expect(suite.texte).toMatch(/^↪ \S/);
				expect(suite.gauche).toBeGreaterThan(debut.gauche + 1);
			}
			expect(debut.texte).not.toContain('↪');
			expect(debut.gauche).toBeGreaterThan(def.gauche + 1);
			const bord = (largeur + MARGE_CM) * PT_PAR_CM;
			for (const l of lignes) expect(l.droite).toBeLessThanOrEqual(bord + 0.1);
			expect(serrer(lignes.map((l) => l.texte).join(''))).toBe(serrer(code.join('')));
		},
		120_000
	);

	it('coupée à une espace, jamais dans un mot quand on peut', async () => {
		const mots = Array.from({ length: 12 }, (_, i) => `mot${i}`);
		const lignes = await imprimer(typst(bloc(mots.join(' ')), 5));
		expect(lignes.length).toBeGreaterThan(1);
		expect(lignes.flatMap((l) => l.texte.replace('↪ ', '').split(/\s+/))).toEqual(mots);
	}, 120_000);

	it('ligne sans espace : coupée au bord, rien de perdu', async () => {
		const mot = 'a'.repeat(150);
		const lignes = await imprimer(typst(bloc(mot), 7));
		expect(lignes.length).toBeGreaterThan(1);
		for (const l of lignes.slice(1)) expect(l.texte).toMatch(/^↪ a+$/);
		expect(serrer(lignes.map((l) => l.texte).join(''))).toBe(mot);
	}, 120_000);

	// Largeur infinie : une erreur ici ferait échouer toute la fiche
	it('bloc seulement mesuré (`measure`) : compile, rien à replier', async () => {
		const source = typst(bloc(LONGUE), 7).replace(
			/#ubu-code\((```[\s\S]*?```)\)/,
			'#context [large #calc.round(measure(ubu-code($1)).width / 1cm)]'
		);
		const lignes = await imprimer(source);
		expect(lignes.map((l) => l.texte).join('')).toMatch(/^large 1\d$/);
	}, 120_000);

	it('retrait plus large que la colonne : se termine, rien de perdu', async () => {
		const lignes = await imprimer(typst(bloc(' '.repeat(60) + 'x = une_valeur + autre'), 3));
		expect(serrer(lignes.map((l) => l.texte).join(''))).toBe('x=une_valeur+autre');
	}, 120_000);

	it("dans une question d'une liste", async () => {
		const md = ['1. On écrit :', '', '   ```python', `   ${LONGUE}`, '   ```'].join('\n');
		const lignes = await imprimer(typst(md, 7));
		expect(lignes.at(-1)!.texte).toMatch(/^↪ /);
	}, 120_000);

	it('départ d’un bloc python-a-ecrire', async () => {
		const md = [
			'```python-a-ecrire',
			'fonction: f',
			'depart: |',
			'  def f(x):',
			`  ${LONGUE}`,
			'          return ...',
			'solution: |',
			'  def f(x):',
			'      return x',
			'essais: f(2)',
			'```'
		].join('\n');
		const lignes = await imprimer(typst(md, 7));
		expect(lignes.some((l) => l.texte.startsWith('↪ '))).toBe(true);
	}, 120_000);
});

describe('code qui tient dans la colonne : le rendu de Typst, au point près', () => {
	const TEXTE = ['AVANT', '', bloc(...COURT, '', ...COURT), '', 'APRES'].join('\n');

	it.each([
		['espacement ordinaire', ''],
		['espacement de bloc choisi par le style', '#set block(spacing: 1.8em)\n']
	])(
		'%s',
		async (_nom, style) => {
			const source = typst(TEXTE, 19).replace(FIN_EN_TETE, style + FIN_EN_TETE);
			expect(await imprimer(source)).toEqual(await imprimer(sansRepli(source)));
		},
		120_000
	);

	// Un `layout` autour du bloc entier laissait « QUESTION : » seul en bas de page
	it('mêmes coupures de page, à toutes les hauteurs', async () => {
		const md = ['1. QUESTION :', '', '   ```', '   u = 1', '   v = 2', '   w = 3', '   ```'];
		const pages = new Set<number>();
		for (let vide = 0; vide <= 6; vide += 0.25) {
			const source = typst(md.join('\n'), 8, 8).replace(
				FIN_EN_TETE,
				`${FIN_EN_TETE}#v(${vide}cm)\n`
			);
			const lignes = await imprimer(source);
			expect(lignes, `${vide} cm`).toEqual(await imprimer(sansRepli(source)));
			pages.add(lignes[0].page);
		}
		// Le balayage passe bien par la coupure
		expect([...pages]).toEqual([1, 2]);
	}, 120_000);
});

describe('PDF des carnets Python', () => {
	const COMMENTAIRE = '# on garde la plus petite distance trouvée jusqu’ici dans toute la liste';
	const LIGNE = `        mini = sqrt((x - xA)**2 + (y - yA)**2) ${COMMENTAIRE}`;
	const cellule = (reste: Partial<NotebookCell>) =>
		({
			id: 'c',
			type: 'code',
			source: '',
			outputs: [],
			execution_count: 1,
			...reste
		}) as NotebookCell;

	function carnet(...cells: NotebookCell[]): string {
		const notebook = {
			id: 'n',
			title: 'Essai',
			description: null,
			content: { version: '1.0', metadata: {}, cells },
			author_id: 'a',
			is_public: false
		} as unknown as PythonNotebook;
		return generateNotebookTypst({
			notebook,
			options: { ...DEFAULT_NOTEBOOK_EXPORT_OPTIONS, includeCoverPage: false }
		});
	}

	it('cellule de code : suite fléchée, en retrait', async () => {
		const lignes = await imprimer(
			carnet(cellule({ source: `def f():\n${LIGNE}\n    return mini` }))
		);
		const i = lignes.findIndex((l) => l.texte.startsWith('mini = sqrt'));
		expect(lignes[i + 1].texte).toMatch(/^↪ \S/);
		expect(lignes[i + 1].gauche).toBeGreaterThan(lignes[i].gauche + 1);
		expect(serrer(lignes[i].texte + lignes[i + 1].texte)).toBe(serrer(LIGNE));
		expect(lignes[i + 2].texte).toBe('return mini');
	}, 120_000);

	it('la suite d’un commentaire coupé garde la couleur du commentaire', async () => {
		const morceaux = await couleurs(carnet(cellule({ source: LIGNE })));
		const debut = morceaux.findIndex((m) => m.texte.startsWith('#'));
		const commentaire = morceaux.slice(debut);
		expect(commentaire.map((m) => m.texte).join('')).toBe(serrer(COMMENTAIRE));
		expect(new Set(commentaire.map((m) => m.couleur)).size).toBe(1);
		// Témoin : le code, lui, n'est pas de cette couleur
		expect(morceaux.find((m) => m.texte.startsWith('mini'))!.couleur).not.toBe(
			commentaire[0].couleur
		);
	}, 120_000);

	it('test à faire passer : suite fléchée', async () => {
		const code = `assert f(${Array.from({ length: 40 }, (_, i) => i).join(', ')}) == 3`;
		const lignes = await imprimer(
			carnet(cellule({ type: 'checkpoint', checkpoint: { mode: 'assert', code } } as never))
		);
		expect(lignes.at(-1)!.texte).toMatch(/^↪ .*== 3$/);
	}, 120_000);

	it('caractère composé coupé par une couleur : rien de perdu en fin de ligne', async () => {
		const source = `t = [${'"\u0301", '.repeat(30)}"ABCDEFGHIJ"]`;
		const lignes = await imprimer(carnet(cellule({ source })));
		// Guillemets imprimés, mais que pdfjs ne relit pas à côté d'un accent combinant
		expect(lignes.at(-1)!.texte).toMatch(/ABCDEFGHIJ\W*\]$/);
		expect(lignes.some((l) => l.texte.startsWith('↪'))).toBe(true);
	}, 120_000);

	it('ligne plus haute qu’une page : tout est imprimé', async () => {
		const source = `data = [${Array.from({ length: 2500 }, (_, i) => i).join(', ')}]\nprint("APRES")`;
		const texte = (await imprimer(carnet(cellule({ source })))).map((l) => l.texte).join('');
		expect(texte).toContain('2499]');
		expect(texte).toContain('print("APRES")');
	}, 120_000);

	it('des milliers d’espaces dans une ligne : le PDF compile', async () => {
		const source = `x = 1${' '.repeat(10_100)}# FIN`;
		const texte = (await imprimer(carnet(cellule({ source })))).map((l) => l.texte).join('');
		expect(texte).toContain('# FIN');
	}, 120_000);

	it('sortie du programme : pas du code, repliée sans flèche', async () => {
		const text = Array.from({ length: 60 }, (_, i) => i).join(', ');
		const lignes = await imprimer(
			carnet(cellule({ source: 'f()', outputs: [{ output_type: 'stream', name: 'stdout', text }] }))
		);
		expect(lignes.map((l) => l.texte).join('')).not.toContain('↪');
	}, 120_000);
});
