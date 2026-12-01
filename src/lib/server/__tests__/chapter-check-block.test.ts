import { describe, expect, it } from 'vitest';
import {
	buildCheckBlock,
	PART_REVIEW_TITLE,
	REVIEW_TITLE,
	SEVERAL_NOTIONS_TITLE,
	splitCheckSeries
} from '../chapter-check-block';
import type { ChapterSeries, CheckPart } from '#lib/types/chapters.ts';
import type { PlanSection } from '../chapter-plan';
import type { SeriesType } from '#lib/validation/series-type.ts';

// Types
type Node = { id: string; name: string };
type Placement = {
	notion?: Node | null;
	notionPart?: Node | null;
	groupName?: string | null;
	partName?: string | null;
};

// Données fictives : séries d'un chapitre de probabilités
const PROBA = { id: 'n-proba', name: 'Probabilités conditionnelles' };
const VA = { id: 'n-va', name: 'Variables aléatoires' };
const INDEP = { id: 'n-indep', name: 'indépendance' };
const ESPERANCE = { id: 'n-esp', name: 'espérance' };

// Functions
function serie(
	id: string,
	seriesType: SeriesType | null,
	placement: Placement = {}
): ChapterSeries {
	const notion = placement.notion ?? null;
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
		notion,
		// Par défaut, la notion est elle-même du niveau notion
		notionPart: placement.notionPart !== undefined ? placement.notionPart : notion,
		groupName: placement.groupName ?? null,
		partName: placement.partName ?? null,
		templateIds: []
	};
}

/** Lecture compacte : `partie > groupe : ids` */
function describeBlock(parts: CheckPart[]): string[] {
	return parts.flatMap((part) =>
		part.groups.map(
			(group) =>
				`${part.title ?? '-'} > ${group.title} : ${group.series.map((s) => s.id).join(' ')}`
		)
	);
}

describe('buildCheckBlock', () => {
	it('une seule partie : groupes par notion dans l’ordre d’apparition, types Cours → Problèmes, sans titre de partie (N4)', () => {
		const parts = buildCheckBlock([
			serie('indep-app', 'applications', { notion: INDEP, notionPart: PROBA }),
			serie('proba-cours', 'course', { notion: PROBA }),
			serie('indep-cours', 'course', { notion: INDEP, notionPart: PROBA }),
			serie('indep-meth', 'methods', { notion: INDEP, notionPart: PROBA })
		]);
		expect(describeBlock(parts)).toEqual([
			'- > indépendance : indep-cours indep-meth indep-app',
			'- > Probabilités conditionnelles : proba-cours'
		]);
	});

	it('N1 : le nom de groupe passe avant la notion ; L1 : à la casse et aux espaces près', () => {
		const parts = buildCheckBlock([
			serie('pc-cours', 'course', { notion: PROBA, groupName: 'Probabilité conditionnelle' }),
			serie('arbres-app', 'applications', { notion: PROBA, groupName: 'Arbres pondérés' }),
			serie('arbres-cours', 'course', { notion: PROBA, groupName: ' arbres  pondérés' })
		]);
		expect(describeBlock(parts)).toEqual([
			'- > Probabilité conditionnelle : pc-cours',
			'- > Arbres pondérés : arbres-cours arbres-app'
		]);
	});

	it('N2–N4 : deux parties titrées, bilan de partie à sa fin, bilan du chapitre tout au bout', () => {
		const parts = buildCheckBlock([
			serie('bilan-chap', 'review'),
			serie('esp-cours', 'course', { notion: ESPERANCE, notionPart: VA }),
			serie('bilan-va', 'review', { notion: VA }),
			serie('pc-cours', 'course', { notion: PROBA, groupName: 'Probabilité conditionnelle' }),
			serie('bilan-proba', 'review', { partName: 'Probabilités conditionnelles' }),
			serie('esp-app', 'applications', { notion: ESPERANCE, notionPart: VA })
		]);
		expect(describeBlock(parts)).toEqual([
			`Variables aléatoires > espérance : esp-cours esp-app`,
			`Variables aléatoires > ${PART_REVIEW_TITLE} : bilan-va`,
			`Probabilités conditionnelles > Probabilité conditionnelle : pc-cours`,
			`Probabilités conditionnelles > ${PART_REVIEW_TITLE} : bilan-proba`,
			`- > ${REVIEW_TITLE} : bilan-chap`
		]);
	});

	it('N2 : la partie écrite passe avant la notion, et L1 vaut aussi pour les parties', () => {
		const parts = buildCheckBlock([
			serie('a', 'course', { notion: ESPERANCE, notionPart: VA, partName: 'Loi et espérance' }),
			serie('b', 'course', { notion: PROBA, partName: 'loi et  ESPÉRANCE' }),
			serie('c', 'course', { notion: PROBA })
		]);
		expect(parts.map((p) => p.title)).toEqual(['Loi et espérance', 'Probabilités conditionnelles']);
	});

	it('N3 : séries sans partie après les parties, « Plusieurs notions » en dernier avant le bilan du chapitre', () => {
		const parts = buildCheckBlock([
			serie('melange', 'applications'),
			serie('bilan-chap', 'review'),
			serie('python', 'algorithms', { groupName: 'Python', notion: null }),
			serie('esp', 'course', { notion: ESPERANCE, notionPart: VA }),
			serie('pc', 'course', { notion: PROBA })
		]);
		expect(describeBlock(parts)).toEqual([
			'Variables aléatoires > espérance : esp',
			'Probabilités conditionnelles > Probabilités conditionnelles : pc',
			'- > Python : python',
			`- > ${SEVERAL_NOTIONS_TITLE} : melange`,
			`- > ${REVIEW_TITLE} : bilan-chap`
		]);
	});

	it('une notion de niveau branche (sans notion au-dessus) ne fait pas de partie', () => {
		const parts = buildCheckBlock([
			serie('b', 'course', { notion: { id: 'br', name: 'Probabilités' }, notionPart: null })
		]);
		expect(describeBlock(parts)).toEqual(['- > Probabilités : b']);
	});

	it('L2 : deux bilans dans une partie, deux tuiles dans le même groupe', () => {
		const parts = buildCheckBlock([
			serie('b1', 'review', { notion: PROBA }),
			serie('b2', 'review', { notion: PROBA })
		]);
		expect(describeBlock(parts)).toEqual([`- > ${PART_REVIEW_TITLE} : b1 b2`]);
	});

	it('ignore une série sans type', () => {
		expect(buildCheckBlock([serie('libre', null, { notion: PROBA })])).toEqual([]);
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
					{ kind: 'series', series: serie('arbres-cours', 'course', { notion: PROBA }) }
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
