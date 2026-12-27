/**
 * Page d'inscription : rendu selon le lien d'inscription d'une classe (`?code=…`).
 * Phase 0 : docs/wip/lien-inscription-classe-progress.md.
 */
import { page } from 'vitest/browser';
import { describe, expect, it } from 'vitest';
import { render } from 'vitest-browser-svelte';
import Register from '../+page.svelte';

// Types

type ClassLink =
	| { status: 'valid'; code: string; className: string; schoolName: string | null }
	| { status: 'invalid' }
	| { status: 'limited'; message: string }
	| { status: 'error' };

// Functions

/** `PageData` partiel (sans les données du layout) : d'où le `as never` */
async function renderRegister(classLink: ClassLink | null) {
	return await render(Register, { props: { data: { classLink }, form: null } as never });
}

describe('page d’inscription', () => {
	it('sans lien : champ « Code de classe » visible, sans champ caché', async () => {
		const { container } = await renderRegister(null);

		await expect.element(page.getByLabelText('Code de classe')).toBeVisible();
		expect(container.querySelector('input[type="hidden"][name="classCode"]')).toBeNull();
		expect(container.querySelector('form')?.getAttribute('action')).toBe('?/register');
		await expect
			.element(page.getByRole('link', { name: "J'inscris mon enfant" }))
			.toHaveAttribute('href', '/auth/register/parent');
	});

	// Le <label> de MyCheckbox est en flex : chaque enfant direct y devient une colonne (E126)
	it('la phrase des conditions est un seul bloc dans son étiquette', async () => {
		const { container } = await renderRegister(null);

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

	it('lien valable : classe et école affichées, code caché dans le formulaire', async () => {
		const { container } = await renderRegister({
			status: 'valid',
			code: '8B237F',
			className: '1re spé A',
			schoolName: 'Lycée Exemple'
		});

		await expect.element(page.getByText('1re spé A')).toBeVisible();
		await expect.element(page.getByText('Lycée Exemple')).toBeVisible();
		await expect.element(page.getByLabelText('Code de classe')).not.toBeInTheDocument();

		const hidden = container.querySelector<HTMLInputElement>(
			'input[type="hidden"][name="classCode"]'
		);
		expect(hidden?.value).toBe('8B237F');
		expect(container.querySelector('form')?.getAttribute('action')).toBe('?code=8B237F&/register');
		// Le parent qui passe à son écran garde la classe du lien
		await expect
			.element(page.getByRole('link', { name: "J'inscris mon enfant" }))
			.toHaveAttribute('href', '/auth/register/parent?code=8B237F');
	});

	it.each([
		[
			'invalid',
			{ status: 'invalid' } as const,
			'Ce lien d’inscription n’est plus valable : demande-en un nouveau à ton professeur.'
		],
		[
			'limited',
			{
				status: 'limited',
				message: 'Trop de tentatives depuis ce réseau. Réessayer dans 1 heure.'
			} as const,
			'Trop de tentatives depuis ce réseau. Réessayer dans 1 heure.'
		],
		[
			'error',
			{ status: 'error' } as const,
			'Impossible de vérifier ce lien pour l’instant. Réessayer dans quelques minutes.'
		]
	])('lien %s : le message seul, sans formulaire', async (_status, classLink, message) => {
		const { container } = await renderRegister(classLink);

		await expect.element(page.getByText(message)).toBeVisible();
		expect(container.querySelector('form')).toBeNull();
		expect(container.querySelector('input[name="classCode"]')).toBeNull();
	});
});
