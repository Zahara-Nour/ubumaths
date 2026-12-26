/**
 * TodayCard — l'encadré « Aujourd'hui » de « Mon travail »
 * ========================================================
 *
 * Règles validées par David le 2026-12-15 (docs/wip/aujourd-hui-progress.md, PR 1) :
 * travaux urgents en cartes, « et N autres », révisions sans nombre (D54),
 * « tu peux t'avancer » quand rien ne presse, vacances.
 */

import { describe, it, expect, vi } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page } from 'vitest/browser';
import type { WorkItem } from '#lib/types/student-inbox.ts';
import type { TodayView } from '#lib/utils/student-today.ts';

// =============================================================================
// MOCKS
// =============================================================================

vi.mock('$app/navigation', () => ({ invalidateAll: vi.fn(async () => {}) }));
vi.mock('#lib/stores/toaster.svelte.ts', () => ({
	toaster: { error: vi.fn(), success: vi.fn() }
}));

import TodayCard from '../TodayCard.svelte';

// =============================================================================
// FIXTURES
// =============================================================================

function makeItem(overrides: Partial<WorkItem> = {}): WorkItem {
	return {
		source: 'homework',
		itemId: 'da41e400-0000-4000-8000-00000000a001',
		assignmentId: 'da41e400-0000-4000-8000-00000000a001',
		title: 'Exercices 3 et 4 p. 52',
		content: 'Exercices 3 et 4 p. 52',
		classId: 'class-a',
		className: '4e B',
		via: 'class',
		dueAt: '2026-12-17T23:59:59.999Z',
		status: 'todo',
		viewed: false,
		doneAt: null,
		href: '',
		assignedAt: '2026-12-14T00:00:00.000Z',
		...overrides
	};
}

function view(overrides: Partial<TodayView> = {}): TodayView {
	return {
		mode: 'school',
		items: [],
		hiddenCount: 0,
		showReview: false,
		nextUp: null,
		automatismesHref: null,
		...overrides
	};
}

// =============================================================================
// TESTS
// =============================================================================

describe('TodayCard', () => {
	it('montre les travaux urgents et compte ceux qui ne tiennent pas', async () => {
		await render(TodayCard, {
			today: view({ items: [{ item: makeItem(), late: false }], hiddenCount: 2 })
		});
		await expect.element(page.getByRole('heading', { name: "Aujourd'hui" })).toBeVisible();
		await expect.element(page.getByText('Exercices 3 et 4 p. 52')).toBeVisible();
		await expect
			.element(page.getByText('Et 2 autres travaux dans la liste ci-dessous.'))
			.toBeVisible();
	});

	it('marque en rouge le travail en retard', async () => {
		await render(TodayCard, { today: view({ items: [{ item: makeItem(), late: true }] }) });
		await expect.element(page.getByText('En retard')).toBeVisible();
	});

	it('mène aux révisions sans aucun nombre', async () => {
		await render(TodayCard, { today: view({ showReview: true }) });
		const lien = page.getByRole('link', { name: 'Réviser quelques cartes', exact: true });
		await expect.element(lien).toHaveAttribute('href', '/dashboard/revisions');
		// D54 : aucun nombre de cartes ; pas de durée promise non plus (David, 2026-12-15)
		const texte = page.getByTestId('today-card').element().textContent ?? '';
		expect(texte).not.toMatch(/\d/);
	});

	it("propose de s'avancer quand rien ne presse", async () => {
		await render(TodayCard, { today: view({ nextUp: makeItem({ content: 'DM 2 pour lundi' }) }) });
		await expect
			.element(page.getByText("Rien d'urgent aujourd'hui. Tu peux t'avancer :"))
			.toBeVisible();
		await expect.element(page.getByText('DM 2 pour lundi')).toBeVisible();
	});

	it('pendant les vacances : titre des vacances', async () => {
		await render(TodayCard, { today: view({ mode: 'holidays', showReview: true }) });
		await expect.element(page.getByRole('heading', { name: 'Pendant les vacances' })).toBeVisible();
	});

	it('rien du tout : le dit simplement', async () => {
		await render(TodayCard, { today: view() });
		await expect.element(page.getByText("Rien à faire pour l'instant.")).toBeVisible();
	});

	it('mène aux automatismes du jour', async () => {
		const href = '/automaths/test?modeles=x&mode=typing&depuis=mon-travail';
		await render(TodayCard, { today: view({ automatismesHref: href }) });
		const lien = page.getByRole('link', { name: 'Automatismes du jour', exact: true });
		await expect.element(lien).toHaveAttribute('href', href);
		await expect.element(page.getByText("Rien à faire pour l'instant.")).not.toBeInTheDocument();
	});

	it('pas de lien des automatismes sans série du jour', async () => {
		await render(TodayCard, { today: view({ showReview: true }) });
		await expect
			.element(page.getByRole('link', { name: 'Automatismes du jour' }))
			.not.toBeInTheDocument();
	});
});
