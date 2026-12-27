import { describe, expect, it } from 'vitest';
import {
	getPrivateLessonLoginLink,
	getPrivateLessonWelcomeEmailHtml,
	getPrivateLessonWelcomeEmailText,
	getPrivateLessonWelcomeSubject,
	type PrivateLessonWelcomeEmailData
} from '../private-lesson-welcome';

const JETON = 'AbC-123_xyzAbC-123_xyzAbC-123_xyzAbC-123_x';
const DATA: PrivateLessonWelcomeEmailData = {
	childFirstname: 'Jade',
	loginId: 'jade123',
	studentEmailGiven: false,
	carnet: { token: JETON, expiresAt: new Date('2027-08-31T23:59:59Z') }
};

describe('courriel final de cours particulier', () => {
	it('sujet', () => {
		expect(getPrivateLessonWelcomeSubject(DATA)).toBe("Chiphre : l'espace de Jade est prêt");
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

	it('lien du carnet et son dernier jour (31 août, pas le lendemain à Paris)', () => {
		for (const body of [
			getPrivateLessonWelcomeEmailText(DATA),
			getPrivateLessonWelcomeEmailHtml(DATA)
		]) {
			expect(body).toContain(`https://www.chiph.re/carnet/${JETON}`);
			expect(body).toContain('31 août 2027');
			expect(body).toContain('sans les notes');
		}
	});

	it('carnet non émis : ni lien ni phrase sur le carnet', () => {
		for (const body of [
			getPrivateLessonWelcomeEmailText({ ...DATA, carnet: null }),
			getPrivateLessonWelcomeEmailHtml({ ...DATA, carnet: null })
		]) {
			expect(body).not.toContain('carnet');
			expect(body).toContain('jade123');
		}
	});

	it('même bandeau que le courriel d’invitation', () => {
		expect(getPrivateLessonWelcomeEmailHtml(DATA)).toContain(
			'src="https://www.chiph.re/images/email/logo-chiphre.png"'
		);
	});

	it('prénom et identifiant échappés en HTML', () => {
		const html = getPrivateLessonWelcomeEmailHtml({
			...DATA,
			childFirstname: '<b>x</b>',
			loginId: 'a&b'
		});
		expect(html).not.toContain('<b>x</b>');
		expect(html).toContain('&lt;b&gt;x&lt;/b&gt;');
		expect(html).toContain('a&amp;b');
	});

	it('adresse de l’élève donnée : le lien de mot de passe pourra aller chez lui, une fois confirmée', () => {
		const suite = "ou à celle de Jade une fois qu'elle est confirmée";
		expect(getPrivateLessonWelcomeEmailText(DATA)).not.toContain(suite);
		expect(getPrivateLessonWelcomeEmailText({ ...DATA, studentEmailGiven: true })).toContain(suite);
	});
});
