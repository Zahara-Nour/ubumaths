/**
 * Connexion perdue : reconnaître un `fetch` sans réponse, et rien d'autre
 * ======================================================================
 *
 * Chaque navigateur écrit l'échec à sa façon ; une erreur rendue par le serveur
 * ou une autre `TypeError` (bogue du code) ne doit pas passer pour une coupure,
 * sinon un vrai bogue se cacherait derrière « vérifie ta connexion ».
 */

import { describe, expect, it } from 'vitest';
import {
	CONNEXION_PERDUE_EXPLANATION,
	CONNEXION_PERDUE_MESSAGE,
	isConnexionPerdue,
	isNetworkError
} from '#lib/utils/connexion-perdue.ts';

describe('isNetworkError', () => {
	it.each([
		['Chrome, Edge', 'Failed to fetch'],
		['Safari', 'Load failed'],
		['Firefox', 'NetworkError when attempting to fetch resource.'],
		['navigateurs mobiles', 'Network request failed']
	])('reconnaît la coupure sous %s', (_navigateur, message) => {
		expect(isNetworkError(new TypeError(message))).toBe(true);
	});

	it('ne prend pas un bogue du code pour une coupure', () => {
		expect(isNetworkError(new TypeError('x is undefined'))).toBe(false);
	});

	it('ne prend pas une erreur ordinaire au même message pour une coupure', () => {
		expect(isNetworkError(new Error('Failed to fetch'))).toBe(false);
		expect(isNetworkError('Failed to fetch')).toBe(false);
		expect(isNetworkError(undefined)).toBe(false);
	});
});

describe('isConnexionPerdue', () => {
	it('lit la marque posée par handleError', () => {
		expect(isConnexionPerdue({ message: 'Connexion perdue', connexionPerdue: true })).toBe(true);
	});

	it('une erreur du serveur n’est pas une coupure', () => {
		expect(isConnexionPerdue({ message: 'Internal Error' })).toBe(false);
		expect(isConnexionPerdue(null)).toBe(false);
	});
});

describe('messages', () => {
	it('le toast et la page d’erreur disent la même chose', () => {
		expect(CONNEXION_PERDUE_MESSAGE.toLowerCase()).toBe(
			`connexion perdue : ${CONNEXION_PERDUE_EXPLANATION.toLowerCase()}`
		);
	});

	it('ne promet pas que rien n’est parti (doublon possible)', () => {
		expect(CONNEXION_PERDUE_MESSAGE).toContain('peut-être');
	});
});
