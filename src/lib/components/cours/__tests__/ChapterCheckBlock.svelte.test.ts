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
import type { ChapterSeries, SeriesMastery } from '#lib/types/chapters.ts';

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
		templateIds: [],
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

	describe('maîtrise (PR 3)', () => {
		function block() {
			return buildCheckBlock([serie({ id: 'pc', notion: PROBA, notionPart: PROBA })]);
		}
		async function carte(mastery: SeriesMastery | 'unavailable' | undefined) {
			const props =
				mastery === undefined
					? { parts: block() }
					: { parts: block(), mastery: mastery === 'unavailable' ? mastery : { pc: mastery } };
			const { container } = await render(ChapterCheckBlock, props);
			return container;
		}

		it('pas commencée → grise, ronds vides (M1)', async () => {
			const c = await carte({ mastered: 0, total: 3, started: false });
			expect(c.querySelector('a')?.dataset.mastery).toBe('not-started');
			expect(c.querySelectorAll('[data-dot]').length).toBe(3);
			expect(c.querySelectorAll('[data-dot="full"]').length).toBe(0);
			expect(c.textContent).toContain('0 / 3');
		});

		it('commencée → orange, pleins d’abord (M1, M2)', async () => {
			const c = await carte({ mastered: 2, total: 3, started: true });
			expect(c.querySelector('a')?.dataset.mastery).toBe('started');
			const dots = [...c.querySelectorAll<HTMLElement>('[data-dot]')].map((d) => d.dataset.dot);
			expect(dots).toEqual(['full', 'full', 'empty']);
			expect(c.textContent).toContain('2 / 3');
		});

		it('10 modèles → encore des ronds (M4)', async () => {
			const c = await carte({ mastered: 4, total: 10, started: true });
			expect(c.querySelectorAll('[data-dot]').length).toBe(10);
			expect(c.querySelector('[data-bar]')).toBeNull();
		});

		it('tous réussis → verte', async () => {
			const c = await carte({ mastered: 3, total: 3, started: true });
			expect(c.querySelector('a')?.dataset.mastery).toBe('mastered');
		});

		it('plus de 10 modèles → une barre au lieu des ronds (M4, seuil baissé de 12 à 10)', async () => {
			const c = await carte({ mastered: 4, total: 11, started: true });
			expect(c.querySelectorAll('[data-dot]').length).toBe(0);
			// La barre est muette : « 4 / 11 » est lu juste à côté
			const bar = c.querySelector<HTMLElement>('[data-bar]');
			expect(bar?.getAttribute('aria-hidden')).toBe('true');
			expect(bar?.querySelector<HTMLElement>('span')?.style.width).toMatch(/^36\.36/);
			expect(c.textContent).toContain('4 / 11');
		});

		it('réponses illisibles → « Progression indisponible », cartes sans maîtrise (M5)', async () => {
			const c = await carte('unavailable');
			expect(c.textContent).toContain('Progression indisponible');
			expect(c.querySelector('a')?.dataset.mastery).toBeUndefined();
			expect(c.querySelectorAll('[data-dot]').length).toBe(0);
		});

		it('sans maîtrise fournie → ni ronds ni message', async () => {
			const c = await carte(undefined);
			expect(c.textContent).not.toContain('Progression indisponible');
			expect(c.querySelectorAll('[data-dot]').length).toBe(0);
		});
	});
});
