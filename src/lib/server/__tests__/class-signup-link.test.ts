/**
 * Lien d'inscription d'une classe : ce que la page montre pour le code de son adresse.
 * Phase 0 : docs/wip/lien-inscription-classe-progress.md.
 */
import { describe, it, expect, vi, beforeEach } from 'vitest';

const { rpcMock, maybeSingleMock, eqMock, checkClassSignupLinkRateLimitByIP } = vi.hoisted(() => ({
	rpcMock: vi.fn(),
	maybeSingleMock: vi.fn(),
	eqMock: vi.fn(),
	checkClassSignupLinkRateLimitByIP: vi.fn()
}));

vi.mock('#lib/server/serviceRoleClient.ts', () => ({
	createServiceRoleClient: () => ({
		rpc: rpcMock,
		from: () => ({
			select: () => ({
				eq: (...args: unknown[]) => {
					eqMock(...args);
					return { maybeSingle: maybeSingleMock };
				}
			})
		})
	})
}));
vi.mock('#lib/server/rateLimiter.ts', () => ({ checkClassSignupLinkRateLimitByIP }));

import { lookupClassSignupLink } from '../class-signup-link.ts';

const IP = '198.51.100.7';
const CLASS_ID = '550e8400-e29b-41d4-a716-446655440020';

beforeEach(() => {
	vi.clearAllMocks();
	checkClassSignupLinkRateLimitByIP.mockResolvedValue({ allowed: true });
	rpcMock.mockResolvedValue({ data: CLASS_ID, error: null });
	maybeSingleMock.mockResolvedValue({
		data: { name: '1re spé A', schools: { name: 'Lycée Exemple' } },
		error: null
	});
});

describe('lookupClassSignupLink', () => {
	it('classe ouverte : rend le nom de la classe et celui de l’école', async () => {
		const result = await lookupClassSignupLink(' 8B237F ', IP);

		expect(result).toEqual({
			status: 'valid',
			code: '8B237F',
			className: '1re spé A',
			schoolName: 'Lycée Exemple'
		});
		expect(rpcMock).toHaveBeenCalledWith('resolve_open_class_by_code', { p_code: '8B237F' });
		expect(eqMock).toHaveBeenCalledWith('id', CLASS_ID);
		expect(checkClassSignupLinkRateLimitByIP).toHaveBeenCalledWith(IP);
	});

	it('classe fermée, archivée ou code inconnu : « invalid », sans lire la classe', async () => {
		rpcMock.mockResolvedValue({ data: null, error: null });

		expect(await lookupClassSignupLink('FERMEE1', IP)).toEqual({ status: 'invalid' });
		expect(maybeSingleMock).not.toHaveBeenCalled();
	});

	it('code vide ou trop long : « invalid », sans consommer le plafond ni toucher la base', async () => {
		expect(await lookupClassSignupLink('   ', IP)).toEqual({ status: 'invalid' });
		expect(await lookupClassSignupLink('A'.repeat(65), IP)).toEqual({ status: 'invalid' });
		expect(checkClassSignupLinkRateLimitByIP).not.toHaveBeenCalled();
		expect(rpcMock).not.toHaveBeenCalled();
	});

	it('plafond atteint : « limited » avec son message, sans résoudre le code', async () => {
		checkClassSignupLinkRateLimitByIP.mockResolvedValue({
			allowed: false,
			message: 'Trop de tentatives depuis ce réseau. Réessayer dans 1 heure.'
		});

		expect(await lookupClassSignupLink('8B237F', IP)).toEqual({
			status: 'limited',
			message: 'Trop de tentatives depuis ce réseau. Réessayer dans 1 heure.'
		});
		expect(rpcMock).not.toHaveBeenCalled();
	});

	it('panne de la résolution du code : « error », jamais « invalid »', async () => {
		rpcMock.mockResolvedValue({ data: null, error: { message: 'boom' } });

		expect(await lookupClassSignupLink('8B237F', IP)).toEqual({ status: 'error' });
	});

	it('panne de la lecture de la classe : « error »', async () => {
		maybeSingleMock.mockResolvedValue({ data: null, error: { message: 'boom' } });

		expect(await lookupClassSignupLink('8B237F', IP)).toEqual({ status: 'error' });
	});

	it('classe sans école lisible : le nom de la classe seul', async () => {
		maybeSingleMock.mockResolvedValue({ data: { name: '1re spé A', schools: null }, error: null });

		expect(await lookupClassSignupLink('8B237F', IP)).toMatchObject({
			status: 'valid',
			className: '1re spé A',
			schoolName: null
		});
	});
});
