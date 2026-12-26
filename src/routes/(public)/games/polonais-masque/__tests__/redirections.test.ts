/**
 * Le jeu s'appelle Cache-cache (D36 du journal docs/archive/wip/qui-est-ce-progress.md) : les anciennes
 * adresses, et les liens de défi déjà envoyés, mènent aux nouvelles.
 */
import { isRedirect } from '@sveltejs/kit';
import { describe, expect, it } from 'vitest';

import { GET as gameGet } from '../+server.ts';
import { GET as duelGet } from '../duel/[id]/+server.ts';

const ID = '00000000-0000-4000-8000-0000000000bb';

function location(run: () => unknown): { status: number; location: string } {
	try {
		run();
	} catch (thrown) {
		if (isRedirect(thrown)) return { status: thrown.status, location: thrown.location };
		throw thrown;
	}
	throw new Error('pas de redirection');
}

describe('les anciennes adresses du Polonais masqué', () => {
	it('la page du jeu redirige vers Cache-cache, pour de bon, paramètres compris', () => {
		const event = (search: string) =>
			({
				url: new URL(`http://localhost/games/polonais-masque${search}`)
			}) as unknown as Parameters<typeof gameGet>[0];
		expect(location(() => gameGet(event('')))).toEqual({
			status: 301,
			location: '/games/cache-cache'
		});
		expect(location(() => gameGet(event('?a=1'))).location).toBe('/games/cache-cache?a=1');
	});

	it('un lien de défi mène au même duel, à sa nouvelle adresse', () => {
		const event = { params: { id: ID } } as unknown as Parameters<typeof duelGet>[0];
		expect(location(() => duelGet(event))).toEqual({
			status: 301,
			location: `/games/cache-cache/duel/${ID}`
		});
	});

	it('un identifiant bizarre est encodé, jamais une autre adresse', () => {
		const event = { params: { id: '../../x?y' } } as unknown as Parameters<typeof duelGet>[0];
		expect(location(() => duelGet(event)).location).toBe('/games/cache-cache/duel/..%2F..%2Fx%3Fy');
	});
});
