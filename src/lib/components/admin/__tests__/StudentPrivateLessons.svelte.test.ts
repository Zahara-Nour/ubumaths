/** StudentPrivateLessons — passer un élève en cours particulier : ce que l'admin voit et envoie. */
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page, userEvent } from 'vitest/browser';
import StudentPrivateLessons from '../StudentPrivateLessons.svelte';

const ELEVE = '550e8400-e29b-41d4-a716-446655440001';
const PROPS = {
	studentId: ELEVE,
	firstname: 'Jade',
	grade: '4',
	hasLoginId: true,
	onloginid: () => {}
};
const LIBRE = {
	school: { name: 'Akadada', hasSchoolYear: true },
	alreadyIn: false,
	classes: [],
	pending: null
};
const EN_ATTENTE = {
	...LIBRE,
	pending: {
		parentEmail: 'parent@exemple.fr',
		studentEmail: null,
		grade: '4',
		targetClassId: null,
		className: 'Jade 4e',
		expiresAt: '2099-01-03T10:00:00Z',
		emailSentAt: '2026-12-27T10:00:00Z',
		canResend: true
	}
};

describe('StudentPrivateLessons', () => {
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

	it('demande envoyée avec le niveau actuel → « En attente du parent »', async () => {
		repondre(LIBRE, { ...EN_ATTENTE, emailSent: true });
		await render(StudentPrivateLessons, PROPS);
		await userEvent.click(page.getByRole('button', { name: 'Passer en cours particulier' }));
		await userEvent.fill(page.getByLabelText('Adresse du parent'), 'parent@exemple.fr');
		await userEvent.click(page.getByRole('button', { name: 'Envoyer au parent' }));
		await expect.element(page.getByText(/En attente du parent, jusqu’au 3 janvier/)).toBeVisible();
		const [adresse, options] = fetchMock.mock.calls[1];
		expect(adresse).toBe(`/api/admin/users/${ELEVE}/private-lessons`);
		expect(options.method).toBe('POST');
		expect(JSON.parse(options.body)).toEqual({
			parentEmail: 'parent@exemple.fr',
			grade: '4',
			targetClassId: 'new',
			className: 'Jade 4e',
			studentEmail: ''
		});
	});

	it('nom pris : le refus garde la saisie, le repère ajouté part', async () => {
		repondre(LIBRE);
		fetchMock.mockResolvedValueOnce(new Response('{"message":"Nom déjà pris"}', { status: 409 }));
		repondre(LIBRE, { ...EN_ATTENTE, emailSent: true });
		await render(StudentPrivateLessons, PROPS);
		await userEvent.click(page.getByRole('button', { name: 'Passer en cours particulier' }));
		await userEvent.fill(page.getByLabelText('Adresse du parent'), 'parent@exemple.fr');
		await userEvent.click(page.getByRole('button', { name: 'Envoyer au parent' }));
		await vi.waitFor(() => expect(fetchMock).toHaveBeenCalledTimes(3));
		await expect.element(page.getByLabelText('Adresse du parent')).toHaveValue('parent@exemple.fr');
		await userEvent.fill(page.getByLabelText('Nom de la classe'), 'Jade 4e mardi');
		await userEvent.click(page.getByRole('button', { name: 'Envoyer au parent' }));
		await expect.element(page.getByText(/nouvelle classe «\sJade 4e\s»/)).toBeVisible();
		expect(JSON.parse(fetchMock.mock.calls[3][1].body).className).toBe('Jade 4e mardi');
	});

	it('annuler → de nouveau « Passer en cours particulier »', async () => {
		repondre(EN_ATTENTE, LIBRE);
		await render(StudentPrivateLessons, PROPS);
		await userEvent.click(page.getByRole('button', { name: 'Annuler la demande' }));
		await expect
			.element(page.getByRole('button', { name: 'Passer en cours particulier' }))
			.toBeVisible();
		expect(fetchMock.mock.calls[1][1].method).toBe('DELETE');
	});

	it('le parent a répondu entre-temps : un refus relit l’état', async () => {
		repondre(EN_ATTENTE);
		fetchMock.mockResolvedValueOnce(new Response('{"message":"Aucune demande"}', { status: 409 }));
		repondre({ ...LIBRE, alreadyIn: true });
		await render(StudentPrivateLessons, PROPS);
		await userEvent.click(page.getByRole('button', { name: 'Renvoyer' }));
		await expect.element(page.getByText(/En attente du parent/)).not.toBeInTheDocument();
		expect(fetchMock).toHaveBeenCalledTimes(3);
	});

	it('déjà en cours particulier : rien à l’écran', async () => {
		repondre({ ...LIBRE, alreadyIn: true });
		await render(StudentPrivateLessons, PROPS);
		await vi.waitFor(() => expect(fetchMock).toHaveBeenCalledOnce());
		await expect.element(page.getByText('Cours particuliers')).not.toBeInTheDocument();
		await expect
			.element(page.getByRole('button', { name: 'Créer un identifiant' }))
			.not.toBeInTheDocument();
	});

	it('déjà en cours particulier, sans identifiant : le bouton le propose', async () => {
		repondre({ ...LIBRE, alreadyIn: true });
		await render(StudentPrivateLessons, { ...PROPS, hasLoginId: false });
		await expect.element(page.getByRole('button', { name: 'Créer un identifiant' })).toBeVisible();
	});
});
