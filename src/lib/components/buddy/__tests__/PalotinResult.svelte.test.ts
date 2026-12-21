import { describe, expect, it } from 'vitest';
import { render } from 'vitest-browser-svelte';
import PalotinResult from '../PalotinResult.svelte';

// V347 : accents de l'écran de suggestion du quiz de choix
describe('PalotinResult', () => {
	it('« On te suggère », « Suggéré », « tu préfères »', async () => {
		const screen = await render(PalotinResult, {
			props: { suggested: 'pile', scores: { giron: 1, pile: 2, cotice: 1 }, onChoose: () => {} }
		});
		await expect.element(screen.getByRole('heading', { name: /On te suggère Pile/ })).toBeVisible();
		await expect.element(screen.getByText('Suggéré', { exact: true })).toBeVisible();
		await expect
			.element(screen.getByText('Mais tu peux choisir celui que tu préfères.'))
			.toBeVisible();
	});
});
