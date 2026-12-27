/**
 * Écran d'un exercice : en aperçu d'un modèle, AUCUNE requête d'écriture ne part (ni « vu », ni
 * « complété ») et l'état change seulement à l'écran ; chez l'élève, elles partent toujours.
 */
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page } from 'vitest/browser';
import type { Exercise } from '#lib/exercises/types.ts';
import StudentExerciseScreen from '../StudentExerciseScreen.svelte';

const ID = '33333333-3333-4333-8333-333333333333';

const exercise = {
	id: ID,
	title: 'Limites',
	variations: [{ label: 'guided', statement_md: 'Énoncé', solution_md: 'Corrigé' }],
	distribution_mode: 'on_demand',
	category: 'application',
	tags: [],
	created_at: '',
	updated_at: '',
	created_by: 'prof'
} as unknown as Exercise;

const props = {
	data: { exercise, assignment: null, completion: null, classIds: [], userId: 'u1' },
	backHref: '/retour'
};

const fetchMock = vi.fn(async () => new Response('{}'));

/** Les appels partis vers l'API d'un exercice, sous la forme « METHODE adresse » */
const calls = () =>
	(fetchMock.mock.calls as unknown as [string, RequestInit?][])
		.filter(([url]) => String(url).startsWith('/api/'))
		.map(([url, init]) => `${init?.method ?? 'GET'} ${url}`);

describe('écran d’un exercice', () => {
	beforeEach(() => {
		fetchMock.mockClear();
		vi.stubGlobal('fetch', fetchMock);
	});
	afterEach(() => vi.unstubAllGlobals());

	it('en aperçu : « complété » bascule à l’écran et rien ne part', async () => {
		await render(StudentExerciseScreen, { ...props, preview: true });
		await expect.element(page.getByText("Rien n'est enregistré.", { exact: false })).toBeVisible();

		await page.getByRole('button', { name: 'Marquer comme complété' }).click();
		await expect.element(page.getByRole('button', { name: '✓ Complété' })).toBeVisible();
		await page.getByRole('button', { name: '✓ Complété' }).click();
		await expect
			.element(page.getByRole('button', { name: 'Marquer comme complété' }))
			.toBeVisible();
		expect(calls()).toEqual([]);
	});

	it('chez l’élève : la vue et « complété » s’enregistrent', async () => {
		await render(StudentExerciseScreen, props);
		await page.getByRole('button', { name: 'Marquer comme complété' }).click();
		await expect.element(page.getByRole('button', { name: '✓ Complété' })).toBeVisible();
		expect(calls()).toEqual([
			`POST /api/exercises/${ID}/view`,
			`POST /api/exercises/${ID}/complete`
		]);
		await expect.element(page.getByRole('note')).not.toBeInTheDocument();
	});
});
