/**
 * Tableau de variations ou de signes : un nombre décimal s'écrit avec une virgule
 * en français, un point en anglais, comme le texte autour et le PDF (V358 :
 * « 0.6375 » dans le tableau, « 0,6375 » dans la phrase)
 */
import { describe, it, expect } from 'vitest';
import { render } from 'vitest-browser-svelte';
import MarkdownRenderer from '../../MarkdownRenderer.svelte';
import VariationTable from '../VariationTable.svelte';
import { parseVariationTableContent } from '#lib/ubumark/parser/variation-table-parser.ts';

const LINES = [
	'variable: x',
	'domain: 0, 1.5, +inf',
	'',
	'sign: x-1.5',
	'  0,1.5: -',
	'  1.5: z',
	'  1.5,+inf: +',
	'',
	'variation: 0.5f(x)',
	'  0: 12345.5, top',
	'  1.5: 0.6375, bottom',
	'  +inf: +inf, top'
];

function parse(lines: string[]) {
	const { node, errors } = parseVariationTableContent(lines);
	if (!node) throw new Error(errors.map((e) => e.message).join(' ; '));
	return node;
}

/** Le LaTeX donné à MathLive, dans l'ordre de lecture */
function latexOf(root: Element): string[] {
	return [...root.querySelectorAll('.variation-table math-span')].map((el) =>
		(el.textContent ?? '').trim()
	);
}

describe('Tableau de variations — nombres décimaux (V358)', () => {
	it('virgule en français : abscisses, étiquettes et valeurs', async () => {
		const screen = await render(VariationTable, { props: { node: parse(LINES) } });
		expect(latexOf(screen.container)).toEqual([
			'x',
			'0',
			'1{,}5',
			'+\\infty',
			'x-1{,}5',
			'0{,}5f(x)',
			'12\\,345{,}5',
			'0{,}6375',
			'+\\infty'
		]);
	});

	it('limites autour d’une double barre', async () => {
		const node = parse([
			'variable: x',
			'domain: 0, 2, 4',
			'',
			'variation: f(x)',
			'  0: 0, top',
			'  2: ||, -1.5, bottom, 2.5, top',
			'  4: 0, bottom'
		]);
		const screen = await render(VariationTable, { props: { node } });
		expect(latexOf(screen.container)).toEqual(expect.arrayContaining(['-1{,}5', '2{,}5']));
	});

	it('case cachée remplie de sa réponse', async () => {
		const node = parse([
			'variable: x',
			'domain: 0, 1',
			'',
			'variation: f(x)',
			'  0: 0, bottom',
			'  1: ?0.6375, top'
		]);
		const screen = await render(VariationTable, { props: { node, hiddenCells: 'filled' } });
		const cell = screen.container.querySelector('.vt-case math-span');
		expect(cell?.textContent).toBe('0{,}6375');
	});

	it('document en anglais : le point reste', async () => {
		const content = ['```variation', ...LINES, '```'].join('\n');
		const screen = await render(MarkdownRenderer, { props: { content, locale: 'en' } });
		await expect.poll(() => latexOf(screen.container)).toContain('0.6375');
		expect(latexOf(screen.container)).toContain('x-1.5');
	});
});
