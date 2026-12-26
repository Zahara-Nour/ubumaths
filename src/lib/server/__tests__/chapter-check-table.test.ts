/**
 * Tableau du prof du bloc « Je vérifie que j'ai compris » (bilan-chapitre, PR 4)
 * ==============================================================================
 *
 * Phase 0 validée par David le 2026-12-01 : une ligne par élève actif (ordre
 * alphabétique), une colonne par série PUBLIÉE du bloc, dans l'ordre du bloc de
 * l'élève ; la case porte la maîtrise de l'élève ; réponses illisibles → cases
 * sans maîtrise (X1) ; aucune série publiée → pas de tableau (L1).
 */

import { describe, expect, it } from 'vitest';
import {
	buildCheckTable,
	checkTableGroups,
	loadCheckTable,
	publishedCheckSeries
} from '../chapter-check-table';
import { buildCheckBlock } from '../chapter-check-block';
import { templateMastery } from '../series-mastery';
import type { ChapterSection, ChapterSeries } from '#lib/types/chapters.ts';
import type { SeriesType } from '#lib/validation/series-type.ts';

// Données fictives
const NOW = new Date('2026-12-01T12:00:00Z');
const PROBA = { id: 'n-proba', name: 'Probabilités conditionnelles' };
const VA = { id: 'n-va', name: 'Variables aléatoires' };
const T1 = '11111111-1111-4111-8111-111111111111';
const T2 = '22222222-2222-4222-8222-222222222222';

// Functions
function serie(
	id: string,
	seriesType: SeriesType | null,
	extra: Partial<ChapterSeries> = {}
): ChapterSeries {
	return {
		id,
		chapterId: 'chap',
		seriesId: `s-${id}`,
		form: 'flash',
		displayOrder: 0,
		sectionId: null,
		sectionOrder: 0,
		createdAt: '2026-11-01T00:00:00Z',
		publishedAt: '2026-11-01T00:00:00Z',
		sourceId: null,
		hidden: false,
		title: `titre ${id}`,
		questionCount: 5,
		launchHref: '/automaths/test?x',
		seriesType,
		notion: PROBA,
		notionPart: PROBA,
		groupName: null,
		partName: null,
		templateIds: [],
		...extra
	};
}

function section(id: string, displayOrder: number): ChapterSection {
	return {
		id,
		chapterId: 'chap',
		sourceId: null,
		hidden: false,
		title: id,
		displayOrder,
		createdAt: '2026-11-01T00:00:00Z',
		updatedAt: '2026-11-01T00:00:00Z'
	};
}

describe('publishedCheckSeries', () => {
	it('garde les séries typées publiées, sans les non publiées, masquées, programmées ni sans type', () => {
		const series = [
			serie('publiee', 'course'),
			serie('preparee', 'methods', { publishedAt: null }),
			serie('programmee', 'applications', { publishedAt: '2026-12-02T08:00:00Z' }),
			serie('masquee', 'problems', { hidden: true }),
			serie('sans-type', null)
		];
		expect(publishedCheckSeries(series, [], NOW).map((s) => s.id)).toEqual(['publiee']);
	});

	it("suit l'ordre du plan de l'élève (sections, puis rang dans la section)", () => {
		const series = [
			serie('b', 'course', { sectionId: 'sec-2', sectionOrder: 0 }),
			serie('a', 'course', { sectionId: 'sec-1', sectionOrder: 1 }),
			serie('c', 'course', { sectionId: null, sectionOrder: 0 })
		];
		const sections = [section('sec-2', 2), section('sec-1', 1)];
		expect(publishedCheckSeries(series, sections, NOW).map((s) => s.id)).toEqual(['a', 'b', 'c']);
	});
});

describe('checkTableGroups', () => {
	it("colonnes groupe par groupe, dans l'ordre du bloc, partie au-dessus", () => {
		const series = [
			serie('proba-appli', 'applications'),
			serie('proba-cours', 'course'),
			serie('va-cours', 'course', { notion: VA, notionPart: VA }),
			serie('proba-bilan', 'review')
		];
		const groups = checkTableGroups(buildCheckBlock(series));
		expect(
			groups.map((g) => `${g.partTitle} > ${g.title} : ${g.columns.map((c) => c.id).join(' ')}`)
		).toEqual([
			'Probabilités conditionnelles > Probabilités conditionnelles : proba-cours proba-appli',
			'Probabilités conditionnelles > Bilan : proba-bilan',
			'Variables aléatoires > Variables aléatoires : va-cours'
		]);
		expect(groups[0].columns[0]).toEqual({
			id: 'proba-cours',
			title: 'titre proba-cours',
			seriesType: 'course'
		});
	});
});

describe('buildCheckTable', () => {
	const series = [serie('cours', 'course', { templateIds: [T1, T2] })];

	it('une ligne par élève, ordre alphabétique (accents et casse ignorés), maîtrise par case', () => {
		const mastery = new Map([
			[
				'e-zoe',
				templateMastery([
					{ templateId: T1, createdAt: '2026-11-29T09:00:00Z', success: true },
					{ templateId: T1, createdAt: '2026-11-30T09:00:00Z', success: true }
				])
			],
			['e-eloise', templateMastery([])]
		]);
		const table = buildCheckTable(
			series,
			[
				{ id: 'e-zoe', name: 'Zoé Martin' },
				{ id: 'e-eloise', name: 'éloïse Durand' }
			],
			mastery
		);
		expect(table.unavailable).toBe(false);
		expect(table.rows.map((r) => r.name)).toEqual(['éloïse Durand', 'Zoé Martin']);
		expect(table.rows[1].cells).toEqual({ cours: { mastered: 1, total: 2, started: true } });
		expect(table.rows[0].cells).toEqual({ cours: { mastered: 0, total: 2, started: false } });
	});

	it('réponses illisibles → cases sans maîtrise, tableau marqué indisponible (X1)', () => {
		const table = buildCheckTable(series, [{ id: 'e-zoe', name: 'Zoé Martin' }], null);
		expect(table.unavailable).toBe(true);
		expect(table.rows[0].cells).toBeNull();
		expect(table.groups).toHaveLength(1);
	});
});

describe('loadCheckTable', () => {
	it('aucune série publiée dans le bloc → pas de tableau, aucune lecture (L1)', async () => {
		let reads = 0;
		const supabase = {
			from: () => {
				reads++;
				throw new Error('ne doit pas lire');
			}
		};
		const table = await loadCheckTable(
			// @ts-expect-error -- client réduit
			supabase,
			{
				series: [serie('preparee', 'course', { publishedAt: null }), serie('libre', null)],
				sections: [],
				students: [{ id: 'e-zoe', name: 'Zoé Martin' }],
				now: NOW
			}
		);
		expect(table).toBeNull();
		expect(reads).toBe(0);
	});
});
