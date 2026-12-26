/**
 * Plein écran des séries (chantier `panier-test-ux`, décision 3) :
 * - niveau 2, automatique : la page de test couvre l'en-tête et le menu du site
 *   (calque fixe, comme l'Atelier en plein écran), pour toutes les formes ;
 * - niveau 1 (navigateur) : demandé dans le clic « C'est parti ! » ; quitté en
 *   quittant la page.
 */
import { describe, it, expect, vi, beforeEach, beforeAll } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page } from 'vitest/browser';
import { SERIES_LINK_PARAM, encodeSeriesParam } from '#lib/validation/series.ts';
import { questionTemplatesCache } from '#lib/stores/questionTemplates.svelte.ts';

const goto = vi.hoisted(() => vi.fn(async () => {}));
const fullscreen = vi.hoisted(() => ({ enter: vi.fn(), exit: vi.fn() }));
const url = vi.hoisted(() => ({ current: new URL('http://localhost/automaths/test') }));
vi.mock('$app/state', () => ({
	page: {
		data: {},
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
vi.mock('#lib/utils/mathlive-fonts.ts', () => ({ switchMathFonts: async () => {} }));
// Clavier de MathLive simulé : la page reçoit sa hauteur (0 = fermé)
const keyboard = vi.hoisted(() => ({ onChange: (_height: number) => {} }));
vi.mock('#lib/utils/series-keyboard.ts', async (importOriginal) => ({
	...(await importOriginal<typeof import('#lib/utils/series-keyboard.ts')>()),
	watchMathKeyboard: (onChange: (height: number) => void) => {
		keyboard.onChange = onChange;
		return () => {};
	}
}));

import Page from '../+page.svelte';
import { preloadSeriesCode } from '#tests/helpers/preload-series-code.ts';

beforeAll(() => preloadSeriesCode(['display', 'interactive', 'course', 'flash', 'typing']));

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

	// E103 : l'en-tête est couvert, la série offre son propre bouton
	for (const mode of ['display', 'interactive', 'course', 'flash', 'typing']) {
		it(`${mode} : bouton « Lecture facilitée » dans la série, qui allume le réglage`, async () => {
			const { container } = await ouvrir(mode);
			const startButton = page.getByRole('button', { name: "C'est parti !" });
			if (startButton.query()) {
				// Écran de lancement : le bouton y est déjà
				await expect
					.element(page.getByRole('button', { name: 'Lecture facilitée' }))
					.toBeInTheDocument();
				await startButton.click();
			}
			const calque = container.querySelector<HTMLElement>('[data-testid="series-fullscreen"]')!;
			const bouton = page.elementLocator(calque).getByRole('button', { name: 'Lecture facilitée' });
			await expect.element(bouton).toBeVisible();
			const avant = document.documentElement.classList.contains('lecture-facilitee');
			await bouton.click();
			expect(document.documentElement.classList.contains('lecture-facilitee')).toBe(!avant);
			await bouton.click();
		});
	}

	// E102 : MathLive allonge le bas du `body`, pas celui du calque
	it('clavier de maths ouvert : le calque garde sa place en bas, la rend à la fermeture', async () => {
		const { container } = await ouvrir('interactive');
		const calque = container.querySelector<HTMLElement>('[data-testid="series-fullscreen"]')!;
		const bas = () => parseFloat(getComputedStyle(calque).paddingBottom);
		expect(bas()).toBe(0);
		keyboard.onChange(300);
		await expect.poll(bas).toBeGreaterThanOrEqual(300);
		keyboard.onChange(0);
		await expect.poll(bas).toBe(0);
	});

	it('quitter la page sort du plein écran du navigateur', async () => {
		const screen = await ouvrir('flash');
		await screen.unmount();
		expect(fullscreen.exit).toHaveBeenCalledTimes(1);
	});
});
