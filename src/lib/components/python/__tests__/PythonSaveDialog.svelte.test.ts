import { afterEach, describe, expect, it, vi } from 'vitest';
import { page } from 'vitest/browser';
import { render } from 'vitest-browser-svelte';
import PythonSaveDialog from '../PythonSaveDialog.svelte';
import { pythonStore } from '#lib/stores/pythonPlayground.svelte.ts';
import { toaster } from '#lib/stores/toaster.svelte.ts';

/** Réponse de l'API : le fichier enregistré */
function mockApi(): void {
	const file = {
		id: '11111111-1111-4111-8111-111111111111',
		title: 'Mon script',
		description: null,
		code: 'print(1)',
		is_public: false,
		owner_id: '22222222-2222-4222-8222-222222222222',
		created_at: '2026-12-26T10:00:00Z',
		updated_at: '2026-12-26T10:00:00Z'
	};
	vi.spyOn(globalThis, 'fetch').mockImplementation(async () => Response.json({ file }));
}

describe('PythonSaveDialog', () => {
	afterEach(() => {
		pythonStore.currentFile = null;
		vi.restoreAllMocks();
	});

	it('dit « Fichier sauvegardé » à la création, « Fichier mis à jour » ensuite', async () => {
		mockApi();
		const success = vi.spyOn(toaster, 'success');
		const first = await render(PythonSaveDialog, { open: true });
		await page.getByLabelText('Titre *').fill('Mon script');
		await page.getByRole('button', { name: 'Sauvegarder' }).click();
		await vi.waitFor(() => expect(success).toHaveBeenLastCalledWith('Fichier sauvegardé'));
		await first.unmount();

		await render(PythonSaveDialog, { open: true });
		await page.getByRole('button', { name: 'Mettre à jour' }).click();
		await vi.waitFor(() => expect(success).toHaveBeenLastCalledWith('Fichier mis à jour'));
	});
});
