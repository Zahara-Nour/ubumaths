/**
 * Simulateur de moyennes (`/moyennes`) : les trois façons de calculer, l'effet d'une nouvelle
 * note et la note nécessaire (phase 0 validée le 2026-12-11, journal
 * `docs/archive/wip/simulateur-moyennes-progress.md`).
 */
import { describe, expect, it } from 'vitest';
import {
	averageLine,
	computeAverage,
	formatGrade,
	hasCoefficients,
	parseGradeRow,
	parseNumber,
	requiredScore,
	roundUpHundredth,
	type Grade
} from '../averages.ts';

// Constantes

/** L'exemple de la phase 0 : 4/10 et 30/40 */
const EXAMPLE: Grade[] = [
	{ score: 4, outOf: 10, coefficient: 1 },
	{ score: 30, outOf: 40, coefficient: 1 }
];

/** 4 notes sur 20 qui font 12 de moyenne (exemple de « gagner + 1 ») */
const TWELVE: Grade[] = [10, 12, 13, 13].map((score) => ({ score, outOf: 20, coefficient: 1 }));

describe('parseNumber', () => {
	it('lit la virgule française et le point', () => {
		expect(parseNumber('12,5')).toBe(12.5);
		expect(parseNumber('12.5')).toBe(12.5);
		expect(parseNumber(' 7 ')).toBe(7);
	});

	it('« -0 » est 0, sans signe', () => {
		expect(Object.is(parseNumber('-0'), 0)).toBe(true);
	});

	it('refuse le vide et ce qui n’est pas un nombre', () => {
		expect(parseNumber('')).toBeNull();
		expect(parseNumber('douze')).toBeNull();
		expect(parseNumber('1,2,3')).toBeNull();
		expect(parseNumber('12abc')).toBeNull();
	});
});

describe('parseGradeRow', () => {
	it('rend la note quand les trois cases sont justes', () => {
		expect(parseGradeRow({ score: '12,5', outOf: '20', coefficient: '2' })).toEqual({
			ok: true,
			grade: { score: 12.5, outOf: 20, coefficient: 2 }
		});
	});

	it('note pas encore tapée : ligne vide, sans erreur', () => {
		expect(parseGradeRow({ score: ' ', outOf: '20', coefficient: '1' })).toEqual({
			ok: false,
			empty: true
		});
	});

	it('coefficient vide : vaut 1', () => {
		expect(parseGradeRow({ score: '8', outOf: '10', coefficient: '' })).toEqual({
			ok: true,
			grade: { score: 8, outOf: 10, coefficient: 1 }
		});
	});

	it('refuse une note plus grande que le barème', () => {
		const result = parseGradeRow({ score: '23', outOf: '20', coefficient: '1' });
		expect(result).toEqual({
			ok: false,
			field: 'score',
			reason: 'La note dépasse le barème (20).'
		});
	});

	it('refuse une note négative', () => {
		const result = parseGradeRow({ score: '-1', outOf: '20', coefficient: '1' });
		expect(result.ok).toBe(false);
	});

	it('refuse un barème nul ou négatif', () => {
		expect(parseGradeRow({ score: '0', outOf: '0', coefficient: '1' })).toMatchObject({
			ok: false,
			field: 'outOf'
		});
		expect(parseGradeRow({ score: '0', outOf: '-5', coefficient: '1' })).toMatchObject({
			ok: false,
			field: 'outOf'
		});
	});

	it('accepte un coefficient 0, refuse un coefficient négatif', () => {
		expect(parseGradeRow({ score: '5', outOf: '20', coefficient: '0' }).ok).toBe(true);
		expect(parseGradeRow({ score: '5', outOf: '20', coefficient: '-1' })).toMatchObject({
			ok: false,
			field: 'coefficient'
		});
	});

	it('refuse une case qui n’est pas un nombre', () => {
		expect(parseGradeRow({ score: 'abc', outOf: '20', coefficient: '1' })).toMatchObject({
			ok: false,
			field: 'score'
		});
	});
});

describe('computeAverage', () => {
	it('méthode A, ramenées sur 20 : 4/10 et 30/40 donnent 11,5', () => {
		expect(computeAverage('scaled', EXAMPLE)).toBeCloseTo(11.5, 10);
	});

	it('méthode C, total des points : 4/10 et 30/40 donnent 13,6', () => {
		expect(computeAverage('points', EXAMPLE)).toBeCloseTo(13.6, 10);
	});

	it('méthode B, avec coefficients : un 8 de coefficient 3', () => {
		const grades: Grade[] = [
			{ score: 15, outOf: 20, coefficient: 1 },
			{ score: 14, outOf: 20, coefficient: 1 },
			{ score: 8, outOf: 20, coefficient: 3 }
		];
		expect(computeAverage('scaled', grades)).toBeCloseTo(37 / 3, 10);
		expect(computeAverage('weighted', grades)).toBeCloseTo(10.6, 10);
		// Tout sur 20 : le total des points pondéré se confond avec B
		expect(computeAverage('points', grades)).toBeCloseTo(10.6, 10);
	});

	it('méthode C pondérée : les points sont multipliés par le coefficient', () => {
		const grades: Grade[] = [
			{ score: 4, outOf: 10, coefficient: 2 },
			{ score: 30, outOf: 40, coefficient: 1 }
		];
		// (2×4 + 30) / (2×10 + 40) × 20
		expect(computeAverage('points', grades)).toBeCloseTo((38 / 60) * 20, 10);
	});

	it('aucune note : pas de moyenne', () => {
		expect(computeAverage('scaled', [])).toBeNull();
		expect(computeAverage('weighted', [])).toBeNull();
		expect(computeAverage('points', [])).toBeNull();
	});

	it('tous les coefficients à 0 : B et C n’ont pas de moyenne, A en a une', () => {
		const grades: Grade[] = [{ score: 10, outOf: 20, coefficient: 0 }];
		expect(computeAverage('weighted', grades)).toBeNull();
		expect(computeAverage('points', grades)).toBeNull();
		expect(computeAverage('scaled', grades)).toBe(10);
	});

	it('coefficient 0 : la note ne compte pas en B et C', () => {
		const grades: Grade[] = [
			{ score: 10, outOf: 20, coefficient: 1 },
			{ score: 0, outOf: 20, coefficient: 0 }
		];
		expect(computeAverage('weighted', grades)).toBe(10);
		expect(computeAverage('points', grades)).toBe(10);
		expect(computeAverage('scaled', grades)).toBe(5);
	});
});

describe('hasCoefficients', () => {
	it('dit si un coefficient diffère de 1', () => {
		expect(hasCoefficients(EXAMPLE)).toBe(false);
		expect(hasCoefficients([{ score: 1, outOf: 20, coefficient: 2 }])).toBe(true);
		expect(hasCoefficients([{ score: 1, outOf: 20, coefficient: 0 }])).toBe(true);
	});
});

describe('averageLine', () => {
	it('la moyenne avec la nouvelle note est affine : 0 et le barème aux deux bouts', () => {
		const line = averageLine('scaled', TWELVE, { outOf: 20, coefficient: 1 });
		expect(line?.at(0)).toBeCloseTo(48 / 5, 10);
		expect(line?.at(20)).toBeCloseTo(68 / 5, 10);
		expect(line?.at(10)).toBeCloseTo(58 / 5, 10);
	});

	it('sans aucune note : la moyenne est la nouvelle note ramenée sur 20', () => {
		const line = averageLine('points', [], { outOf: 10, coefficient: 1 });
		expect(line?.at(7)).toBeCloseTo(14, 10);
	});

	it('A ignore le coefficient de la nouvelle note, B le prend', () => {
		const next = { outOf: 20, coefficient: 3 };
		expect(averageLine('scaled', TWELVE, next)?.at(20)).toBeCloseTo(68 / 5, 10);
		expect(averageLine('weighted', TWELVE, next)?.at(20)).toBeCloseTo((48 + 60) / 7, 10);
	});

	it('nouvelle note de coefficient 0 : B et C ne bougent pas', () => {
		const line = averageLine('weighted', TWELVE, { outOf: 20, coefficient: 0 });
		expect(line?.at(0)).toBeCloseTo(12, 10);
		expect(line?.at(20)).toBeCloseTo(12, 10);
	});
});

describe('requiredScore', () => {
	it('gagner + 1 sur 4 notes à 12 de moyenne : il faut 17/20', () => {
		expect(requiredScore('scaled', TWELVE, { outOf: 20, coefficient: 1 }, 13)).toEqual({
			kind: 'needed',
			score: 17
		});
	});

	it('impossible en un seul devoir : rend la note qu’il faudrait', () => {
		expect(requiredScore('scaled', TWELVE, { outOf: 20, coefficient: 1 }, 16)).toEqual({
			kind: 'impossible',
			score: 32
		});
	});

	it('déjà acquis, même avec 0', () => {
		expect(requiredScore('scaled', TWELVE, { outOf: 20, coefficient: 1 }, 9)).toEqual({
			kind: 'reached'
		});
	});

	it('exactement 0 suffit : déjà acquis', () => {
		expect(requiredScore('scaled', TWELVE, { outOf: 20, coefficient: 1 }, 48 / 5)).toEqual({
			kind: 'reached'
		});
	});

	it('exactement le barème : atteignable', () => {
		expect(requiredScore('scaled', TWELVE, { outOf: 20, coefficient: 1 }, 68 / 5)).toEqual({
			kind: 'needed',
			score: 20
		});
	});

	it('coefficient 0 en B : la nouvelle note ne change rien', () => {
		expect(requiredScore('weighted', TWELVE, { outOf: 20, coefficient: 0 }, 13)).toEqual({
			kind: 'noEffect'
		});
	});

	it('suit le barème de la nouvelle note : sur 40 en total des points', () => {
		// 34 points sur 50 ; viser 15 : (34 + x) / 90 × 20 = 15 → x = 33,5
		const result = requiredScore('points', EXAMPLE, { outOf: 40, coefficient: 1 }, 15);
		expect(result.kind).toBe('needed');
		if (result.kind === 'needed') expect(result.score).toBeCloseTo(33.5, 10);
	});

	it('sans aucune note : la note visée, ramenée au barème', () => {
		const result = requiredScore('scaled', [], { outOf: 10, coefficient: 1 }, 14);
		expect(result.kind).toBe('needed');
		if (result.kind === 'needed') expect(result.score).toBeCloseTo(7, 10);
	});
});

describe('roundUpHundredth', () => {
	it('arrondit au centième par excès, pour que la note annoncée suffise', () => {
		expect(roundUpHundredth(16.661)).toBe(16.67);
		expect(roundUpHundredth(17)).toBe(17);
		// Le bruit des flottants ne fait pas monter d'un centième
		expect(roundUpHundredth(0.1 + 0.2)).toBe(0.3);
		// Presque 0 : 0, jamais -0
		expect(Object.is(roundUpHundredth(2e-9), 0)).toBe(true);
	});
});

describe('formatGrade', () => {
	it('écrit avec la virgule, au centième au plus', () => {
		expect(formatGrade(13.6)).toBe('13,6');
		expect(formatGrade(37 / 3)).toBe('12,33');
		expect(formatGrade(17)).toBe('17');
		expect(formatGrade(-0)).toBe('0');
	});
});
