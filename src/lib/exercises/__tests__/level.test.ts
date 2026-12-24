import { describe, it, expect } from 'vitest';
import { displayedGrades, levelFromRow, levelProblem, type ExerciseLevel } from '../level.ts';

const level = (fields: Partial<ExerciseLevel>): ExerciseLevel => ({
	basis: 'nodes',
	computed: [],
	extra: [],
	unlinkedNodeIds: [],
	...fields
});

describe('levelFromRow', () => {
	it('lit une ligne de la vue, niveaux inconnus écartés', () => {
		expect(
			levelFromRow({
				basis: 'points',
				computed_grades: ['1_SPE', '1re'],
				extra_grades: ['T_EXP'],
				unlinked_node_ids: [],
				off_programme: false
			})
		).toEqual({
			basis: 'points',
			computed: ['1_SPE'],
			extra: ['T_EXP'],
			unlinkedNodeIds: [],
			offProgramme: false
		});
	});

	it('une base inconnue ou absente devient null', () => {
		expect(
			levelFromRow({
				basis: null,
				computed_grades: null,
				extra_grades: null,
				unlinked_node_ids: null,
				off_programme: null
			})
		).toEqual({
			basis: null,
			computed: [],
			extra: [],
			unlinkedNodeIds: [],
			offProgramme: false
		});
	});
});

describe('displayedGrades', () => {
	it('le niveau calculé, puis « possible aussi en… », dans l’ordre des niveaux, sans doublon', () => {
		expect(
			displayedGrades(level({ computed: ['T_SPE', '1_SPE'], extra: ['2', '1_SPE'] }), ['3'])
		).toEqual(['2', '1_SPE', 'T_SPE']);
	});

	it('sans niveau calculé ni exception : les niveaux cochés à la main', () => {
		expect(displayedGrades(level({}), ['1_SPE', 'xx'])).toEqual(['1_SPE']);
	});

	it('sans niveau lu (ancienne lecture) : les niveaux cochés', () => {
		expect(displayedGrades(undefined, ['2'])).toEqual(['2']);
		expect(displayedGrades(null, null)).toEqual([]);
	});

	it('« possible aussi en… » s’ajoute aux niveaux cochés quand il n’y a pas de niveau calculé', () => {
		expect(displayedGrades(level({ extra: ['T_EXP'] }), ['2'])).toEqual(['2', 'T_EXP']);
		expect(displayedGrades(level({ extra: ['T_EXP'] }), [])).toEqual(['T_EXP']);
	});
});

describe('hors programme', () => {
	it('les niveaux choisis à la main seulement, jamais ceux cochés autrefois', () => {
		expect(displayedGrades(level({ offProgramme: true, extra: ['T_SPE'] }), ['2'])).toEqual([
			'T_SPE'
		]);
	});

	it('rien à signaler, même sans niveau calculé', () => {
		expect(levelProblem(level({ offProgramme: true, basis: null }))).toBeNull();
	});
});

describe('levelProblem', () => {
	it('un nœud sans point : hors programme ou pas encore relié', () => {
		expect(levelProblem(level({ unlinkedNodeIds: ['n1'] }))).toBe('unlinked');
	});

	it('des nœuds sans niveau commun', () => {
		expect(levelProblem(level({ basis: 'nodes' }))).toBe('no_common');
	});

	it('ni point ni nœud', () => {
		expect(levelProblem(level({ basis: null }))).toBe('no_basis');
	});

	it('un niveau calculé : rien à signaler', () => {
		expect(levelProblem(level({ computed: ['2'] }))).toBeNull();
	});
});
