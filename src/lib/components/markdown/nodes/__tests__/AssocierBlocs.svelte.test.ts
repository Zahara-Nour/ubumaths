/**
 * Associer, outil 27 — autres blocs d'affichage dans un élément, à l'écran
 * (chantier `docs/wip/outil-associer-blocs-progress.md`)
 *
 * Figure, horloge… en petit (180 px au plus) ; bloc large (tableau de variation,
 * droite graduée…) jusqu'à 300 px ; deux colonnes même au téléphone.
 */
import { describe, it, expect, afterEach } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page } from 'vitest/browser';
import AssocierPlacer from '../AssocierPlacer.svelte';
import { parseAssocierContent } from '#lib/ubumark/parser/associer-parser.ts';

let mains: HTMLElement[] = [];
function mainElement(): HTMLElement {
	const main = document.body.appendChild(document.createElement('main'));
	mains.push(main);
	return main;
}
afterEach(() => {
	for (const m of mains) m.remove();
	mains = [];
});

const FIGURE = [
	'- ```figure',
	'  fenetre: -1 ; 8 ; -1 ; 6',
	'  ---',
	'  A = point(0, 0)',
	'  B = point(5, 0)',
	'  C = point(0, 4)',
	'  p = polygone(A, B, C)',
	'  ```',
	'  ->'
];
const VARIATION = [
	'- ```variation',
	'  variable: x',
	'  domain: -inf, 2, +inf',
	'',
	'  sign: 2x-4',
	'    -inf,2: -',
	'    2: z',
	'    2,+inf: +',
	'  ```',
	'  ->'
];
const node = () =>
	parseAssocierContent(
		[
			'case: 0',
			...FIGURE,
			...VARIATION,
			'- -> triangle',
			'- -> signe de $2x-4$',
			'- -> carré'
		].join('\n')
	);

const answers = () =>
	[0, 1].map(() => ({ value: '', isCorrect: null, disabled: false, onChange: () => {} }));

describe('Associer — blocs d’affichage dans un élément', () => {
	it('figure en petit (≤ 180 px), tableau de signes plus large (≤ 300 px)', async () => {
		expect(node().errors).toEqual([]);
		const screen = await render(AssocierPlacer, {
			target: mainElement(),
			props: { node: node(), answers: answers() }
		});
		const blocs = [...screen.container.querySelectorAll<HTMLElement>('[data-associer-bloc]')];
		expect(blocs).toHaveLength(2);
		const [figure, variation] = blocs.map((b) => b.getBoundingClientRect().width);
		expect(figure).toBeLessThanOrEqual(181);
		expect(variation).toBeGreaterThan(181);
		expect(variation).toBeLessThanOrEqual(301);
		await expect.poll(() => blocs[0].querySelector('svg, canvas')).not.toBeNull();
	});

	it('téléphone (360 px) : deux colonnes, rien ne déborde', async () => {
		await page.viewport(360, 740);
		try {
			const screen = await render(AssocierPlacer, {
				target: mainElement(),
				props: { node: node(), answers: answers() }
			});
			const root = screen.container as HTMLElement;
			expect(root.scrollWidth).toBeLessThanOrEqual(root.clientWidth + 1);
			const item = root.querySelector('button[data-relier-case="item:1"]')!.getBoundingClientRect();
			const label = root
				.querySelector('button[data-relier-case^="label:"]')!
				.getBoundingClientRect();
			expect(label.left).toBeGreaterThan(item.left);
		} finally {
			await page.viewport(1280, 800);
		}
	});
});
