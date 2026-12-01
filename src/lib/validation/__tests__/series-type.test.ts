import { describe, expect, it } from 'vitest';
import { seriesTypeRank, suggestSeriesTitle, toSeriesType } from '../series-type';

describe('suggestSeriesTitle', () => {
	it('niveau · notion · type', () => {
		expect(suggestSeriesTitle('1ère Spé', 'Arbres pondérés', 'methods')).toBe(
			'1ère Spé · Arbres pondérés · Méthodes'
		);
	});

	it('saute la notion absente (bilan, plusieurs notions)', () => {
		expect(suggestSeriesTitle('1ère Spé', null, 'review')).toBe('1ère Spé · Bilan');
	});

	it('rien à proposer sans notion ni type', () => {
		expect(suggestSeriesTitle('1ère Spé', null, null)).toBeNull();
	});
});

describe('toSeriesType / seriesTypeRank', () => {
	it('une valeur inconnue ou absente devient null', () => {
		expect(toSeriesType('bilan')).toBeNull();
		expect(toSeriesType(null)).toBeNull();
		expect(toSeriesType('course')).toBe('course');
	});

	it('Cours d’abord, Bilan en dernier', () => {
		expect(seriesTypeRank('course')).toBeLessThan(seriesTypeRank('methods'));
		expect(seriesTypeRank('problems')).toBeLessThan(seriesTypeRank('review'));
	});
});
