/**
 * Mail de bienvenue : le prénom est échappé dans le HTML (écart L142), pas dans le texte brut.
 */
import { describe, expect, it } from 'vitest';
import { getWelcomeEmailHtml, getWelcomeEmailText } from '../welcome.ts';

describe('getWelcomeEmailHtml', () => {
	it('échappe un prénom qui contient du HTML', () => {
		const html = getWelcomeEmailHtml('<b>Zoé</b> & "Léo"');
		expect(html).toContain('Bonjour &lt;b&gt;Zoé&lt;/b&gt; &amp; &quot;Léo&quot;,');
		expect(html).not.toContain('<b>Zoé</b>');
	});

	it('garde un prénom ordinaire tel quel', () => {
		expect(getWelcomeEmailHtml('Zoé')).toContain('<p>Bonjour Zoé,</p>');
	});

	it('salue « cher Galopin » sans prénom', () => {
		expect(getWelcomeEmailHtml(null)).toContain('<p>Bonjour cher Galopin,</p>');
	});
});

describe('getWelcomeEmailText', () => {
	it('laisse le prénom tel quel dans le texte brut', () => {
		expect(getWelcomeEmailText('Zoé & Léo')).toContain('Bonjour Zoé & Léo,');
	});
});
