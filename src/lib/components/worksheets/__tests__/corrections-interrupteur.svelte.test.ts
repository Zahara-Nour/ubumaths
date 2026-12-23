/**
 * Les corrections se règlent dans le gestionnaire, plus dans le formulaire (L241)
 * =============================================================================
 *
 * La case « Activer la consultation en ligne » coupait en fait les corrections : retirée. Une
 * distribution d'avant, en mode « Immédiat » mais coupée, se rallume par « OK ».
 */
import { afterEach, describe, expect, it, vi } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page } from 'vitest/browser';
import type {
	WorksheetAssignmentRow,
	WorksheetAssignmentWithRelations
} from '#lib/types/worksheets.ts';
import CorrectionManager from '../CorrectionManager.svelte';
import WorksheetAssignmentForm from '../WorksheetAssignmentForm.svelte';

const FICHE = '550e8400-e29b-41d4-a716-446655440011';
const CLASSE = '550e8400-e29b-41d4-a716-446655440012';

let sent: { method: string; url: string; body: Record<string, unknown> }[] = [];

function stubFetch(): void {
	sent = [];
	vi.stubGlobal(
		'fetch',
		vi.fn(async (input: string, init?: RequestInit) => {
			if (init?.method) {
				sent.push({
					method: init.method,
					url: String(input),
					body: JSON.parse(String(init.body)) as Record<string, unknown>
				});
			}
			return Response.json({ groups: [], exercises: [], exercise_settings: [], students: [] });
		})
	);
}

function assignment(show: boolean, mode = 'immediate'): WorksheetAssignmentRow {
	return {
		id: '550e8400-e29b-41d4-a716-446655440010',
		worksheet_id: FICHE,
		correction_release_mode: mode,
		correction_release_at: null,
		show_corrections: show,
		classes: [{ id: CLASSE, name: '4e Z' }],
		assigned_students: []
	} as unknown as WorksheetAssignmentRow;
}

afterEach(() => vi.unstubAllGlobals());

describe('formulaire de distribution', () => {
	it('n’a plus la case et n’envoie rien sur les corrections', async () => {
		stubFetch();
		const onSuccess = vi.fn();
		await render(WorksheetAssignmentForm, {
			props: {
				worksheetId: FICHE,
				worksheetTitle: 'Fiche',
				classes: [{ id: CLASSE, name: '4e Z' }],
				assignment: assignment(true) as unknown as WorksheetAssignmentWithRelations,
				onSuccess
			}
		});
		expect(document.body.textContent).not.toContain('consultation en ligne');
		await page.getByRole('button', { name: 'Mettre à jour' }).click();
		await expect.poll(() => onSuccess.mock.calls.length).toBe(1);
		const patch = sent.find((request) => request.method === 'PATCH');
		expect(patch?.body).toHaveProperty('title');
		expect(patch?.body).not.toHaveProperty('show_corrections');
	});
});

describe('gestionnaire de corrections', () => {
	const ok = () => page.getByRole('button', { name: 'OK', exact: true });

	it('mode immédiat mais corrections coupées : « OK » enregistre le mode', async () => {
		stubFetch();
		await render(CorrectionManager, {
			props: { assignment: assignment(false), worksheetId: FICHE }
		});
		await ok().click();
		await expect
			.poll(() => sent.find((request) => request.method === 'PATCH')?.body)
			.toMatchObject({ correction_release_mode: 'immediate' });
	});

	it('programmé mais coupé : « OK » garde la date enregistrée, à la minute près', async () => {
		stubFetch();
		const at = '2027-01-10T08:00:00.000Z';
		await render(CorrectionManager, {
			props: {
				assignment: { ...assignment(false, 'scheduled'), correction_release_at: at },
				worksheetId: FICHE
			}
		});
		await ok().click();
		await expect
			.poll(() => sent.find((request) => request.method === 'PATCH')?.body)
			.toMatchObject({ correction_release_mode: 'scheduled', correction_release_at: at });
	});

	it.each([
		[true, 'immediate'],
		[false, 'manual']
	])('interrupteur %s, mode %s : rien à enregistrer', async (show, mode) => {
		stubFetch();
		await render(CorrectionManager, {
			props: { assignment: assignment(show, mode), worksheetId: FICHE }
		});
		await expect.element(page.getByText('Mode:')).toBeVisible();
		expect(ok().elements()).toHaveLength(0);
	});
});
