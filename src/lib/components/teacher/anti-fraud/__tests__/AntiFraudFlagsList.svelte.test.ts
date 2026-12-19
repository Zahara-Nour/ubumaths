/**
 * AntiFraudFlagsList — component tests.
 *
 * Mock fetch + smoke checks rendering, anonymisation, click resolve, empty state.
 */

import { describe, it, expect, vi, beforeEach, afterEach } from 'vitest';
import { lore } from '#lib/config/lore.ts';
import { render } from 'vitest-browser-svelte';
import { page, userEvent } from 'vitest/browser';
import AntiFraudFlagsList from '../AntiFraudFlagsList.svelte';

const sampleFlags = {
	flags: [
		{
			id: 'f1',
			student: { id: 's1', first_name: 'Alice', last_name: 'Martin' },
			point: { id: 'cap1', name: 'Additionner' },
			flag_type: 'burst',
			severity: 4,
			score: 0.85,
			sample_size: 20,
			details: { burst_count: 20 },
			resolved: false,
			created_at: '2026-06-10T10:00:00Z'
		},
		{
			id: 'f2',
			student: { id: 's2', first_name: 'Bob', last_name: 'Dupont' },
			point: null,
			flag_type: 'composite',
			severity: 5,
			score: 0.95,
			sample_size: 25,
			details: { signals: [] },
			resolved: false,
			created_at: '2026-06-10T11:00:00Z'
		}
	],
	total: 2,
	resolved_count: 0
};

describe('AntiFraudFlagsList', () => {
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

	it('renders student names with curriculum point after fetch', async () => {
		mockFetch(sampleFlags);
		await render(AntiFraudFlagsList, { classId: 'class-1' });
		await expect.element(page.getByText('Alice Martin')).toBeVisible();
		await expect.element(page.getByText('Bob Dupont')).toBeVisible();
		await expect.element(page.getByText('Additionner')).toBeVisible();
	});

	it('shows empty state when no flags', async () => {
		mockFetch({ flags: [], total: 0, resolved_count: 0 });
		await render(AntiFraudFlagsList, { classId: 'class-1' });
		await expect
			.element(page.getByText(new RegExp(`Aucun ${lore.entities.student} à surveiller`)))
			.toBeVisible();
	});

	it('anonymizes student names when anonymized=true', async () => {
		mockFetch(sampleFlags);
		await render(AntiFraudFlagsList, { classId: 'class-1', anonymized: true });
		await expect.element(page.getByText(`${lore.entities.student} 1`)).toBeVisible();
		await expect.element(page.getByText(`${lore.entities.student} 2`)).toBeVisible();
	});

	it('renders flag type labels and score', async () => {
		mockFetch(sampleFlags);
		await render(AntiFraudFlagsList, { classId: 'class-1' });
		await expect.element(page.getByText('Rafale de révisions')).toBeVisible();
		await expect.element(page.getByText('Synthèse de plusieurs signaux')).toBeVisible();
		await expect.element(page.getByText(/score 85\/100/)).toBeVisible();
	});

	it('V299 : aucun jargon (flags, reviews, anti-fraud, breakdown, SRS) à l’écran', async () => {
		mockFetch(sampleFlags);
		const { container } = await render(AntiFraudFlagsList, { classId: 'class-1' });
		await expect
			.element(page.getByText(/Signalements de la détection des révisions suspectes/))
			.toBeVisible();
		await expect.element(page.getByText(/Cliquez sur « Détails »/)).toBeVisible();
		const text = container.textContent ?? '';
		expect(text).not.toMatch(/\bflags?\b|reviews?\b|anti-fraud|breakdown|\bSRS\b|Voir détails/i);
	});

	it('renders "Marquer comme vu" button on each non-resolved flag', async () => {
		mockFetch(sampleFlags);
		await render(AntiFraudFlagsList, { classId: 'class-1' });
		const buttons = page.getByText('Marquer comme vu');
		await expect.element(buttons.first()).toBeVisible();
	});

	it('shows error message when fetch fails', async () => {
		globalThis.fetch = vi.fn().mockResolvedValue({
			ok: false,
			status: 403,
			json: async () => ({ error: 'Forbidden' })
		} as Response);
		await render(AntiFraudFlagsList, { classId: 'class-1' });
		await expect.element(page.getByText(/Forbidden/)).toBeVisible();
	});

	it('V298 : projection, numéros de la page, confirmation sur le bon élève', async () => {
		mockFetch(sampleFlags);
		const confirmSpy = vi.spyOn(window, 'confirm').mockReturnValue(false);
		const { container } = await render(AntiFraudFlagsList, {
			classId: 'class-1',
			anonymized: true,
			projectionNumbers: new Map([
				['s1', 5],
				['s2', 3]
			])
		});
		await expect.element(page.getByText(`${lore.entities.student} 5`)).toBeVisible();
		// Lignes rangées par numéro : Bob (3) avant Alice (5)
		const names = [...container.querySelectorAll('li span.font-medium')]
			.map((e) => e.textContent ?? '')
			.filter((t) => t.startsWith(lore.entities.student));
		expect(names).toEqual([`${lore.entities.student} 3`, `${lore.entities.student} 5`]);
		await userEvent.click(page.getByText('Marquer comme vu').nth(0));
		expect(confirmSpy).toHaveBeenCalledWith(expect.stringContaining(`${lore.entities.student} 3`));
		confirmSpy.mockRestore();
	});

	it('V298 : projection sans numéros de page, la confirmation suit la ligne', async () => {
		mockFetch(sampleFlags);
		const confirmSpy = vi.spyOn(window, 'confirm').mockReturnValue(false);
		await render(AntiFraudFlagsList, { classId: 'class-1', anonymized: true });
		await expect.element(page.getByText(`${lore.entities.student} 2`)).toBeVisible();
		await userEvent.click(page.getByText('Marquer comme vu').nth(1));
		expect(confirmSpy).toHaveBeenCalledWith(expect.stringContaining(`${lore.entities.student} 2`));
		confirmSpy.mockRestore();
	});
});
