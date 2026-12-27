/**
 * Quand une page doit s'ouvrir en haut (V423) : la règle, sans navigateur.
 * Le geste entier (clic, « Précédent ») est joué par `e2e/verifs/defilement-pages.spec.ts`.
 */

import { describe, expect, it } from 'vitest';
import { doitRemonterEnHaut } from '../defilement-des-pages.ts';

const nav = (from: string | null, to: string | null, type = 'link', shallow = false) => ({
	type,
	shallow,
	from: from === null ? null : { url: new URL(from, 'http://localhost') },
	to: to === null ? null : { url: new URL(to, 'http://localhost') }
});

describe('doitRemonterEnHaut', () => {
	it.each([
		['un lien vers une autre page', nav('/fiches', '/fiches/12')],
		['un goto vers une autre page', nav('/fiches', '/fiches/12', 'goto')],
		['un formulaire qui mène ailleurs', nav('/fiches/nouvelle', '/fiches/12', 'form')],
		['la page suivante d’une liste', nav('/shtam', '/shtam?page=2')],
		[
			'la page suivante d’une liste filtrée',
			nav('/f?niveau=6&page=2', '/f?niveau=6&page=3', 'goto')
		],
		['le retour à la première page par un lien', nav('/shtam?page=2', '/shtam')]
	])('en haut : %s', (_nom, navigation) => {
		expect(doitRemonterEnHaut(navigation)).toBe(true);
	});

	it.each([
		['la première ouverture', nav(null, '/fiches', 'enter')],
		['Précédent / Suivant', nav('/fiches/12', '/fiches', 'popstate')],
		['un filtre', nav('/fiches', '/fiches?niveau=6', 'goto')],
		['un filtre qui écrit page=1', nav('/fiches', '/fiches?niveau=6&page=1', 'goto')],
		['un filtre posé depuis la page 3', nav('/f?page=3', '/f?niveau=6&page=1', 'goto')],
		['un onglet', nav('/marche?tab=a', '/marche?tab=b')],
		['la même adresse', nav('/fiches', '/fiches', 'goto')],
		['une fenêtre ouverte sans changer de page', nav('/fiches', '/fiches/12', 'goto', true)],
		['une sortie sans destination', nav('/fiches', null)]
	])('rien ne bouge : %s', (_nom, navigation) => {
		expect(doitRemonterEnHaut(navigation)).toBe(false);
	});
});
