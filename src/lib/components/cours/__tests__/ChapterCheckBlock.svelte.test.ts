/**
 * Le bloc « Je vérifie que j'ai compris », vu par l'élève (bilan-chapitre, PR 2)
 * ==============================================================================
 *
 * Le rangement vient de `buildCheckBlock` : on asserte ici le RENDU — titres
 * de partie à partir de deux parties seulement (N4), groupes sous leur partie,
 * titre de la série en infobulle (L2).
 */

import { describe, it, expect } from 'vitest';
import { render } from 'vitest-browser-svelte';
import ChapterCheckBlock from '../ChapterCheckBlock.svelte';
import { buildCheckBlock } from '#lib/server/chapter-check-block.ts';
import type { ChapterSeries } from '#lib/types/chapters.ts';

// Données fictives
const PROBA = { id: 'n-proba', name: 'Probabilités conditionnelles' };
const VA = { id: 'n-va', name: 'Variables aléatoires' };

function serie(partiel: Partial<ChapterSeries> & { id: string }): ChapterSeries {
	return {
		chapterId: 'chap-1',
		seriesId: `s-${partiel.id}`,
		form: 'flash',
		displayOrder: 0,
		sectionId: null,
		sectionOrder: 0,
		createdAt: '2026-12-01T00:00:00Z',
		publishedAt: '2026-12-01T00:00:00Z',
		sourceId: null,
		hidden: false,
		title: partiel.id,
		questionCount: 5,
		launchHref: '/automaths/test?modeles=abc&mode=flash',
		seriesType: 'course',
		notion: null,
		notionPart: null,
		groupName: null,
		partName: null,
		...partiel
	};
}

function headings(container: HTMLElement, tag: string): string[] {
	return [...container.querySelectorAll(tag)].map((h) => h.textContent!.trim());
}

describe('ChapterCheckBlock', () => {
	it('deux parties : titres de partie (h3), groupes dessous (h4), bilan de partie à sa fin', async () => {
		const parts = buildCheckBlock([
			serie({
				id: 'pc',
				notion: PROBA,
				notionPart: PROBA,
				groupName: 'Probabilité conditionnelle'
			}),
			serie({
				id: '1ère Spé · Probabilités conditionnelles · Bilan',
				seriesType: 'review',
				notion: PROBA,
				notionPart: PROBA
			}),
			serie({ id: 'esp', notion: VA, notionPart: VA, groupName: 'Espérance' })
		]);
		const { container } = await render(ChapterCheckBlock, { parts });
		expect(headings(container, 'h3')).toEqual([
			'Probabilités conditionnelles',
			'Variables aléatoires'
		]);
		expect(headings(container, 'h4')).toEqual(['Probabilité conditionnelle', 'Bilan', 'Espérance']);
		const bilan = container.querySelector(
			'a[title="1ère Spé · Probabilités conditionnelles · Bilan"]'
		);
		expect(bilan?.textContent).toContain('Bilan');
	});

	it('une seule partie : pas de titre de partie, les groupes en h3', async () => {
		const parts = buildCheckBlock([
			serie({
				id: 'pc',
				notion: PROBA,
				notionPart: PROBA,
				groupName: 'Probabilité conditionnelle'
			}),
			serie({ id: 'arbres', notion: PROBA, notionPart: PROBA, groupName: 'Arbres pondérés' })
		]);
		const { container } = await render(ChapterCheckBlock, { parts });
		expect(headings(container, 'h3')).toEqual(['Probabilité conditionnelle', 'Arbres pondérés']);
		expect(headings(container, 'h4')).toEqual([]);
	});

	it('parties titrées puis séries sans partie : les groupes sans partie restent en h3', async () => {
		const parts = buildCheckBlock([
			serie({ id: 'pc', notion: PROBA, notionPart: PROBA }),
			serie({ id: 'esp', notion: VA, notionPart: VA }),
			serie({ id: 'python', groupName: 'Python' })
		]);
		const { container } = await render(ChapterCheckBlock, { parts });
		expect(headings(container, 'h3')).toEqual([
			'Probabilités conditionnelles',
			'Variables aléatoires',
			'Python'
		]);
	});
});
