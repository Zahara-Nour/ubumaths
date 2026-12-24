/**
 * Fiche ouverte par un lien (cours, cahier de texte) : une fiche « Pour aller
 * plus loin » y porte la mention « Facultatif », comme sur la page de l'élève
 * (ADR 0041, amendé le 2026-12-24).
 */
import { describe, expect, it, vi } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page } from 'vitest/browser';
import CourseSheet from '../cours/[token]/fiche/[id]/+page.svelte';
import LogbookSheet from '../cahier/[token]/fiche/[id]/+page.svelte';

// Le PDF n'est pas l'objet du test : sa composition charge un compilateur
vi.mock('#lib/components/worksheets/PdfPreview.svelte', async () => ({
	default: (await import('#lib/components/ui/separator/index.ts')).Separator
}));

const MENTION = 'Facultatif : pas exigible cette année';

function data(category: string | null) {
	return {
		token: 'jeton',
		worksheet: { title: 'Suites', description: null, type: 'worksheet', category }
	} as never;
}

describe.each([
	['cours', CourseSheet],
	['cahier de texte', LogbookSheet]
])('fiche ouverte par le lien du %s', (_nom, Page) => {
	it('« Pour aller plus loin » : la mention est affichée', async () => {
		await render(Page, { data: data('going_further') } as never);
		await expect.element(page.getByText(MENTION)).toBeVisible();
	});

	it('autre catégorie : aucune mention', async () => {
		await render(Page, { data: data('applications') } as never);
		await expect.element(page.getByRole('heading', { name: 'Suites' })).toBeVisible();
		expect(page.getByText(MENTION).elements()).toHaveLength(0);
	});
});
