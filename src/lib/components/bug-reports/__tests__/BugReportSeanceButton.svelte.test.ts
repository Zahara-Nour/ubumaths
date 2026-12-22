/**
 * « Signaler un problème » en révision (E123) : au téléphone, un seul bouton, dans la
 * ligne « Quitter » ; sur ordinateur, un seul bouton, en bas à droite.
 */

import { afterEach, describe, expect, it, vi } from 'vitest';
import { page as screen } from 'vitest/browser';
import { render } from 'vitest-browser-svelte';
import BugReportFAB from '../BugReportFAB.svelte';
import BugReportSeanceButton from '../BugReportSeanceButton.svelte';

const button = () => screen.getByRole('button', { name: 'Signaler un problème' });
const isFixed = () => getComputedStyle(button().element()).position === 'fixed';

describe('« Signaler un problème » en révision', () => {
	afterEach(async () => {
		await screen.viewport(1280, 720);
	});

	it('au téléphone : seulement dans l’en-tête, et il ouvre le dialogue', async () => {
		await screen.viewport(393, 659);
		const onclick = vi.fn();
		await render(BugReportFAB, { onclick });
		await render(BugReportSeanceButton);
		await vi.waitFor(() => expect(isFixed()).toBe(false));
		expect(button().elements()).toHaveLength(1);
		await button().click();
		expect(onclick).toHaveBeenCalledOnce();
	});

	it('au téléphone, séance quittée : le bouton revient en bas à droite', async () => {
		await screen.viewport(393, 659);
		await render(BugReportFAB, { onclick: vi.fn() });
		const header = await render(BugReportSeanceButton);
		await vi.waitFor(() => expect(isFixed()).toBe(false));
		await header.unmount();
		await vi.waitFor(() => expect(isFixed()).toBe(true));
		expect(button().elements()).toHaveLength(1);
	});

	it('sur ordinateur : seulement en bas à droite', async () => {
		await screen.viewport(1280, 720);
		await render(BugReportFAB, { onclick: vi.fn() });
		await render(BugReportSeanceButton);
		await expect.element(button()).toBeVisible();
		expect(button().elements()).toHaveLength(1);
		expect(isFixed()).toBe(true);
	});

	it('bouton désactivé par l’admin : rien dans l’en-tête', async () => {
		await screen.viewport(393, 659);
		await render(BugReportSeanceButton);
		expect(button().elements()).toHaveLength(0);
	});
});
