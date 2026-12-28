import { describe, expect, it } from 'vitest';
import { getLoginIdCreatedHtml, getLoginIdCreatedText } from '../login-id-created';

describe('courriel « voici l’identifiant »', () => {
	it('identifiant, les deux façons de se connecter, même mot de passe', () => {
		const data = { firstname: 'Zoé', loginId: 'zoe042' };
		const texte = getLoginIdCreatedText(data);
		expect(texte).toContain('Identifiant : zoe042');
		expect(texte).toContain('au choix');
		expect(texte).toContain('/auth/login');
		expect(getLoginIdCreatedHtml(data)).toContain('zoe042');
	});

	it('prénom échappé en HTML', () => {
		const html = getLoginIdCreatedHtml({ firstname: '<b>Zoé</b>', loginId: 'zoe042' });
		expect(html).not.toContain('<b>Zoé</b>');
	});
});
