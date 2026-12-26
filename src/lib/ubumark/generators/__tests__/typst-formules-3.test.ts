/**
 * Formules justes à l'écran, fausses au PDF (lot « typst-formules-3 », écarts V372 à V410).
 * Comportements validés par David le 2026-12-26. La compilation réelle de ces mêmes
 * formules est vérifiée par `typst-formules-3-compilation.test.ts`.
 */
import { describe, expect, it } from 'vitest';
import { parseMarkdown } from '#lib/ubumark/index.ts';
import {
	convertLatexToTypstMath,
	escapeTypst,
	generateTypst
} from '#lib/ubumark/generators/typst-generator.ts';

/** Typst d'un énoncé, sans l'en-tête */
function typst(markdown: string): string {
	const code = generateTypst(parseMarkdown(markdown));
	return code.slice(code.indexOf('// ubumark: fin'));
}

const align = (contenu: string) => typst(`$$\\begin{align*}${contenu}\\end{align*}$$`);

describe('V374 : variantes des lettres grecques', () => {
	it.each([
		['\\varphi', 'phi'],
		['\\varepsilon', 'epsilon'],
		['\\vartheta', 'theta.alt'],
		['\\varpi', 'pi.alt'],
		['\\varrho', 'rho.alt'],
		['\\varsigma', 'sigma.alt'],
		['\\phi', 'phi'],
		['\\epsilon', 'epsilon']
	])('%s → %s', (latex, attendu) => {
		expect(convertLatexToTypstMath(latex)).toBe(attendu);
	});

	it('collée à une lettre, un chiffre ou une parenthèse', () => {
		expect(convertLatexToTypstMath('k\\vartheta2')).toBe('k theta.alt 2');
		expect(convertLatexToTypstMath('\\varphi(x)')).toBe('phi (x)');
	});
});

describe('V372, V403 : un indice ou un exposant sans accolades prend un seul caractère', () => {
	it.each([
		['v_nu_n', 'v_n u_n'],
		['x^23', 'x^2 3'],
		['u_12', 'u_1 2'],
		['\\sin^245', 'sin^2 45'],
		['x^{23}', 'x^(23)'],
		['x^2y', 'x^2y']
	])('%s → %s', (latex, attendu) => {
		expect(convertLatexToTypstMath(latex)).toBe(attendu);
	});
});

describe('V391, V396 : coefficients binomiaux', () => {
	it('collé à une lettre', () => {
		expect(convertLatexToTypstMath('n\\binom{n}{k}')).toBe('n binom(n, k)');
	});

	it('\\dbinom : toujours en grand', () => {
		expect(convertLatexToTypstMath('n\\dbinom{n}{n}')).toBe('n display(binom(n, n))');
	});

	it('\\binom au fil du texte ou dans une fraction : petit', () => {
		expect(typst('Soit $\\binom{5}{2}$.')).toContain('$binom(5, 2)$');
		expect(align('P&=\\dfrac{\\binom{5}{2}}{3}')).toContain('display(frac(binom(5, 2), 3))');
	});

	it('\\binom dans un align* : en grand', () => {
		expect(align('P&=\\binom{5}{2}')).toContain('[$display(binom(5, 2))$]');
	});

	it('argument à accolades imbriquées', () => {
		expect(convertLatexToTypstMath('\\binom{n_{1}}{k}')).toBe('binom(n_(1), k)');
	});
});

describe('V373 : \\phantom laisse un blanc', () => {
	it('\\phantom et \\hphantom', () => {
		expect(convertLatexToTypstMath('a\\phantom{=}b')).toBe('a #hide[$=$];b');
		expect(convertLatexToTypstMath('\\hphantom{00}7')).toBe('#hide[$00$];7');
	});

	it('en tête d’une ligne d’align* : dans la colonne des signes', () => {
		expect(align('x&=1\\\\&\\phantom{=}+2')).toContain('([], [$#hide[$=$];$], [$+2$], [])');
	});
});

describe('V386, V402 : parties entières, i et j sans point', () => {
	it('\\lfloor … \\rfloor, \\lceil … \\rceil', () => {
		expect(convertLatexToTypstMath('\\lfloor y\\rfloor')).toBe('floor.l y floor.r');
		expect(convertLatexToTypstMath('2\\lceil y\\rceil')).toBe('2 ceil.l y ceil.r');
	});

	it('avec \\left et \\right : grandissent', () => {
		expect(convertLatexToTypstMath('\\left\\lfloor\\frac{x}{2}\\right\\rfloor')).toMatch(
			/^lr\(\s*floor\.l\s+frac\(x, 2\)\s*floor\.r\s*\)$/
		);
	});

	it('\\vec{\\imath}, \\vec{\\jmath}', () => {
		expect(convertLatexToTypstMath('\\vec{\\imath}')).toBe('arrow(dotless.i)');
		expect(convertLatexToTypstMath('\\vec{\\jmath}')).toBe('arrow(dotless.j)');
	});
});

describe('V404 : fractions à étages en taille normale', () => {
	it('\\cfrac', () => {
		expect(typst('Soit $2+\\cfrac{1}{3+\\cfrac{1}{4}}$.')).toContain(
			'2+display(frac(1, 3+display(frac(1, 4))))'
		);
	});

	it('\\dfrac dans une \\dfrac, au fil du texte et en formule centrée', () => {
		expect(typst('Soit $\\dfrac{1-\\dfrac{2}{n}}{2}$.')).toContain(
			'display(frac(1-display(frac(2, n)), 2))'
		);
		expect(typst('$$\\dfrac{1-\\dfrac{2}{n}}{2}$$')).toContain(
			'$ frac(1-display(frac(2, n)), 2) $'
		);
	});

	it('\\frac dans une \\dfrac et \\dfrac en exposant : réduites, comme avant', () => {
		expect(typst('Soit $\\dfrac{\\frac{1}{2}}{3}$.')).toContain('display(frac(frac(1, 2), 3))');
		expect(typst('Soit $x^{\\dfrac{1}{2}}$.')).toContain('x^(frac(1, 2))');
	});

	it('trop large pour la colonne : l’étage du dedans reste réduit lui aussi', () => {
		const large = 'a+b+c+d+e+f+g+h+i+j+k+l+m+n+o+p+q';
		expect(typst(`Soit $\\dfrac{${large}+\\dfrac{1}{2}}{3}$.`)).not.toContain('display(');
	});
});

describe('V394, V405, V391 : grandes formules dans un align*', () => {
	it('intégrale : grande dans un align*', () => {
		expect(align('I&=\\int_0^1 x')).toContain('[$display(#$integral_0^1 x$)$]');
	});

	it('\\displaystyle : jusqu’à la fin du groupe', () => {
		expect(convertLatexToTypstMath('a+\\displaystyle\\int_0^1 x')).toBe(
			'a+ display(#$integral_0^1 x$)'
		);
		expect(convertLatexToTypstMath('\\frac{\\displaystyle\\sum k}{2}')).toBe(
			'frac( display(#$sum k$), 2)'
		);
		expect(convertLatexToTypstMath('\\displaystyle x+1')).toBe('x+1');
	});

	it('fraction après un signe autre que = (\\approx) : même grille, même taille', () => {
		expect(align('x&\\approx\\dfrac{1}{3}')).toContain('[$approx$], [$display(frac(1, 3))$]');
	});

	it('\\frac d’un align* : en grand, \\tfrac : petite', () => {
		expect(align('x&=\\frac{1}{3}')).toContain('[$display(frac(1, 3))$]');
		expect(align('x&=\\tfrac{1}{3}')).toContain('[$inline(frac(1, 3))$]');
	});

	it('align* sans signe reconnu : fractions en grand aussi', () => {
		expect(align('x&\\dfrac{1}{3}')).toContain('[$display(frac(1, 3))$]');
	});
});

describe('V381 : deux égalités par ligne', () => {
	it('deux groupes de colonnes séparés', () => {
		const code = align('a &= 1 & b &= 2\\\\ c&=3 & d&=4');
		expect(code).toContain('#ubu-grille(7,');
		expect(code).toContain('([$a$], [$=$], [$1$], [#h(2em)$b$], [$=$], [$2$], [])');
		expect(code).toContain('([$c$], [$=$], [$3$], [#h(2em)$d$], [$=$], [$4$], [])');
	});

	it('`a &\\iff& b` : toujours une seule égalité', () => {
		expect(align('a &\\iff& b')).toContain('([$a$], [$<=>$], [$b$], [])');
	});
});

describe('V410 : signe = sur la ligne de base de sa ligne', () => {
	it('les cellules passent par `ubu-grille`, défini une seule fois', () => {
		const code = generateTypst(
			parseMarkdown('$$\\begin{align*}\\overrightarrow{IJ}&=\\overrightarrow{IB}\\end{align*}$$')
		);
		expect(code.split('#let ubu-grille(')).toHaveLength(2);
		expect(code).toContain('#ubu-grille(4,');
		expect(code).not.toContain('horizon, center + horizon');
	});
});

describe('V406 : `\\\\\\frac` dans une matrice', () => {
	it('deux lignes, fraction entière', () => {
		expect(
			convertLatexToTypstMath('\\begin{pmatrix}\\frac{1}{2}\\\\\\frac{1}{6}\\end{pmatrix}')
		).toBe('mat(delim: "(", frac(1, 2); frac(1, 6))');
	});

	it('`\\\\dfrac` : saut de ligne, pas une fraction marquée', () => {
		expect(typst('$a\\\\dfrac{1}{2}$')).not.toContain('u b u');
	});
});

describe('V409 : étiquette de tableau de variations', () => {
	it('\\dfrac en taille normale', () => {
		const code = typst(
			'```variation\nvariable: x\ndomain: 0, 1\nsign: \\dfrac{1}{x}\n0: +\n1: +\n```'
		);
		expect(code).toContain('([$display(frac(1, x))$], "s")');
	});
});

describe('V378, V408 : pas de coupure de ligne', () => {
	it('entre une formule et le trait d’union qui la suit', () => {
		expect(typst('The $y$-coordinate.')).toContain('$y$\u2060-coordinate');
		expect(typst('Soit $y$ - un nombre.')).toContain('$y$ - un');
	});

	it.each(['km/s', 'm/s²', 'tr/min', 'kWh/an', '€/kg'])('dans l’unité %s', (unite) => {
		expect(escapeTypst(`29,8 ${unite} ici`)).toBe(`29,8 ${unite.replace('/', '/\u2060')} ici`);
	});

	it('ni dans une adresse, ni entre deux mots longs', () => {
		expect(escapeTypst('https://chiph.re/aide/ici')).toBe('https://chiph.re/aide/ici');
		expect(escapeTypst('entrée/sortie')).toBe('entrée/sortie');
	});
});

// Relecture du 2026-12-26 : cas voisins des précédents, trouvés en essayant
describe('interactions entre les règles', () => {
	it('fraction sans accolades : même taille que ses voisines', () => {
		expect(align('A&=\\frac12+\\frac{1}{2}+\\binom nk')).toContain(
			'[$display(frac(1, 2))+display(frac(1, 2))+display(binom(n, k))$]'
		);
	});

	it('\\frac dans une matrice d’un align* : réduite, comme à l’écran', () => {
		expect(align('u&=\\begin{pmatrix}\\frac{1}{2}\\\\3\\end{pmatrix}+\\frac{1}{3}')).toContain(
			'display(mat(delim: "(", frac(1, 2); 3))+display(frac(1, 3))'
		);
	});

	it('\\phantom d’un membre entier : pas dans la colonne des signes', () => {
		expect(align('a&=c+d\\\\&\\phantom{=c+d}+e')).toContain('([], [], [$#hide[$=c+d$];+e$], [])');
		expect(align('a&=c\\\\&\\phantom{={}}+2')).toContain('([], [$#hide[$=$];$], [$+2$], [])');
	});

	it('`a &=& b &=& c` : une seule chaîne d’égalités', () => {
		expect(align('a &=& b &=& c')).toContain('#ubu-grille(4,');
	});

	it('une adresse reste intacte', () => {
		const adresse = 'https://exemple.fr/?q=ab/cd';
		expect(escapeTypst(`voir ${adresse} à 90km/h`)).toBe(`voir ${adresse} à 90km/\u2060h`);
	});

	it('\\big\\lfloor', () => {
		expect(convertLatexToTypstMath('\\big\\lfloor x\\big\\rfloor')).toBe('floor.l x floor.r');
	});
});
