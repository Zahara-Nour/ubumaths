/**
 * Tests — la ligne écrite par « Ajouter au cahier de texte » (mon-travail PR 3, point 4)
 */
import { describe, it, expect } from 'vitest';
import { citedWorksheets, isCitationOnly } from '../homework-citations';
import {
	assessmentLineContent,
	blocklyLineContent,
	exerciseLineContent,
	constructionLineContent,
	pythonExerciseLineContent,
	seriesLineContent,
	worksheetLineContent,
	worksheetReferenceLabel
} from '../worksheet-line';

const FICHE = '11111111-2222-4333-8444-555555555555';

describe('worksheetLineContent', () => {
	it('la fiche seule : une ligne qui ne fait que citer (« fait » automatique)', () => {
		const content = worksheetLineContent(FICHE, 'Dérivées 2');
		expect(content).toBe(`[[worksheet:${FICHE}|Dérivées 2]]`);
		expect(isCitationOnly(content)).toBe(true);
		expect(citedWorksheets(content)).toEqual([{ worksheetId: FICHE, numbers: null }]);
	});

	it('avec du texte en plus : une ligne mixte (l’élève coche)', () => {
		const content = worksheetLineContent(
			FICHE,
			'Dérivées 2',
			'Faire les ex. 1 à 3\n\n  Bien relire '
		);
		expect(content).toBe(`[[worksheet:${FICHE}|Dérivées 2]]\nFaire les ex. 1 à 3\nBien relire`);
		expect(isCitationOnly(content)).toBe(false);
		expect(citedWorksheets(content)).toEqual([{ worksheetId: FICHE, numbers: null }]);
	});

	it('un titre qui casserait la référence reste une référence', () => {
		const content = worksheetLineContent(FICHE, 'Suites [partie 1] | bilan');
		expect(citedWorksheets(content)).toEqual([{ worksheetId: FICHE, numbers: null }]);
		expect(isCitationOnly(content)).toBe(true);
	});

	it('un texte fait seulement d’espaces ne rend pas la ligne mixte', () => {
		expect(isCitationOnly(worksheetLineContent(FICHE, 'Fiche', '  \n \n'))).toBe(true);
	});
});

describe('worksheetReferenceLabel', () => {
	it('fiche sans titre : « Fiche »', () => {
		expect(worksheetReferenceLabel(null)).toBe('Fiche');
		expect(worksheetReferenceLabel('  [ ] ')).toBe('Fiche');
	});
});

describe('blocklyLineContent (mon-travail PR 4)', () => {
	const ID = 'ABCDEF12-3456-4789-8abc-def012345678';

	it('la référence seule : la ligne ne fait que citer', () => {
		const line = blocklyLineContent(ID, 'Table [de] 7 | bis');
		expect(line).toBe(`[[blockly_exercise:${ID.toLowerCase()}|Table de 7 bis]]`);
		expect(isCitationOnly(line)).toBe(true);
	});

	it('avec du texte en plus : ligne mixte ; sans titre : « Exercice Blocs »', () => {
		const line = blocklyLineContent(ID, '  ', '  puis l’adapter  \n\n');
		expect(line).toBe(`[[blockly_exercise:${ID.toLowerCase()}|Exercice Blocs]]\npuis l’adapter`);
		expect(isCitationOnly(line)).toBe(false);
	});
});

describe('assessmentLineContent (mon-travail PR 6)', () => {
	const ID = 'ABCDEF12-3456-4789-8abc-def012345678';

	it('la référence seule : la ligne ne fait que citer, titre nettoyé de [ ] |', () => {
		const line = assessmentLineContent(ID, 'Contrôle [n° 2] | bis');
		expect(line).toBe(`[[assessment:${ID.toLowerCase()}|Contrôle n° 2 bis]]`);
		expect(isCitationOnly(line)).toBe(true);
	});

	it('avec du texte en plus : ligne mixte ; sans titre : « Contrôle »', () => {
		const line = assessmentLineContent(ID, '  ', '  revoir les fiches  \n\n');
		expect(line).toBe(`[[assessment:${ID.toLowerCase()}|Contrôle]]\nrevoir les fiches`);
		expect(isCitationOnly(line)).toBe(false);
	});
});

describe('exerciseLineContent (mon-travail PR 8)', () => {
	const ID = 'ABCDEF12-3456-4789-8abc-def012345678';

	it('la référence seule : la ligne ne fait que citer, titre nettoyé de [ ] |', () => {
		const line = exerciseLineContent(ID, 'Fractions [2] | bis');
		expect(line).toBe(`[[exercise:${ID.toLowerCase()}|Fractions 2 bis]]`);
		expect(isCitationOnly(line)).toBe(true);
	});

	it('avec du texte en plus : ligne mixte ; sans titre : « Exercice »', () => {
		const line = exerciseLineContent(ID, null, ' questions 1 et 2 ');
		expect(line).toBe(`[[exercise:${ID.toLowerCase()}|Exercice]]\nquestions 1 et 2`);
		expect(isCitationOnly(line)).toBe(false);
	});
});

describe('pythonExerciseLineContent (mon-travail PR 9)', () => {
	const ID = 'ABCDEF12-3456-4789-8abc-def012345678';

	it('la référence seule : la ligne ne fait que citer, titre nettoyé de [ ] |', () => {
		const line = pythonExerciseLineContent(ID, 'Somme [carrés] | v2');
		expect(line).toBe(`[[python_exercise:${ID.toLowerCase()}|Somme carrés v2]]`);
		expect(isCitationOnly(line)).toBe(true);
	});

	it('avec du texte en plus : ligne mixte ; sans titre : « Exercice Python »', () => {
		const line = pythonExerciseLineContent(ID, '  ', 'jusqu’à la question 3');
		expect(line).toBe(
			`[[python_exercise:${ID.toLowerCase()}|Exercice Python]]\njusqu’à la question 3`
		);
		expect(isCitationOnly(line)).toBe(false);
	});
});

describe('seriesLineContent (mon-travail PR 10)', () => {
	const ID = 'ABCDEF12-3456-4789-8abc-def0123456aa';

	it('la référence seule : la ligne ne fait que citer, titre nettoyé de [ ] |', () => {
		const line = seriesLineContent(ID, 'Fractions [1] | rappel');
		expect(line).toBe(`[[series:${ID.toLowerCase()}|Fractions 1 rappel]]`);
		expect(isCitationOnly(line)).toBe(true);
	});

	it('avec du texte en plus : ligne mixte ; sans titre : « Série »', () => {
		const line = seriesLineContent(ID, '', 'jusqu’à tout réussir');
		expect(line).toBe(`[[series:${ID.toLowerCase()}|Série]]\njusqu’à tout réussir`);
		expect(isCitationOnly(line)).toBe(false);
	});
});

describe('constructionLineContent (mon-travail PR 11)', () => {
	const ID = 'ABCDEF12-3456-4789-8abc-def0123456cc';

	it('la référence seule, titre nettoyé de [ ] | ; la coche reste (non suivie)', () => {
		const line = constructionLineContent(ID, 'Médiatrice [1] | compas');
		expect(line).toBe(`[[construction:${ID.toLowerCase()}|Médiatrice 1 compas]]`);
		expect(isCitationOnly(line)).toBe(false);
	});

	it('avec du texte en plus ; sans titre : « Construction »', () => {
		expect(constructionLineContent(ID, '  ', 'étapes 1 à 3')).toBe(
			`[[construction:${ID.toLowerCase()}|Construction]]\nétapes 1 à 3`
		);
	});
});
