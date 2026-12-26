/**
 * MySelect — liste ouverte sur un petit écran (écart E125)
 *
 * La liste avait une hauteur fixe (24rem) : au téléphone, elle dépassait l'écran
 * et son dernier choix restait hors d'atteinte, même défilée jusqu'en bas.
 */
import { afterEach, describe, it, expect } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page } from 'vitest/browser';
import MySelect from '../MySelect.svelte';

const ITEMS = Array.from({ length: 15 }, (_, i) => ({
	value: `c${i + 1}`,
	label: `Classe ${i + 1}`
}));

const initialSize = { width: window.innerWidth, height: window.innerHeight };

afterEach(async () => {
	await page.viewport(initialSize.width, initialSize.height);
});

describe('MySelect — petit écran', () => {
	it('le dernier choix, liste défilée, tient dans l’écran', async () => {
		await page.viewport(393, 320);
		await render(MySelect, { items: ITEMS });
		await page.getByRole('combobox').click();
		await expect.element(page.getByRole('option', { name: 'Classe 15' })).toBeInTheDocument();

		const viewport = document.querySelector<HTMLElement>('[data-select-viewport]');
		if (!viewport) throw new Error('liste absente');

		// Le placement de bits-ui se calcule après l'ouverture : on attend qu'il se pose
		await expect
			.poll(() => {
				viewport.scrollTop = viewport.scrollHeight;
				const last = page.getByRole('option', { name: 'Classe 15' }).element();
				const list = viewport.getBoundingClientRect();
				const { top, bottom } = last.getBoundingClientRect();
				return list.top >= 0 && top >= 0 && bottom <= window.innerHeight;
			})
			.toBe(true);
	});

	it('sur un grand écran, la liste garde sa hauteur de 24rem', async () => {
		await page.viewport(1280, 900);
		await render(MySelect, { items: ITEMS });
		await page.getByRole('combobox').click();
		await expect.element(page.getByRole('option', { name: 'Classe 1', exact: true })).toBeVisible();

		await expect
			.poll(() => document.querySelector<HTMLElement>('[data-select-content]')?.offsetHeight)
			.toBe(384);
	});
});
