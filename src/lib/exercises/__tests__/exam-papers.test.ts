/**
 * Sujets d'examen (ADR 0058, PR 3) : aperçu du texte, centres et années proposés.
 * Le texte enregistré est écrit par la base (tests/integration/sujets-examen.test.ts).
 */
import { describe, it, expect } from 'vitest';
import {
	examSourceText,
	knownCentres,
	paperYears,
	type ExamPaperOption
} from '#lib/exercises/exam-papers.ts';

const PAPERS: ExamPaperOption[] = [
	{ id: 'a', year: 2024, centre: 'Métropole', label: 'Bac 2024 Métropole juin J1' },
	{ id: 'b', year: 2025, centre: 'métropole', label: 'Bac 2025 métropole juin J1' },
	{ id: 'c', year: 2025, centre: 'Asie', label: 'Bac 2025 Asie juin J1' },
	{ id: 'd', year: 2021, centre: null, label: 'Bac 2021 janvier (sujet zéro)' }
];

describe('sujets d’examen', () => {
	it('le texte de la source ajoute le numéro de l’exercice au nom du sujet', () => {
		expect(examSourceText('Bac 2025 Métropole juin J1', 2)).toBe(
			'Bac 2025 Métropole juin J1 · exercice 2'
		);
	});

	it('les centres proposés sont uniques sans tenir compte de la casse, triés, sans les absents', () => {
		expect(knownCentres(PAPERS)).toEqual(['Asie', 'Métropole']);
	});

	it('les années vont de la plus récente à la plus ancienne, sans doublon', () => {
		expect(paperYears(PAPERS)).toEqual([2025, 2024, 2021]);
	});

	it('sans sujet : ni centre ni année', () => {
		expect(knownCentres([])).toEqual([]);
		expect(paperYears([])).toEqual([]);
	});
});
