/**
 * Les poignées de l'aire (chantier lois-post-bac, PR L1g ; phase 0 § 6g,
 * validée le 2026-12-06) : dessinées sur la loi de la ligne de l'Atelier, prises
 * au clavier par leur réglette, la probabilité écrite sous le dessin, « Revenir »,
 * « Écrire » (l'Atelier seulement), et avec F à côté : cachées quand le curseur a
 * bougé (Q-F-3). Rendu dans <main>, décor réel.
 */

import { describe, it, expect, afterEach } from 'vitest';
import { render } from 'vitest-browser-svelte';
import StatChart from '../StatChart.svelte';
import LawWriterHarness from './LawWriterHarness.svelte';
import { parseStatChartContent } from '#lib/ubumark/parser/stat-chart-parser.ts';
import { buildStatChartScene, type LawScene } from '#lib/ubumark/utils/stat-chart-scene.ts';
import { lawHandlesFor } from '#lib/ubumark/utils/law-handles.ts';

let mains: HTMLElement[] = [];
function mainElement(): HTMLElement {
	const main = document.body.appendChild(document.createElement('main'));
	main.style.width = '1100px';
	mains.push(main);
	return main;
}
afterEach(() => {
	for (const m of mains) m.remove();
	mains = [];
});

/** La scène d'une ligne de loi de l'Atelier : celle du bloc, plus ses poignées */
function atelierScene(head: string, event: string, cdf = false): LawScene {
	const lines = [head, 'indicateurs: aucun', 'diagramme: oui', `probabilités: ${event}`];
	if (cdf) lines.push('répartition: oui');
	const node = parseStatChartContent('loi', lines.join('\n'));
	expect(node.errors).toEqual([]);
	const scene = buildStatChartScene(node.spec!, { locale: 'fr' }) as LawScene;
	const handles = lawHandlesFor(head, event, scene);
	expect(handles).toBeDefined();
	return { ...scene, handles };
}

const frame = () => new Promise((resolve) => requestAnimationFrame(resolve));

function ranges(container: HTMLElement): HTMLInputElement[] {
	return [
		...container.querySelectorAll<HTMLInputElement>('.stat-poignees-ligne input[type="range"]')
	];
}

function phrase(container: HTMLElement): string {
	return (
		container.querySelector('.stat-poignees-texte')?.textContent?.replace(/\s+/g, ' ').trim() ?? ''
	);
}

function buttons(container: HTMLElement): string[] {
	return [...container.querySelectorAll('.stat-poignees-ligne button')].map(
		(b) => b.textContent?.trim() ?? ''
	);
}

async function press(input: HTMLInputElement, key: string) {
	input.dispatchEvent(new KeyboardEvent('keydown', { key, bubbles: true, cancelable: true }));
	await frame();
}

describe('la loi seule', () => {
	it('deux poignées dessinées, deux réglettes nommées', async () => {
		const screen = await render(StatChart, {
			target: mainElement(),
			props: { scene: atelierScene('Y ~ N(0 ; 1)', 'P(1 ⩽ Y ⩽ 2)') }
		});
		expect(screen.container.querySelectorAll('.stat-poignee')).toHaveLength(2);
		expect(ranges(screen.container).map((r) => r.getAttribute('aria-label'))).toEqual([
			'Poignée de l’aire : borne gauche',
			'Poignée de l’aire : borne droite'
		]);
		expect(phrase(screen.container)).toBe('Fais glisser les poignées pour changer l’événement.');
		expect(buttons(screen.container)).toEqual([]);
	});

	it('au clavier : la probabilité suit, « Revenir » remet l’événement écrit', async () => {
		const screen = await render(StatChart, {
			target: mainElement(),
			props: { scene: atelierScene('Y ~ N(0 ; 1)', 'P(1 ⩽ Y ⩽ 2)') }
		});
		const [low] = ranges(screen.container);
		await press(low, 'PageUp');
		expect(phrase(screen.container)).toMatch(/^P\(1,1 ⩽ Y ⩽ 2\) ≈ 0,1/);
		expect(low.getAttribute('aria-valuetext')).toMatch(/^borne gauche 1,1, P\(1,1 ⩽ Y ⩽ 2\)/);
		// Hors de l'Atelier (pas de contexte) : pas de bouton « Écrire »
		expect(buttons(screen.container)).toEqual(['Revenir']);
		(screen.container.querySelector('.stat-poignees-ligne button') as HTMLButtonElement).click();
		await frame();
		expect(phrase(screen.container)).toBe('Fais glisser les poignées pour changer l’événement.');
	});

	it('le focus du clavier se voit sur la poignée du dessin', async () => {
		const screen = await render(StatChart, {
			target: mainElement(),
			props: { scene: atelierScene('Y ~ N(0 ; 1)', 'P(Y ⩽ 1)') }
		});
		ranges(screen.container)[0].focus();
		await frame();
		expect(screen.container.querySelector('.stat-poignee-focus')).not.toBeNull();
	});

	it('loi discrète : les bâtons de l’événement en couleur', async () => {
		const screen = await render(StatChart, {
			target: mainElement(),
			props: { scene: atelierScene('X ~ B(10 ; 0,5)', 'P(2 ⩽ X ⩽ 5)') }
		});
		const [, high] = ranges(screen.container);
		await press(high, 'ArrowRight');
		expect(phrase(screen.container)).toBe('P(2 ⩽ X ⩽ 6) ≈ 0,817');
		expect(screen.container.querySelectorAll('.stat-poignee')).toHaveLength(2);
	});

	it('un bloc de fiche : ni poignée ni réglette', async () => {
		const node = parseStatChartContent(
			'loi',
			'Y ~ N(0 ; 1)\nindicateurs: aucun\ndiagramme: oui\nprobabilités: P(1 ⩽ Y ⩽ 2)'
		);
		const screen = await render(StatChart, { target: mainElement(), props: { node } });
		expect(screen.container.querySelector('.stat-aire')).not.toBeNull();
		expect(screen.container.querySelector('.stat-poignee')).toBeNull();
		expect(ranges(screen.container)).toEqual([]);
	});
});

describe('« Écrire » dans l’Atelier', () => {
	it('ajoute la probabilité, comme tapée', async () => {
		const written: string[] = [];
		const screen = await render(LawWriterHarness, {
			target: mainElement(),
			props: { scene: atelierScene('Y ~ N(0 ; 1)', 'P(1 ⩽ Y ⩽ 2)'), written }
		});
		await press(ranges(screen.container)[0], 'PageUp');
		expect(buttons(screen.container)).toEqual(['Revenir', 'Écrire']);
		(
			[...screen.container.querySelectorAll('.stat-poignees-ligne button')].at(
				-1
			) as HTMLButtonElement
		).click();
		expect(written).toEqual(['P(1,1 ⩽ Y ⩽ 2)']);
	});

	it('pas de bouton quand la variable a changé de loi depuis', async () => {
		const screen = await render(LawWriterHarness, {
			target: mainElement(),
			props: { scene: atelierScene('Y ~ N(0 ; 1)', 'P(1 ⩽ Y ⩽ 2)'), written: [], sameLaw: false }
		});
		await press(ranges(screen.container)[0], 'PageUp');
		expect(buttons(screen.container)).toEqual(['Revenir']);
	});
});

describe('avec F à côté', () => {
	it('les poignées sur la loi ; le curseur bougé les cache, « Revenir » les remet', async () => {
		const screen = await render(StatChart, {
			target: mainElement(),
			props: { scene: atelierScene('Y ~ N(0 ; 1)', 'P(1 ⩽ Y ⩽ 2)', true) }
		});
		expect(screen.container.querySelectorAll('.stat-poignee')).toHaveLength(2);
		const [low] = ranges(screen.container);
		await press(low, 'PageUp');
		expect(phrase(screen.container)).toMatch(/^P\(1,1 ⩽ Y ⩽ 2\)/);
		const cursor = screen.container.querySelector<HTMLInputElement>(
			'.stat-curseur input[type="range"]'
		)!;
		cursor.value = '10';
		cursor.dispatchEvent(new Event('input', { bubbles: true }));
		await frame();
		expect(screen.container.querySelector('.stat-poignee')).toBeNull();
		expect(ranges(screen.container)).toEqual([]);
		const back = [...screen.container.querySelectorAll('.stat-curseur button')].find(
			(b) => b.textContent?.trim() === 'Revenir'
		) as HTMLButtonElement;
		back.click();
		await frame();
		// Là où on les avait laissées
		expect(phrase(screen.container)).toMatch(/^P\(1,1 ⩽ Y ⩽ 2\)/);
	});
});
