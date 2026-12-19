/**
 * TopObservablesToConsolidate — component tests (Widget G).
 */

import { describe, it, expect, vi, beforeEach, afterEach } from 'vitest';
import { lore } from '#lib/config/lore.ts';
import { render } from 'vitest-browser-svelte';
import { page, userEvent } from 'vitest/browser';
import TopObservablesToConsolidate from '../TopObservablesToConsolidate.svelte';

describe('TopObservablesToConsolidate', () => {
	let originalFetch: typeof globalThis.fetch;
	beforeEach(() => {
		originalFetch = globalThis.fetch;
	});
	afterEach(() => {
		globalThis.fetch = originalFetch;
	});

	function mockFetch(payload: unknown) {
		globalThis.fetch = vi.fn().mockResolvedValue({
			ok: true,
			json: async () => payload
		} as Response);
	}

	it('renders rows with observable_code badge', async () => {
		mockFetch({
			rows: [
				{
					observable_id: 'sk1',
					observable_code: 'CHER-A1',
					observable_name: 'Modéliser un problème',
					subdimension_letter: 'A',
					subdimension_name: 'Sous-A',
					competence_code: 'CHER',
					students_concerned: [{ student_id: 's1', display_name: 'Alice', last_attempt_at: null }],
					students_total: 5,
					minus_pct: 20
				}
			]
		});
		await render(TopObservablesToConsolidate, { classId: 'class-1' });
		await expect.element(page.getByText('Modéliser un problème')).toBeVisible();
		await expect.element(page.getByText('CHER-A1')).toBeVisible();
		await expect
			.element(
				page.getByText(`20 % des ${lore.entities.student}s observés en difficulté (1 sur 5)`)
			)
			.toBeVisible();
		await expect
			.element(page.getByText('Observables des compétences avec le plus haut % en difficulté.'))
			.toBeVisible();
	});

	it('shows congratulations when no rows', async () => {
		mockFetch({ rows: [] });
		await render(TopObservablesToConsolidate, { classId: 'class-1' });
		await expect.element(page.getByText(/Bravo, tous les observables/)).toBeVisible();
	});

	it('V298 : projection, la fenêtre « Voir » numérote les élèves', async () => {
		mockFetch({
			rows: [
				{
					observable_id: 'sk1',
					observable_code: 'CHER-A1',
					observable_name: 'Modéliser un problème',
					subdimension_letter: 'A',
					subdimension_name: 'Sous-A',
					competence_code: 'CHER',
					students_concerned: [
						{ student_id: 's1', display_name: 'Alice Martin', last_attempt_at: null }
					],
					minus_pct: 80
				}
			]
		});
		await render(TopObservablesToConsolidate, {
			classId: 'class-1',
			anonymized: true,
			projectionNumbers: new Map([['s1', 3]])
		});
		await userEvent.click(page.getByRole('button', { name: 'Voir' }));
		await expect.element(page.getByText(`${lore.entities.student} 3`)).toBeVisible();
		expect(document.body.textContent).not.toContain('Alice Martin');
	});
});
