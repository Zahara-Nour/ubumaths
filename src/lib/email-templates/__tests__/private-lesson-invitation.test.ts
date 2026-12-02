import { describe, expect, it } from 'vitest';
import { escapeHtml } from '#lib/utils/html-escape.ts';
import {
	getPrivateLessonInvitationEmailHtml,
	getPrivateLessonInvitationEmailText,
	getPrivateLessonInvitationLink,
	getPrivateLessonInvitationSubject,
	type PrivateLessonInvitationEmailData
} from '../private-lesson-invitation';

const DATA: PrivateLessonInvitationEmailData = {
	childFirstname: 'Jade',
	schoolName: 'Akadada',
	token: 'AbC-123_xyzAbC-123_xyzAbC-123_xyzAbC-123_x',
	expiresAt: new Date('2026-12-02T23:30:00Z')
};

describe("courriel d'invitation de cours particulier", () => {
	it('sujet de la phase 0', () => {
		expect(getPrivateLessonInvitationSubject(DATA)).toBe("Créez l'espace de Jade sur Chiphre");
	});

	it('le lien de la page du parent, dans les deux versions', () => {
		const link = getPrivateLessonInvitationLink(DATA.token);
		expect(link).toBe(`https://www.chiph.re/auth/register/invitation/${DATA.token}`);
		for (const body of [
			getPrivateLessonInvitationEmailText(DATA),
			getPrivateLessonInvitationEmailHtml(DATA)
		]) {
			expect(body).toContain(link);
			expect(body).toContain('consentement');
		}
	});

	it("phrase d'accueil de David (2026-12-02) : sans l'école, avec M. Le Jolly", () => {
		const sentence =
			"Pour les cours particuliers de Jade, voici le lien qui crée son espace sur Chiphre, la plateforme éducative personnelle de M. Le Jolly pour l'enseignement des Mathématiques.";
		expect(getPrivateLessonInvitationEmailText(DATA)).toContain(sentence);
		expect(getPrivateLessonInvitationEmailHtml(DATA)).toContain(escapeHtml(sentence));
		for (const body of [
			getPrivateLessonInvitationEmailText(DATA),
			getPrivateLessonInvitationEmailHtml(DATA)
		]) {
			expect(body).not.toContain('Akadada');
			expect(body).toContain('M. Le Jolly');
			expect(body).toContain('Professeur de mathématiques');
			expect(body).not.toContain("L'équipe Chiphre");
		}
	});

	it('bandeau : logo hébergé sur le site, bouton orange', () => {
		const html = getPrivateLessonInvitationEmailHtml(DATA);
		expect(html).toContain('src="https://www.chiph.re/images/email/logo-chiphre.png"');
		expect(html).toContain('background-color: #e8820c');
	});

	it("l'échéance est dite à l'heure de Paris (23 h 30 UTC = le lendemain)", () => {
		expect(getPrivateLessonInvitationEmailText(DATA)).toContain('jeudi 3 décembre 2026');
	});

	it('prénom échappé en HTML', () => {
		const html = getPrivateLessonInvitationEmailHtml({ ...DATA, childFirstname: '<b>x</b>' });
		expect(html).not.toContain('<b>x</b>');
		expect(html).toContain('&lt;b&gt;x&lt;/b&gt;');
	});
});
