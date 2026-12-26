/**
 * Écran de départ affiché avant le moteur de maths (chantier `automaths-test-lcp`, étape 2) :
 * - il est là tout de suite, avec le nombre de questions du lien, sans attendre les modèles ;
 * - un appui trop tôt n'est pas perdu : « Préparation… », puis la série démarre seule ;
 * - contrôle noté : le code est chargé AVANT le démarrage de la tentative, dont le chrono part
 *   côté serveur.
 */
import { describe, it, expect, vi, beforeAll, beforeEach, afterEach } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page } from 'vitest/browser';
import { SERIES_LINK_PARAM, encodeSeriesParam } from '#lib/validation/series.ts';
import { questionTemplatesCache } from '#lib/stores/questionTemplates.svelte.ts';

const fullscreen = vi.hoisted(() => ({ enter: vi.fn(), exit: vi.fn() }));
const url = vi.hoisted(() => ({ current: new URL('http://localhost/automaths/test') }));
/** Retient le chargement du code d'une forme jusqu'à la fin de cette promesse */
const formGate = vi.hoisted(() => ({ wait: Promise.resolve() as Promise<void> }));
vi.mock('$app/state', () => ({
	page: {
		data: {},
		get url() {
			return url.current;
		}
	}
}));
vi.mock('$app/navigation', async () =>
	(await import('#tests/helpers/app-navigation-mock.ts')).appNavigationMock({
		goto: vi.fn(async () => {})
	})
);
vi.mock('#lib/utils/browser-fullscreen.ts', () => ({
	enterBrowserFullscreen: fullscreen.enter,
	exitBrowserFullscreen: fullscreen.exit
}));
vi.mock('#lib/components/test/load-series-form.ts', async (importOriginal) => {
	const original =
		await importOriginal<typeof import('#lib/components/test/load-series-form.ts')>();
	return {
		...original,
		loadSeriesForm: async (mode: Parameters<typeof original.loadSeriesForm>[0]) => {
			await formGate.wait;
			return original.loadSeriesForm(mode);
		}
	};
});

import Page from '../+page.svelte';
import { preloadSeriesCode } from '#tests/helpers/preload-series-code.ts';

// L'attente du code se teste par `formGate`, pas par la lenteur du premier chargement
beforeAll(() => preloadSeriesCode(['display', 'interactive', 'course']));

const TEMPLATE_ID = '11111111-1111-4111-8111-111111111111';
const REMOVED_ID = '22222222-2222-4222-8222-222222222222';
const ASSIGNMENT = '44444444-4444-4444-8444-444444444444';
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

/** Rend la main quand on appelle `open` */
function gate(): { wait: Promise<void>; open: () => void } {
	let open = () => {};
	const wait = new Promise<void>((resolve) => {
		open = resolve;
	});
	return { wait, open };
}

async function openLink(mode: string, templateIds = [TEMPLATE_ID]) {
	url.current = new URL(
		`http://localhost/automaths/test?${new URLSearchParams({
			[SERIES_LINK_PARAM]: encodeSeriesParam(
				templateIds.map((templateId) => ({ templateId, quantity: 2, delay: 20 }))
			),
			mode
		})}`
	);
	const main = document.body.appendChild(document.createElement('main'));
	return await render(Page, { target: main, props: { data: { user: null } } as never });
}

/** Réponse des modèles retenue jusqu'à `open` */
function holdTemplates(reply: () => Response) {
	const { wait, open } = gate();
	vi.stubGlobal('fetch', async () => {
		await wait;
		return reply();
	});
	return open;
}

const templatesReply = () => Response.json({ templates: [TEMPLATE] });
const startButton = () => page.getByRole('button', { name: "C'est parti !" });
const preparingButton = () => page.getByRole('button', { name: 'Préparation…' });
const summary = () => page.getByTestId('series-start-summary');

beforeEach(() => {
	fullscreen.enter.mockClear();
	formGate.wait = Promise.resolve();
	questionTemplatesCache.clear();
});
afterEach(() => vi.unstubAllGlobals());

describe('écran de départ avant le moteur', () => {
	it.each([
		['display', 'En classe', '2 questions · environ 40 s'],
		['interactive', 'Contrôle blanc', '2 questions · environ 40 s'],
		['course', 'Course aux nombres', '2 questions · 5 min']
	])('%s : titre et résumé sans attendre les modèles', async (mode, title, text) => {
		holdTemplates(templatesReply);
		await openLink(mode);

		await expect.element(page.getByRole('heading', { name: title })).toBeVisible();
		await expect.element(summary()).toHaveTextContent(text);
		await expect.element(startButton()).toBeEnabled();
	});

	it.each(['display', 'interactive', 'course'])(
		'%s : appui trop tôt → « Préparation… », puis la série démarre sans second appui',
		async (mode) => {
			const open = holdTemplates(templatesReply);
			await openLink(mode);

			await startButton().click();
			await expect.element(preparingButton()).toBeDisabled();
			// Plein écran : demandé DANS l'appui, pas à la fin du chargement
			expect(fullscreen.enter).toHaveBeenCalledTimes(1);
			open();

			await expect.element(page.getByText(/Nombre tiré : \d{6}/).first()).toBeVisible();
			await expect.element(preparingButton()).not.toBeInTheDocument();
			expect(fullscreen.enter).toHaveBeenCalledTimes(1);
		}
	);

	it('chargement fini sans appui : rien ne démarre, le résumé compte les vraies questions', async () => {
		const open = holdTemplates(templatesReply);
		await openLink('interactive', [TEMPLATE_ID, REMOVED_ID]);
		await expect.element(summary()).toHaveTextContent('4 questions');

		open();

		// Modèle retiré : sa ligne est sautée
		await expect.element(summary()).toHaveTextContent('2 questions');
		await expect.element(startButton()).toBeEnabled();
		expect(document.querySelector('math-field, input[type="text"]')).toBeNull();
	});

	it('lecture en échec après un appui : le message remplace « Préparation… »', async () => {
		vi.spyOn(console, 'error').mockImplementation(() => {});
		const open = holdTemplates(() => new Response('', { status: 503 }));
		await openLink('interactive');
		await startButton().click();

		open();

		await expect.element(page.getByText(/Aucun modèle disponible/)).toBeVisible();
		await expect.element(preparingButton()).not.toBeInTheDocument();
	});

	it('code de la forme illisible : le dire, sans rester sur « Préparation… »', async () => {
		vi.spyOn(console, 'error').mockImplementation(() => {});
		vi.stubGlobal('fetch', async () => templatesReply());
		formGate.wait = Promise.reject(new Error('fichier introuvable'));
		formGate.wait.catch(() => {});
		await openLink('interactive');

		await expect.element(page.getByText(/n’a pas pu être chargée/)).toBeVisible();
	});

	it('En classe, page déjà en plein écran : la projection n’en ouvre pas un second et sait en sortir', async () => {
		const exit = vi.spyOn(document, 'exitFullscreen').mockResolvedValue();
		const enter = vi.spyOn(Element.prototype, 'requestFullscreen').mockResolvedValue();
		const open = holdTemplates(templatesReply);
		await openLink('display');
		await startButton().click();
		Object.defineProperty(document, 'fullscreenElement', {
			configurable: true,
			get: () => document.documentElement
		});
		try {
			open();
			await page.getByRole('button', { name: 'Quitter le plein écran' }).click();

			expect(enter).not.toHaveBeenCalled();
			expect(exit).toHaveBeenCalledTimes(1);
		} finally {
			Reflect.deleteProperty(document, 'fullscreenElement');
			exit.mockRestore();
			enter.mockRestore();
		}
	});

	it('« Recommencer » ramène à l’écran de départ, qui redemande le plein écran', async () => {
		vi.stubGlobal('fetch', async () => templatesReply());
		vi.spyOn(window, 'confirm').mockReturnValue(true);
		await openLink('course');
		await startButton().click();
		await expect.element(page.getByText(/Nombre tiré : \d{6}/).first()).toBeVisible();

		await page.getByRole('button', { name: /Terminer/ }).click();
		await page.getByRole('button', { name: /Recommencer/ }).click();
		await startButton().click();

		await expect.element(page.getByText(/Nombre tiré : \d{6}/).first()).toBeVisible();
		expect(fullscreen.enter).toHaveBeenCalledTimes(2);
	});
});

describe('contrôle noté', () => {
	it('le code est chargé avant le démarrage de la tentative', async () => {
		const calls: string[] = [];
		vi.stubGlobal('fetch', async (input: string, init?: RequestInit) => {
			calls.push(`${init?.method ?? 'GET'} ${String(input)}`);
			if (init?.method === 'POST') return new Response('{}', { status: 500 });
			return Response.json({
				preview: false,
				evaluation: { id: 'e', form: 'course', time_limit: 300, title: 'Tables' },
				questionCount: 2,
				durationSeconds: 300,
				resumed: false
			});
		});
		const { wait, open } = gate();
		formGate.wait = wait;
		vi.spyOn(console, 'error').mockImplementation(() => {});
		url.current = new URL(`http://localhost/automaths/test?assignment=${ASSIGNMENT}`);
		await render(Page, { props: { data: { user: { id: 'eleve' } } } as never });

		await startButton().click();
		await new Promise((resolve) => setTimeout(resolve, 100));
		expect(calls.filter((call) => call.startsWith('POST'))).toEqual([]);

		open();
		await vi.waitFor(() =>
			expect(calls).toContain(`POST /api/evaluations/assignments/${ASSIGNMENT}/start`)
		);
	});
});
