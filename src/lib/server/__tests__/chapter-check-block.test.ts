import { describe, expect, it } from 'vitest';
import {
	buildCheckBlock,
	REVIEW_TITLE,
	SEVERAL_NOTIONS_TITLE,
	splitCheckSeries
} from '../chapter-check-block';
import type { ChapterSeries } from '#lib/types/chapters.ts';
import type { PlanSection } from '../chapter-plan';
import type { SeriesType } from '#lib/validation/series-type.ts';

// Données fictives : séries d'un chapitre de probabilités
function serie(
	id: string,
	seriesType: SeriesType | null,
	notion: { id: string; name: string } | null = null
): ChapterSeries {
	return {
		id,
		chapterId: 'chap',
		seriesId: `s-${id}`,
		form: 'flash',
		displayOrder: 0,
		sectionId: null,
		sectionOrder: 0,
		createdAt: '2026-12-01T00:00:00Z',
		publishedAt: '2026-12-01T00:00:00Z',
		sourceId: null,
		hidden: false,
		title: id,
		questionCount: 5,
		launchHref: '/automaths/test?x',
		seriesType,
		notion
	};
}

const ARBRES = { id: 'n-arbres', name: 'Arbres pondérés' };
const INDEP = { id: 'n-indep', name: 'Indépendance' };

describe('buildCheckBlock', () => {
	it('groupe par notion dans l’ordre d’apparition, types dans l’ordre Cours → Problèmes', () => {
		const groups = buildCheckBlock([
			serie('arbres-app', 'applications', ARBRES),
			serie('indep-cours', 'course', INDEP),
			serie('arbres-cours', 'course', ARBRES),
			serie('arbres-meth', 'methods', ARBRES)
		]);
		expect(groups.map((g) => g.title)).toEqual(['Arbres pondérés', 'Indépendance']);
		expect(groups[0].series.map((s) => s.id)).toEqual([
			'arbres-cours',
			'arbres-meth',
			'arbres-app'
		]);
	});

	it('une série typée sans notion va dans « Plusieurs notions », un bilan sans notion en dernier', () => {
		const groups = buildCheckBlock([
			serie('bilan', 'review'),
			serie('melange', 'applications'),
			serie('arbres-cours', 'course', ARBRES)
		]);
		expect(groups.map((g) => g.title)).toEqual([
			'Arbres pondérés',
			SEVERAL_NOTIONS_TITLE,
			REVIEW_TITLE
		]);
	});

	it('ignore une série sans type', () => {
		expect(buildCheckBlock([serie('libre', null, ARBRES)])).toEqual([]);
	});
});

describe('splitCheckSeries', () => {
	it('sort les séries typées du plan et retire une section devenue vide', () => {
		const plan: PlanSection[] = [
			{
				id: 'sec-1',
				title: 'Exercices',
				items: [
					{ kind: 'series', series: serie('libre', null) },
					{ kind: 'series', series: serie('arbres-cours', 'course', ARBRES) }
				]
			},
			{
				id: 'sec-2',
				title: 'Vérifier',
				items: [{ kind: 'series', series: serie('bilan', 'review') }]
			}
		];
		const { plan: rest, checkSeries } = splitCheckSeries(plan);
		expect(rest.map((s) => s.id)).toEqual(['sec-1']);
		expect(rest[0].items).toHaveLength(1);
		expect(checkSeries.map((s) => s.id)).toEqual(['arbres-cours', 'bilan']);
	});
});
