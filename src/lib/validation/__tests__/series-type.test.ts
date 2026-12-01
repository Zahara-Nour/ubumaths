import { describe, expect, it } from 'vitest';
import {
	placementKey,
	placementNameSchema,
	seriesTypeRank,
	suggestSeriesTitle,
	toSeriesType
} from '../series-type';

describe('suggestSeriesTitle', () => {
	it('niveau · notion · type', () => {
		expect(suggestSeriesTitle('1ère Spé', { notionName: 'Arbres pondérés', type: 'methods' })).toBe(
			'1ère Spé · Arbres pondérés · Méthodes'
		);
	});

	it('N5 : le nom de groupe passe avant la notion', () => {
		expect(
			suggestSeriesTitle('1ère Spé', {
				groupName: 'Arbres pondérés et probabilités totales',
				notionName: 'Probabilités conditionnelles',
				type: 'applications'
			})
		).toBe('1ère Spé · Arbres pondérés et probabilités totales · Applications');
	});

	it('N5 : un bilan prend la partie, pas le groupe', () => {
		expect(
			suggestSeriesTitle('1ère Spé', {
				groupName: 'Arbres',
				partName: 'Variables aléatoires',
				type: 'review'
			})
		).toBe('1ère Spé · Variables aléatoires · Bilan');
	});

	it('N5 : un bilan sans partie prend la notion (niveau notion) de la série', () => {
		expect(
			suggestSeriesTitle('1ère Spé', {
				notionName: 'espérance',
				notionPartName: 'Variables aléatoires',
				type: 'review'
			})
		).toBe('1ère Spé · Variables aléatoires · Bilan');
	});

	it('saute la notion absente (bilan, plusieurs notions)', () => {
		expect(suggestSeriesTitle('1ère Spé', { type: 'review' })).toBe('1ère Spé · Bilan');
	});

	it('rien à proposer sans notion, groupe ni type', () => {
		expect(suggestSeriesTitle('1ère Spé', {})).toBeNull();
	});
});

describe('placementNameSchema', () => {
	it('retire les espaces en trop, vide → null', () => {
		expect(placementNameSchema.parse('  Arbres   pondérés ')).toBe('Arbres pondérés');
		expect(placementNameSchema.parse('   ')).toBeNull();
		expect(placementNameSchema.parse('')).toBeNull();
		expect(placementNameSchema.parse(null)).toBeNull();
		expect(placementNameSchema.parse(undefined)).toBeUndefined();
	});

	it('80 caractères au plus, comptés après nettoyage', () => {
		expect(placementNameSchema.safeParse('x'.repeat(80)).success).toBe(true);
		expect(placementNameSchema.safeParse(` ${'x'.repeat(80)} `).success).toBe(true);
		expect(placementNameSchema.safeParse('x'.repeat(81)).success).toBe(false);
	});
});

describe('placementKey', () => {
	it('L1 : même nom à la casse ou aux espaces près', () => {
		expect(placementKey(' Arbres  Pondérés')).toBe(placementKey('arbres pondérés'));
		expect(placementKey('Arbres')).not.toBe(placementKey('Arbre'));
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
