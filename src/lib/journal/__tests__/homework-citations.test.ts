import { describe, it, expect } from 'vitest';
import { citedWorksheets, isCitationOnly } from '../homework-citations.ts';

const F1 = '11111111-1111-4111-8111-111111111111';
const F2 = '22222222-2222-4222-8222-222222222222';
const P1 = '33333333-3333-4333-8333-333333333333';
const S1 = '44444444-4444-4444-8444-444444444444';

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
		expect(isCitationOnly(`${fiche(F1)} [[series:${S1}|Série]]`)).toBe(false);
	});

	it('texte libre ou vide : non', () => {
		expect(isCitationOnly('Exercices 12 et 13 p. 45')).toBe(false);
		expect(isCitationOnly('')).toBe(false);
		expect(isCitationOnly(`[[point:${P1}|Dériver]]`)).toBe(false);
	});

	it('une formule compte comme du texte', () => {
		expect(isCitationOnly(`${fiche(F1)} $x^2$`)).toBe(false);
	});
});
