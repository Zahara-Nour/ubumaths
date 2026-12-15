/**
 * Plein écran du navigateur (chantier `panier-test-ux`, décision 3) : demandé
 * dans le clic qui lance la série depuis le panier, pour toutes les formes sauf
 * « En classe », qui a son propre plein écran (diaporama, réglage).
 */
import { describe, it, expect, vi, beforeEach, afterEach } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page } from 'vitest/browser';

const goto = vi.hoisted(() => vi.fn(async () => {}));
const enterBrowserFullscreen = vi.hoisted(() => vi.fn());
vi.mock('$app/state', () => ({
	page: { url: new URL('http://localhost/automaths/panier'), state: {} }
}));
vi.mock('$app/navigation', async () =>
	(await import('#tests/helpers/app-navigation-mock.ts')).appNavigationMock({ goto })
);
vi.mock('#lib/utils/browser-fullscreen.ts', () => ({
	enterBrowserFullscreen,
	exitBrowserFullscreen: vi.fn()
}));

import Page from '../+page.svelte';
import { questionTemplatesCache } from '#lib/stores/questionTemplates.svelte.ts';
import { questionCart } from '#lib/stores/questionCart.svelte.ts';

const TEMPLATE_ID = '11111111-1111-4111-8111-111111111111';

async function renderPanier() {
	questionTemplatesCache.clear();
	vi.stubGlobal('fetch', async () => new Response(JSON.stringify({ templates: [] })));
	await questionTemplatesCache.fetchTemplates();
	vi.unstubAllGlobals();
	const main = document.body.appendChild(document.createElement('main'));
	return await render(Page, { target: main, props: { data: { userRole: null } } as never });
}

/** « Commencer », puis la carte de la forme */
async function lancer(forme: string) {
	await page.getByRole('button', { name: 'Commencer', exact: true }).click();
	await page.getByRole('button', { name: new RegExp(`^${forme}`) }).click();
	await vi.waitFor(() => expect(goto).toHaveBeenCalled());
}

describe('panier : plein écran au lancement', () => {
	beforeEach(() => {
		goto.mockClear();
		enterBrowserFullscreen.mockClear();
		questionCart.clearCart();
		questionCart.addToCart(TEMPLATE_ID, 3, 20);
	});

	afterEach(() => {
		questionCart.clearCart();
	});

	for (const forme of ['Contrôle blanc', 'Flash-cards', 'Saisie']) {
		it(`${forme} : plein écran demandé dans le clic`, async () => {
			await renderPanier();
			await lancer(forme);
			expect(enterBrowserFullscreen).toHaveBeenCalledTimes(1);
		});
	}

	it('En classe : rien (le diaporama a son propre plein écran)', async () => {
		await renderPanier();
		await lancer('En classe');
		expect(enterBrowserFullscreen).not.toHaveBeenCalled();
	});
});
