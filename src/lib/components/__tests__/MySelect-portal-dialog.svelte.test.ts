/**
 * MySelect — liste ouverte dans un `<dialog>` modal (lot selects-natifs, L228)
 *
 * Un `<dialog>` ouvert par `showModal()` passe dans la couche supérieure du
 * navigateur : une liste accrochée à `body` s'ouvre dessous, invisible. Avec
 * `portalTo`, la liste s'accroche au dialog et reste visible.
 */
import { describe, it, expect, afterEach } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page, userEvent } from 'vitest/browser';
import MySelect from '../MySelect.svelte';

const ITEMS = [
	{ value: 'trimester', label: 'Trimestre' },
	{ value: 'semester', label: 'Semestre' }
];

let dialog: HTMLDialogElement | null = null;

afterEach(() => {
	dialog?.close();
	dialog?.remove();
	dialog = null;
});

describe('MySelect — portalTo', () => {
	it('la liste ouverte est dans le dialog modal, pas sous lui', async () => {
		// Comme dans la page : un titre et d'autres champs au-dessus de la liste
		dialog = document.createElement('dialog');
		const header = document.createElement('div');
		header.style.height = '160px';
		const field = document.createElement('div');
		field.style.width = '320px';
		dialog.append(header, field);
		document.body.append(dialog);
		dialog.showModal();

		await render(MySelect, {
			target: field,
			props: { items: ITEMS, value: 'trimester', portalTo: dialog, triggerAriaLabel: 'Type' }
		});

		// Ouverture au clavier : au clic, le décor de test fait naître la liste
		// sous le pointeur avant de la placer (artefact absent de la vraie page,
		// vérifiée dans Chromium).
		(page.getByRole('combobox', { name: 'Type' }).element() as HTMLElement).focus();
		await userEvent.keyboard('{Enter}');

		const option = page.getByRole('option', { name: 'Semestre' });
		await expect.element(option).toBeVisible();
		expect(dialog.contains(option.element())).toBe(true);

		await option.click();
		await expect
			.element(page.getByRole('combobox', { name: 'Type' }))
			.toHaveTextContent('Semestre');
	});
});
