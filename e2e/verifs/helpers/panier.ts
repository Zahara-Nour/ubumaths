// Barre d'actions de « Ma série » (/automaths/panier), en icônes depuis le 2026-12-09 (371b77d7cb) :
// « Commencer » ouvre le choix de la forme, « Partager » ouvre la fenêtre du lien et du QR code.
import { expect, type Locator, type Page } from '@playwright/test';

// ============================================================================
// Fonctions
// ============================================================================

/** « Commencer » : ouvre la fenêtre du choix de la forme et la rend */
export async function startCart(page: Page): Promise<Locator> {
	await page.getByRole('button', { name: 'Commencer', exact: true }).click();
	const dialog = page.getByRole('dialog');
	await expect(dialog).toBeVisible();
	return dialog;
}

/** « Partager » : ouvre (si elle ne l'est pas déjà) la fenêtre « Partager cette série » (forme du lien, Copier le lien, QR) et la rend */
// ⚠️ Pas avec le QR ouvert par-dessus : la fenêtre de partage est alors cachée (`aria-hidden`)
export async function openCartShare(page: Page): Promise<Locator> {
	const dialog = page.getByRole('dialog', { name: 'Partager cette série' });
	if (await dialog.isVisible()) return dialog;
	await page.getByRole('button', { name: 'Partager', exact: true }).click();
	await expect(dialog).toBeVisible();
	return dialog;
}

/** La fenêtre du QR code, ouverte par-dessus « Partager cette série » */
export function qrDialog(page: Page): Locator {
	return page.getByRole('dialog', { name: /^QR code de/ });
}
