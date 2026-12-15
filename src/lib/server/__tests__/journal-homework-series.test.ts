/**
 * « Fait » d'une série citée par une ligne du cahier (mon-travail PR 10, Q43 A, Q44).
 */
import { describe, it, expect } from 'vitest';
import { seriesProgress } from '../journal-homework-series.ts';

const T1 = 'aaaaaaaa-aaaa-4aaa-8aaa-aaaaaaaaaaa1';
const T2 = 'aaaaaaaa-aaaa-4aaa-8aaa-aaaaaaaaaaa2';
const T3 = 'AAAAAAAA-AAAA-4AAA-8AAA-AAAAAAAAAAA3';

describe('seriesProgress', () => {
	it('chaque modèle réussi depuis la séance : fait, date = la plus récente des premières réussites', () => {
		const progress = seriesProgress(
			[T1, T2],
			[
				{ templateId: T1, createdAt: '2026-12-15T09:00:00.000Z' },
				{ templateId: T2, createdAt: '2026-12-15T10:00:00.000Z' },
				{ templateId: T1, createdAt: '2026-12-16T09:00:00.000Z' }
			],
			'2026-12-14'
		);
		expect(progress).toEqual({ mastered: 2, total: 2, doneAt: '2026-12-15T10:00:00.000Z' });
	});

	it('un modèle sans réponse juste : pas fait, l’avancement compte les autres', () => {
		expect(
			seriesProgress(
				[T1, T2],
				[{ templateId: T1, createdAt: '2026-12-15T09:00:00.000Z' }],
				'2026-12-14'
			)
		).toEqual({ mastered: 1, total: 2, doneAt: null });
	});

	it('une réponse juste d’avant la séance ne compte pas (jour de Paris)', () => {
		// 13/12 à 23 h 30 UTC = 14/12 à 0 h 30 à Paris : compte ; 13/12 à 22 h 30 UTC = 23 h 30 à Paris : non
		expect(
			seriesProgress(
				[T1, T2],
				[
					{ templateId: T1, createdAt: '2026-12-13T23:30:00.000Z' },
					{ templateId: T2, createdAt: '2026-12-13T22:30:00.000Z' }
				],
				'2026-12-14'
			)
		).toEqual({ mastered: 1, total: 2, doneAt: null });
	});

	it('un modèle présent deux fois compte une fois ; casse des id ignorée', () => {
		expect(
			seriesProgress(
				[T1, T1, T3],
				[
					{ templateId: T1.toUpperCase(), createdAt: '2026-12-14T09:00:00.000Z' },
					{ templateId: T3.toLowerCase(), createdAt: '2026-12-14T09:05:00.000Z' }
				],
				'2026-12-14'
			)
		).toEqual({ mastered: 2, total: 2, doneAt: '2026-12-14T09:05:00.000Z' });
	});

	it('une réponse à un modèle hors de la série est ignorée', () => {
		expect(
			seriesProgress(
				[T1],
				[{ templateId: T2, createdAt: '2026-12-14T09:00:00.000Z' }],
				'2026-12-14'
			)
		).toEqual({ mastered: 0, total: 1, doneAt: null });
	});
});
