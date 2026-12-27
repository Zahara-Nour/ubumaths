/**
 * Points du programme d'un modèle : la carte ne montre que les points reliés ;
 * tout le programme du niveau ne s'ouvre qu'avec « Modifier les points ».
 */
import { afterEach, describe, expect, it, vi } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { formatGradeShort } from '#lib/utils/grades.ts';
import TemplatePointsCard from '../TemplatePointsCard.svelte';

function point(id: string, name: string) {
	return {
		id,
		code: id.toUpperCase(),
		name,
		display_order: 1,
		rubrique: null,
		archived_at: null,
		node_id: 'n',
		grade: '1_spe',
		subnotionName: null,
		subnotionArchived: false
	};
}

const grades = [
	{
		grade: '1_spe',
		tree: [
			{
				id: 'b1',
				name: 'Analyse',
				archived: false,
				notions: [
					{
						id: 'n1',
						name: 'Suites',
						archived: false,
						points: [point('p1', 'Suite arithmétique'), point('p2', 'Suite géométrique')]
					}
				]
			},
			{
				id: 'b2',
				name: 'Géométrie',
				archived: false,
				notions: [
					{ id: 'n2', name: 'Vecteurs', archived: false, points: [point('p3', 'Produit scalaire')] }
				]
			}
		]
	}
];

async function renderCard(linkedPointIds: string[], shown: unknown = grades) {
	return await render(TemplatePointsCard, {
		props: {
			templateId: 't1',
			linkedPointIds,
			grades: shown as never,
			otherTemplatesByPoint: { p1: ['Autre chapitre'] }
		}
	});
}

describe('TemplatePointsCard', () => {
	afterEach(() => vi.unstubAllGlobals());

	it('ne montre que les points reliés, sous leur branche et leur notion', async () => {
		const screen = await renderCard(['p1']);
		// La notion est repliée, avec le nombre de ses points reliés (pas du programme)
		const notion = screen.getByRole('button', { name: /Suites.*1 point$/ });
		await expect.element(notion).toHaveAttribute('aria-expanded', 'false');
		expect(screen.container.textContent).not.toContain('Suite arithmétique');
		await notion.click();
		await expect.element(screen.getByText('Suite arithmétique')).toBeVisible();
		await expect.element(screen.getByText('Aussi dans : Autre chapitre')).toBeVisible();
		const text = screen.container.textContent ?? '';
		expect(text).not.toContain('Suite géométrique');
		expect(text).not.toContain('Géométrie');
		expect(screen.container.querySelectorAll('[role="checkbox"]').length).toBe(0);
	});

	it('sans point relié : aucune branche du programme, mais le bouton pour en choisir', async () => {
		const screen = await renderCard([]);
		await expect.element(screen.getByRole('button', { name: 'Choisir les points' })).toBeVisible();
		expect(screen.container.textContent).not.toContain('Analyse');
	});

	it('« Modifier les points » ouvre tout le programme ; un point coché reste après « Terminer »', async () => {
		vi.stubGlobal(
			'fetch',
			vi.fn(async () => new Response('{"success":true}', { status: 201 }))
		);
		const screen = await renderCard(['p1']);
		await screen.getByRole('button', { name: 'Modifier les points' }).click();
		await screen.getByRole('button', { name: /Géométrie/ }).click();
		await screen.getByRole('button', { name: /Vecteurs/ }).click();
		await screen.getByRole('checkbox', { name: /Produit scalaire/ }).click();
		await screen.getByRole('button', { name: 'Terminer' }).click();
		await expect.element(screen.getByText('Produit scalaire')).toBeVisible();
		await screen.getByRole('button', { name: /Suites/ }).click();
		await expect.element(screen.getByText('Suite arithmétique')).toBeVisible();
		expect(screen.container.textContent).not.toContain('Suite géométrique');
	});

	it('modèle à deux niveaux, points reliés dans un seul : ce niveau est nommé, l’autre absent', async () => {
		const second = {
			grade: '2',
			tree: [
				{
					id: 'b3',
					name: 'Statistiques',
					archived: false,
					notions: [
						{ id: 'n3', name: 'Moyenne', archived: false, points: [point('p4', 'Moyenne')] }
					]
				}
			]
		};
		const screen = await renderCard(['p1'], [{ ...grades[0], grade: '1_SPE' }, second]);
		await expect
			.element(screen.getByText(formatGradeShort('1_SPE'), { exact: true }))
			.toBeVisible();
		await expect
			.element(screen.getByText(formatGradeShort('2'), { exact: true }))
			.not.toBeInTheDocument();
		expect(screen.container.textContent).not.toContain('Statistiques');
	});

	it('refus de l’API reçu après « Terminer » : le point quitte la liste', async () => {
		let answer: (r: Response) => void = () => {};
		vi.stubGlobal(
			'fetch',
			vi.fn(() => new Promise<Response>((resolve) => (answer = resolve)))
		);
		const screen = await renderCard([]);
		await screen.getByRole('button', { name: 'Choisir les points' }).click();
		await screen.getByRole('button', { name: /Géométrie/ }).click();
		await screen.getByRole('button', { name: /Vecteurs/ }).click();
		await screen.getByRole('checkbox', { name: /Produit scalaire/ }).click();
		await screen.getByRole('button', { name: 'Terminer' }).click();
		await expect.element(screen.getByText('Produit scalaire')).toBeVisible();
		answer(new Response('{"error":"Refus"}', { status: 500 }));
		await expect.element(screen.getByText('Produit scalaire')).not.toBeInTheDocument();
		await expect.element(screen.getByText('Aucun point relié.')).toBeVisible();
	});
});
