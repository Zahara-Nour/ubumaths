/**
 * Formules des lots « typst-formules-3 » et « typst-formules-4 » : compilation RÉELLE
 * par le compilateur de la production (typst.ts), avec les polices de l'énoncé puis celles du corrigé. Une seule
 * variable inconnue (`varphi`, V374) faisait échouer tout le PDF.
 *
 * Témoin : `$varphi$` est refusé, sinon ce test ne prouverait rien.
 */
import { afterAll, beforeAll, expect, it, vi } from 'vitest';
import { readFileSync } from 'node:fs';
import { resolve } from 'node:path';
import { loadFonts } from '@myriaddreamin/typst.ts/options.init';
import { parseMarkdown } from '#lib/ubumark/index.ts';
import { generateTypst } from '#lib/ubumark/generators/typst-generator.ts';
import { CORRECTION_FONT_RULES } from '#lib/typst/correction-fonts.ts';

const FORMULES = [
	'$\\varphi(x)$, $\\varepsilon>0$, $k\\vartheta$, $\\varpi$, $2\\varrho$, $\\varsigma$, $\\phi$, $\\epsilon$',
	'$v_nu_n$, $x^23$, $u_12$, $\\sin^245$, $n\\dbinom{n}{n}$, $k\\binom{n}{k}$, $2\\binom{5}{2}$',
	'$a\\phantom{=}b$, $\\hphantom{00}7$, $\\vec{\\imath}$, $(O\\,;\\vec{\\imath},\\vec{\\jmath})$',
	'$\\lfloor y\\rfloor$, $\\left\\lfloor\\dfrac{x}{2}\\right\\rfloor$, $\\lceil y\\rceil$',
	'$2+\\cfrac{1}{3+\\cfrac{1}{4+\\cfrac{1}{5}}}$, $\\dfrac{1-\\dfrac{2}{n}}{2+\\dfrac{3}{n^2}}$',
	'$\\begin{pmatrix}\\frac{1}{2}\\\\\\frac{1}{6}\\end{pmatrix}$',
	'$a+\\displaystyle\\int_0^1 f(x,y)\\,dx$, $\\displaystyle\\lim_{x\\to 0} [0;1[$, $\\left\\{\\displaystyle\\sum_{k=1}^n k ; 2\\right\\}$',
	'$$\\begin{align*}\\overrightarrow{IJ}&=\\overrightarrow{IB}+\\overrightarrow{BJ}\\\\&\\approx\\dfrac{1}{2}\\binom{5}{2}\\quad\\text{car } x>0\\\\&\\phantom{=}+\\int_0^1 f(x,y)\\,dx\\\\x\\end{align*}$$',
	'$$\\begin{align*}a &= 1 & b &= 2\\\\ c&=3\\end{align*}$$',
	'$$\\begin{align*}a & \\dfrac{1}{2}\\\\ b\\end{align*}$$',
	// `\ ` en fin de groupe : son antislash seul échappait le `$` fermant
	'$$\\begin{align*}\\int_0^1 x\\,dx\\ &= \\lim_{x\\to0} f(x)\\ \\\\ &= 2\\end{align*}$$',
	'$f(x)=\\begin{cases}\\displaystyle\\frac{x}{2}\\ & \\text{si } x>0\\\\ 0 & \\text{sinon}\\end{cases}$',
	'$\\left(\\displaystyle\\frac{1}{2}\\ \\right)$, ${\\displaystyle\\frac12\\ }x$',
	'$\\begin{pmatrix}\\displaystyle\\frac{1}{2}\\ \\\\ 3\\end{pmatrix}$',
	'The $y$-coordinate, 29,8 km/s.',
	// V414 : `\!` seul, en indice, en argument, dans un align* et dans un tableau
	'$P\\!\\left(A\\right)$, $x_{\\!A}$, $\\dfrac{a\\!b}{2}$, $\\begin{pmatrix}a\\!b\\\\2\\end{pmatrix}$',
	'$$\\begin{align*}P\\!\\left(A\\right)&=\\int_c^d\\!f(x)\\,dx\\\\&=2\\end{align*}$$',
	'| a | b |\n|---|---|\n| $P\\!(A)$ | $\\int_c^d x\\,dx$ |'
];

const NOMS_POLICES = [
	'ShantellSans-Light.ttf',
	'ShantellSans-Bold.ttf',
	'ChiphreMath.ttf',
	'ChiphreMath-Bold.ttf'
];

let compiler: { pdf: (o: { mainContent: string }) => Promise<Uint8Array | undefined> };

beforeAll(async () => {
	const { $typst } = await import('@myriaddreamin/typst.ts/dist/esm/contrib/snippet.mjs');
	const wasm = readFileSync(
		resolve('node_modules/@myriaddreamin/typst-ts-web-compiler/pkg/typst_ts_web_compiler_bg.wasm')
	);
	const fonts = NOMS_POLICES.map(
		(f) => new Uint8Array(readFileSync(resolve('static/fonts/chiphre-math-typst', f)))
	);
	vi.stubGlobal('fetch', () => Promise.reject(new Error('réseau interdit dans ce test')));
	$typst.setCompilerInitOptions({
		getModule: () => wasm,
		beforeBuild: [loadFonts(fonts, { assets: false })]
	});
	compiler = $typst;
}, 120_000);

afterAll(() => vi.unstubAllGlobals());

// Chiphre Math dans les deux cas : le compilateur du test n'a pas New Computer Modern
const enTete = (code: string) =>
	code.replace(/\/\/ ubumark: fin[^\n]*\n/, (fin) => `${fin}${CORRECTION_FONT_RULES}\n`);

it.each(FORMULES)('compile : %s', async (formule) => {
	const pdf = await compiler.pdf({ mainContent: enTete(generateTypst(parseMarkdown(formule))) });
	expect(pdf?.length ?? 0).toBeGreaterThan(1000);
});

it('témoin : une variable inconnue est refusée', async () => {
	await expect(
		compiler.pdf({ mainContent: `${CORRECTION_FONT_RULES}\n$varphi$` })
	).rejects.toBeDefined();
});
