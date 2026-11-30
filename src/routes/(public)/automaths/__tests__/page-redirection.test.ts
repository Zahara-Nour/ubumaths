/**
 * Chantier `travail-libre`, PR 1 : le catalogue du prof passe à `/automaths/catalogue`.
 * En attendant la page de travail libre, `/automaths` y renvoie en gardant les
 * réglages de l'adresse (niveau, notion, recherche…), pour les anciens liens.
 */
import { describe, expect, it } from 'vitest';
import { isRedirect } from '@sveltejs/kit';
import { load } from '../+page.ts';

function callLoad(href: string): unknown {
	try {
		load({ url: new URL(href) } as Parameters<typeof load>[0]);
	} catch (thrown) {
		return thrown;
	}
	return undefined;
}

describe('/automaths renvoie au catalogue', () => {
	it('sans réglage : /automaths/catalogue', () => {
		const thrown = callLoad('http://localhost/automaths');
		expect(isRedirect(thrown)).toBe(true);
		if (!isRedirect(thrown)) return;
		expect(thrown.location).toBe('/automaths/catalogue');
		expect(thrown.status).toBe(307);
	});

	it('ancien lien avec réglages : ils sont gardés tels quels', () => {
		const thrown = callLoad(
			'http://localhost/automaths?niveau=6&inferieurs=1&vue=notions&notion=n-1'
		);
		expect(isRedirect(thrown)).toBe(true);
		if (!isRedirect(thrown)) return;
		expect(thrown.location).toBe(
			'/automaths/catalogue?niveau=6&inferieurs=1&vue=notions&notion=n-1'
		);
	});
});
