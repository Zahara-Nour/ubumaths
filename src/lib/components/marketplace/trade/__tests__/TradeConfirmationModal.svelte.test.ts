import { describe, it, expect, vi } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page } from 'vitest/browser';
import TradeConfirmationModal from '../TradeConfirmationModal.svelte';

async function ouvrir(partnerCardsReady: boolean) {
	const onReloadCards = vi.fn();
	await render(TradeConfirmationModal, {
		myOffer: { cards: [], gidouilles: 5 },
		partnerOffer: { cards: [], gidouilles: 0 },
		partnerName: 'Tom Fictif',
		deadline: new Date(Date.now() + 300_000),
		myConfirmation: false,
		partnerConfirmation: false,
		partnerCardsReady,
		onReloadCards,
		onConfirm: vi.fn(),
		onRefuse: vi.fn()
	});
	return { onReloadCards };
}

describe('Confirmation d’un échange', () => {
	it('une carte offerte n’est pas affichée : confirmer est bloqué, réessayer proposé', async () => {
		const { onReloadCards } = await ouvrir(false);
		await expect.element(page.getByRole('button', { name: 'Confirmer' })).toBeDisabled();
		await page.getByRole('button', { name: 'Réessayer' }).click();
		expect(onReloadCards).toHaveBeenCalledTimes(1);
	});

	it('toutes les cartes sont affichées : confirmer est possible', async () => {
		await ouvrir(true);
		await expect.element(page.getByRole('button', { name: 'Confirmer' })).toBeEnabled();
		await expect.element(page.getByRole('button', { name: 'Réessayer' })).not.toBeInTheDocument();
	});
});
