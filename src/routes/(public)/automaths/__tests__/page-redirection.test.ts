/**
 * Chantier `travail-libre`, PR 2 : `/automaths` est la page de travail libre.
 * Seuls les anciens liens du catalogue, qui portent ses réglages (niveau,
 * notion, recherche…), y renvoient encore, réglages gardés.
 */
import { describe, expect, it } from 'vitest';
import { isRedirect } from '@sveltejs/kit';
import { load } from '../+page.ts';

function callLoad(href: string): unknown {
	try {
		return load({ url: new URL(href) } as Parameters<typeof load>[0]);
	} catch (thrown) {
		return thrown;
	}
}

describe('/automaths : travail libre, anciens liens au catalogue', () => {
	it('sans réglage : la page de travail libre, aucune redirection', () => {
		expect(isRedirect(callLoad('http://localhost/automaths'))).toBe(false);
	});

	it('un paramètre étranger au catalogue ne redirige pas', () => {
		expect(isRedirect(callLoad('http://localhost/automaths?utm_source=lettre'))).toBe(false);
	});

	it('ancien lien avec réglages : catalogue, réglages gardés tels quels', () => {
		const thrown = callLoad(
			'http://localhost/automaths?niveau=6&inferieurs=1&vue=notions&notion=n-1'
		);
		expect(isRedirect(thrown)).toBe(true);
		if (!isRedirect(thrown)) return;
		expect(thrown.location).toBe(
			'/automaths/catalogue?niveau=6&inferieurs=1&vue=notions&notion=n-1'
		);
		expect(thrown.status).toBe(307);
	});
});
