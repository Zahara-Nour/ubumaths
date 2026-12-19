/**
 * Corrigé d'une case « résolution » (outil 55) : les lignes de l'élève, relues par le
 * professeur, montrées l'une sous l'autre, chacune neutralisée À PART.
 *
 * Avant (#3376, CI rouge) : la valeur entière passait à `neutralizeStudentLatex`, qui
 * retire `\\` hors matrice → `2x=4\\x=2` affiché « 2x = 4 = 2 ».
 */
import { describe, it, expect } from 'vitest';
import { convertLatexToMarkup } from 'mathlive/ssr';
import { buildSimpleCorrection, resolutionStudentLatex } from '../simple-correction';
import { formatResolutionAnswer } from '../resolution/resolution-lines';
import { generateInstance } from '../generator/instance-generator';
import type { QuestionInstance, QuestionTemplate, TemplateBlank } from '../types';

const BLANK: TemplateBlank = {
	expectedAnswer: 'x=2',
	answerKind: 'resolution',
	minLines: 2,
	equation: '2x=4'
};

function generate(): QuestionInstance {
	const result = generateInstance(
		{
			id: 'test-resolution',
			title: 'Résolution',
			status: 'draft',
			type: 'fill_in_blanks',
			variations: [
				{
					statement: 'Résous $2x=4$ ligne par ligne.\n\n$$?$$',
					blanks: [BLANK]
				}
			],
			grades: ['2'],
			level: 1
		} as unknown as QuestionTemplate,
		42
	);
	if (!result.success) throw new Error(result.errors.join(' ; '));
	return result.instance;
}

describe('resolutionStudentLatex', () => {
	it('deux lignes : l’une sous l’autre', () => {
		expect(resolutionStudentLatex(formatResolutionAnswer(['2x=4', 'x=2']))).toBe(
			'\\begin{array}{l}{2x=4}\\\\{x=2}\\end{array}'
		);
	});

	it('rendu MathLive : un tableau de deux lignes, sans erreur', () => {
		const latex = resolutionStudentLatex(formatResolutionAnswer(['2x=4', 'x=2'])) ?? '';
		const html = convertLatexToMarkup(String.raw`\textcolor{red}{${latex}}`, {
			defaultMode: 'math'
		});
		expect(html).toContain('ML__mtable');
		expect(html).not.toMatch(/ML__error/);
	});

	it('rien d’écrit : null', () => {
		expect(resolutionStudentLatex('')).toBeNull();
		expect(resolutionStudentLatex('\\\\ \\\\')).toBeNull();
	});

	it('chaque ligne neutralisée : commande hors liste retirée, sortie de tableau impossible', () => {
		const latex = resolutionStudentLatex(
			formatResolutionAnswer(['\\end{array}\\href{https://e.x}{2x}=4', 'x=2'])
		);
		expect(latex).not.toContain('href');
		expect(latex?.match(/\\end\{array\}/g)).toHaveLength(1);
	});

	it('une accolade ouverte sur une ligne ne déborde pas sur la suivante', () => {
		const latex = resolutionStudentLatex('\\frac{2x=4\\\\x}=2') ?? '';
		expect(latex.startsWith('\\begin{array}{l}')).toBe(true);
		const html = convertLatexToMarkup(latex, { defaultMode: 'math' });
		expect(html).not.toMatch(/ML__error/);
	});

	it('les & ne deviennent pas des colonnes', () => {
		expect(resolutionStudentLatex(formatResolutionAnswer(['2x&=4', 'x=2']))).toContain('2x\\&=4');
	});

	it('bornes mesurées sur la réponse entière : lignes longues → texte inerte', () => {
		const line = '2x=' + Array.from({ length: 40 }, () => '\\frac{1}{2}').join('+');
		expect(line.length).toBeLessThan(1000);
		const latex = resolutionStudentLatex(formatResolutionAnswer(Array(4).fill(line)));
		expect(latex).not.toContain('\\begin{array}');
		expect(latex?.startsWith('\\text{')).toBe(true);
	});

	it('au-delà de 20 lignes : texte inerte, rien de caché sans le dire', () => {
		const latex = resolutionStudentLatex(formatResolutionAnswer(Array(21).fill('x=2')));
		expect(latex).not.toContain('\\begin{array}');
		expect(latex?.startsWith('\\text{')).toBe(true);
	});
});

/** Plus grande dimension en em du rendu (même mesure que student-answer-safety.render.test.ts) */
function largestEm(html: string): number {
	const measured = html.replace(/<svg width=400em /g, '<svg ');
	return Math.max(
		0,
		...[...measured.matchAll(/(-?\d+(?:\.\d+)?)em/g)].map((m) => Math.abs(Number(m[1])))
	);
}

const render = (latex: string | null) => convertLatexToMarkup(latex ?? '', { defaultMode: 'math' });

describe('resolutionStudentLatex : géométrie du corrigé bornée (audit de sécurité)', () => {
	it('une ligne commençant par [dim] ne devient pas l’espacement du tableau', () => {
		for (const start of ['[999em]', '[-999em]', '\t[999em]', ' [999em]', '\u00a0[999em]']) {
			const typed = `2x=4\\\\${start}x=2`;
			expect(largestEm(render(resolutionStudentLatex(typed))), start).toBeLessThan(50);
		}
	});

	it('plafond cumulé admis : 20 lignes profondes restent sous 120em (figé)', () => {
		const deep = (s: string) => String.raw`\dfrac{${s}}{1}`;
		let line = 'x';
		for (let i = 0; i < 4; i++) line = deep(line);
		const typed = formatResolutionAnswer(Array(20).fill(`x=${line}`));
		const latex = resolutionStudentLatex(typed);
		expect(latex?.startsWith('\\begin{array}')).toBe(true);
		expect(largestEm(render(latex))).toBeLessThan(120);
	});
});

describe('corrigé d’une case résolution', () => {
	it('« Ta réponse » porte les lignes l’une sous l’autre', () => {
		const instance = generate();
		const typed = formatResolutionAnswer(['2x=4', 'x=2']);
		const result = buildSimpleCorrection(instance, { values: [typed], latex: [typed] });
		const text = JSON.stringify(result.lines);
		expect(text).toContain(
			JSON.stringify('\\begin{array}{l}{2x=4}\\\\{x=2}\\end{array}').slice(1, -1)
		);
		expect(text).not.toContain('2x=4x=2');
	});
});
