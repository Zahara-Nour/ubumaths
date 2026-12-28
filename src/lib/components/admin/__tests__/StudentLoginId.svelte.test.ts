/** StudentLoginId — « Créer un identifiant » : ce que l'admin voit et envoie. */
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page, userEvent } from 'vitest/browser';
import StudentLoginId from '../StudentLoginId.svelte';
import { toaster } from '#lib/stores/toaster.svelte.ts';

const ELEVE = '550e8400-e29b-41d4-a716-446655440001';

describe('StudentLoginId', () => {
	const originalFetch = globalThis.fetch;
	const fetchMock = vi.fn();
	const oncreated = vi.fn();

	async function creer(corps: unknown, status = 200) {
		fetchMock.mockResolvedValueOnce(new Response(JSON.stringify(corps), { status }));
		await render(StudentLoginId, { studentId: ELEVE, oncreated });
		await userEvent.click(page.getByRole('button', { name: 'Créer un identifiant' }));
	}

	beforeEach(() => {
		vi.restoreAllMocks();
		fetchMock.mockReset();
		oncreated.mockReset();
		globalThis.fetch = fetchMock as unknown as typeof globalThis.fetch;
	});
	afterEach(() => {
		globalThis.fetch = originalFetch;
	});

	it('créé : l’identifiant est dit et rendu à la fiche', async () => {
		const succes = vi.spyOn(toaster, 'success');
		await creer({ loginId: 'zoe042', parentInformed: true, studentInformed: true });
		await vi.waitFor(() => expect(oncreated).toHaveBeenCalledWith('zoe042'));
		expect(fetchMock).toHaveBeenCalledWith(`/api/admin/users/${ELEVE}/login-id`, {
			method: 'POST'
		});
		expect(succes).toHaveBeenCalledWith('Identifiant créé : zoe042');
	});

	it('courriel du parent non parti : dit à l’admin', async () => {
		const echec = vi.spyOn(toaster, 'error');
		await creer({ loginId: 'zoe042', parentInformed: false, studentInformed: true });
		await vi.waitFor(() => expect(oncreated).toHaveBeenCalled());
		expect(echec).toHaveBeenCalledWith('Le courriel n’est pas parti : prévenir le parent.');
	});

	it('rien à envoyer au parent : aucune consigne de le prévenir', async () => {
		const echec = vi.spyOn(toaster, 'error');
		await creer({ loginId: 'zoe042', parentInformed: null, studentInformed: null });
		await vi.waitFor(() => expect(oncreated).toHaveBeenCalled());
		expect(echec).not.toHaveBeenCalled();
	});

	it('refus : le message du serveur, la fiche ne change pas', async () => {
		const echec = vi.spyOn(toaster, 'error');
		await creer({ message: 'Adresse jamais confirmée' }, 409);
		await vi.waitFor(() => expect(echec).toHaveBeenCalledWith('Adresse jamais confirmée'));
		expect(oncreated).not.toHaveBeenCalled();
	});
});
