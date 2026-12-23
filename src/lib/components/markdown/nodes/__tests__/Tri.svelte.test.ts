/**
 * Tri animé à l'écran (outil n° 127, `docs/wip/outil-127-progress.md`)
 *
 * Phase 0 : animé partout où il est écrit, énoncé compris ; rien ne démarre tout seul ;
 * Lecture / Pause, Pas suivant, Recommencer ; compteurs toujours visibles.
 *
 * Rendu dans <main> : décor réel de l'application (`app.css` y impose des règles).
 */
import { describe, it, expect, afterEach } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page } from 'vitest/browser';
import MarkdownRenderer from '#lib/components/markdown/MarkdownRenderer.svelte';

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

async function show(...lines: string[]): Promise<HTMLElement> {
	const container = mainElement();
	await render(MarkdownRenderer, {
		target: container,
		props: { content: ['Regarde.', '', '```tri', ...lines, '```'].join('\n') }
	});
	return container;
}

/** Nombres lus de gauche à droite, à la position où les barres sont DESSINÉES */
const drawn = (container: HTMLElement) =>
	[...container.querySelectorAll<SVGGElement>('.tri-barre')]
		.map((g) => ({ x: g.getBoundingClientRect().x, value: g.textContent?.trim() }))
		.sort((a, b) => a.x - b.x)
		.map((b) => b.value)
		.join(' ');

/** La phrase affichée sous les barres (sa copie pour lecteurs d'écran est à part) */
const phrase = (container: HTMLElement) => container.querySelector<HTMLElement>('.tri-phrase');

const button = (name: string) => page.getByRole('button', { name, exact: true });

describe('bloc ```tri à l’écran', () => {
	it('au départ : barres dans l’ordre écrit, compteurs à zéro, rien ne bouge', async () => {
		const container = await show('valeurs: 40 ; 10 ; 20', 'légende: Trois Palotins');
		await expect.element(button('Lecture')).toBeVisible();
		expect(drawn(container)).toBe('40 10 20');
		await expect.element(page.getByText('Comparaisons : 0')).toBeVisible();
		await expect.element(page.getByText('Échanges : 0')).toBeVisible();
		await expect.element(page.getByText('Trois Palotins')).toBeVisible();
		await expect.element(button('Recommencer')).toHaveAttribute('aria-disabled', 'true');
		const heights = [...container.querySelectorAll('.tri-barre rect')].map(
			(r) => r.getBoundingClientRect().height
		);
		expect(heights[0] / heights[1]).toBeCloseTo(4, 0);
		await new Promise((r) => setTimeout(r, 1200));
		expect(drawn(container)).toBe('40 10 20');
	});

	it('« Pas suivant » : une comparaison, son échange, puis plus rien', async () => {
		const container = await show('valeurs: 40 ; 10 ; 20');
		await button('Pas suivant').click();
		await expect.poll(() => container.querySelectorAll('.tri-comparee').length).toBe(2);
		await expect.element(phrase(container)).toHaveTextContent('40 et 10 : échange');
		await expect.poll(() => drawn(container)).toBe('10 40 20');
		await new Promise((r) => setTimeout(r, 1500));
		expect(drawn(container)).toBe('10 40 20');
		await expect.element(page.getByText('Comparaisons : 1')).toBeVisible();
		await expect.element(page.getByText('Échanges : 1')).toBeVisible();
	});

	it('deux appuis rapprochés : deux pas, aucun perdu', async () => {
		const container = await show('valeurs: 40 ; 10 ; 20');
		await button('Pas suivant').click();
		await button('Pas suivant').click();
		await expect.element(page.getByText('Comparaisons : 2')).toBeVisible();
		await expect.poll(() => drawn(container)).toBe('10 20 40');
		await expect.poll(() => container.querySelectorAll('.tri-rangee').length).toBe(1);
	});

	it('« Lecture » jusqu’au bout, puis « Recommencer »', async () => {
		const container = await show('valeurs: 40 ; 10 ; 20');
		await button('Lecture').click();
		await expect.element(button('Pause')).toBeVisible();
		await expect
			.element(phrase(container), { timeout: 8000 })
			.toHaveTextContent('Rangé : 3 comparaisons et 2 échanges.');
		await expect.poll(() => drawn(container)).toBe('10 20 40');
		expect(container.querySelectorAll('.tri-rangee')).toHaveLength(3);
		await expect.element(button('Lecture')).toHaveAttribute('aria-disabled', 'true');
		await expect.element(button('Pas suivant')).toHaveAttribute('aria-disabled', 'true');
		await button('Recommencer').click();
		await expect.poll(() => drawn(container)).toBe('40 10 20');
		await expect.element(page.getByText('Comparaisons : 0')).toBeVisible();
	});

	it('« Pause » arrête le tri', async () => {
		const container = await show('valeurs: 9 ; 8 ; 7 ; 6 ; 5 ; 4');
		await button('Lecture').click();
		await expect.element(page.getByText('Comparaisons : 2')).toBeVisible();
		await button('Pause').click();
		// Le pas commencé se termine, glissement compris (1 s au plus)
		await new Promise((r) => setTimeout(r, 1300));
		const frozen = drawn(container);
		await new Promise((r) => setTimeout(r, 1500));
		expect(drawn(container)).toBe(frozen);
		await expect.element(button('Lecture')).toHaveAttribute('aria-disabled', 'false');
	});

	it('bloc modifié après la fin du tri : repart du départ, sans planter', async () => {
		const container = mainElement();
		const content = (values: string) => `\`\`\`tri\nvaleurs: ${values}\n\`\`\``;
		const view = await render(MarkdownRenderer, {
			target: container,
			props: { content: content('3 ; 2 ; 1') }
		});
		for (let i = 0; i < 3; i++) await button('Pas suivant').click();
		await expect.element(phrase(container)).toHaveTextContent('Rangé : 3 comparaisons');
		await view.rerender({ content: content('20 ; 10') });
		await expect.poll(() => drawn(container)).toBe('20 10');
		await expect.element(page.getByText('Comparaisons : 0')).toBeVisible();
	});

	it('texte modifié ailleurs : le tri en cours continue', async () => {
		const container = mainElement();
		const content = (text: string) => `${text}\n\n\`\`\`tri\nvaleurs: 40 ; 10 ; 20\n\`\`\``;
		const view = await render(MarkdownRenderer, {
			target: container,
			props: { content: content('Regarde.') }
		});
		await button('Pas suivant').click();
		await expect.poll(() => drawn(container)).toBe('10 40 20');
		await view.rerender({ content: content('Regarde bien.') });
		await expect.element(page.getByText('Regarde bien.')).toBeVisible();
		expect(drawn(container)).toBe('10 40 20');
		await expect.element(page.getByText('Comparaisons : 1')).toBeVisible();
	});

	it('au clavier : le bouton pressé garde le focus quand il ne sert plus', async () => {
		await show('valeurs: 2 ; 1');
		await button('Pas suivant').click();
		await expect.element(button('Pas suivant')).toHaveAttribute('aria-disabled', 'true');
		await expect.element(button('Pas suivant')).toHaveFocus();
		await button('Recommencer').click();
		await expect.element(button('Recommencer')).toHaveAttribute('aria-disabled', 'true');
		await expect.element(button('Recommencer')).toHaveFocus();
	});

	it('lecteur d’écran : muet pendant la lecture, le bilan est annoncé à la fin', async () => {
		const container = await show('valeurs: 40 ; 10 ; 20');
		const live = container.querySelector('[aria-live="polite"]');
		await button('Lecture').click();
		await expect.element(page.getByText('Comparaisons : 2')).toBeVisible();
		expect(live?.textContent?.trim()).toBe('');
		await expect
			.poll(() => live?.textContent?.trim(), { timeout: 8000 })
			.toBe('Rangé : 3 comparaisons et 2 échanges.');
	});

	it('bloc en erreur : cadre neutre pour l’élève', async () => {
		await show('valeurs: 12');
		await expect.element(page.getByText('Tri indisponible')).toBeVisible();
		expect(document.querySelector('.tri-erreur')).toBeNull();
	});
});
