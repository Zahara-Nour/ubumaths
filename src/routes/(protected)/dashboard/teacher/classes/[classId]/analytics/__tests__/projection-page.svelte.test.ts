/**
 * V298 — mode projection de la page analytique : un même numéro pour un même
 * élève dans tous les blocs, aucun vrai nom à l'écran. Le test vérifie le
 * branchement de la page : la grille reçoit les élèves dans l'ordre inverse
 * de la page, donc un bloc privé des numéros de page les numéroterait autrement.
 */
import { afterEach, describe, expect, it, vi } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page, userEvent } from 'vitest/browser';
import { lore } from '#lib/config/lore.ts';
import AnalyticsPage from '../+page.svelte';

const G = lore.entities.student;
const CLASS = '1a2b3c4d-1111-4111-8111-111111111111';

// Ordre de la page (tri par nom) : Alice = 1, Bob = 2
const data = {
	classId: CLASS,
	className: 'Seconde Test',
	grade: null,
	students: [
		{ id: 's1', display_name: 'Alice Martin' },
		{ id: 's2', display_name: 'Bob Dupont' }
	],
	branches: [],
	unresolvedFlagsCount: 0
};

function respond(body: unknown, status = 200): Response {
	return new Response(JSON.stringify(body), { status });
}

function stubFetch() {
	vi.stubGlobal(
		'fetch',
		vi.fn(async (input: string) => {
			const url = String(input);
			if (url.includes('/analytics/knowledge-grid')) {
				return respond({
					// Ordre inverse de la page : Bob d'abord
					students: [
						{ id: 's2', display_name: 'Bob Dupont' },
						{ id: 's1', display_name: 'Alice Martin' }
					],
					points: [{ id: 'cap1', name: 'Additionner', notion_name: null }],
					cells: { 's1:cap1': 'acquise_en_memoire', 's2:cap1': 'a_remedier' },
					columnStats: { cap1: { acquise_pct: 50, remediate_pct: 50 } }
				});
			}
			if (url.includes('/analytics/knowledge-top-remediate')) {
				return respond({
					rows: [
						{
							point_id: 'cap1',
							point_name: 'Additionner',
							notion_name: null,
							students_concerned: [
								{ student_id: 's2', display_name: 'Bob Dupont', badge: 'a_remedier' }
							],
							remediate_pct: 50
						}
					]
				});
			}
			return respond({ error: 'indisponible' }, 500);
		})
	);
}

afterEach(() => vi.unstubAllGlobals());

describe('Page analytique — mode projection (V298)', () => {
	it('un même numéro par élève dans la grille, la liste et la fenêtre « Voir »', async () => {
		stubFetch();
		// Données de page partielles : seuls les champs lus par la page (même usage que les autres tests de page)
		await render(AnalyticsPage, { props: { data } } as never);
		await expect.element(page.getByRole('link', { name: 'Bob Dupont' })).toBeVisible();

		await userEvent.click(page.getByRole('button', { name: 'Mode projection' }));

		const grid = page.getByRole('table', { name: new RegExp('Grille points') });
		const rows = [...grid.element().querySelectorAll('tbody tr td:first-child')].map((td) =>
			td.textContent?.trim()
		);
		expect(rows).toEqual([`${G} 2`, `${G} 1`]);
		// L'export affiche les vrais noms : plus de bouton en projection
		expect(document.querySelector('a[href="/dashboard/teacher/competences/export"]')).toBeNull();
		// Liste « Choisir un Galopin » : premier élève de la page choisi
		await expect.element(page.getByRole('combobox').first()).toHaveTextContent(`${G} 1`);

		await userEvent.click(page.getByRole('button', { name: 'Voir' }));
		await expect.element(page.getByRole('dialog')).toHaveTextContent(`${G} 2`);

		const titles = [...document.querySelectorAll('[title],[aria-label]')].flatMap((el) => [
			el.getAttribute('title') ?? '',
			el.getAttribute('aria-label') ?? ''
		]);
		expect(document.body.textContent).not.toMatch(/Alice|Bob/);
		expect(titles.filter((t) => /Alice|Bob/.test(t))).toEqual([]);
	});
});
