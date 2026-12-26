/**
 * V316 — un carnet qu'on vient d'ouvrir n'est pas « Non enregistré ».
 *
 * L'effet d'autosave de `NotebookView` partait d'une empreinte vide : au
 * chargement, les cellules du carnet en différaient, le carnet était marqué
 * modifié et réenregistré 5 secondes plus tard sans aucun changement.
 */
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { userEvent } from 'vitest/browser';
import NotebookView from '../NotebookView.svelte';
import { NotebookStore } from '#lib/stores/notebookStore.svelte.ts';

const NOTEBOOK_ID = '550e8400-e29b-41d4-a716-446655440077';
const IL_Y_A_DIX_MINUTES = new Date(Date.now() - 10 * 60_000).toISOString();

const CARNET = {
	id: NOTEBOOK_ID,
	title: 'Boucles',
	description: null,
	author_id: '550e8400-e29b-41d4-a716-446655440011',
	is_public: false,
	is_template: false,
	created_at: IL_Y_A_DIX_MINUTES,
	updated_at: IL_Y_A_DIX_MINUTES,
	content: {
		version: '1.0',
		metadata: { title: 'Boucles', created_at: IL_Y_A_DIX_MINUTES, updated_at: IL_Y_A_DIX_MINUTES },
		cells: [
			{
				id: 'c1',
				type: 'code',
				source: 'for i in range(3):\n    print(i)',
				execution_count: null,
				outputs: [],
				state: 'idle'
			}
		]
	}
};

let fetchMock: ReturnType<typeof vi.fn>;

beforeEach(() => {
	// Pas de Pyodide dans ce test : seul l'état d'enregistrement compte
	vi.spyOn(NotebookStore.prototype, 'initPyodide').mockImplementation(() => {});
	fetchMock = vi.fn(async (input: RequestInfo | URL, init?: RequestInit) => {
		const url = String(input);
		if (init?.method === 'PUT') {
			return Response.json({ notebook: { ...CARNET, updated_at: new Date().toISOString() } });
		}
		if (url.endsWith(`/api/python-notebooks/${NOTEBOOK_ID}`)) {
			return Response.json({ notebook: structuredClone(CARNET) });
		}
		return Response.json({ runs: [] });
	});
	vi.stubGlobal('fetch', fetchMock);
});

afterEach(() => {
	vi.unstubAllGlobals();
	vi.restoreAllMocks();
	vi.useRealTimers();
});

function enregistrements(): number {
	return fetchMock.mock.calls.filter(
		([, init]) => (init as RequestInit | undefined)?.method === 'PUT'
	).length;
}

describe('Carnet ouvert sans changement (V316)', () => {
	it('affiche l’heure du dernier enregistrement, jamais « Non enregistré », et ne réenregistre rien', async () => {
		const screen = await render(NotebookView, { props: { notebookId: NOTEBOOK_ID } });
		const el = screen.container as HTMLElement;

		await expect
			.poll(() => el.textContent, { timeout: 10_000 })
			.toContain('Enregistré il y a 10 min');
		expect(el.textContent).not.toContain('Non enregistré');

		// Au-delà du délai d'autosave (5 s) : toujours aucun PUT
		await new Promise((r) => setTimeout(r, 5_500));
		expect(enregistrements()).toBe(0);
		expect(el.textContent).not.toContain('Non enregistré');
	}, 20_000);

	it('dès qu’on tape : « Non enregistré », puis enregistrement automatique', async () => {
		const screen = await render(NotebookView, { props: { notebookId: NOTEBOOK_ID } });
		const el = screen.container as HTMLElement;
		await expect
			.poll(() => el.textContent, { timeout: 10_000 })
			.toContain('Enregistré il y a 10 min');

		const editeur = await vi.waitFor(
			() => {
				const e = el.querySelector<HTMLElement>('.cm-content');
				if (!e) throw new Error('éditeur pas encore monté');
				return e;
			},
			{ timeout: 10_000 }
		);
		await userEvent.click(editeur);
		await userEvent.keyboard('x');

		await expect.poll(() => el.textContent).toContain('Non enregistré');
		await expect.poll(() => enregistrements(), { timeout: 8_000 }).toBe(1);
	}, 25_000);
});
