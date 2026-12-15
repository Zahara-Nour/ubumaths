/**
 * Page /auth/register — chargement : le lien d'inscription d'une classe (`?code=…`).
 * Phase 0 : docs/wip/lien-inscription-classe-progress.md.
 */
import { describe, it, expect, vi, beforeEach } from 'vitest';

const { lookupClassSignupLink } = vi.hoisted(() => ({ lookupClassSignupLink: vi.fn() }));

vi.mock('#lib/server/class-signup-link.ts', () => ({ lookupClassSignupLink }));

import { load } from '../+page.server';

type LoadEvent = Parameters<typeof load>[0];

function evenement(adresse: string, user: unknown = null) {
	const setHeaders = vi.fn();
	const event = {
		url: new URL(adresse),
		locals: { safeGetSession: async () => ({ user, session: null }) },
		getClientAddress: () => '198.51.100.7',
		setHeaders
	} as unknown as LoadEvent;
	return { event, setHeaders };
}

beforeEach(() => {
	vi.clearAllMocks();
	lookupClassSignupLink.mockResolvedValue({
		status: 'valid',
		code: '8B237F',
		className: '1re spé A',
		schoolName: 'Lycée Exemple'
	});
});

describe('load de /auth/register', () => {
	it('sans code dans l’adresse : pas de lien de classe, rien n’est lu', async () => {
		const { event } = evenement('http://localhost/auth/register');

		expect(await load(event)).toEqual({ classLink: null });
		expect(lookupClassSignupLink).not.toHaveBeenCalled();
	});

	it('avec un code : rend la classe lue, pour l’adresse du visiteur, sans cache partagé', async () => {
		const { event, setHeaders } = evenement('http://localhost/auth/register?code=8B237F');

		expect(await load(event)).toEqual({
			classLink: {
				status: 'valid',
				code: '8B237F',
				className: '1re spé A',
				schoolName: 'Lycée Exemple'
			}
		});
		expect(lookupClassSignupLink).toHaveBeenCalledWith('8B237F', '198.51.100.7');
		expect(setHeaders).toHaveBeenCalledWith({ 'cache-control': 'private, no-store' });
	});

	it('visiteur déjà connecté : renvoyé au tableau de bord, même avec un code', async () => {
		const { event } = evenement('http://localhost/auth/register?code=8B237F', { id: 'u1' });

		await expect(load(event)).rejects.toMatchObject({ status: 303, location: '/dashboard' });
		expect(lookupClassSignupLink).not.toHaveBeenCalled();
	});
});
