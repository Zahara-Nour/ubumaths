import { page, userEvent } from 'vitest/browser';
import { describe, expect, it, vi, afterEach } from 'vitest';
import { render } from 'vitest-browser-svelte';

import ExamSourceField from '../ExamSourceField.svelte';

/**
 * Source d'un exercice (ADR 0058, PR 3) : un sujet d'examen et son numéro, ou
 * un texte libre. Avec un sujet, l'aperçu montre le texte que la base écrira ;
 * « Nouveau sujet » crée un sujet et le choisit, ou choisit celui qui existait.
 */

const papers = [
	{ id: 'p-met', year: 2025, month: 6, centre: 'Métropole', label: 'Bac 2025 Métropole juin J1' },
	{ id: 'p-asie', year: 2025, month: 6, centre: 'Asie', label: 'Bac 2025 Asie juin J1' },
	{ id: 'p-old', year: 2024, month: 6, centre: 'Métropole', label: 'Bac 2024 Métropole juin J1' }
];
const sourceTypes = [{ id: 'st-bac', name: 'Bac' }];

afterEach(() => {
	vi.unstubAllGlobals();
});

describe('ExamSourceField', () => {
	it('sans sujet : le texte libre se saisit', async () => {
		await render(ExamSourceField, {
			papers,
			sourceTypes,
			paperId: null,
			exerciseNumber: null,
			source: 'Manuel, p. 12'
		});
		await expect.element(page.getByLabelText('Source (texte libre)')).toHaveValue('Manuel, p. 12');
		await expect.element(page.getByLabelText('Exercice n°')).not.toBeInTheDocument();
	});

	it('avec un sujet : le numéro et l’aperçu du texte écrit par la base', async () => {
		await render(ExamSourceField, {
			papers,
			sourceTypes,
			paperId: 'p-met',
			exerciseNumber: 2,
			source: ''
		});
		await expect
			.element(page.getByText('Bac 2025 Métropole juin J1 · exercice 2'))
			.toBeInTheDocument();
		await expect.element(page.getByLabelText('Source (texte libre)')).not.toBeInTheDocument();
	});

	it('choisir un sujet de l’année : numéro 1 par défaut, puis modifiable', async () => {
		const onchange = vi.fn();
		await render(ExamSourceField, {
			papers,
			sourceTypes,
			paperId: null,
			exerciseNumber: null,
			source: '',
			onchange
		});
		await page.getByRole('combobox', { name: 'Sujet d’examen' }).click();
		// Seuls les sujets de l'année choisie (la plus récente) sont proposés
		await expect
			.element(page.getByRole('option', { name: 'Bac 2024 Métropole juin J1' }))
			.not.toBeInTheDocument();
		await page.getByRole('option', { name: 'Bac 2025 Asie juin J1' }).click();
		await expect.element(page.getByText('Bac 2025 Asie juin J1 · exercice 1')).toBeInTheDocument();

		const number = page.getByLabelText('Exercice n°');
		await userEvent.fill(number, '3');
		await expect.element(page.getByText('Bac 2025 Asie juin J1 · exercice 3')).toBeInTheDocument();
		expect(onchange).toHaveBeenCalled();
	});

	it('changer d’année ne détache pas le sujet choisi', async () => {
		await render(ExamSourceField, {
			papers,
			sourceTypes,
			paperId: 'p-met',
			exerciseNumber: 2,
			source: ''
		});
		await page.getByRole('combobox', { name: 'Année du sujet' }).click();
		await page.getByRole('option', { name: '2024' }).click();
		await expect
			.element(page.getByText('Bac 2025 Métropole juin J1 · exercice 2'))
			.toBeInTheDocument();
	});

	it('retirer le sujet : son texte devient le texte libre, visible et modifiable', async () => {
		await render(ExamSourceField, {
			papers,
			sourceTypes,
			paperId: 'p-met',
			exerciseNumber: 2,
			source: 'Ancien texte'
		});
		await page.getByRole('combobox', { name: 'Sujet d’examen' }).click();
		await page.getByRole('option', { name: 'Aucun (texte libre)' }).click();
		await expect
			.element(page.getByLabelText('Source (texte libre)'))
			.toHaveValue('Bac 2025 Métropole juin J1 · exercice 2');
	});

	it('nouveau sujet : une année hors des bornes ne part pas', async () => {
		const fetchMock = vi.fn();
		vi.stubGlobal('fetch', fetchMock);
		await render(ExamSourceField, {
			papers,
			sourceTypes,
			paperId: null,
			exerciseNumber: null,
			source: ''
		});
		await page.getByRole('button', { name: 'Nouveau sujet' }).click();
		await userEvent.fill(page.getByRole('spinbutton', { name: 'Année' }), '');
		await page.getByRole('button', { name: 'Créer et choisir' }).click();
		expect(fetchMock).not.toHaveBeenCalled();
	});

	it('nouveau sujet : créé par l’API, puis choisi', async () => {
		const fetchMock = vi.fn(async () =>
			Response.json(
				{
					paper: {
						id: 'p-new',
						year: 2026,
						month: 6,
						centre: 'Polynésie',
						label: 'Bac 2026 Polynésie juin J1'
					},
					existed: false
				},
				{ status: 201 }
			)
		);
		vi.stubGlobal('fetch', fetchMock);
		await render(ExamSourceField, {
			papers,
			sourceTypes,
			paperId: null,
			exerciseNumber: null,
			source: ''
		});
		await page.getByRole('button', { name: 'Nouveau sujet' }).click();
		await userEvent.fill(page.getByRole('spinbutton', { name: 'Année' }), '2026');
		await userEvent.fill(page.getByLabelText('Centre (facultatif)'), 'Polynésie');
		await page.getByRole('button', { name: 'Créer et choisir' }).click();

		await expect
			.element(page.getByText('Bac 2026 Polynésie juin J1 · exercice 1'))
			.toBeInTheDocument();
		const calls = fetchMock.mock.calls as unknown as [string, RequestInit][];
		expect(calls[0][0]).toBe('/api/exam-papers');
		expect(JSON.parse(String(calls[0][1].body))).toEqual({
			source_type_id: 'st-bac',
			year: 2026,
			month: 6,
			centre: 'Polynésie',
			day: null,
			variant: null
		});
	});
});
