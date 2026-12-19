/**
 * V298 — mode projection de la page analytique : un même numéro pour un même
 * élève dans tous les blocs, tiré au hasard à chaque activation, lignes rangées
 * par numéro, aucun vrai nom à l'écran. Le hasard est fixé (`Math.random`) ;
 * un bloc privé des numéros de page numéroterait dans l'ordre de l'API (Alice
 * d'abord) et le test le verrait à l'icône de la case.
 */
import { afterEach, describe, expect, it, vi } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page, userEvent } from 'vitest/browser';
import { lore } from '#lib/config/lore.ts';
import AnalyticsPage from '../+page.svelte';

const G = lore.entities.student;
const CLASS = '1a2b3c4d-1111-4111-8111-111111111111';

// Ordre de la page (tri par nom) : Alice, Bob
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
					students: [
						{ id: 's1', display_name: 'Alice Martin' },
						{ id: 's2', display_name: 'Bob Dupont' }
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
							students_total: 2,
							remediate_pct: 50
						}
					]
				});
			}
			return respond({ error: 'indisponible' }, 500);
		})
	);
}

afterEach(() => {
	vi.unstubAllGlobals();
	vi.restoreAllMocks();
});

/** Lignes de la grille des points : nom affiché et libellé de la case (Alice acquise, Bob à remédier) */
function gridRows(): string[] {
	const grid = page.getByRole('table', { name: new RegExp('Grille points') });
	return [...grid.element().querySelectorAll('tbody tr')].map((tr) => {
		const name = tr.querySelector('td')?.textContent?.trim();
		const cell = tr.querySelector('td[title]')?.getAttribute('title') ?? '';
		return `${name} : ${cell.split(' : ').pop()}`;
	});
}

describe('Page analytique — mode projection (V298)', () => {
	it('un même numéro par élève dans la grille, la liste et la fenêtre « Voir »', async () => {
		stubFetch();
		// Tirage toujours à 0 : [Alice, Bob] devient [Bob, Alice] → Bob = 1, Alice = 2
		const random = vi.spyOn(Math, 'random').mockReturnValue(0);
		// Données de page partielles : seuls les champs lus par la page (même usage que les autres tests de page)
		await render(AnalyticsPage, { props: { data } } as never);
		await expect.element(page.getByRole('link', { name: 'Bob Dupont' })).toBeVisible();
		// V299 : le titre dit « Acquisition », comme le bouton qui y mène
		await expect
			.element(page.getByRole('heading', { level: 1, name: /^Acquisition — / }))
			.toBeVisible();

		await userEvent.click(page.getByRole('button', { name: 'Mode projection' }));

		expect(gridRows()).toEqual([`${G} 1 : À remédier`, `${G} 2 : Acquise`]);
		// L'export affiche les vrais noms : plus de bouton en projection
		expect(document.querySelector('a[href="/dashboard/teacher/competences/export"]')).toBeNull();
		// Liste « Choisir un Galopin » : passée au Galopin 1 (le choix par défaut, premier par
		// ordre alphabétique, dirait sinon qui est Alice)
		await expect.element(page.getByRole('combobox').first()).toHaveTextContent(`${G} 1`);

		await userEvent.click(page.getByRole('button', { name: 'Voir' }));
		await expect.element(page.getByRole('dialog')).toHaveTextContent(`${G} 1`);

		const titles = [...document.querySelectorAll('[title],[aria-label]')].flatMap((el) => [
			el.getAttribute('title') ?? '',
			el.getAttribute('aria-label') ?? ''
		]);
		expect(document.body.textContent).not.toMatch(/Alice|Bob/);
		expect(titles.filter((t) => /Alice|Bob/.test(t))).toEqual([]);

		// Nouvelle activation, nouveau tirage (aucun échange) : Alice = 1, Bob = 2
		await userEvent.keyboard('{Escape}');
		random.mockReturnValue(0.999);
		await userEvent.click(page.getByRole('button', { name: 'Afficher les noms' }));
		// Hors projection, la liste revient au choix d'avant (Alice, premier par défaut)
		await expect.element(page.getByRole('combobox').first()).toHaveTextContent('Alice Martin');
		await userEvent.click(page.getByRole('button', { name: 'Mode projection' }));
		expect(gridRows()).toEqual([`${G} 1 : Acquise`, `${G} 2 : À remédier`]);
	});
});
