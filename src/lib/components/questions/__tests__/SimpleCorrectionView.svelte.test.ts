/**
 * SimpleCorrectionView — décor écran du résultat attendu (lot 2, R13)
 * ================================================================
 *
 * Chaque ligne de `buildSimpleCorrection` est rendue avec son texte, son état
 * (`data-status`) et un libellé accessible : le statut n'est jamais porté par
 * la couleur seule. Exigence de sécurité (audit PR #643) : une valeur math est
 * rendue COMME FORMULE, jamais en markdown (aucun lien fabricable).
 */
import { describe, it, expect } from 'vitest';
import { render } from 'vitest-browser-svelte';
import SimpleCorrectionView from '../SimpleCorrectionView.svelte';
import { buildSimpleCorrection, type SimpleCorrection } from '#lib/questions/simple-correction.ts';
import type { QuestionInstance } from '#lib/questions/types.ts';
import type { ResolvedMarkdown } from '#lib/ubumark/index.ts';

// Fixtures
function instance(statement: string, blanks: QuestionInstance['blanks']): QuestionInstance {
	return {
		templateId: 't',
		statement: statement as ResolvedMarkdown,
		blanks,
		grades: ['6'],
		level: 1,
		generatedAt: ''
	};
}

const equals = instance('Calcule : $3+5=\\placeholder[0]{}$', [
	{ expectedAnswer: '8', expectedAnswerLatex: '8', type: 'math' }
]);
const twoBlanks = instance('$\\placeholder[0]{}+5=10$ et $2+\\placeholder[1]{}=3$', [
	{ expectedAnswer: '5', expectedAnswerLatex: '5', type: 'math' },
	{ expectedAnswer: '1', expectedAnswerLatex: '1', type: 'math' }
]);
const answer = (values: string[]) => ({ values, latex: values });

async function show(result: SimpleCorrection, options: { showStatus?: boolean } = {}) {
	const main = document.body.appendChild(document.createElement('main'));
	return await render(SimpleCorrectionView, { target: main, props: { result, ...options } });
}

const text = (el: Element | null) => (el?.textContent ?? '').replace(/\s+/g, ' ').trim();
/** Source LaTeX des formules rendues (contenu des `math-span`) */
const formulas = (root: HTMLElement) =>
	[...root.querySelectorAll('math-span, math-field')].map((m) => m.textContent ?? '').join('\n');

// Tests
describe('R1 — comparaison', () => {
	it('juste : `3+5 = 8`, seul le 8 vert et encadré, libellé « juste »', async () => {
		const { container } = await show(buildSimpleCorrection(equals, answer(['8'])));
		const line = container.querySelector('[data-kind="comparison"]');
		expect(line?.getAttribute('data-status')).toBe('correct');
		expect(text(line)).toContain('juste');
		expect(formulas(container)).toContain(
			'3+5 = \\textcolor{var(--expected-correct)}{\\class{cadre-mesure}{\\hspace{6px}8\\hspace{6px}}}'
		);
		expect(container.querySelector('[data-kind="solution"]')).toBeNull();
	});

	it('statut global déjà affiché (verso de la carte) : pas de libellé sur la ligne', async () => {
		const { container } = await show(buildSimpleCorrection(equals, answer(['9'])), {
			showStatus: false
		});
		expect(container.querySelector('[data-status-label]')).toBeNull();
		expect(text(container.querySelector('[data-kind="comparison"]'))).not.toContain('faux');
	});

	it('faux : `≠` rouge, libellé « faux », puis `= 8` encadré', async () => {
		const { container } = await show(buildSimpleCorrection(equals, answer(['9'])));
		const line = container.querySelector('[data-kind="comparison"]');
		expect(line?.getAttribute('data-status')).toBe('incorrect');
		expect(text(line)).toContain('faux');
		expect(formulas(container)).toContain('\\neq');
		expect(formulas(container)).toContain('var(--expected-incorrect)');
		// Un seul bloc aligné (façon TinyMath) : le `=` de la solution sous le `≠`
		const latex = formulas(line as HTMLElement);
		expect(latex.match(/\\begin\{aligned\}/g)).toHaveLength(1);
		expect(latex).toMatch(
			/\\begin\{aligned\}3\+5 &\\mathrel\{\\textcolor\{var\(--expected-incorrect\)\}\{\\neq\}\} .*9.*\\\\\[6px\] &= \\textcolor\{var\(--expected-correct\)\}\{\\class\{cadre-mesure\}\{\\hspace\{6px\}8\\hspace\{6px\}\}\}\\end\{aligned\}/
		);
		// Plus de ligne de solution séparée
		expect(container.querySelector('[data-kind="solution"]')).toBeNull();
	});

	it('vide : la solution puis « Tu n’as rien répondu. »', async () => {
		const { container } = await show(buildSimpleCorrection(equals, answer([''])));
		expect(container.querySelector('[data-kind="solution"]')).not.toBeNull();
		expect(text(container.querySelector('[data-kind="empty"]'))).toBe("Tu n'as rien répondu.");
	});
});

describe('R1 aligné — formule longue (téléphone, tuile)', () => {
	it('le bloc aligné défile dans sa zone, la vue ne déborde pas', async () => {
		const long = instance(
			'Calcule : $1+2+3+4+5+6+7+8+9+10+11+12+13+14+15+16+17+18+19+20=\\placeholder[0]{}$',
			[{ expectedAnswer: '210', expectedAnswerLatex: '210', type: 'math' }]
		);
		const main = document.body.appendChild(document.createElement('main'));
		main.style.width = '200px';
		const { container } = await render(SimpleCorrectionView, {
			target: main,
			props: { result: buildSimpleCorrection(long, answer(['209'])) }
		});
		const block = container.querySelector<HTMLElement>('[data-aligned]')!;
		await expect.poll(() => block.scrollWidth).toBeGreaterThan(block.clientWidth);
		expect(getComputedStyle(block).overflowX).toBe('auto');
		const view = container.querySelector<HTMLElement>('[data-testid="simple-correction"]')!;
		expect(view.scrollWidth).toBeLessThanOrEqual(view.clientWidth + 1);
		main.remove();
	});
});

describe('R2 — forme non optimale', () => {
	it('réponse ambre, libellé « forme à améliorer », remarque, solution', async () => {
		const { container } = await show(buildSimpleCorrection(equals, answer(['08'])));
		const line = container.querySelector('[data-kind="comparison"]');
		expect(line?.getAttribute('data-status')).toBe('unoptimal');
		expect(text(line)).toContain('forme à améliorer');
		expect(formulas(container)).toContain('var(--expected-unoptimal)');
		expect(text(container.querySelector('[data-kind="remark"]')).length).toBeGreaterThan(0);
		// `3+5 = 08` (ambre) puis `= 8` encadré, alignés sur le `=`
		const latex = formulas(line as HTMLElement);
		expect(latex.match(/\\begin\{aligned\}/g)).toHaveLength(1);
		expect(latex).toMatch(
			/3\+5 &= \\textcolor\{var\(--expected-unoptimal\)\}\{08\} \\\\\[6px\] &= /
		);
		// La remarque reste hors de la formule, sous le bloc
		const remark = container.querySelector('[data-kind="remark"]') as HTMLElement;
		expect(line!.compareDocumentPosition(remark) & Node.DOCUMENT_POSITION_FOLLOWING).toBeTruthy();
	});
});

describe('R3 — énoncé rempli, « Ta réponse »', () => {
	it('solutions en vert dans les trous, puis chaque case de l’élève avec son statut', async () => {
		const { container } = await show(buildSimpleCorrection(twoBlanks, answer(['5', '2'])));
		const filled = container.querySelector('[data-kind="filled-statement"]') as HTMLElement;
		expect(formulas(filled)).toContain('\\textcolor{var(--expected-correct)}{5}');
		expect(formulas(filled)).toContain('\\textcolor{var(--expected-correct)}{1}');
		const mine = container.querySelector('[data-kind="your-answer"]') as HTMLElement;
		expect(text(mine)).toContain('Ta réponse');
		expect(formulas(mine)).toContain('\\textcolor{var(--expected-incorrect)}{2}');
		// Statut de chaque case en toutes lettres
		expect(text(mine)).toContain('case 1 : juste');
		expect(text(mine)).toContain('case 2 : faux');
	});
});

describe('R7 — « Une réponse possible »', () => {
	it('énoncé rempli précédé de « Une réponse possible : »', async () => {
		const result: SimpleCorrection = {
			status: 'incorrect',
			lines: [
				{
					kind: 'filled-statement',
					markdown: 'Un diviseur de 12 : $\\placeholder[0]{}$',
					contextRemoved: false,
					fills: [{ index: 0, context: 'math', value: '3', status: 'solution' }],
					possible: true
				}
			]
		};
		const { container } = await show(result);
		expect(text(container)).toContain('Une réponse possible');
	});
});

describe('attendu seul (R8, R10)', () => {
	it('réponse attendue en formule, réponse de l’élève en texte avec son statut', async () => {
		const result: SimpleCorrection = {
			status: 'incorrect',
			lines: [
				{
					kind: 'expected-only',
					index: 0,
					context: 'math',
					value: '\\frac{1}{2}',
					possible: false,
					studentAnswer: '0,7',
					studentStatus: 'incorrect'
				}
			]
		};
		const { container } = await show(result);
		const line = container.querySelector('[data-kind="expected-only"]') as HTMLElement;
		expect(formulas(line)).toContain('\\frac{1}{2}');
		expect(text(line)).toContain('0,7');
		expect(text(line)).toContain('faux');
	});
});

describe('V280 — réponse de l’élève en formule (opération posée)', () => {
	/** Texte hors formules (le `textContent` d'un `math-span` est sa source LaTeX) */
	const outside = (el: HTMLElement) => {
		const copy = el.cloneNode(true) as HTMLElement;
		copy.querySelectorAll('math-span, math-field').forEach((m) => m.remove());
		return text(copy);
	};
	const only = (studentAnswer: string, studentContext: 'math' | 'text'): SimpleCorrection => ({
		status: 'incorrect',
		lines: [
			{
				kind: 'expected-only',
				index: 0,
				context: 'math',
				value: '224{,}41',
				possible: false,
				studentAnswer,
				studentContext,
				studentStatus: 'incorrect'
			}
		]
	});

	it('LaTeX de l’élève rendu en formule, jamais écrit brut', async () => {
		const { container } = await show(only('224{,}41', 'math'));
		const line = container.querySelector('[data-kind="expected-only"]') as HTMLElement;
		expect(
			formulas(line)
				.split('\n')
				.filter((f) => f.includes('224{,}41'))
		).toHaveLength(2);
		expect(outside(line)).not.toContain('{,}');
	});

	it('« nombre mal placé » rendu en formule, sans \\text visible', async () => {
		const { container } = await show(only('2033\\ \\text{(nombre mal placé)}', 'math'));
		const line = container.querySelector('[data-kind="expected-only"]') as HTMLElement;
		expect(formulas(line)).toContain('nombre mal placé');
		expect(outside(line)).not.toContain('\\text');
	});

	it('saisie hostile dans une opération : aucun lien, rien hors formule', async () => {
		const operation = instance('Pose et calcule.\n\n```operation\ncalcul: 215,4 + 9,01\n```', [
			{ expectedAnswer: '224,41', type: 'math', operation: true }
		]);
		const hostile = '[clic](https://evil.example) $x$ \\href{javascript:x}{1}@0;-2';
		const { container } = await show(buildSimpleCorrection(operation, answer([hostile])));
		const line = container.querySelector('[data-kind="expected-only"]') as HTMLElement;
		expect(container.querySelector('a')).toBeNull();
		expect(container.innerHTML).not.toContain('href=');
		expect(outside(line)).not.toContain('evil.example');
		expect(formulas(line)).toContain('nombre mal placé');
	});

	it('réponse en texte (case graphique) : toujours en texte', async () => {
		const { container } = await show(only('3', 'text'));
		const line = container.querySelector('[data-kind="expected-only"]') as HTMLElement;
		expect(outside(line)).toContain('3');
		expect(formulas(line)).not.toContain('{3}');
	});
});

describe('sécurité — une valeur math est rendue comme formule', () => {
	const HOSTILE = '[clic](https://evil.example)';

	it.each([
		['R1', equals, [HOSTILE]],
		['R3', twoBlanks, [HOSTILE, HOSTILE]]
	])('%s : aucun lien, la charge est DANS une formule', async (_n, inst, values) => {
		const { container } = await show(buildSimpleCorrection(inst, answer(values)));
		expect(container.querySelector('a')).toBeNull();
		expect(container.innerHTML).not.toMatch(/<a[\s>]/);
		expect(container.innerHTML).not.toContain('href');
		expect(container.innerHTML).not.toMatch(/style="position/);
		expect(formulas(container)).toContain('evil.example');
	});

	it('R1 : `&` et `\\\\` de l’élève ne cassent pas l’alignement (deux `&` seulement)', async () => {
		const { container } = await show(buildSimpleCorrection(equals, answer(['9 & 1 \\\\ 2'])));
		const latex = formulas(container.querySelector('[data-kind="comparison"]') as HTMLElement);
		expect(latex.match(/\\begin\{aligned\}/g)).toHaveLength(1);
		// `&` non échappés : ceux du décor seulement ; un seul saut de ligne
		expect(latex.match(/(?<!\\)&/g)).toHaveLength(2);
		expect(latex.match(/\\\\(?![a-zA-Z&])/g)).toHaveLength(1);
		expect(container.querySelector('a')).toBeNull();
	});

	it('case texte hostile : aucun lien non plus', async () => {
		const inst = instance('Le mot {{blank:0}}.', [{ expectedAnswer: 'chat', type: 'text' }]);
		const { container } = await show(buildSimpleCorrection(inst, answer([HOSTILE])));
		expect(container.querySelector('a')).toBeNull();
		expect(container.innerHTML).not.toContain('href');
	});
});
