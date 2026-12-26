import { describe, it, expect } from 'vitest';
import {
	assessmentWorksheetIds,
	citedWorksheetIds,
	stripAllWorksheetReferences,
	stripWorksheetReferences
} from '../assessment-subjects';
import { contentForReader, homeworkForReader } from '../references';

const A = '11111111-1111-4111-8111-111111111111';
const B = '22222222-2222-4222-8222-222222222222';
const C = '33333333-3333-4333-8333-333333333333';

describe('assessmentWorksheetIds — fiches citées dans un encadré Évaluation', () => {
	it('rend les fiches de l’encadré Évaluation, pas celles d’un encadré Exercices', () => {
		const content = [
			'> [!évaluation]',
			`> Sujets : [[worksheet:${A}|Sujet A]] et [[worksheet:${B}|Sujet B]]`,
			'',
			'> [!exercices]',
			`> [[worksheet:${C}|Fiche C]]`
		].join('\n');
		expect(assessmentWorksheetIds(content).sort()).toEqual([A, B]);
	});

	it('mot d’auteur sans accent, et sujet avec sélection d’exercices', () => {
		const content = `> [!evaluation]\n> [[worksheet:${A}#2,4|Sujet A — ex. 2 et 4]]`;
		expect(assessmentWorksheetIds(content)).toEqual([A]);
	});

	it('identifiant en majuscules : rendu en minuscules', () => {
		const content = `> [!évaluation]\n> [[worksheet:${A.toUpperCase()}|Sujet A]]`;
		expect(assessmentWorksheetIds(content)).toEqual([A]);
	});

	it('fiche citée hors de tout encadré : pas un sujet', () => {
		expect(assessmentWorksheetIds(`Voir [[worksheet:${A}|Fiche]]`)).toEqual([]);
	});

	it('une citation ordinaire n’est pas un encadré Évaluation', () => {
		expect(assessmentWorksheetIds(`> [[worksheet:${A}|Fiche]]`)).toEqual([]);
	});

	it('autre type de ressource dans l’encadré : ignoré', () => {
		const content = `> [!évaluation]\n> [[exercise:${A}|Exercice]]`;
		expect(assessmentWorksheetIds(content)).toEqual([]);
	});

	it('texte vide ou absent', () => {
		expect(assessmentWorksheetIds(null)).toEqual([]);
		expect(assessmentWorksheetIds('')).toEqual([]);
	});
});

describe('citedWorksheetIds', () => {
	it('toutes les fiches citées, sans doublon, en minuscules', () => {
		expect(
			citedWorksheetIds(
				`[[worksheet:${A}|A]] et [[exercise:${B}|B]]`,
				`[[worksheet:${A.toUpperCase()}#3|A ex. 3]]`,
				null
			)
		).toEqual([A]);
	});
});

describe('stripWorksheetReferences — ni lien, ni nom', () => {
	const content = `Contrôle : [[worksheet:${A}|Sujet A]] puis [[worksheet:${B}#1|Fiche B]]`;

	it('retire la référence cachée (et l’espace qui précède), garde les autres', () => {
		expect(stripWorksheetReferences(content, new Set([A]))).toBe(
			`Contrôle : puis [[worksheet:${B}#1|Fiche B]]`
		);
	});

	it('avec sélection, et identifiant en majuscules dans le texte', () => {
		const upper = `Voir [[worksheet:${A.toUpperCase()}#2,4|Sujet A]].`;
		expect(stripWorksheetReferences(upper, new Set([A]))).toBe('Voir.');
	});

	it('rien de caché : texte inchangé', () => {
		expect(stripWorksheetReferences(content, new Set())).toBe(content);
	});

	it('repli : toutes les fiches retirées', () => {
		expect(stripAllWorksheetReferences(content)).toBe('Contrôle : puis');
	});
});

describe('contentForReader / homeworkForReader avec un masque', () => {
	const hide = (text: string) => stripWorksheetReferences(text, new Set([A]));

	it('séance : sujet retiré, reste du texte gardé', () => {
		expect(contentForReader(`> [!évaluation]\n> Suites [[worksheet:${A}|Sujet A]]`, hide)).toBe(
			'> [!évaluation]\n> Suites'
		);
	});

	it('travail fait seulement du sujet caché : retiré', () => {
		const items = [
			{ id: '1', content: `[[worksheet:${A}|Sujet A]]` },
			{ id: '2', content: `Revoir [[worksheet:${A}|Sujet A]]` }
		];
		expect(homeworkForReader(items, hide)).toEqual([{ id: '2', content: 'Revoir' }]);
	});
});
