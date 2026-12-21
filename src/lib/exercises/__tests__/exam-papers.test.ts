/**
 * Sujets d'examen (ADR 0058, PR 3) : aperçu du texte, centres et années proposés.
 * Le texte enregistré est écrit par la base (tests/integration/sujets-examen.test.ts).
 */
import { describe, it, expect } from 'vitest';
import {
	examSourceText,
	knownCentres,
	paperYears,
	sortPapers,
	type ExamPaperOption
} from '#lib/exercises/exam-papers.ts';

const PAPERS: ExamPaperOption[] = [
	{ id: 'a', year: 2024, month: 6, centre: 'Métropole', label: 'Bac 2024 Métropole juin J1' },
	{ id: 'b', year: 2025, month: 6, centre: 'métropole', label: 'Bac 2025 métropole juin J1' },
	{ id: 'c', year: 2025, month: 6, centre: 'Asie', label: 'Bac 2025 Asie juin J1' },
	{ id: 'd', year: 2021, month: 1, centre: null, label: 'Bac 2021 janvier (sujet zéro)' }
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

	it('tri : année la plus récente, puis mois dans l’ordre (septembre après juin), puis nom', () => {
		const sorted = sortPapers([
			{ id: 'sep', year: 2025, month: 9, centre: 'Asie', label: 'Bac 2025 Asie septembre J1' },
			{ id: 'old', year: 2024, month: 6, centre: 'Asie', label: 'Bac 2024 Asie juin J1' },
			{ id: 'jun', year: 2025, month: 6, centre: 'Asie', label: 'Bac 2025 Asie juin J1' },
			{ id: 'mar', year: 2025, month: 3, centre: 'Asie', label: 'Bac 2025 Asie mars J1' }
		]);
		expect(sorted.map((p) => p.id)).toEqual(['mar', 'jun', 'sep', 'old']);
	});

	it('sans sujet : ni centre ni année', () => {
		expect(knownCentres([])).toEqual([]);
		expect(paperYears([])).toEqual([]);
	});
});
