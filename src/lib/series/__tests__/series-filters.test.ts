/**
 * Filtres de la page « Mes séries » et filtre « contrôles d'une série » de la
 * page « Mes contrôles » (chantier `series-tuiles`).
 */
import { describe, expect, it } from 'vitest';
import {
	ALL_GRADES,
	evaluationsOfSeries,
	filterSeries,
	gradeShortLabel,
	seriesGradeOptions
} from '../series-filters.ts';

const LIST = [
	{ title: 'Tables de 7', grade: '6' },
	{ title: 'Équations du premier degré', grade: '4' },
	{ title: 'Tables de 8', grade: '5' },
	{ title: 'Suites', grade: '1_SPE' }
];

describe('filterSeries', () => {
	it('sans filtre : toutes les séries, dans leur ordre', () => {
		expect(filterSeries(LIST, { query: '', grade: ALL_GRADES })).toEqual(LIST);
	});

	it('recherche dans le titre sans casse ni accents, espaces ignorés', () => {
		expect(filterSeries(LIST, { query: '  EQUATION ', grade: ALL_GRADES })).toEqual([LIST[1]]);
		expect(filterSeries(LIST, { query: 'tables', grade: ALL_GRADES })).toEqual([LIST[0], LIST[2]]);
	});

	it('niveau, combiné à la recherche', () => {
		expect(filterSeries(LIST, { query: '', grade: '5' })).toEqual([LIST[2]]);
		expect(filterSeries(LIST, { query: 'tables', grade: '4' })).toEqual([]);
	});
});

describe('seriesGradeOptions', () => {
	it('« Tous les niveaux » puis les niveaux présents, dans l’ordre scolaire, sans doublon', () => {
		expect(seriesGradeOptions([...LIST, { title: 'x', grade: '6' }])).toEqual([
			{ value: ALL_GRADES, label: 'Tous les niveaux' },
			{ value: '6', label: '6ème' },
			{ value: '5', label: '5ème' },
			{ value: '4', label: '4ème' },
			{ value: '1_SPE', label: '1ère spécialité maths' }
		]);
	});

	it('niveau inconnu : gardé, à la fin, sous son code', () => {
		expect(seriesGradeOptions([{ title: 'x', grade: 'inconnu' }, LIST[0]])).toEqual([
			{ value: ALL_GRADES, label: 'Tous les niveaux' },
			{ value: '6', label: '6ème' },
			{ value: 'inconnu', label: 'inconnu' }
		]);
	});
});

describe('gradeShortLabel', () => {
	it('nom court du niveau ; code inconnu tel quel', () => {
		expect(gradeShortLabel('1_SPE')).toBe('1ère Spé');
		expect(gradeShortLabel('6')).toBe('6e');
		expect(gradeShortLabel('inconnu')).toBe('inconnu');
	});
});

describe('evaluationsOfSeries', () => {
	const ID = '11111111-1111-4111-8111-111111111111';
	const OTHER = '22222222-2222-4222-8222-222222222222';
	const EVALUATIONS = [
		{ id: 'e1', series: { id: ID, title: 'Tables de 7' } },
		{ id: 'e2', series: { id: OTHER, title: 'Suites' } },
		{ id: 'e3', series: { id: ID, title: 'Tables de 7' } }
	];

	it('sans paramètre : tout, sans série retenue', () => {
		expect(evaluationsOfSeries(EVALUATIONS, null)).toEqual({
			series: null,
			evaluations: EVALUATIONS
		});
	});

	it('?serie=<id> : les contrôles de cette série, et son titre', () => {
		expect(evaluationsOfSeries(EVALUATIONS, ID)).toEqual({
			series: { id: ID, title: 'Tables de 7' },
			evaluations: [EVALUATIONS[0], EVALUATIONS[2]]
		});
	});

	it('paramètre qui n’est pas un identifiant, ou série sans contrôle : ignoré, tout', () => {
		for (const param of ['pas-un-uuid', '33333333-3333-4333-8333-333333333333']) {
			expect(evaluationsOfSeries(EVALUATIONS, param)).toEqual({
				series: null,
				evaluations: EVALUATIONS
			});
		}
	});
});
