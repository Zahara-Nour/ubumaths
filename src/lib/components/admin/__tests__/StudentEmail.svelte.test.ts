/** StudentEmail — adresse personnelle de l'élève sur sa fiche : ce que le prof voit et envoie. */
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page, userEvent } from 'vitest/browser';
import StudentEmail from '../StudentEmail.svelte';

const ELEVE = '550e8400-e29b-41d4-a716-446655440001';
const VIDE = {
	email: null,
	pendingEmail: null,
	pendingExpiresAt: null,
	pendingSentAt: null,
	pendingTaken: false,
	pendingBlocked: false
};
const EN_ATTENTE = {
	email: null,
	pendingEmail: 'noelie@exemple.fr',
	pendingExpiresAt: '2099-01-01T00:00:00Z',
	pendingSentAt: '2026-12-27T10:00:00Z',
	pendingTaken: false,
	pendingBlocked: false
};

describe('StudentEmail', () => {
	const originalFetch = globalThis.fetch;
	const fetchMock = vi.fn();

	function repondre(...corps: unknown[]) {
		for (const c of corps) {
			fetchMock.mockResolvedValueOnce(
				new Response(JSON.stringify(c), { headers: { 'Content-Type': 'application/json' } })
			);
		}
	}

	beforeEach(() => {
		fetchMock.mockReset();
		globalThis.fetch = fetchMock as unknown as typeof globalThis.fetch;
	});
	afterEach(() => {
		globalThis.fetch = originalFetch;
	});

	it('ajouter une adresse → envoyée, puis « en attente du clic »', async () => {
		repondre(VIDE, { ...EN_ATTENTE, emailSent: true });
		await render(StudentEmail, { studentId: ELEVE, hasLoginId: true });
		await userEvent.click(page.getByRole('button', { name: 'Ajouter une adresse' }));
		await userEvent.fill(page.getByLabelText('Adresse de l’élève'), 'noelie@exemple.fr');
		await userEvent.click(page.getByRole('button', { name: 'Envoyer' }));

		await expect.element(page.getByText('En attente du clic de l’élève')).toBeVisible();
		await expect.element(page.getByText('noelie@exemple.fr')).toBeVisible();
		expect(fetchMock).toHaveBeenLastCalledWith(
			`/api/admin/users/${ELEVE}/email`,
			expect.objectContaining({
				method: 'POST',
				body: JSON.stringify({ email: 'noelie@exemple.fr' })
			})
		);
	});

	it('courriel pas parti → dit, avec « Renvoyer »', async () => {
		repondre({ ...EN_ATTENTE, pendingSentAt: null });
		await render(StudentEmail, { studentId: ELEVE, hasLoginId: true });
		await expect
			.element(page.getByText('Le courriel de confirmation n’est pas parti.'))
			.toBeVisible();
		await expect.element(page.getByRole('button', { name: 'Renvoyer' })).toBeVisible();
	});

	it('adresse confirmée → affichée, « Retirer » l’enlève', async () => {
		repondre({ ...VIDE, email: 'noelie@exemple.fr' }, VIDE);
		await render(StudentEmail, { studentId: ELEVE, hasLoginId: true });
		await userEvent.click(page.getByRole('button', { name: 'Retirer' }));
		await expect.element(page.getByText('noelie@exemple.fr')).not.toBeInTheDocument();
		expect(fetchMock).toHaveBeenLastCalledWith(
			`/api/admin/users/${ELEVE}/email`,
			expect.objectContaining({ method: 'DELETE' })
		);
	});

	it('adresse prise (saisie par le parent) → le prof l’apprend ici', async () => {
		repondre({ ...EN_ATTENTE, pendingSentAt: null, pendingTaken: true });
		await render(StudentEmail, { studentId: ELEVE, hasLoginId: true });
		await expect.element(page.getByText('sert déjà à un autre compte')).toBeVisible();
	});

	it('trop d’identifiants faux → le prof l’apprend, et peut renvoyer', async () => {
		repondre({ ...EN_ATTENTE, pendingBlocked: true });
		await render(StudentEmail, { studentId: ELEVE, hasLoginId: true });
		await expect.element(page.getByText('5 identifiants faux')).toBeVisible();
		await expect.element(page.getByRole('button', { name: 'Renvoyer' })).toBeEnabled();
	});

	it('« Annuler » une demande garde l’adresse confirmée', async () => {
		repondre(
			{ ...EN_ATTENTE, email: 'ancienne@example.com' },
			{ ...VIDE, email: 'ancienne@example.com' }
		);
		await render(StudentEmail, { studentId: ELEVE, hasLoginId: true });
		await userEvent.click(page.getByRole('button', { name: 'Annuler' }));
		await expect.element(page.getByText('noelie@exemple.fr')).not.toBeInTheDocument();
		await expect.element(page.getByText('ancienne@example.com')).toBeVisible();
		expect(fetchMock).toHaveBeenLastCalledWith(
			`/api/admin/users/${ELEVE}/email?pending=1`,
			expect.objectContaining({ method: 'DELETE' })
		);
	});

	it('lecture en échec → dit, et « Réessayer » relit', async () => {
		fetchMock.mockResolvedValueOnce(new Response('{}', { status: 500 }));
		repondre(VIDE);
		await render(StudentEmail, { studentId: ELEVE, hasLoginId: false });
		await userEvent.click(page.getByRole('button', { name: 'Réessayer' }));
		await expect.element(page.getByRole('button', { name: 'Changer' })).toBeVisible();
	});
});
