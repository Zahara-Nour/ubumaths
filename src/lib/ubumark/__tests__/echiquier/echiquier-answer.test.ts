/**
 * Échiquier à construire — juge (outil n° 67, chantier `outil-echiquier`)
 */

import { describe, it, expect } from 'vitest';
import {
	ECHIQUIER_INCOMPLET,
	ECHIQUIER_ILLISIBLE,
	echiquierAnswerVerdict,
	ecrireTableau,
	expectedEchiquierAnswer,
	lireReponseEchiquier,
	TABLEAU_VIDE,
	tableauVide
} from '../../utils/echiquier-answer';
import { parseEchiquierContent } from '../../parser/echiquier-parser';

const spec = parseEchiquierContent(
	[
		'lignes: prix unitaire ; masse totale ; prix total',
		'colonnes: pommes',
		'cases: 3 €/kg ; 5 kg ; ?',
		'autres lignes: durée',
		'construire: oui'
	].join('\n')
).spec!;
const ATTENDU = expectedEchiquierAnswer(spec);

const verdict = (lignes: string[], colonnes: string[], cases: string[][]) =>
	echiquierAnswerVerdict(ecrireTableau({ lignes, colonnes, cases }), ATTENDU);

describe('echiquierAnswerVerdict', () => {
	it('le tableau de l’auteur est juste', () => {
		expect(echiquierAnswerVerdict(ATTENDU, ATTENDU).juste).toBe(true);
	});

	it('ordre des lignes indifférent, majuscules et espaces ignorés', () => {
		const v = verdict(
			['Prix total', 'prix  unitaire', 'masse totale'],
			['Pommes'],
			[['?'], ['3 €/kg'], ['5 kg']]
		);
		expect(v.juste).toBe(true);
	});

	it('une ligne en trop : nommée, marquée', () => {
		const v = verdict(
			['prix unitaire', 'masse totale', 'prix total', 'durée'],
			['pommes'],
			[['3 €/kg'], ['5 kg'], ['?'], ['']]
		);
		expect(v.juste).toBe(false);
		expect(v.message).toBe('La ligne « durée » ne sert pas.');
		expect(v.lignesFausses).toEqual([3]);
	});

	it('une ligne manquante et une colonne en trop', () => {
		const v = verdict(
			['prix unitaire', 'prix total'],
			['pommes', 'oranges'],
			[
				['3 €/kg', ''],
				['?', '']
			]
		);
		expect(v.message).toBe(
			'La colonne « oranges » ne sert pas. Il manque la ligne « masse totale ».'
		);
		expect(v.colonnesFausses).toEqual([1]);
	});

	it('un en-tête choisi deux fois : le second en trop', () => {
		const v = verdict(
			['prix unitaire', 'prix unitaire', 'masse totale', 'prix total'],
			['pommes'],
			[['3 €/kg'], [''], ['5 kg'], ['?']]
		);
		expect(v.lignesFausses).toEqual([1]);
	});

	it('en-têtes justes, données mal placées', () => {
		const une = verdict(
			['prix unitaire', 'masse totale', 'prix total'],
			['pommes'],
			[['5 kg'], ['5 kg'], ['?']]
		);
		expect(une.message).toBe(
			"Les en-têtes sont justes, mais la case « prix unitaire » – « pommes » n'est pas la bonne."
		);
		expect(une.casesFausses).toEqual([[0, 0]]);
		const deux = verdict(
			['prix unitaire', 'masse totale', 'prix total'],
			['pommes'],
			[['5 kg'], ['3 €/kg'], ['?']]
		);
		expect(deux.message).toBe('Les en-têtes sont justes, mais 2 cases ne sont pas les bonnes.');
	});

	it('une donnée oubliée est une case fausse', () => {
		const v = verdict(
			['prix unitaire', 'masse totale', 'prix total'],
			['pommes'],
			[['3 €/kg'], ['5 kg'], ['']]
		);
		expect(v.casesFausses).toEqual([[2, 0]]);
	});

	it('en-tête pas choisi : incomplet ; JSON cassé : illisible', () => {
		expect(verdict(['prix unitaire', ''], ['pommes'], [[''], ['']]).message).toBe(
			ECHIQUIER_INCOMPLET
		);
		expect(echiquierAnswerVerdict('{', ATTENDU).message).toBe(ECHIQUIER_ILLISIBLE);
	});

	it('attendu illisible : jamais juste', () => {
		expect(echiquierAnswerVerdict(ATTENDU, 'n’importe quoi').juste).toBe(false);
	});
});

describe('lecture de la réponse', () => {
	it('réponse vide : le tableau de départ', () => {
		expect(lireReponseEchiquier('')).toEqual(TABLEAU_VIDE);
		expect(tableauVide(TABLEAU_VIDE)).toBe(true);
	});

	it('cases manquantes complétées par du vide', () => {
		expect(lireReponseEchiquier('{"lignes":["a","b"],"colonnes":["x"],"cases":[["1"]]}')).toEqual({
			lignes: ['a', 'b'],
			colonnes: ['x'],
			cases: [['1'], ['']]
		});
	});
});
