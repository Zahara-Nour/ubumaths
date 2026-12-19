/**
 * CitedWorksheets — l'état des fiches citées sous un travail à faire (ADR 0053, PR 2)
 *
 * Points validés : 1 (une distribution → retenue), 2 (aucune → « L'ouvrir à la classe »),
 * 11 (plusieurs → le prof choisit), 14 (échec de l'ouverture → message).
 */

import { describe, it, expect, vi, beforeEach, afterEach } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page } from 'vitest/browser';
import type { ClassDistribution } from '#lib/types/journal.ts';

const mocks = vi.hoisted(() => ({ toastError: vi.fn(), toastSuccess: vi.fn() }));
vi.mock('#lib/stores/toaster.svelte.ts', () => ({
	toaster: { error: mocks.toastError, success: mocks.toastSuccess }
}));

import CitedWorksheets from '../CitedWorksheets.svelte';

const CLASSE = 'aaaaaaaa-aaaa-4aaa-8aaa-aaaaaaaaaaaa';
const FICHE = '11111111-1111-4111-8111-111111111111';
const cite = `Pour jeudi : [[worksheet:${FICHE}|Dérivées 2]]`;
const RECENTE: ClassDistribution = { id: 'd-2', title: null, openedAt: '2026-12-01T08:00:00Z' };
const ANCIENNE: ClassDistribution = {
	id: 'd-1',
	title: 'Version 1',
	openedAt: '2026-10-01T08:00:00Z'
};

beforeEach(() => {
	mocks.toastError.mockClear();
	mocks.toastSuccess.mockClear();
});

afterEach(() => {
	vi.unstubAllGlobals();
});

describe('CitedWorksheets', () => {
	it('fiche pas encore ouverte : le dit, et propose « L’ouvrir à la classe » (point 2)', async () => {
		const fetchMock = vi.fn(async () =>
			Response.json({ distributions: [RECENTE] }, { status: 200 })
		);
		vi.stubGlobal('fetch', fetchMock);
		const onopened = vi.fn();

		await render(CitedWorksheets, {
			props: {
				content: cite,
				classId: CLASSE,
				distributions: { [FICHE]: [] },
				choices: {},
				onopened
			}
		});

		await expect.element(page.getByText('Fiche pas encore ouverte à la classe')).toBeVisible();
		await page.getByRole('button', { name: 'L’ouvrir à la classe' }).click();

		await vi.waitFor(() => expect(onopened).toHaveBeenCalledWith(FICHE, [RECENTE]));
		expect(fetchMock).toHaveBeenCalledWith(
			'/api/teacher/journal/open-worksheet',
			expect.objectContaining({ body: JSON.stringify({ classId: CLASSE, worksheetId: FICHE }) })
		);
		expect(mocks.toastSuccess).toHaveBeenCalledWith('Fiche ouverte à la classe');
	});

	it('échec de l’ouverture : message, rien d’autre (point 14)', async () => {
		vi.stubGlobal(
			'fetch',
			vi.fn(async () => new Response('{}', { status: 500 }))
		);
		const onopened = vi.fn();

		await render(CitedWorksheets, {
			props: {
				content: cite,
				classId: CLASSE,
				distributions: { [FICHE]: [] },
				choices: {},
				onopened
			}
		});
		await page.getByRole('button', { name: 'L’ouvrir à la classe' }).click();

		await vi.waitFor(() =>
			expect(mocks.toastError).toHaveBeenCalledWith('La fiche n’a pas pu être ouverte à la classe')
		);
		expect(onopened).not.toHaveBeenCalled();
	});

	it('refus du serveur (400) : sa raison est montrée (L188)', async () => {
		const raison =
			'Cette fiche est le sujet d’une évaluation pas encore passée : elle pourra être ouverte après.';
		vi.stubGlobal(
			'fetch',
			vi.fn(async () => Response.json({ error: raison }, { status: 400 }))
		);
		const onopened = vi.fn();

		await render(CitedWorksheets, {
			props: {
				content: cite,
				classId: CLASSE,
				distributions: { [FICHE]: [] },
				choices: {},
				onopened
			}
		});
		await page.getByRole('button', { name: 'L’ouvrir à la classe' }).click();

		await vi.waitFor(() => expect(mocks.toastError).toHaveBeenCalledWith(raison));
		expect(onopened).not.toHaveBeenCalled();
	});

	it('une distribution : « Ouverte à la classe », rien à choisir (point 1)', async () => {
		await render(CitedWorksheets, {
			props: {
				content: cite,
				classId: CLASSE,
				distributions: { [FICHE]: [RECENTE] },
				choices: {},
				onopened: vi.fn()
			}
		});

		await expect.element(page.getByText('Ouverte à la classe')).toBeVisible();
		await expect.element(page.getByRole('combobox')).not.toBeInTheDocument();
	});

	it('plusieurs distributions : un menu, la plus récente proposée (point 11)', async () => {
		await render(CitedWorksheets, {
			props: {
				content: cite,
				classId: CLASSE,
				distributions: { [FICHE]: [RECENTE, ANCIENNE] },
				choices: {},
				onopened: vi.fn()
			}
		});

		await expect
			.element(page.getByRole('combobox', { name: 'Distribution retenue pour Dérivées 2' }))
			.toHaveTextContent('Ouverte le 1 décembre 2026');
	});

	it('plusieurs distributions : le choix enregistré est montré', async () => {
		await render(CitedWorksheets, {
			props: {
				content: cite,
				classId: CLASSE,
				distributions: { [FICHE]: [RECENTE, ANCIENNE] },
				choices: { [FICHE]: 'd-1' },
				onopened: vi.fn()
			}
		});

		await expect
			.element(page.getByRole('combobox', { name: 'Distribution retenue pour Dérivées 2' }))
			.toHaveTextContent('Version 1 (ouverte le 1 octobre 2026)');
	});

	it('ligne sans fiche citée : rien', async () => {
		await render(CitedWorksheets, {
			props: {
				content: 'Exercices 12 et 13 p. 45',
				classId: CLASSE,
				distributions: {},
				choices: {},
				onopened: vi.fn()
			}
		});
		await expect.element(page.getByTestId('cited-worksheets')).not.toBeInTheDocument();
	});
});
