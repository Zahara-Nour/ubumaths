/**
 * POST /api/blockly-exercises/[id]/verifier — plafond d'un visiteur sans compte (L152).
 *
 * Sans compte, le plafond compte par adresse : en IPv6, par le préfixe /64 de l'abonné, qui
 * change d'adresse à volonté dans ce bloc. La suite de la route n'est pas jouée ici : le faux
 * plafond lève dès qu'il est appelé.
 */
import { describe, it, expect, vi, beforeEach } from 'vitest';

const rateLimit = vi.fn();
vi.mock('#lib/server/middleware/rateLimit.ts', () => ({
	rateLimit: (...args: unknown[]) => rateLimit(...args)
}));
vi.mock('#lib/server/serviceRoleClient.ts', () => ({ createServiceRoleClient: vi.fn() }));

const { POST } = await import('../+server');

type PostEvent = Parameters<typeof POST>[0];

const EXERCICE_ID = '00000000-0000-4000-8000-000000000001';
const ARRET = new Error('arrêt après le plafond');

function evenement(user: { id: string } | null, adresse: string): PostEvent {
	return {
		params: { id: EXERCICE_ID },
		locals: { user },
		request: new Request(`http://localhost/api/blockly-exercises/${EXERCICE_ID}/verifier`, {
			method: 'POST',
			body: '{}'
		}),
		getClientAddress: () => adresse
	} as unknown as PostEvent;
}

beforeEach(() => {
	rateLimit.mockReset().mockRejectedValue(ARRET);
});

describe('plafond de « Vérifier »', () => {
	it('visiteur en IPv6 : compté par son préfixe /64', async () => {
		await expect(POST(evenement(null, '2001:db8:1:2:aaaa::7'))).rejects.toBe(ARRET);
		expect(rateLimit).toHaveBeenCalledWith('blocs-verifier:ip:2001:db8:1:2', 20, 60_000);
	});

	it('visiteur en IPv4 : compté par son adresse', async () => {
		await expect(POST(evenement(null, '203.0.113.7'))).rejects.toBe(ARRET);
		expect(rateLimit).toHaveBeenCalledWith('blocs-verifier:ip:203.0.113.7', 20, 60_000);
	});

	it('compte connecté : compté par la personne, pas par l’adresse', async () => {
		await expect(POST(evenement({ id: 'eleve-1' }, '2001:db8:1:2::7'))).rejects.toBe(ARRET);
		expect(rateLimit).toHaveBeenCalledWith('blocs-verifier:u:eleve-1', 20, 60_000);
	});
});
