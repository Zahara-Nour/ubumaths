/**
 * Tableau des objectifs de la classe (objectifs-chapitre, étape 3, PR 2)
 * ======================================================================
 * État calculé pour un objectif qui a des modèles, case pour les autres ; le
 * pourcentage compte les verts et les cochés ; illisible = « – », jamais 0 %.
 */

import { describe, it, expect } from 'vitest';
import { page } from 'vitest/browser';
import { render } from 'vitest-browser-svelte';
import StudentProgressTable from '../StudentProgressTable.svelte';
import type { ChapterChecklistItem, ObjectiveMastery } from '#lib/types/chapters.ts';

// Données fictives
function item(id: string, order: number): ChapterChecklistItem {
	return {
		id,
		chapterId: 'ch',
		content: `Objectif ${id}`,
		description: null,
		groupName: null,
		practiceTemplateIds: [],
		testTemplateIds: [],
		displayOrder: order,
		sectionId: null,
		sectionOrder: order,
		createdAt: '2026-12-01T00:00:00Z',
		updatedAt: '2026-12-01T00:00:00Z',
		publishedAt: '2026-12-01T00:00:00Z',
		sourceId: null,
		hidden: false
	};
}
const CALCULE = item('calcule', 0);
const COCHE = item('coche', 1);
const STUDENTS = [
	{ id: 'e1', name: 'Alice Fictive' },
	{ id: 'e2', name: 'Bruno Fictif' }
];

async function show(mastery: ObjectiveMastery) {
	await render(StudentProgressTable, {
		students: STUDENTS,
		checklistItems: [CALCULE, COCHE],
		progress: [
			{
				studentId: 'e1',
				items: [
					// Vieille case cochée d'un objectif désormais calculé : ne compte plus
					{ ...CALCULE, isCompleted: true, completedAt: null },
					{ ...COCHE, isCompleted: true, completedAt: null }
				]
			}
		],
		mastery
	});
}
const row = (name: string) =>
	page.getByRole('row').filter({ hasText: name }).element().textContent?.replace(/\s+/g, ' ');

describe('StudentProgressTable', () => {
	it('montre l’état calculé, et compte les verts et les cochés', async () => {
		await show({
			computedIds: ['calcule'],
			byStudent: {
				e1: { calcule: { mastered: 2, total: 4, started: true } },
				e2: { calcule: { mastered: 4, total: 4, started: true } }
			},
			unavailable: false
		});
		await expect.element(page.getByText('50% global')).toBeVisible();
		expect(row('Alice Fictive')).toContain('2/4');
		expect(row('Alice Fictive')).toContain('50%');
		expect(row('Bruno Fictif')).toContain('4/4');
		expect(
			[...document.querySelectorAll('[data-mastery]')].map((e) => e.getAttribute('data-mastery'))
		).toEqual(['started', 'mastered']);
	});

	it('illisible : « – » et « Progression indisponible », jamais 0 %', async () => {
		await show({ computedIds: ['calcule'], byStudent: {}, unavailable: true });
		await expect
			.element(page.getByText('Progression indisponible', { exact: true }).first())
			.toBeVisible();
		await expect.element(page.getByText('– global')).toBeVisible();
		expect(row('Bruno Fictif')).not.toContain('0%');
		expect(document.querySelectorAll('[data-mastery]')).toHaveLength(0);
	});

	it('sans modèle nulle part : le tableau de cases', async () => {
		await show({ computedIds: [], byStudent: {}, unavailable: false });
		await expect.element(page.getByText('50% global')).toBeVisible();
		expect(row('Alice Fictive')).toContain('100%');
	});
});
