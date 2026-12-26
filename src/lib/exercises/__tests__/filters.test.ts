/**
 * Filtres de la banque d'exercices dans l'adresse (ADR 0058 point 9, PR 5) : une valeur
 * invalide est ignorée, la page s'affiche sans ce filtre.
 */
import { describe, it, expect } from 'vitest';
import {
	EMPTY_EXERCISE_FILTERS,
	examCentresOf,
	examYearsOf,
	hasActiveExerciseFilters,
	parseExerciseFilters,
	searchNodes,
	withKnownClass,
	writeExerciseFilters,
	type ExerciseFilterState
} from '../filters.ts';
import type { TreeNode } from '#lib/questions/classification-tree.ts';

const ID1 = '11111111-1111-4111-8111-111111111111';
const ID2 = '22222222-2222-4222-8222-222222222222';

function parse(query: string) {
	return parseExerciseFilters(new URLSearchParams(query));
}

describe('parseExerciseFilters', () => {
	it('adresse vide : aucun filtre', () => {
		expect(parse('')).toEqual(EMPTY_EXERCISE_FILTERS);
	});

	it('retire le caractère nul, que la base refuse', () => {
		const state = parse(`search=%00a&tags=b%00,%00&source=${ID1}&centre=As%00ie`);
		expect(state).toMatchObject({ search: 'a', tags: ['b'], centre: 'Asie' });
	});

	it('lit chaque filtre', () => {
		expect(
			parse(
				`search=+exponentielle+&category=technique&format=mcq&tags=python,tableur` +
					`&nodes=${ID1},${ID2}&themes=${ID1}&level=2&new_only=1&source=${ID2}` +
					`&year=2025&centre=Métropole&correction=without&non_rangees=1&not_given_to=${ID1}`
			)
		).toEqual({
			search: 'exponentielle',
			category: 'technique',
			format: 'mcq',
			tags: ['python', 'tableur'],
			nodeIds: [ID1, ID2],
			themeIds: [ID1],
			level: '2',
			newOnly: true,
			sourceType: ID2,
			year: 2025,
			centre: 'Métropole',
			correction: 'without',
			unranked: true,
			notGivenTo: ID1
		});
	});

	it('ignore les valeurs invalides', () => {
		expect(
			parse(
				'category=mission&format=dessin&nodes=pas-un-uuid&themes=x&level=CE7' +
					'&source=abc&year=20x5&correction=peut-etre&non_rangees=oui&not_given_to=1A'
			)
		).toEqual(EMPTY_EXERCISE_FILTERS);
	});

	it('garde les UUID valides d’une liste mêlée, sans doublon', () => {
		expect(parse(`nodes=${ID1},faux,${ID1},${ID2}`).nodeIds).toEqual([ID1, ID2]);
	});

	it('ancienne catégorie « automatisme » → technique', () => {
		expect(parse('category=automatisme').category).toBe('technique');
	});

	it('ancienne adresse `grades` → premier niveau connu', () => {
		expect(parse('grades=CE7,2,1_SPE').level).toBe('2');
		expect(parse('grades=1_SPE&level=3').level).toBe('3');
	});

	it('année et centre seulement sous un type de source', () => {
		expect(parse('year=2025&centre=Asie')).toMatchObject({ year: null, centre: '' });
		expect(parse('source=none&year=2025')).toMatchObject({ year: null });
		expect(parse(`source=${ID1}&year=2025&centre=Asie`)).toMatchObject({
			year: 2025,
			centre: 'Asie'
		});
	});

	it('« Sans niveau » et « Sans source »', () => {
		expect(parse('level=none&source=none')).toMatchObject({ level: 'none', sourceType: 'none' });
	});

	it('« nouveau à ce niveau » seulement avec un vrai niveau', () => {
		expect(parse('new_only=1').newOnly).toBe(false);
		expect(parse('level=none&new_only=1').newOnly).toBe(false);
	});

	it('borne les listes et les textes', () => {
		const many = Array.from({ length: 30 }, (_, i) => `t${i}`).join(',');
		expect(parse(`tags=${many}`).tags).toHaveLength(20);
		expect(parse(`search=${'a'.repeat(500)}`).search).toHaveLength(200);
	});
});

describe('writeExerciseFilters', () => {
	it('aller-retour : relire l’adresse redonne les mêmes filtres', () => {
		const state: ExerciseFilterState = {
			...EMPTY_EXERCISE_FILTERS,
			search: 'suite',
			format: 'true_false',
			nodeIds: [ID1],
			themeIds: [ID1, ID2],
			level: 'T_SPE',
			newOnly: true,
			sourceType: ID2,
			year: 2024,
			centre: 'Asie',
			correction: 'with',
			notGivenTo: ID2
		};
		const params = new URLSearchParams();
		writeExerciseFilters(params, state);
		expect(parseExerciseFilters(params)).toEqual(state);
	});

	it('n’écrit que les filtres actifs et garde les autres paramètres', () => {
		const params = new URLSearchParams('page=3&grades=2&category=technique');
		writeExerciseFilters(params, { ...EMPTY_EXERCISE_FILTERS, level: '2' });
		expect(params.toString()).toBe('page=3&level=2');
	});
});

describe('hasActiveExerciseFilters', () => {
	it('la recherche par mots seule ne compte pas', () => {
		expect(hasActiveExerciseFilters({ ...EMPTY_EXERCISE_FILTERS, search: 'x' })).toBe(false);
		expect(hasActiveExerciseFilters({ ...EMPTY_EXERCISE_FILTERS, unranked: true })).toBe(true);
	});
});

describe('withKnownClass', () => {
	const classes = [{ id: ID1, name: '1re A' }];
	it('garde une classe proposée, retire une classe inconnue ou inactive', () => {
		const known = { ...EMPTY_EXERCISE_FILTERS, notGivenTo: ID1 };
		expect(withKnownClass(known, classes)).toEqual(known);
		expect(withKnownClass({ ...known, notGivenTo: ID2 }, classes).notGivenTo).toBeNull();
	});
});

describe('années et centres des sujets', () => {
	const papers = [
		{ sourceTypeId: 'bac', year: 2024, centre: 'Asie' },
		{ sourceTypeId: 'bac', year: 2025, centre: 'Métropole' },
		{ sourceTypeId: 'bac', year: 2025, centre: 'métropole' },
		{ sourceTypeId: 'bac', year: 2025, centre: null },
		{ sourceTypeId: 'brevet', year: 2023, centre: 'Polynésie' }
	];

	it('années du type, la plus récente d’abord', () => {
		expect(examYearsOf(papers, 'bac')).toEqual([2025, 2024]);
	});

	it('centres du type (et de l’année), sans doublon de casse', () => {
		expect(examCentresOf(papers, 'bac', null)).toEqual(['Asie', 'Métropole']);
		expect(examCentresOf(papers, 'bac', 2025)).toEqual(['Métropole']);
	});
});

describe('searchNodes', () => {
	const node = (
		id: string,
		name: string,
		parent_id: string | null,
		kind: TreeNode['kind']
	): TreeNode => ({ id, name, parent_id, kind, position: 0, translations: {} });
	const nodes = [
		node('b', 'Analyse', null, 'branch'),
		node('n1', 'Fonction exponentielle', 'b', 'notion'),
		node('n2', 'Équations', 'b', 'notion'),
		node('s1', 'Équations avec exponentielle', 'n2', 'subnotion')
	];

	it('sans accents ni majuscules, chemin compris, le début du nom d’abord', () => {
		// Aucun nom ne commence par le texte : ordre des chemins (É se range avec E)
		expect(searchNodes(nodes, 'EXPONENTIELLE')).toEqual([
			{ id: 's1', path: 'Analyse › Équations › Équations avec exponentielle' },
			{ id: 'n1', path: 'Analyse › Fonction exponentielle' }
		]);
		expect(searchNodes(nodes, 'equa')[0].id).toBe('n2');
	});

	it('tous les mots tapés ; rien tapé, rien proposé', () => {
		expect(searchNodes(nodes, 'equations expo').map((s) => s.id)).toEqual(['s1']);
		expect(searchNodes(nodes, '  ')).toEqual([]);
	});
});
