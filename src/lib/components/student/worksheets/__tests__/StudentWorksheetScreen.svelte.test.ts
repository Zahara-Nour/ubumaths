/**
 * Écran d'une fiche : en aperçu d'un modèle, rien ne part (ni les lectures réservées à l'élève,
 * ni la maîtrise, ni les signalements, ni les réglages du PDF) ; chez l'élève, tout part.
 */
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page } from 'vitest/browser';
import type { StudentWorksheetView } from '#lib/types/worksheets.ts';
import StudentWorksheetScreen from '../StudentWorksheetScreen.svelte';

const ASSIGNMENT = '00000000-0000-4000-8000-0000000000a1';
const EXERCISE = '00000000-0000-4000-8000-00000000020a';

const worksheet: StudentWorksheetView = {
	assignment_id: ASSIGNMENT,
	worksheet_id: '00000000-0000-4000-8000-0000000000f1',
	title: 'Fiche',
	language: 'fr',
	description: null,
	type: 'worksheet',
	instructions: null,
	available_from: null,
	closes_at: null,
	show_corrections: false,
	class_name: null,
	read_only: false,
	exercises: [
		{
			id: '00000000-0000-4000-8000-00000000010a',
			exercise_id: EXERCISE,
			title: 'Titre A',
			position: 1,
			points: null,
			custom_instructions: null,
			statement: 'Énoncé',
			correction: null,
			correction_visible: false,
			answers: null,
			section_id: null,
			is_essential: false
		}
	],
	sections: []
};

const fetchMock = vi.fn(
	async () => new Response(JSON.stringify({ mastery: [], reports: [], pagination: {} }))
);

const calls = () =>
	(fetchMock.mock.calls as unknown as [string, RequestInit?][])
		.filter(([url]) => String(url).startsWith('/api/'))
		.map(([url, init]) => `${init?.method ?? 'GET'} ${String(url).split('?')[0]}`);

/** Ouvre l'exercice et coche « OK » (la fenêtre porte une version large et une version étroite) */
async function markMastered() {
	await page.getByRole('button', { name: /Ouvrir/ }).click();
	const ok = page.getByTitle('Maîtrisé').first();
	await expect
		.poll(() => document.querySelectorAll('[title="Maîtrisé"]').length)
		.toBeGreaterThan(0);
	const visible = [...document.querySelectorAll<HTMLButtonElement>('[title="Maîtrisé"]')].find(
		(button) => button.offsetParent !== null
	);
	if (visible) visible.click();
	else await ok.click();
	await expect
		.poll(() => document.querySelector('[title="Maîtrisé"]')?.getAttribute('aria-pressed'))
		.toBe('true');
}

describe('écran d’une fiche', () => {
	beforeEach(() => {
		fetchMock.mockClear();
		vi.stubGlobal('fetch', fetchMock);
	});
	afterEach(() => vi.unstubAllGlobals());

	it('en aperçu : la maîtrise bascule à l’écran, les signalements sont vides, rien ne part', async () => {
		await render(StudentWorksheetScreen, {
			data: { worksheet },
			previewBackHref: '/apercu'
		});
		await expect
			.element(page.getByRole('link', { name: 'Quitter' }))
			.toHaveAttribute('href', '/apercu');
		await page.getByRole('tab', { name: /Signalements/ }).click();
		await expect.element(page.getByText('Aucun signalement.')).toBeVisible();
		await page.getByRole('tab').first().click();
		await markMastered();
		expect(calls()).toEqual([]);
	});

	it('chez l’élève : la maîtrise et les signalements sont lus, « OK » s’enregistre', async () => {
		await render(StudentWorksheetScreen, { data: { worksheet } });
		await markMastered();
		await expect.poll(calls).toContain(`PUT /api/student/exercise-mastery/${EXERCISE}`);
		expect(calls()).toContain('GET /api/student/exercise-mastery');
		expect(calls()).toContain(`GET /api/student/worksheets/${ASSIGNMENT}/reports`);
	});
});
