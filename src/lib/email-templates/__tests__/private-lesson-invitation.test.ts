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
	isTransfer: false,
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
			expect(body).toContain('donnez votre accord');
			expect(body).toContain('carnet de liaison');
			// Même texte à tout âge (chantier `parcours-inscription`, D9)
			expect(body).not.toMatch(/15 ans|RGPD/);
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
		expect(html).toContain('background-color: #b85309');
		expect(html).not.toContain('#e8820c');
	});

	it('Outlook de bureau : cadre de 600 px réservé à Outlook, ouvert puis fermé', () => {
		const html = getPrivateLessonInvitationEmailHtml(DATA);
		const opening = html.indexOf(
			'<!--[if mso]><table role="presentation" width="600" align="center"'
		);
		const content = html.indexOf('max-width: 600px');
		const closing = html.indexOf('<!--[if mso]></td></tr></table><![endif]-->');
		expect(opening).toBeGreaterThan(-1);
		expect(content).toBeGreaterThan(opening);
		expect(closing).toBeGreaterThan(content);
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

describe("demande d'accord pour un élève qui a déjà un compte", () => {
	const PASSAGE = { ...DATA, isTransfer: true };

	it("parle d'accord, jamais de créer un espace ni de mot de passe à choisir", () => {
		expect(getPrivateLessonInvitationSubject(PASSAGE)).toBe(
			'Votre accord pour les cours particuliers de Jade sur Chiphre'
		);
		for (const corps of [
			getPrivateLessonInvitationEmailText(PASSAGE),
			getPrivateLessonInvitationEmailHtml(PASSAGE)
		]) {
			expect(corps).toContain('Donner mon accord');
			expect(corps).toContain(getPrivateLessonInvitationLink(DATA.token));
			expect(corps).not.toContain('Créer l');
			expect(corps).not.toContain('vous choisissez');
		}
	});
});
