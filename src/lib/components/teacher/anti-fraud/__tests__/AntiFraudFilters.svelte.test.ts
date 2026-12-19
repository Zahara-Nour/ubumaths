/**
 * AntiFraudFilters — component tests.
 */

import { describe, it, expect } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page } from 'vitest/browser';
import AntiFraudFilters from '../AntiFraudFilters.svelte';

describe('AntiFraudFilters', () => {
	it('renders the "Inclure les signalements déjà vus" toggle', async () => {
		await render(AntiFraudFilters, { showResolved: false });
		await expect.element(page.getByText(/Inclure les signalements déjà vus/)).toBeVisible();
	});

	it('renders the help text', async () => {
		await render(AntiFraudFilters, { showResolved: false });
		await expect.element(page.getByText(/Décoché par défaut/)).toBeVisible();
	});

	it('renders with showResolved=true', async () => {
		await render(AntiFraudFilters, { showResolved: true });
		await expect.element(page.getByText(/Inclure les signalements déjà vus/)).toBeVisible();
	});
});
