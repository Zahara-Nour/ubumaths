/**
 * « J'inscris mon enfant » : rendu selon le lien d'inscription d'une classe (`?code=…`).
 * Phase 0 : docs/wip/parcours-inscription-progress.md, situation S1.
 */
import { page } from 'vitest/browser';
import { describe, expect, it } from 'vitest';
import { render } from 'vitest-browser-svelte';
import type { ClassSignupLink } from '#lib/server/class-signup-link.ts';
import RegisterParent from '../+page.svelte';

// Functions

/** `PageData` partiel (sans les données du layout) : d'où le `as never` */
async function renderParent(classLink: ClassSignupLink | null, form: unknown = null) {
	return await render(RegisterParent, { props: { data: { classLink }, form } as never });
}

const VALID = {
	status: 'valid',
	code: '8B237F',
	className: '6e A',
	schoolName: 'Collège Exemple'
} as const;

describe('page « J’inscris mon enfant »', () => {
	it('sans lien : champ « Code de classe » visible, sans champ caché', async () => {
		const { container } = await renderParent(null);

		await expect.element(page.getByLabelText('Code de classe')).toBeVisible();
		expect(container.querySelector('input[type="hidden"][name="classCode"]')).toBeNull();
		expect(container.querySelector('form')?.getAttribute('action')).toBe('?/register');
		await expect
			.element(page.getByRole('link', { name: "Il s'inscrit lui-même" }))
			.toHaveAttribute('href', '/auth/register');
	});

	// Le <label> de MyCheckbox est en flex : chaque enfant direct y devient une colonne (E126)
	it('la phrase des conditions est un seul bloc dans son étiquette', async () => {
		const { container } = await renderParent(null);

		const link = page.getByRole('link', { name: "conditions générales d'utilisation" });
		await expect.element(link).toBeVisible();
		const label = link.element().closest('label');
		const parts = [...(label?.childNodes ?? [])].filter((n) => n.textContent?.trim());
		expect(parts).toHaveLength(1);
		expect(parts[0].textContent?.replace(/\s+/g, ' ').trim()).toBe(
			"J'accepte les conditions générales d'utilisation et la politique de confidentialité."
		);

		// Cliquer la phrase coche toujours la case
		label?.click();
		await expect.element(page.getByRole('checkbox')).toBeChecked();
		expect(container.querySelector<HTMLInputElement>('input[name="acceptTerms"]')?.value).toBe(
			'true'
		);
	});

	it('lien valable : classe et école affichées, code caché, gardé au retour vers l’élève', async () => {
		const { container } = await renderParent(VALID);

		await expect.element(page.getByText('6e A')).toBeVisible();
		await expect.element(page.getByText('Collège Exemple')).toBeVisible();
		await expect.element(page.getByLabelText('Code de classe')).not.toBeInTheDocument();
		expect(
			container.querySelector<HTMLInputElement>('input[type="hidden"][name="classCode"]')?.value
		).toBe('8B237F');
		expect(container.querySelector('form')?.getAttribute('action')).toBe('?code=8B237F&/register');
		await expect
			.element(page.getByRole('link', { name: "Il s'inscrit lui-même" }))
			.toHaveAttribute('href', '/auth/register?code=8B237F');
	});

	it('classe fermée entre-temps : l’erreur du code reste visible, le champ étant caché', async () => {
		await renderParent(VALID, {
			errors: { classCode: ['Code de classe invalide ou inscriptions fermées.'] }
		});
		await expect
			.element(page.getByText('Code de classe invalide ou inscriptions fermées.'))
			.toBeVisible();
	});

	it.each([
		[
			'invalid',
			{ status: 'invalid' } as const,
			'Ce lien d’inscription n’est plus valable : demandez-en un nouveau au professeur.'
		],
		[
			'limited',
			{ status: 'limited', message: 'Trop de tentatives.' } as const,
			'Trop de tentatives.'
		],
		[
			'error',
			{ status: 'error' } as const,
			'Impossible de vérifier ce lien pour l’instant. Réessayer dans quelques minutes.'
		]
	])('lien %s : le message seul, sans formulaire', async (_status, classLink, message) => {
		const { container } = await renderParent(classLink);

		await expect.element(page.getByText(message)).toBeVisible();
		expect(container.querySelector('form')).toBeNull();
		await expect
			.element(page.getByRole('link', { name: 'Se connecter' }))
			.toHaveAttribute('href', '/auth/login');
	});

	it('inscription réussie, classe fermée aussitôt après : l’identifiant reste affiché', async () => {
		await renderParent(
			{ status: 'invalid' },
			{
				success: true,
				loginId: 'noelie042',
				childFirstname: 'Noélie',
				parentEmail: 'parent@exemple.fr',
				emailSent: true,
				consentRequired: true
			}
		);
		await expect.element(page.getByText('noelie042')).toBeVisible();
	});
});
