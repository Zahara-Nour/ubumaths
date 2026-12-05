import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page as navigateur, userEvent } from 'vitest/browser';
import { createRawSnippet, flushSync } from 'svelte';
import Layout from '../+layout.svelte';
import { privateMessages } from '#lib/stores/privateMessages.svelte.ts';

vi.mock('$app/state', () => ({
	page: { url: new URL('http://localhost/messages/inbox') }
}));

// V215 : en arrivant directement sur la messagerie (lien, rechargement), le compteur
// « Messages non lus » affichait 0 : seul le tableau de bord le chargeait.
describe('messagerie : compteur de messages non lus', () => {
	const enfants = createRawSnippet(() => ({ render: () => '<p>contenu</p>' }));

	beforeEach(() => {
		privateMessages.unreadCount = 0;
		vi.stubGlobal(
			'fetch',
			vi.fn(async (adresse: string) =>
				adresse === '/api/messages/unread-count'
					? new Response(JSON.stringify({ unreadCount: 3 }), { status: 200 })
					: new Response('{}', { status: 404 })
			)
		);
	});

	afterEach(() => {
		vi.unstubAllGlobals();
	});

	it("charge le nombre de non-lus dès l'arrivée (ordinateur)", async () => {
		await navigateur.viewport(1280, 800);
		const screen = await render(Layout, { props: { children: enfants } });
		const stats = screen.getByText('Messages non lus').element().parentElement;
		await expect.poll(() => stats?.textContent).toContain('3');
	});

	it('la pastille du menu sur téléphone suit le compteur', async () => {
		await navigateur.viewport(390, 800);
		const screen = await render(Layout, { props: { children: enfants } });
		await expect.poll(() => privateMessages.unreadCount).toBe(3);
		// Ouvrir un message fait baisser le compteur : la pastille doit suivre.
		privateMessages.unreadCount = 2;
		flushSync();
		await userEvent.click(screen.getByRole('button', { name: 'Ouvrir le menu' }));
		const lien = screen.getByRole('link', { name: /Boîte de réception/ });
		await expect.element(lien).toHaveTextContent('2');
	});
});
