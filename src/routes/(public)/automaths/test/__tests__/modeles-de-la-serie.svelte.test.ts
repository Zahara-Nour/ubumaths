/**
 * Lenteur d'un lien de série (chantier `panier-test-ux`, décision 4) : la page
 * de test ouverte directement lisait TOUS les modèles publiés (15 Mo) avant de
 * démarrer. Elle ne lit plus que ceux de sa série ; venue du panier, elle
 * reprend la liste déjà lue, sans rien relire.
 */
import { describe, it, expect, vi, beforeEach, afterEach, beforeAll } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page } from 'vitest/browser';
import { SERIES_LINK_PARAM, encodeSeriesParam } from '#lib/validation/series.ts';
import { questionTemplatesCache } from '#lib/stores/questionTemplates.svelte.ts';

const goto = vi.hoisted(() => vi.fn(async () => {}));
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

import Page from '../+page.svelte';
import { preloadSeriesCode } from '#tests/helpers/preload-series-code.ts';

beforeAll(() => preloadSeriesCode(['interactive']));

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

/** Adresses lues par la page */
let lectures: string[] = [];

/** Lectures de modèles seulement (le dictionnaire des mots cliquables est lu aussi) */
function lecturesDeModeles(): string[] {
	return lectures.filter((adresse) => adresse.startsWith('/api/questions/templates'));
}

function stubFetch(reponse: () => Response) {
	vi.stubGlobal(
		'fetch',
		vi.fn(async (adresse: string) => {
			lectures.push(adresse);
			return reponse();
		})
	);
}

async function ouvrirLien() {
	url.current = new URL(
		`http://localhost/automaths/test?${new URLSearchParams({
			[SERIES_LINK_PARAM]: encodeSeriesParam([{ templateId: TEMPLATE_ID, quantity: 2, delay: 20 }]),
			mode: 'interactive'
		})}`
	);
	const main = document.body.appendChild(document.createElement('main'));
	return await render(Page, { target: main, props: { data: { user: null } } as never });
}

/** Page d'attente passée (« C'est parti ! »), un énoncé est affiché */
async function premiereQuestion() {
	await page.getByRole('button', { name: "C'est parti !" }).click();
	await expect.element(page.getByText(/Nombre tiré : \d{6}/).first()).toBeVisible();
}

beforeEach(() => {
	lectures = [];
	questionTemplatesCache.clear();
});

afterEach(() => {
	vi.unstubAllGlobals();
});

describe('modèles lus par la page de test', () => {
	it('lien ouvert directement : seulement les modèles de la série, jamais la liste complète', async () => {
		stubFetch(() => new Response(JSON.stringify({ templates: [TEMPLATE] })));

		await ouvrirLien();

		await premiereQuestion();
		expect(lecturesDeModeles()).toEqual([`/api/questions/templates/series?ids=${TEMPLATE_ID}`]);
	});

	it('venue du panier (liste de l’onglet déjà lue) : aucune lecture', async () => {
		stubFetch(() => new Response(JSON.stringify({ templates: [TEMPLATE], nodes: [] })));
		await questionTemplatesCache.fetchTemplates();
		lectures = [];

		await ouvrirLien();

		await premiereQuestion();
		expect(lecturesDeModeles()).toEqual([]);
	});

	it('lecture en échec (hors ligne) : le dire, rien ne démarre', async () => {
		vi.spyOn(console, 'error').mockImplementation(() => {});
		stubFetch(() => new Response('', { status: 503 }));

		await ouvrirLien();

		await expect.element(page.getByText(/Aucun modèle disponible/)).toBeVisible();
	});

	it('aucun modèle de la série publié : le dire, pas de série vide', async () => {
		stubFetch(() => new Response(JSON.stringify({ templates: [] })));

		await ouvrirLien();

		await expect.element(page.getByText(/ne sont plus disponibles/)).toBeVisible();
	});
});
