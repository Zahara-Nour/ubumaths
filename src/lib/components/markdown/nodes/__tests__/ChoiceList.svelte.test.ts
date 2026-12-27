/**
 * ChoiceList corrigée — choix d'une case choix dans le résultat attendu
 * ====================================================================
 *
 * Repris des tests du QCM d'`SimpleCorrectionView` (ADR 0033, lot 5) : la liste
 * corrigée est aujourd'hui celle de la case choix (`ChoiceBlock`). Chaque choix
 * porte son état (`data-status`) et un libellé : jamais la couleur seule.
 */
import { describe, it, expect } from 'vitest';
import { render } from 'vitest-browser-svelte';
import ChoiceList from '../ChoiceList.svelte';
import type { ExpectedStatus } from '#lib/questions/simple-correction.ts';

type Item = { content: string; status?: ExpectedStatus; checked?: boolean };

async function show(items: Item[]) {
	const main = document.body.appendChild(document.createElement('main'));
	return await render(ChoiceList, { target: main, props: { items, corrected: true } });
}

const text = (el: Element | null) => (el?.textContent ?? '').replace(/\s+/g, ' ').trim();
const lines = (container: HTMLElement) => [
	...container.querySelectorAll('[data-kind="choices"] li')
];

describe('statuts : bon coché, coché à tort, bon oublié', () => {
	it('état et libellé de chaque choix', async () => {
		const { container } = await show([
			{ content: 'c', checked: false, status: 'unoptimal' },
			{ content: 'a', checked: true, status: 'correct' },
			{ content: 'b', checked: true, status: 'incorrect' }
		]);
		const items = lines(container);
		expect(items.map((li) => li.getAttribute('data-status'))).toEqual([
			'unoptimal',
			'correct',
			'incorrect'
		]);
		expect(text(items[0])).toContain('oublié');
		expect(text(items[1])).toContain('coché, juste');
		expect(text(items[2])).toContain('coché à tort');
	});
});

describe('corrigé (David, 2026-12-27) : cadre vert = attendu, pastille = coché', () => {
	const items: Item[] = [
		{ content: 'neutre', checked: false, status: 'neutral' },
		{ content: 'juste', checked: true, status: 'correct' },
		{ content: 'tort', checked: true, status: 'incorrect' },
		{ content: 'oubli', checked: false, status: 'unoptimal' }
	];
	const badge = (li: Element) =>
		li.querySelector('[data-choice-badge]')?.getAttribute('data-choice-badge') ?? null;

	it('un mauvais choix non coché n’est pas montré, les autres gardent leur lettre', async () => {
		const { container } = await show(items);
		expect(lines(container).map((li) => text(li.querySelector('[data-letter]')))).toEqual([
			'B',
			'C',
			'D'
		]);
		expect(text(container)).not.toContain('neutre');
	});

	it('pastille sur ce que l’élève a coché, et là seulement', async () => {
		const { container } = await show(items);
		expect(lines(container).map(badge)).toEqual(['correct', 'incorrect', null]);
	});

	it('cadre de la bonne réponse : le même, cochée ou oubliée ; pas celui du choix à tort', async () => {
		const { container } = await show(items);
		const [right, wrong, missed] = lines(container).map((li) => getComputedStyle(li));
		expect(missed.borderColor).toBe(right.borderColor);
		expect(missed.borderStyle).toBe(right.borderStyle);
		expect(wrong.borderColor).not.toBe(right.borderColor);
	});

	it('rien coché : les bons choix seuls, sans pastille', async () => {
		const { container } = await show([
			{ content: 'a', checked: false, status: 'neutral' },
			{ content: 'b', checked: false, status: 'solution' }
		]);
		expect(lines(container)).toHaveLength(1);
		expect(badge(lines(container)[0])).toBeNull();
	});

	it('téléphone (V431) : rien ne recouvre une formule longue, la pastille tient dans la liste', async () => {
		const main = document.body.appendChild(document.createElement('main'));
		main.style.width = '313px';
		const { container } = await render(ChoiceList, {
			target: main,
			props: {
				corrected: true,
				items: [
					{ content: '$$(x+5)^2=x^2+10x+25$$', checked: true, status: 'correct' },
					{ content: '$$(x+5)^2=x^2+5x+25$$', checked: true, status: 'incorrect' },
					{ content: '$$(x-5)(x+5)=x^2-25$$', checked: false, status: 'unoptimal' },
					{ content: '$(x+5)^2=x^2+10x+25$', checked: true, status: 'incorrect' }
				]
			}
		});
		// Caractères DESSINÉS par MathLive, pas la boîte de `math-div` : elle rétrécit avec la
		// ligne et ne chevauche jamais sa voisine, même quand la formule en déborde
		const glyphs = (li: Element) =>
			li
				.querySelector('math-div, math-span')
				?.shadowRoot?.querySelector('.ML__latex')
				?.getBoundingClientRect();
		await expect
			.poll(() => Math.min(...lines(container).map((li) => glyphs(li)?.width ?? 0)))
			.toBeGreaterThan(100);
		await document.fonts.ready;
		const list = container.querySelector('ul')!.getBoundingClientRect();
		for (const li of lines(container)) {
			const formula = glyphs(li)!;
			expect(formula.right).toBeLessThanOrEqual(li.getBoundingClientRect().right);
			const others = [...li.children].filter(
				(child) => !child.querySelector('math-div, math-span')
			);
			for (const other of others) {
				const box = other.getBoundingClientRect();
				const apart =
					box.left >= formula.right || box.right <= formula.left || box.bottom <= formula.top;
				expect(apart, `« ${text(other)} » recouvre la formule`).toBe(true);
				// Débordante, la pastille serait coupée par le verso de la carte (`overflow-x: auto`)
				expect(box.right).toBeLessThanOrEqual(list.right);
				expect(box.top).toBeGreaterThanOrEqual(list.top);
			}
		}
	});
});

describe('choix d’horloges (chantier horloge, décision 5)', () => {
	it('un choix en bloc ```horloge est dessiné, à 3 cm, pas affiché en texte brut', async () => {
		const clock = (h: number) => `\`\`\`horloge\nheure: ${h} h\n\`\`\``;
		const { container } = await show([
			{ content: clock(3), checked: false, status: 'unoptimal' },
			{ content: clock(9), checked: true, status: 'incorrect' }
		]);
		const items = lines(container);
		expect(text(items[0])).not.toContain('```');
		for (const li of items) {
			const svg = li.querySelector('svg[role="img"]');
			expect(svg).not.toBeNull();
			expect(svg!.getBoundingClientRect().width / (96 / 2.54)).toBeCloseTo(3, 1);
		}
		expect(text(items[1])).toContain('coché à tort');
	});
});

describe('choix qui ne sont qu’une formule $$…$$ (QCM « Comparer deux nombres entiers »)', () => {
	const symboles: Item[] = [{ content: '$$<$$' }, { content: '$$=$$' }, { content: '$$>$$' }];

	it('liste non cliquable (catalogue, panier) : formules rendues, jamais le code', async () => {
		const main = document.body.appendChild(document.createElement('main'));
		const { container } = await render(ChoiceList, { target: main, props: { items: symboles } });
		await expect.poll(() => container.querySelectorAll('li math-div, li math-span').length).toBe(3);
		expect(text(container)).not.toContain('$$');
	});

	it('liste corrigée : formules rendues, jamais le code', async () => {
		const { container } = await show(
			symboles.map((item, i) => ({
				...item,
				checked: i === 0,
				status: i === 0 ? 'correct' : 'unoptimal'
			}))
		);
		await expect.poll(() => container.querySelectorAll('li math-div, li math-span').length).toBe(3);
		expect(text(container)).not.toContain('$$');
	});

	it('formule seule calée à gauche, contre la lettre, comme un choix de texte', async () => {
		const main = document.body.appendChild(document.createElement('main'));
		main.style.width = '600px';
		const { container } = await render(ChoiceList, {
			target: main,
			props: { items: [...symboles, { content: 'Texte' }] }
		});
		await expect.poll(() => container.querySelectorAll('li math-div, li math-span').length).toBe(3);
		const lis = [...container.querySelectorAll('li')];
		for (const li of lis.slice(0, 3)) {
			const lettre = li.querySelector('[data-letter]')!.getBoundingClientRect();
			const formule = li.querySelector('math-div, math-span')!.getBoundingClientRect();
			// écart lettre → formule : celui d'un choix de texte (gap 0,5 rem), pas le milieu de la ligne
			expect(formule.left - lettre.right).toBeLessThan(24);
		}
	});
});
