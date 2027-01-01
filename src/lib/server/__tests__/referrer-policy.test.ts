import { existsSync } from 'node:fs';
import { describe, expect, it } from 'vitest';
import { referrerPolicyFor, TOKEN_ROUTE_IDS } from '../referrer-policy.ts';

// Écart L148 : sur les pages dont l'adresse porte un jeton, le Referer ne doit
// jamais contenir le chemin, même pour les préchargements que SvelteKit place
// avant la balise <meta name="referrer"> de la page.
describe('referrerPolicyFor (écart L148)', () => {
	it.each([
		'/(public)/carnet/[token]',
		'/(public)/carnet/confirmer/[token]',
		'/(public)/auth/register/invitation/[token]',
		'/(public)/auth/confirm-email/[token]',
		'/(public)/cours/[token]',
		'/(public)/cours/[token]/fiche/[id]',
		'/(public)/cours/[token]/document/[id]',
		// Le 303 vers l'entraînement : sans strict-origin, le jeton partirait dans le referrer
		'/(public)/cours/[token]/serie/[id]',
		'/(public)/cahier/[token]',
		'/(public)/cahier/[token]/fiche/[id]',
		'/(public)/consent/[token]'
	])('page à jeton %s : origine seule (strict-origin)', (routeId) => {
		expect(referrerPolicyFor(routeId)).toBe('strict-origin');
	});

	it('autre page : la règle du site', () => {
		expect(referrerPolicyFor('/(public)/carnet/lien-perdu')).toBe(
			'strict-origin-when-cross-origin'
		);
	});

	it.each([...TOKEN_ROUTE_IDS])('le dossier de la route %s existe', (routeId) => {
		expect(existsSync(`src/routes${routeId}`)).toBe(true);
	});

	it('route inconnue (404 sans route) : la règle du site', () => {
		expect(referrerPolicyFor(null)).toBe('strict-origin-when-cross-origin');
	});
});
