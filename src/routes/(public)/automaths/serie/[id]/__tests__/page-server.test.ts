/**
 * Lien d'une série (`/automaths/serie/<id>`) — chargement serveur
 * ===============================================================
 *
 * Comportements validés par David (chantier `cahier-de-texte`, PR 1b) :
 *  - série lisible → entraînement en Saisie, composition relue en base ;
 *  - série sans question → la page le dit (pas de redirection) ;
 *  - identifiant inconnu ou supprimée → 404 « Cette série n'existe pas… » ;
 *  - identifiant mal formé → le MÊME 404, sans appeler la base ;
 *  - `noindex` partout.
 *
 * La base est simulée (un `rpc`) : la fonction elle-même est prouvée par
 * `tests/integration/serie-lancement-par-lien.test.ts`.
 */

import { describe, it, expect, vi, beforeEach } from 'vitest';

const { load } = await import('../+page.server');

// Types
type Event = Parameters<typeof load>[0];

// Constantes
const ID = '11111111-1111-4111-8111-111111111111';
const MODELE = '22222222-2222-4222-8222-222222222222';

// Variables
const rpc = vi.fn();

// Functions
function evenement(id: string) {
	const headers: Record<string, string> = {};
	const ev = {
		params: { id },
		locals: { supabase: { rpc } },
		setHeaders: (h: Record<string, string>) => Object.assign(headers, h)
	} as unknown as Event;
	return { ev, headers };
}

/** Ce que `load` lève (erreur ou redirection SvelteKit), ou ce qu'il rend. */
async function issue(p: unknown): Promise<{ status?: number; location?: string; body?: unknown }> {
	try {
		return { body: await p };
	} catch (e) {
		const x = e as { status?: number; location?: string; body?: { message?: string } };
		return { status: x.status, location: x.location, body: x.body };
	}
}

describe('/automaths/serie/[id]', () => {
	beforeEach(() => {
		rpc.mockReset();
	});

	it('lance l’entraînement en Saisie avec la composition relue en base', async () => {
		rpc.mockResolvedValue({ data: [{ templateId: MODELE, quantity: 3, delay: 20 }], error: null });
		const { ev, headers } = evenement(ID);

		const r = await issue(load(ev));

		expect(rpc).toHaveBeenCalledWith('get_series_items_for_launch', { p_series_id: ID });
		expect(r.status).toBe(303);
		const url = new URL(r.location ?? '', 'http://localhost');
		expect(url.pathname).toBe('/automaths/test');
		expect(url.searchParams.get('mode')).toBe('typing');
		expect(url.searchParams.get('modeles')).toContain(MODELE);
		expect(headers['X-Robots-Tag']).toBe('noindex, nofollow');
	});

	it('série sans question : la page s’affiche, sans redirection', async () => {
		rpc.mockResolvedValue({ data: [], error: null });

		const r = await issue(load(evenement(ID).ev));

		expect(r.status).toBeUndefined();
		expect(r.body).toEqual({});
	});

	it('composition illisible (ancienne forme) : traitée comme une série sans question', async () => {
		rpc.mockResolvedValue({ data: [{ category: 'entiers/1', quantity: 2 }], error: null });

		const r = await issue(load(evenement(ID).ev));

		expect(r.status).toBeUndefined();
	});

	it('série inconnue ou supprimée : 404', async () => {
		rpc.mockResolvedValue({ data: null, error: null });

		const r = await issue(load(evenement(ID).ev));

		expect(r.status).toBe(404);
		expect(r.body).toMatchObject({ message: 'Cette série n’existe pas ou a été supprimée' });
	});

	it('base injoignable : 503, pas « série supprimée »', async () => {
		rpc.mockResolvedValue({ data: null, error: { message: 'panne' } });

		expect((await issue(load(evenement(ID).ev))).status).toBe(503);
	});

	it('identifiant mal formé : le même 404, sans appeler la base', async () => {
		const r = await issue(load(evenement('pas-un-uuid').ev));

		expect(r.status).toBe(404);
		expect(r.body).toMatchObject({ message: 'Cette série n’existe pas ou a été supprimée' });
		expect(rpc).not.toHaveBeenCalled();
	});
});
