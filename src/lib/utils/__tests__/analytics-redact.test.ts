import { describe, it, expect } from 'vitest';
import { TOKEN_ROUTE_IDS } from '#lib/server/referrer-policy.ts';
import { redactAnalyticsEvent, redactSecretUrl } from '../analytics-redact';

const JETON = 'AbCdEfGhJkMnPqRsTuVwXyZ0123456789_-abcdefg';

describe('redactSecretUrl', () => {
	it('masque le jeton du carnet, adresse absolue ou relative', () => {
		expect(redactSecretUrl(`https://chiph.re/carnet/${JETON}`)).toBe(
			'https://chiph.re/carnet/[token]'
		);
		expect(redactSecretUrl(`/carnet/${JETON}?bienvenue=1#courriels`)).toBe(
			'/carnet/[token]?bienvenue=1#courriels'
		);
	});

	it('masque le jeton de confirmation', () => {
		expect(redactSecretUrl(`https://chiph.re/carnet/confirmer/${JETON}`)).toBe(
			'https://chiph.re/carnet/confirmer/[token]'
		);
	});

	it('masque chaque jeton d’un texte qui en cite plusieurs', () => {
		expect(redactSecretUrl(`de /carnet/${JETON} vers /carnet/confirmer/${JETON}.`)).toBe(
			'de /carnet/[token] vers /carnet/confirmer/[token].'
		);
	});

	it('masque le jeton qui confirme l’adresse d’un élève', () => {
		expect(redactSecretUrl(`https://chiph.re/auth/confirm-email/${JETON}?/confirm`)).toBe(
			'https://chiph.re/auth/confirm-email/[token]?/confirm'
		);
	});

	it('retire le compte et le jeton du lien qui choisit un mot de passe', () => {
		const lien = 'https://chiph.re/auth/reset-password/parent';
		expect(redactSecretUrl(`${lien}?u=compte&t=${JETON}&pour=eleve`)).toBe(lien);
		expect(redactSecretUrl('https://chiph.re/auth/reset-password')).toBe(
			'https://chiph.re/auth/reset-password'
		);
	});

	it('masque le jeton d’une invitation de cours particulier', () => {
		expect(redactSecretUrl(`https://chiph.re/auth/register/invitation/${JETON}?/create`)).toBe(
			'https://chiph.re/auth/register/invitation/[token]?/create'
		);
		expect(redactSecretUrl('https://chiph.re/auth/register/parent')).toBe(
			'https://chiph.re/auth/register/parent'
		);
	});

	it('masque le jeton du consentement parental (L175)', () => {
		const uuid = '3f2b8c1e-9a4d-4e6f-8b7a-1c2d3e4f5a6b';
		expect(redactSecretUrl(`https://chiph.re/consent/${uuid}?/approve`)).toBe(
			'https://chiph.re/consent/[token]?/approve'
		);
		expect(redactSecretUrl(`/consent/${uuid.toUpperCase()}`)).toBe('/consent/[token]');
		expect(redactSecretUrl('https://chiph.re/consent/success')).toBe(
			'https://chiph.re/consent/success'
		);
		expect(redactSecretUrl('https://chiph.re/dashboard/teacher/consent')).toBe(
			'https://chiph.re/dashboard/teacher/consent'
		);
	});

	it('masque le jeton d’un cours partagé et d’un cahier partagé (L215)', () => {
		const jeton = 'Kq7Zt2Lm9Xw4Pb8Rn3Vy';
		expect(redactSecretUrl(`https://chiph.re/cours/${jeton}`)).toBe(
			'https://chiph.re/cours/[token]'
		);
		expect(redactSecretUrl(`https://chiph.re/cours/${jeton}/fiche/12?x=1`)).toBe(
			'https://chiph.re/cours/[token]/fiche/12?x=1'
		);
		expect(redactSecretUrl(`/cours/${jeton}/document/3`)).toBe('/cours/[token]/document/3');
		expect(redactSecretUrl(`https://chiph.re/cahier/${jeton}`)).toBe(
			'https://chiph.re/cahier/[token]'
		);
		expect(redactSecretUrl(`/cahier/${jeton}/fiche/7#haut`)).toBe('/cahier/[token]/fiche/7#haut');
		// Suivi d'un tiret : masqué quand même (on se trompe du côté sûr).
		expect(redactSecretUrl(`/cours/${jeton}-x`)).not.toContain(jeton);
	});

	it('laisse lisibles les pages de cours du tableau de bord', () => {
		const chapitre = '3f2b8c1e-9a4d-4e6f-8b7a-1c2d3e4f5a6b';
		expect(redactSecretUrl(`https://chiph.re/dashboard/student/cours/${chapitre}`)).toBe(
			`https://chiph.re/dashboard/student/cours/${chapitre}`
		);
		expect(redactSecretUrl('https://chiph.re/dashboard/teacher/cours')).toBe(
			'https://chiph.re/dashboard/teacher/cours'
		);
	});

	it('masque le code de classe du lien d’inscription, élève et parent (L280)', () => {
		expect(redactSecretUrl('https://chiph.re/auth/register?code=8B237F')).toBe(
			'https://chiph.re/auth/register?code=[code]'
		);
		expect(redactSecretUrl('/auth/register/parent?code=8B237F#haut')).toBe(
			'/auth/register/parent?code=[code]#haut'
		);
		// L'adresse du formulaire après l'envoi, et un code encodé
		expect(redactSecretUrl('/auth/register?code=1SPE%26A%20B&/register')).toBe(
			'/auth/register?code=[code]&/register'
		);
		expect(redactSecretUrl('/auth/register?source=qr&code=8B237F')).toBe(
			'/auth/register?source=qr&code=[code]'
		);
		// Un texte qui cite deux adresses
		expect(
			redactSecretUrl('de /auth/register?code=8B237F vers /auth/register/parent?code=8B237F')
		).toBe('de /auth/register?code=[code] vers /auth/register/parent?code=[code]');
	});

	it('laisse lisibles les autres paramètres et les autres pages à `?code=`', () => {
		for (const url of [
			'https://chiph.re/auth/register',
			'https://chiph.re/auth/register?/register',
			'https://chiph.re/auth/register?postcode=75001',
			'https://chiph.re/python?code=NoIgLg'
		]) {
			expect(redactSecretUrl(url)).toBe(url);
		}
	});

	it('laisse les autres adresses intactes', () => {
		expect(redactSecretUrl('https://chiph.re/parents')).toBe('https://chiph.re/parents');
		expect(redactSecretUrl('https://chiph.re/dashboard/student/carnet')).toBe(
			'https://chiph.re/dashboard/student/carnet'
		);
	});
});

describe('redactSecretUrl et les routes à jeton', () => {
	// Une route ajoutée à TOKEN_ROUTE_IDS sans son masque laissait le jeton partir
	// en clair vers l'analytique et le journal des erreurs (L215).
	const uuid = '3f2b8c1e-9a4d-4e6f-8b7a-1c2d3e4f5a6b';
	const alnum = 'Kq7Zt2Lm9Xw4Pb8Rn3Vy';

	it.each([...TOKEN_ROUTE_IDS])('masque le jeton de %s', (routeId) => {
		const jeton = routeId.startsWith('/(public)/consent/') ? uuid : alnum;
		const chemin = routeId
			.replace(/\/\([^)]+\)/g, '')
			.replace('[token]', jeton)
			.replace('[id]', '12');
		const masque = redactSecretUrl(`https://chiph.re${chemin}`);
		expect(masque).not.toContain(jeton);
		expect(masque).toContain('[token]');
	});
});

describe('redactAnalyticsEvent', () => {
	it('garde les autres champs de l’événement', () => {
		const event = { type: 'pageview' as const, url: `https://chiph.re/carnet/${JETON}` };
		expect(redactAnalyticsEvent(event)).toEqual({
			type: 'pageview',
			url: 'https://chiph.re/carnet/[token]'
		});
	});
});
