/**
 * Arbre pondéré à l'écran : aucune probabilité n'est traversée par une branche (V416).
 * Mesuré sur le rendu : la boîte du texte contre chaque trait du dessin.
 */
import { describe, it, expect } from 'vitest';
import { render } from 'vitest-browser-svelte';
import ProbabilityTree from '../ProbabilityTree.svelte';
import { parseProbTreeContent } from '#lib/ubumark/parser/probability-tree-parser.ts';

/** Le segment traverse-t-il l'intérieur de la boîte ? (échantillonné) */
function crosses(line: SVGLineElement, box: DOMRect, svg: DOMRect): boolean {
	const [x1, y1, x2, y2] = ['x1', 'y1', 'x2', 'y2'].map((a) => Number(line.getAttribute(a)));
	for (let i = 0; i <= 400; i++) {
		const x = svg.left + x1 + ((x2 - x1) * i) / 400;
		const y = svg.top + y1 + ((y2 - y1) * i) / 400;
		if (x > box.left && x < box.right && y > box.top && y < box.bottom) return true;
	}
	return false;
}

async function crossedLabels(lines: string[]): Promise<string[]> {
	const { node } = parseProbTreeContent(lines);
	if (!node) throw new Error('arbre non analysé');
	const { container } = await render(ProbabilityTree, { props: { node } });
	const spans = [...container.querySelectorAll<HTMLElement>('.pt-prob-label math-span')];
	await expect.poll(() => spans.every((s) => s.getBoundingClientRect().width > 5)).toBe(true);
	const svg = container.querySelector('svg')!.getBoundingClientRect();
	const branches = [...container.querySelectorAll<SVGLineElement>('.pt-branch-line')];
	expect(branches.length).toBe(spans.length);
	return spans
		.filter((span) => {
			const box = span.getBoundingClientRect();
			// Hauteur des chiffres (≈ 10 px), pas celle de la ligne de texte
			const middle = (box.top + box.bottom) / 2;
			const digits = new DOMRect(box.left, middle - 5, box.width, 10);
			return branches.some((branch) => crosses(branch, digits, svg));
		})
		.map((span) => span.textContent ?? '');
}

const tree = (a: string, b: string) => [
	`Malade:${a}`,
	`  Positif:${b}`,
	`  Négatif:${a}`,
	`Non malade:${b}`,
	`  Positif:${a}`,
	`  Négatif:${b}`
];

describe('arbre pondéré : probabilités et branches à l’écran', () => {
	it('témoin : 0.3 et 0.7', async () => {
		expect(await crossedLabels(tree('0.3', '0.7'))).toEqual([]);
	});

	it('0.0001 et 0.9999', async () => {
		expect(await crossedLabels(tree('0.0001', '0.9999'))).toEqual([]);
	});

	it('0.000001 et 0.999999', async () => {
		expect(await crossedLabels(tree('0.000001', '0.999999'))).toEqual([]);
	});
});
