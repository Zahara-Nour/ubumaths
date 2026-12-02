import { describe, expect, it } from 'vitest';
import {
	getPrivateLessonLoginLink,
	getPrivateLessonWelcomeEmailHtml,
	getPrivateLessonWelcomeEmailText,
	getPrivateLessonWelcomeSubject,
	type PrivateLessonWelcomeEmailData
} from '../private-lesson-welcome';

const DATA: PrivateLessonWelcomeEmailData = { childFirstname: 'Jade', loginId: 'jade123' };

describe('courriel final de cours particulier', () => {
	it('sujet', () => {
		expect(getPrivateLessonWelcomeSubject(DATA)).toBe("L'espace de Jade est prêt sur Chiphre");
	});

	it('identifiant et adresse de connexion, signature de M. Le Jolly, dans les deux versions', () => {
		for (const body of [
			getPrivateLessonWelcomeEmailText(DATA),
			getPrivateLessonWelcomeEmailHtml(DATA)
		]) {
			expect(body).toContain('jade123');
			expect(body).toContain(getPrivateLessonLoginLink());
			expect(body).toContain('M. Le Jolly');
			expect(body).not.toContain("L'équipe Chiphre");
		}
	});

	it('même bandeau que le courriel d’invitation', () => {
		expect(getPrivateLessonWelcomeEmailHtml(DATA)).toContain(
			'src="https://www.chiph.re/images/email/logo-chiphre.png"'
		);
	});

	it('prénom et identifiant échappés en HTML', () => {
		const html = getPrivateLessonWelcomeEmailHtml({
			childFirstname: '<b>x</b>',
			loginId: 'a&b'
		});
		expect(html).not.toContain('<b>x</b>');
		expect(html).toContain('&lt;b&gt;x&lt;/b&gt;');
		expect(html).toContain('a&amp;b');
	});
});
