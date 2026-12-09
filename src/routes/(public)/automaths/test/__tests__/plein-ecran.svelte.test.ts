/**
 * Plein écran des séries (chantier `panier-test-ux`, décision 3) :
 * - niveau 2, automatique : la page de test couvre l'en-tête et le menu du site
 *   (calque fixe, comme l'Atelier en plein écran), pour toutes les formes ;
 * - niveau 1 (navigateur) : demandé dans le clic « C'est parti ! » ; quitté en
 *   quittant la page.
 */
import { describe, it, expect, vi, beforeEach } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page } from 'vitest/browser';
import { SERIES_LINK_PARAM, encodeSeriesParam } from '#lib/validation/series.ts';
import { questionTemplatesCache } from '#lib/stores/questionTemplates.svelte.ts';

const goto = vi.hoisted(() => vi.fn(async () => {}));
const fullscreen = vi.hoisted(() => ({ enter: vi.fn(), exit: vi.fn() }));
const url = vi.hoisted(() => ({ current: new URL('http://localhost/automaths/test') }));
vi.mock('$app/state', () => ({
	page: {
		get url() {
			return url.current;
		}
	}
}));
vi.mock('$app/navigation', async () =>
	(await import('#tests/helpers/app-navigation-mock.ts')).appNavigationMock({ goto })
);
vi.mock('#lib/utils/browser-fullscreen.ts', () => ({
	enterBrowserFullscreen: fullscreen.enter,
	exitBrowserFullscreen: fullscreen.exit
}));

import Page from '../+page.svelte';

const TEMPLATE_ID = '11111111-1111-4111-8111-111111111111';
const TEMPLATE = {
	id: TEMPLATE_ID,
	title: 'Nombre tiré',
	level: 1,
	grades: ['6'],
	status: 'published',
	variations: [
		{
			statement: 'Nombre tiré : {{x}} [_]',
			variables: [{ name: 'x', expression: '{{random:100000..999999}}' }],
			blanks: [{ expectedAnswer: '{{x}}' }]
		}
	]
};

async function ouvrir(mode: string) {
	url.current = new URL(
		`http://localhost/automaths/test?${new URLSearchParams({
			[SERIES_LINK_PARAM]: encodeSeriesParam([{ templateId: TEMPLATE_ID, quantity: 2, delay: 20 }]),
			mode
		})}`
	);
	questionTemplatesCache.clear();
	vi.stubGlobal('fetch', async () => new Response(JSON.stringify({ templates: [TEMPLATE] })));
	const main = document.body.appendChild(document.createElement('main'));
	return await render(Page, { target: main, props: { data: { user: null } } as never });
}

beforeEach(() => {
	fullscreen.enter.mockClear();
	fullscreen.exit.mockClear();
	vi.unstubAllGlobals();
});

describe('plein écran des séries', () => {
	for (const mode of ['display', 'interactive', 'course', 'flash', 'typing']) {
		it(`${mode} : la page couvre l’en-tête et le menu du site (calque fixe)`, async () => {
			const { container } = await ouvrir(mode);
			const calque = container.querySelector<HTMLElement>('[data-testid="series-fullscreen"]');
			expect(calque).not.toBeNull();
			const style = getComputedStyle(calque!);
			expect(style.position).toBe('fixed');
			expect(style.top).toBe('0px');
			expect(style.zIndex).toBe('50');
		});
	}

	it('« C’est parti ! » demande le plein écran du navigateur, dans le clic', async () => {
		await ouvrir('interactive');
		expect(fullscreen.enter).not.toHaveBeenCalled();
		await page.getByRole('button', { name: "C'est parti !" }).click();
		expect(fullscreen.enter).toHaveBeenCalledTimes(1);
	});

	it('quitter la page sort du plein écran du navigateur', async () => {
		const screen = await ouvrir('flash');
		await screen.unmount();
		expect(fullscreen.exit).toHaveBeenCalledTimes(1);
	});
});
