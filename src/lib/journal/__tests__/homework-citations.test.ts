import { describe, it, expect } from 'vitest';
import {
	citedAssessments,
	citedBlocklyExercises,
	citedExercises,
	citedConstructions,
	citedPythonExercises,
	citedSeries,
	citedWorksheets,
	isCitationOnly
} from '../homework-citations.ts';

const F1 = '11111111-1111-4111-8111-111111111111';
const F2 = '22222222-2222-4222-8222-222222222222';
const P1 = '33333333-3333-4333-8333-333333333333';
const S1 = '44444444-4444-4444-8444-444444444444';
const B1 = '55555555-5555-4555-8555-55555555555A';
const B2 = '66666666-6666-4666-8666-666666666666';

const controle = (id: string) => `[[assessment:${id}|Contrôle ${id.slice(0, 2)}]]`;
const blocs = (id: string) => `[[blockly_exercise:${id}|Blocs ${id.slice(0, 2)}]]`;

const fiche = (id: string, selection = '') =>
	`[[worksheet:${id}${selection}|Fiche ${id.slice(0, 2)}]]`;

describe('citedWorksheets', () => {
	it('rend chaque fiche citée, sans sélection = toute la fiche', () => {
		expect(citedWorksheets(`À faire : ${fiche(F1)}`)).toEqual([{ worksheetId: F1, numbers: null }]);
	});

	it('rend les numéros désignés, triés', () => {
		expect(citedWorksheets(fiche(F1, '#5-6,3'))).toEqual([{ worksheetId: F1, numbers: [3, 5, 6] }]);
	});

	it('réunit les sélections d’une même fiche citée deux fois', () => {
		expect(citedWorksheets(`${fiche(F1, '#3')} puis ${fiche(F1, '#5')}`)).toEqual([
			{ worksheetId: F1, numbers: [3, 5] }
		]);
	});

	it('une citation sans sélection l’emporte : toute la fiche', () => {
		expect(citedWorksheets(`${fiche(F1, '#3')} et ${fiche(F1)}`)).toEqual([
			{ worksheetId: F1, numbers: null }
		]);
	});

	it('plusieurs fiches, dans l’ordre du texte ; identifiants en minuscules', () => {
		expect(citedWorksheets(`${fiche(F2.toUpperCase())} ${fiche(F1)}`)).toEqual([
			{ worksheetId: F2, numbers: null },
			{ worksheetId: F1, numbers: null }
		]);
	});

	it('ignore les autres références', () => {
		expect(citedWorksheets(`[[series:${S1}|Série]] [[point:${P1}|Point]]`)).toEqual([]);
	});
});

describe('isCitationOnly (points 4, 5, 8)', () => {
	it('une fiche seule', () => {
		expect(isCitationOnly(fiche(F1))).toBe(true);
	});

	it('une fiche avec sa sélection, ponctuation et pastille de programme', () => {
		expect(isCitationOnly(`- ${fiche(F1, '#3')} ; [[point:${P1}|Dériver]].`)).toBe(true);
	});

	it('deux fiches', () => {
		expect(isCitationOnly(`${fiche(F1)}, ${fiche(F2)}`)).toBe(true);
	});

	it('« Finir » + la fiche : ligne mixte (point 8)', () => {
		expect(isCitationOnly(`Finir ${fiche(F1)}`)).toBe(false);
	});

	it('fiche + exercices du manuel : ligne mixte (point 5)', () => {
		expect(isCitationOnly(`${fiche(F1)} + exercices 12 et 13 p. 45`)).toBe(false);
	});

	it('un numéro seul compte comme du texte', () => {
		expect(isCitationOnly(`${fiche(F1)} 12`)).toBe(false);
	});

	it('une autre ressource citée : pas de « fait » automatique', () => {
		expect(isCitationOnly(`${fiche(F1)} [[document:${S1}|Document]]`)).toBe(false);
	});

	it('texte libre ou vide : non', () => {
		expect(isCitationOnly('Exercices 12 et 13 p. 45')).toBe(false);
		expect(isCitationOnly('')).toBe(false);
		expect(isCitationOnly(`[[point:${P1}|Dériver]]`)).toBe(false);
	});

	it('une formule compte comme du texte', () => {
		expect(isCitationOnly(`${fiche(F1)} $x^2$`)).toBe(false);
	});

	it('un exercice Blocs seul, ou avec une fiche : automatique (PR 4, point 2)', () => {
		expect(isCitationOnly(blocs(B1))).toBe(true);
		expect(isCitationOnly(`${blocs(B1)}, ${fiche(F1)}`)).toBe(true);
	});

	it('un exercice Blocs + du texte : ligne mixte (PR 4, point 3)', () => {
		expect(isCitationOnly(`Faire ${blocs(B1)} puis l’adapter pour la table de 9`)).toBe(false);
	});
});

describe('citedBlocklyExercises', () => {
	it('rend chaque exercice Blocs cité, une fois, en minuscules, dans l’ordre du texte', () => {
		expect(citedBlocklyExercises(`${blocs(B2)} et ${blocs(B1)}, puis ${blocs(B2)}`)).toEqual([
			B2,
			B1.toLowerCase()
		]);
	});

	it('ignore les fiches et les autres références ; texte vide : rien', () => {
		expect(citedBlocklyExercises(`${fiche(F1)} [[series:${S1}|Série]]`)).toEqual([]);
		expect(citedBlocklyExercises(null)).toEqual([]);
	});
});

describe('contrôles cités (mon-travail PR 6)', () => {
	const C1 = '77777777-7777-4777-8777-77777777777A';
	const C2 = '88888888-8888-4888-8888-888888888888';

	it('un contrôle seul, ou avec une fiche et un exercice Blocs : la ligne ne fait que citer', () => {
		expect(isCitationOnly(controle(C1))).toBe(true);
		expect(isCitationOnly(`${controle(C1)}, ${fiche(F1)}, ${blocs(B1)}`)).toBe(true);
	});

	it('un contrôle + du texte : ligne mixte', () => {
		expect(isCitationOnly(`Réviser pour ${controle(C1)}`)).toBe(false);
	});

	it('un document cité n’est pas suivi : la ligne n’est pas automatique', () => {
		expect(isCitationOnly(`${controle(C1)} [[document:${S1}|Document]]`)).toBe(false);
	});

	it('citedAssessments : une fois chacun, en minuscules, dans l’ordre du texte', () => {
		expect(citedAssessments(`${controle(C2)} puis ${controle(C1)} et ${controle(C2)}`)).toEqual([
			C2,
			C1.toLowerCase()
		]);
	});

	it('citedAssessments ignore les fiches et les autres références ; texte vide : rien', () => {
		expect(citedAssessments(`${fiche(F1)} [[series:${S1}|Série]]`)).toEqual([]);
		expect(citedAssessments(null)).toEqual([]);
	});
});

describe('exercices cités (mon-travail PR 8)', () => {
	const E1 = '99999999-9999-4999-8999-99999999999A';
	const E2 = 'aaaaaaaa-aaaa-4aaa-8aaa-aaaaaaaaaaaa';
	const exercice = (id: string) => `[[exercise:${id}|Exercice ${id.slice(0, 2)}]]`;

	it('un exercice seul, ou avec une fiche, un exercice Blocs et un contrôle : la ligne ne fait que citer (Q34)', () => {
		expect(isCitationOnly(exercice(E1))).toBe(true);
		expect(isCitationOnly(`${exercice(E1)}, ${fiche(F1)}, ${blocs(B1)}, ${controle(E2)}`)).toBe(
			true
		);
	});

	it('un exercice + du texte : ligne mixte, l’élève coche (Q34)', () => {
		expect(isCitationOnly(`${exercice(E1)} questions 1 et 2`)).toBe(false);
	});

	it('citedExercises : une fois chacun, en minuscules, dans l’ordre du texte', () => {
		expect(citedExercises(`${exercice(E2)} puis ${exercice(E1)} et ${exercice(E2)}`)).toEqual([
			E2,
			E1.toLowerCase()
		]);
	});

	it('citedExercises ignore fiches, Blocs, exercices de fiche ; texte vide : rien', () => {
		expect(
			citedExercises(`${fiche(F1)} ${blocs(B1)} [[worksheet_exercise:${S1}|Exercice 3]]`)
		).toEqual([]);
		expect(citedExercises(undefined)).toEqual([]);
	});
});

describe('exercices Python cités (mon-travail PR 9)', () => {
	const P1 = '77777777-7777-4777-8777-77777777777B';
	const P2 = '88888888-8888-4888-8888-888888888888';
	const python = (id: string) => `[[python_exercise:${id}|Python ${id.slice(0, 2)}]]`;

	it('un exercice Python seul, ou avec une fiche et un exercice Blocs : la ligne ne fait que citer (Q39)', () => {
		expect(isCitationOnly(python(P1))).toBe(true);
		expect(isCitationOnly(`${python(P1)}, ${fiche(F1)}, ${blocs(B1)}`)).toBe(true);
	});

	it('un exercice Python + du texte : ligne mixte, l’élève coche', () => {
		expect(isCitationOnly(`${python(P1)} questions 1 et 2`)).toBe(false);
	});

	it('citedPythonExercises : une fois chacun, en minuscules, dans l’ordre ; ignore les autres types', () => {
		expect(citedPythonExercises(`${python(P2)} puis ${python(P1)} et ${python(P2)}`)).toEqual([
			P2,
			P1.toLowerCase()
		]);
		expect(citedPythonExercises(`${fiche(F1)} ${blocs(B1)}`)).toEqual([]);
		expect(citedPythonExercises(null)).toEqual([]);
	});
});

describe('séries citées (mon-travail PR 10)', () => {
	const S2 = '99999999-9999-4999-8999-99999999999C';
	const serie = (id: string) => `[[series:${id}|Série ${id.slice(0, 2)}]]`;

	it('une série seule, ou avec une fiche et un exercice Python : la ligne ne fait que citer (Q43)', () => {
		expect(isCitationOnly(serie(S1))).toBe(true);
		expect(isCitationOnly(`${serie(S1)}, ${fiche(F1)}`)).toBe(true);
	});

	it('une série + du texte : ligne mixte, l’élève coche', () => {
		expect(isCitationOnly(`${serie(S1)} à refaire deux fois`)).toBe(false);
	});

	it('citedSeries : une fois chacune, en minuscules, dans l’ordre ; ignore les autres types', () => {
		expect(citedSeries(`${serie(S2)} puis ${serie(S1)} et ${serie(S2)}`)).toEqual([
			S2.toLowerCase(),
			S1
		]);
		expect(citedSeries(`${fiche(F1)} ${blocs(B1)}`)).toEqual([]);
		expect(citedSeries(null)).toEqual([]);
	});
});

describe('constructions citées (mon-travail PR 11)', () => {
	const C1 = '99999999-9999-4999-8999-99999999999B';
	const C2 = 'aaaaaaaa-aaaa-4aaa-8aaa-aaaaaaaaaaaa';
	const construction = (id: string) => `[[construction:${id}|Construction ${id.slice(0, 2)}]]`;

	it('une construction n’est pas un contenu suivi : la ligne garde la coche, même seule', () => {
		expect(isCitationOnly(construction(C1))).toBe(false);
		expect(isCitationOnly(`${construction(C1)}, ${fiche(F1)}`)).toBe(false);
	});

	it('citedConstructions : une fois chacune, en minuscules, dans l’ordre ; ignore les autres types', () => {
		expect(
			citedConstructions(`${construction(C2)} puis ${construction(C1)} et ${construction(C2)}`)
		).toEqual([C2, C1.toLowerCase()]);
		expect(citedConstructions(`${fiche(F1)} ${blocs(B1)}`)).toEqual([]);
		expect(citedConstructions(null)).toEqual([]);
	});
});
