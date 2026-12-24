/**
 * Écart V283 — le store du chat dit quels comptes sont du personnel
 * (`staffIds`), pour que « Supprimer » suive la règle de la route.
 */
import { afterEach, describe, expect, it, vi } from 'vitest';
import type { SupabaseClient } from '@supabase/supabase-js';
import type { Database } from '#lib/types/database.ts';
import { chatStore } from '../chat.svelte.ts';

const ANNUAIRE = [
	{ id: 'zz-prof', firstname: 'Prof', lastname: 'Fictif', avatar_url: null, role: 'teacher' },
	{ id: 'zz-admin', firstname: 'Admin', lastname: 'Fictif', avatar_url: null, role: 'admin' }
];

function ouvrirChat(rpc: ReturnType<typeof vi.fn>) {
	chatStore.init({ rpc } as unknown as SupabaseClient<Database>, 'zz-prof');
	return chatStore;
}

describe('chatStore.staffIds (V283)', () => {
	afterEach(() => chatStore.cleanup());

	it("inconnu (null) tant que l'annuaire n'est pas lu, puis le personnel", async () => {
		const rpc = vi.fn(() => Promise.resolve({ data: ANNUAIRE, error: null }));
		const store = ouvrirChat(rpc);
		expect(store.staffIds).toBeNull();

		await store.loadStaffDirectory();

		expect([...(store.staffIds ?? [])]).toEqual(['zz-prof', 'zz-admin']);
	});

	it('lu une seule fois, même demandé deux fois en même temps', async () => {
		const rpc = vi.fn(() => Promise.resolve({ data: ANNUAIRE, error: null }));
		const store = ouvrirChat(rpc);

		await Promise.all([store.loadStaffDirectory(), store.loadStaffDirectory()]);
		await store.loadStaffDirectory();

		expect(rpc).toHaveBeenCalledOnce();
	});

	it.each([
		['une erreur', () => Promise.resolve({ data: null, error: { message: 'panne' } })],
		['un annuaire vide', () => Promise.resolve({ data: [], error: null })],
		['une exception', () => Promise.reject(new Error('réseau'))]
	])('après %s : reste inconnu, puis relu à la demande suivante', async (_cas, echec) => {
		const rpc = vi
			.fn<() => Promise<unknown>>()
			.mockImplementationOnce(echec)
			.mockResolvedValue({ data: ANNUAIRE, error: null });
		const store = ouvrirChat(rpc);

		await store.loadStaffDirectory();
		expect(store.staffIds).toBeNull();

		await store.loadStaffDirectory();
		expect(store.staffIds?.has('zz-admin')).toBe(true);
	});

	it('oublié à la fermeture du chat', async () => {
		const store = ouvrirChat(vi.fn(() => Promise.resolve({ data: ANNUAIRE, error: null })));
		await store.loadStaffDirectory();

		await store.cleanup();

		expect(store.staffIds).toBeNull();
	});

	it('réponse arrivée après la fermeture : ignorée, le chat rouvert relit', async () => {
		let repondre: (reponse: unknown) => void = () => {};
		const lente = vi.fn(() => new Promise((resolve) => (repondre = resolve)));
		const store = ouvrirChat(lente);
		const lecture = store.loadStaffDirectory();
		await store.cleanup();

		const relecture = vi.fn(() => Promise.resolve({ data: ANNUAIRE, error: null }));
		repondre({ data: [{ ...ANNUAIRE[0], id: 'zz-perime' }], error: null });
		await lecture;
		expect(store.staffIds).toBeNull();

		ouvrirChat(relecture);
		await store.loadStaffDirectory();
		expect(relecture).toHaveBeenCalledOnce();
		expect(store.staffIds?.has('zz-perime')).toBe(false);
	});
});
