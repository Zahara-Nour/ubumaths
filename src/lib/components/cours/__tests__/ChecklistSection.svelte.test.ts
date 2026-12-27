/**
 * Les objectifs du chapitre, vus par l'élève (objectifs-chapitre, étape 3, PR 3)
 */
import { describe, it, expect } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page } from 'vitest/browser';
import ChecklistSection from '../ChecklistSection.svelte';
import type { ObjectiveStudy } from '#lib/types/chapters.ts';

const PRACTICE = '/automaths/test?modeles=a&mode=typing';
const TEST = '/automaths/test?modeles=b&mode=typing&aide=non';

function item(id: string, partial: Partial<ObjectiveStudy> = {}, more = {}) {
	return {
		id,
		content: `Énoncé ${id}`,
		description: null,
		groupName: null as string | null,
		displayOrder: 0,
		isCompleted: false,
		study: { practiceHref: null, testHref: null, mastery: null, ...partial },
		...more
	};
}

function row(container: HTMLElement, id: string): HTMLElement {
	const li = [...container.querySelectorAll('li')].find((e) =>
		e.textContent?.includes(`Énoncé ${id}`)
	);
	if (!li) throw new Error(`objectif ${id} absent`);
	return li;
}

describe('ChecklistSection', () => {
	it('objectif calculé : un état et deux boutons, pas de case', async () => {
		const { container } = await render(ChecklistSection, {
			items: [
				item('gris', {
					practiceHref: PRACTICE,
					testHref: TEST,
					mastery: { mastered: 0, total: 4, started: false }
				}),
				item('orange', { testHref: TEST, mastery: { mastered: 2, total: 4, started: true } }),
				item('vert', { testHref: TEST, mastery: { mastered: 4, total: 4, started: true } })
			]
		});
		expect(container.querySelector('[role="checkbox"]')).toBeNull();
		expect(row(container, 'gris').dataset.mastery).toBe('not-started');
		expect(row(container, 'gris').textContent).toContain('pas commencé');
		expect(row(container, 'orange').dataset.mastery).toBe('started');
		expect(row(container, 'orange').textContent).toContain('2 / 4');
		expect(row(container, 'vert').dataset.mastery).toBe('mastered');

		const links = [...row(container, 'gris').querySelectorAll('a')];
		expect(links.map((a) => [a.textContent?.trim(), a.getAttribute('href')])).toEqual([
			["M'entraîner", PRACTICE],
			['Me tester', TEST]
		]);
		// « M'entraîner » vide : pas de bouton
		expect(row(container, 'orange').querySelectorAll('a')).toHaveLength(1);
		await expect.element(page.getByText('1/3 atteint')).toBeVisible();
	});

	it('objectif sans modèle « me tester » : sa case, « à cocher toi-même »', async () => {
		const { container } = await render(ChecklistSection, {
			items: [item('libre', { practiceHref: PRACTICE })]
		});
		expect(row(container, 'libre').querySelector('[role="checkbox"]')).not.toBeNull();
		expect(row(container, 'libre').textContent).toContain('à cocher toi-même');
		expect(row(container, 'libre').querySelectorAll('a')).toHaveLength(1);
	});

	it('réponses illisibles : « Progression indisponible », les boutons restent', async () => {
		const { container } = await render(ChecklistSection, {
			items: [item('panne', { testHref: TEST, mastery: 'unavailable' })]
		});
		await expect.element(page.getByText('Progression indisponible')).toBeVisible();
		expect(container.textContent).not.toContain('0/1');
		expect(container.textContent).not.toContain('0%');
		expect(row(container, 'panne').textContent).toContain('état indisponible');
		expect(row(container, 'panne').querySelectorAll('a')).toHaveLength(1);
	});

	it('groupes repliables avec leur compte, seul le premier inachevé ouvert', async () => {
		const green = { mastered: 1, total: 1, started: true };
		const grey = { mastered: 0, total: 1, started: false };
		await render(ChecklistSection, {
			items: [
				item('f1', { mastery: green }, { groupName: 'Formes' }),
				item('r1', { mastery: green }, { groupName: 'Racines' }),
				item('r2', { mastery: grey }, { groupName: 'Racines' }),
				item('s1', { mastery: grey }, { groupName: 'Signe' })
			]
		});
		const formes = page.getByRole('button', { name: /Formes/ });
		await expect.element(formes).toHaveTextContent('1 / 1');
		await expect.element(formes).toHaveAttribute('aria-expanded', 'false');
		const racines = page.getByRole('button', { name: /Racines/ });
		await expect.element(racines).toHaveTextContent('1 / 2');
		await expect.element(racines).toHaveAttribute('aria-expanded', 'true');
		await expect
			.element(page.getByRole('button', { name: /Signe/ }))
			.toHaveAttribute('aria-expanded', 'false');
		await expect.element(page.getByText('Énoncé r2')).toBeVisible();

		await formes.click();
		await expect.element(page.getByText('Énoncé f1')).toBeVisible();
	});

	it('sans groupe : une liste simple, dans l’ordre reçu (celui du professeur)', async () => {
		const { container } = await render(ChecklistSection, {
			items: [item('b', {}, { displayOrder: 5 }), item('a', {}, { displayOrder: 1 })]
		});
		expect(container.querySelector('[aria-expanded]')).toBeNull();
		const texts = [...container.querySelectorAll('li')].map((li) => li.textContent);
		expect(texts[0]).toContain('Énoncé b');
		expect(texts[1]).toContain('Énoncé a');
	});
});
