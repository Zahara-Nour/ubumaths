/**
 * Série donnée par le prof (`?don=`, chantier `donner-serie`) : la fin du passage part au serveur ;
 * en échec, « Réessayer » renvoie LE MÊME passage. Sans `don`, rien ne part.
 */
import { afterEach, beforeEach, describe, expect, it, vi, beforeAll } from 'vitest';
import { page as screen } from 'vitest/browser';
import { render } from 'vitest-browser-svelte';
import { SERIES_LINK_PARAM, encodeSeriesParam } from '#lib/validation/series.ts';
import { questionTemplatesCache } from '#lib/stores/questionTemplates.svelte.ts';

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
	(await import('#tests/helpers/app-navigation-mock.ts')).appNavigationMock({
		goto: vi.fn(async () => {})
	})
);

import Page from '../+page.svelte';
import { preloadSeriesCode } from '#tests/helpers/preload-series-code.ts';

beforeAll(() => preloadSeriesCode(['typing']));

const TEMPLATE_ID = '11111111-1111-4111-8111-111111111111';
const DON = '22222222-2222-4222-8222-222222222222';
const TEMPLATE = {
	id: TEMPLATE_ID,
	title: 'Carte',
	level: 1,
	grades: ['6'],
	status: 'published',
	options: { courseCard: true },
	variations: [{ statement: 'Que vaut un angle droit ?', correction: { steps: ['90°'] } }]
};

const passages: { url: string; runId: string }[] = [];
let statuts: number[];

beforeEach(async () => {
	passages.length = 0;
	statuts = [201];
	questionTemplatesCache.clear();
	vi.stubGlobal('fetch', async (adresse: string, init?: RequestInit) => {
		if (String(adresse).includes('/passages')) {
			passages.push({ url: adresse, runId: JSON.parse(String(init?.body)).runId });
			return new Response('{}', { status: statuts.shift() ?? 201 });
		}
		return Response.json({ templates: [TEMPLATE], buddy_xp: null });
	});
	await questionTemplatesCache.fetchTemplates();
});
afterEach(() => vi.unstubAllGlobals());

/** Retourne la carte de cours, puis « Réussi » : la série (une question) est finie */
async function jouerCarte() {
	await vi.waitFor(() =>
		expect(
			document.querySelector(
				'[data-testid="typing-card"] [role="button"], [data-testid="typing-card"] button'
			)
		).not.toBeNull()
	);
	document
		.querySelector<HTMLElement>(
			'[data-testid="typing-card"] [role="button"], [data-testid="typing-card"] button'
		)!
		.click();
	await vi.waitFor(() =>
		expect(document.querySelector('[data-self-assess="found"]')).not.toBeNull()
	);
	document.querySelector<HTMLElement>('[data-self-assess="found"]')!.click();
	await expect.element(screen.getByText('Série terminée')).toBeVisible();
}

async function finir(don: string | null) {
	const params = new URLSearchParams({
		[SERIES_LINK_PARAM]: encodeSeriesParam([{ templateId: TEMPLATE_ID, quantity: 1, delay: 20 }]),
		mode: 'typing',
		...(don && { don })
	});
	url.current = new URL(`http://localhost/automaths/test?${params}`);
	await render(Page, { data: { user: { id: 'eleve' } } } as never);
	await jouerCarte();
}

describe('série donnée', () => {
	it('un passage terminé est envoyé une fois', async () => {
		await finir(DON);
		await vi.waitFor(() => expect(passages).toHaveLength(1));
		expect(passages[0].url).toBe(`/api/series/dons/${DON}/passages`);
	});

	it('échec : « Réessayer » renvoie le même passage, puis le message part', async () => {
		statuts = [500, 201];
		await finir(DON);
		const bouton = screen.getByRole('button', { name: 'Réessayer' });
		await bouton.click();
		await expect.element(bouton).not.toBeInTheDocument();
		expect(passages).toHaveLength(2);
		expect(passages[1].runId).toBe(passages[0].runId);
	});

	it('échec puis « Recommencer » : les deux passages partent, dans l’ordre', async () => {
		statuts = [500, 201, 201];
		await finir(DON);
		await expect.element(screen.getByRole('button', { name: 'Réessayer' })).toBeVisible();
		await screen.getByRole('button', { name: /Recommencer/ }).click();
		await jouerCarte();
		await vi.waitFor(() => expect(passages).toHaveLength(3));
		expect(passages[1].runId).toBe(passages[0].runId);
		expect(passages[2].runId).not.toBe(passages[0].runId);
		await expect.element(screen.getByRole('button', { name: 'Réessayer' })).not.toBeInTheDocument();
	});

	it('série retirée entre-temps : le dire, sans « Réessayer »', async () => {
		statuts = [404];
		await finir(DON);
		await expect.element(screen.getByText(/t’a retiré cette série/)).toBeVisible();
		await expect.element(screen.getByRole('button', { name: 'Réessayer' })).not.toBeInTheDocument();
	});

	it.each([null, 'abc'])('don %s : rien ne part', async (don) => {
		await finir(don);
		expect(passages).toEqual([]);
	});
});
