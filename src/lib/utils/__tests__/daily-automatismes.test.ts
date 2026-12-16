/**
 * « Automatismes du jour » (chantier aujourd-hui, PR 2)
 * Règles validées par David les 2026-12-15 et 2026-12-16 : journal docs/wip/aujourd-hui-progress.md.
 */

import { describe, expect, it } from 'vitest';
import { resolveTestLaunch } from '#lib/utils/test-launch.ts';
import {
	automatismesGradeOf,
	dailyAutomatismesHref,
	dailyAutomatismesLine,
	dailySeed,
	DAILY_AUTOMATISMES_COUNT,
	pickDailyTemplates,
	type AutomatismeCandidate
} from '#lib/utils/daily-automatismes.ts';

const LEA = '11111111-1111-4111-8111-111111111111';
const TODAY = '2026-12-16';

/** `n` points, `perPoint` modèles par point ; identifiants uuid lisibles. */
function candidates(n: number, perPoint = 2): AutomatismeCandidate[] {
	const list: AutomatismeCandidate[] = [];
	for (let p = 0; p < n; p++) {
		for (let t = 0; t < perPoint; t++) {
			const suffix = `${String(p).padStart(6, '0')}${String(t).padStart(6, '0')}`;
			list.push({
				pointId: `00000000-0000-4000-8000-${String(p).padStart(12, '0')}`,
				templateId: `aaaaaaaa-0000-4000-8000-${suffix}`
			});
		}
	}
	return list;
}

function pointOf(templateId: string, list: AutomatismeCandidate[]): string | undefined {
	return list.find((c) => c.templateId === templateId)?.pointId;
}

describe('automatismesGradeOf', () => {
	it('élève de 1re spé : son niveau', () => {
		expect(automatismesGradeOf(['1_SPE'])).toBe('1_SPE');
	});

	it('élève hors 1re (2de, Tle, collège) ou sans classe : aucun', () => {
		expect(automatismesGradeOf(['2', 'T_SPE', '3'])).toBeNull();
		expect(automatismesGradeOf([])).toBeNull();
		expect(automatismesGradeOf([null])).toBeNull();
	});

	it('deux classes de 1re : toujours le même niveau, quel que soit l’ordre', () => {
		expect(automatismesGradeOf(['1_TECHNO', '1_SPE'])).toBe('1_SPE');
		expect(automatismesGradeOf(['1_SPE', '1_TECHNO'])).toBe('1_SPE');
	});

	it('une classe de 1re parmi d’autres : son niveau', () => {
		expect(automatismesGradeOf(['T_COMP', '1_GEN'])).toBe('1_GEN');
	});
});

describe('dailySeed', () => {
	it('la même toute la journée, une autre le lendemain ou pour un autre élève', () => {
		expect(dailySeed(LEA, TODAY)).toBe(dailySeed(LEA, TODAY));
		expect(dailySeed(LEA, '2026-12-17')).not.toBe(dailySeed(LEA, TODAY));
		expect(dailySeed('22222222-2222-4222-8222-222222222222', TODAY)).not.toBe(
			dailySeed(LEA, TODAY)
		);
	});

	it('reste une graine acceptée par un lien de série', () => {
		const seed = dailySeed(LEA, TODAY);
		expect(Number.isInteger(seed)).toBe(true);
		expect(seed).toBeGreaterThanOrEqual(0);
		expect(seed).toBeLessThanOrEqual(2 ** 31 - 1);
	});
});

describe('pickDailyTemplates', () => {
	it('5 modèles de 5 points différents', () => {
		const list = candidates(20);
		const picked = pickDailyTemplates(list, 42);
		expect(picked).toHaveLength(DAILY_AUTOMATISMES_COUNT);
		expect(new Set(picked.map((id) => pointOf(id, list))).size).toBe(DAILY_AUTOMATISMES_COUNT);
	});

	it('même graine : mêmes modèles, quel que soit l’ordre de lecture', () => {
		const list = candidates(20);
		expect(pickDailyTemplates([...list].reverse(), 42)).toEqual(pickDailyTemplates(list, 42));
	});

	it('une autre graine change la série', () => {
		const list = candidates(40);
		expect(pickDailyTemplates(list, 1)).not.toEqual(pickDailyTemplates(list, 2));
	});

	it('moins de 5 points : un modèle par point, pas plus', () => {
		const list = candidates(3, 4);
		const picked = pickDailyTemplates(list, 7);
		expect(picked).toHaveLength(3);
		expect(new Set(picked.map((id) => pointOf(id, list))).size).toBe(3);
	});

	it('un modèle rattaché à deux points ne sort pas deux fois', () => {
		const shared = 'bbbbbbbb-0000-4000-8000-000000000000';
		const list: AutomatismeCandidate[] = [
			{ pointId: '00000000-0000-4000-8000-000000000001', templateId: shared },
			{ pointId: '00000000-0000-4000-8000-000000000002', templateId: shared }
		];
		expect(pickDailyTemplates(list, 3)).toEqual([shared]);
	});

	it('aucun candidat : aucun modèle', () => {
		expect(pickDailyTemplates([], 42)).toEqual([]);
	});
});

describe('dailyAutomatismesHref', () => {
	it('lance la série en Saisie, avec la graine du jour, une question par modèle', () => {
		const ids = pickDailyTemplates(candidates(10), 99);
		const href = dailyAutomatismesHref(ids, 99);
		const url = new URL(href, 'https://exemple.test');
		expect(url.pathname).toBe('/automaths/test');
		expect(url.searchParams.get('depuis')).toBe('mon-travail');
		const launch = resolveTestLaunch(url.searchParams);
		expect(launch.kind).toBe('start');
		if (launch.kind !== 'start') return;
		expect(launch.mode).toBe('typing');
		expect(launch.seed).toBe(99);
		expect(launch.lines.map((line) => line.templateId)).toEqual(ids);
		expect(launch.lines.every((line) => line.quantity === 1)).toBe(true);
	});
});

describe('dailyAutomatismesLine', () => {
	const list = candidates(20);

	it('nominal : un lien vers la série du jour', () => {
		const href = dailyAutomatismesLine({
			studentId: LEA,
			today: TODAY,
			candidates: list,
			answeredToday: new Set()
		});
		expect(href).toContain('/automaths/test?');
	});

	it('recharger la page redonne la même série', () => {
		const input = {
			studentId: LEA,
			today: TODAY,
			candidates: list,
			answeredToday: new Set<string>()
		};
		expect(dailyAutomatismesLine(input)).toBe(dailyAutomatismesLine({ ...input }));
	});

	it('série du jour faite : plus de ligne', () => {
		const done = new Set(pickDailyTemplates(list, dailySeed(LEA, TODAY)));
		expect(
			dailyAutomatismesLine({ studentId: LEA, today: TODAY, candidates: list, answeredToday: done })
		).toBeNull();
	});

	it('série commencée seulement : la ligne reste', () => {
		const [first] = pickDailyTemplates(list, dailySeed(LEA, TODAY));
		expect(
			dailyAutomatismesLine({
				studentId: LEA,
				today: TODAY,
				candidates: list,
				answeredToday: new Set([first])
			})
		).not.toBeNull();
	});

	it('niveau sans modèle publié : pas de ligne', () => {
		expect(
			dailyAutomatismesLine({
				studentId: LEA,
				today: TODAY,
				candidates: [],
				answeredToday: new Set()
			})
		).toBeNull();
	});
});
