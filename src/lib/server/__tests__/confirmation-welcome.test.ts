/**
 * Message de bienvenue après la confirmation de l'adresse (chantier `confirmation-arrivee`).
 */

import { describe, it, expect, vi } from 'vitest';
import { welcomeMessage, fetchWelcomeMessage } from '../confirmation-welcome';

describe('welcomeMessage', () => {
	it('une classe → nommée', () => {
		expect(welcomeMessage(['1SPE 1'])).toBe(
			'Ton adresse est confirmée. Bienvenue dans la classe 1SPE 1 !'
		);
	});

	it('deux classes → toutes deux nommées', () => {
		expect(welcomeMessage(['1SPE 1', 'AP Maths'])).toBe(
			'Ton adresse est confirmée. Bienvenue dans tes classes 1SPE 1 et AP Maths !'
		);
	});

	it('aucune classe → sans nom', () => {
		expect(welcomeMessage([])).toBe('Ton adresse est confirmée. Bienvenue !');
	});
});

function fakeClient(result: { data: unknown; error: unknown }) {
	const chain: Record<string, unknown> = {};
	for (const m of ['select', 'eq', 'order']) chain[m] = vi.fn(() => chain);
	chain.then = (resolve: (v: unknown) => unknown) => Promise.resolve(result).then(resolve);
	return { client: { from: vi.fn(() => chain) }, chain };
}

describe('fetchWelcomeMessage', () => {
	it('lit les classes ACTIVES de l’élève', async () => {
		const { client, chain } = fakeClient({
			data: [{ classes: { name: '1SPE 1' } }],
			error: null
		});

		const message = await fetchWelcomeMessage(client as never, 'eleve-1');

		expect(message).toBe('Ton adresse est confirmée. Bienvenue dans la classe 1SPE 1 !');
		expect(client.from).toHaveBeenCalledWith('class_members');
		expect(chain.eq).toHaveBeenCalledWith('student_id', 'eleve-1');
		expect(chain.eq).toHaveBeenCalledWith('status', 'active');
	});

	it('lecture en échec → la bienvenue reste, sans nom de classe', async () => {
		const { client } = fakeClient({ data: null, error: { message: 'panne' } });

		expect(await fetchWelcomeMessage(client as never, 'eleve-1')).toBe(
			'Ton adresse est confirmée. Bienvenue !'
		);
	});
});
