/**
 * Le tableau du prof du bloc « Je vérifie que j'ai compris » (bilan-chapitre, PR 4)
 * ================================================================================
 *
 * On asserte le RENDU : partie, groupe et type abrégé en en-tête (titre complet
 * en infobulle, T2), couleur et « 4/6 » par case (T3), élèves au vert en bas
 * (T4), « Aucun élève » (L2), « Progression indisponible » (X1).
 */

import { describe, it, expect } from 'vitest';
import { render } from 'vitest-browser-svelte';
import ChapterCheckTable from '../ChapterCheckTable.svelte';
import type { CheckTable } from '#lib/types/chapters.ts';

// Données fictives
function table(partial: Partial<CheckTable> = {}): CheckTable {
	return {
		groups: [
			{
				key: 'g1',
				partTitle: 'Probabilités conditionnelles',
				title: 'Arbres pondérés',
				columns: [
					{ id: 'c1', title: '1ère Spé · Arbres pondérés · Cours', seriesType: 'course' },
					{
						id: 'c2',
						title: '1ère Spé · Arbres pondérés · Applications',
						seriesType: 'applications'
					}
				]
			},
			{
				key: 'g2',
				partTitle: 'Variables aléatoires',
				title: 'Espérance',
				columns: [{ id: 'c3', title: '1ère Spé · Espérance · Cours', seriesType: 'course' }]
			}
		],
		rows: [
			{
				studentId: 'e1',
				name: 'Alice Fictive',
				cells: {
					c1: { mastered: 6, total: 6, started: true },
					c2: { mastered: 4, total: 6, started: true },
					c3: { mastered: 0, total: 5, started: false }
				}
			},
			{
				studentId: 'e2',
				name: 'Bob Fictif',
				cells: {
					c1: { mastered: 6, total: 6, started: true },
					c2: { mastered: 0, total: 6, started: false },
					c3: { mastered: 0, total: 5, started: false }
				}
			}
		],
		unavailable: false,
		...partial
	};
}

describe('ChapterCheckTable', () => {
	it('en-tête : partie, groupe, type abrégé avec le titre de la série en infobulle', async () => {
		const { container } = await render(ChapterCheckTable, { table: table() });
		const text = container.querySelector('thead')?.textContent ?? '';
		expect(text).toContain('Probabilités conditionnelles');
		expect(text).toContain('Variables aléatoires');
		expect(text).toContain('Arbres pondérés');
		const typeCells = [...container.querySelectorAll('thead tr:last-child th[title]')];
		expect(typeCells.map((th) => th.getAttribute('title'))).toEqual([
			'1ère Spé · Arbres pondérés · Cours',
			'1ère Spé · Arbres pondérés · Applications',
			'1ère Spé · Espérance · Cours'
		]);
		expect(typeCells.map((th) => th.querySelector('[aria-hidden]')?.textContent)).toEqual([
			'C',
			'A',
			'C'
		]);
	});

	it('une case par élève et par série : couleur et « 4/6 »', async () => {
		const { container } = await render(ChapterCheckTable, { table: table() });
		const alice = container.querySelectorAll('tbody tr')[0];
		expect(alice.querySelector('th')?.textContent?.trim()).toBe('Alice Fictive');
		const cells = [...alice.querySelectorAll('[data-mastery]')];
		expect(cells.map((c) => c.getAttribute('data-mastery'))).toEqual([
			'mastered',
			'started',
			'not-started'
		]);
		expect(cells[1].textContent).toContain('4/6');
	});

	it('dernière ligne : élèves au vert par série', async () => {
		const { container } = await render(ChapterCheckTable, { table: table() });
		const counts = [...container.querySelectorAll('tfoot [data-mastered-count]')].map((td) =>
			td.textContent?.trim()
		);
		expect(counts).toEqual(['2/2', '0/2', '0/2']);
	});

	it('une seule partie affichée → pas de ligne de partie', async () => {
		const t = table();
		const { container } = await render(ChapterCheckTable, {
			table: { ...t, groups: t.groups.map((g) => ({ ...g, partTitle: null })) }
		});
		expect(container.querySelectorAll('thead tr')).toHaveLength(2);
	});

	it('aucun élève → « Aucun élève dans cette classe. » (L2)', async () => {
		const { container } = await render(ChapterCheckTable, { table: table({ rows: [] }) });
		expect(container.textContent).toContain('Aucun élève dans cette classe.');
		expect(container.querySelector('table')).toBeNull();
	});

	it('réponses illisibles → cases sans couleur, « Progression indisponible » (X1)', async () => {
		const { container } = await render(ChapterCheckTable, {
			table: table({
				unavailable: true,
				rows: [{ studentId: 'e1', name: 'Alice Fictive', cells: null }]
			})
		});
		expect(container.textContent).toContain('Progression indisponible');
		expect(container.querySelectorAll('[data-mastery]')).toHaveLength(0);
		expect(container.querySelector('tfoot [data-mastered-count]')?.textContent?.trim()).toBe('');
	});
});

describe('ChapterCheckTable — case sans maîtrise', () => {
	it('série sans modèle lisible → « Aucun modèle », pas « Progression indisponible »', async () => {
		const { container } = await render(ChapterCheckTable, {
			table: table({
				rows: [
					{
						studentId: 'e1',
						name: 'Alice Fictive',
						cells: {
							c1: { mastered: 0, total: 0, started: false },
							c2: { mastered: 0, total: 6, started: false },
							c3: { mastered: 0, total: 5, started: false }
						}
					}
				]
			})
		});
		const first = container.querySelector('tbody td');
		expect(first?.querySelector('.sr-only')?.textContent).toBe('Aucun modèle');
		expect(container.textContent).not.toContain('Progression indisponible');
	});
});
