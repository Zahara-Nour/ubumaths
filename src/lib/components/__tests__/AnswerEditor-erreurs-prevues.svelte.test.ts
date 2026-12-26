/**
 * AnswerEditor — erreurs prévues d'une case (chantier idees-format, idée 3, PR 6)
 * ================================================================================
 *
 * Phase 0 validée par David (2026-11-21, `docs/wip/idees-format-progress.md` § Idée 3) :
 * sous chaque case, « Ajouter une erreur prévue » ; trois champs : réponse fausse,
 * message à l'élève, nom court facultatif (Q2 A). Case choix : un message sous chaque
 * mauvaise option (outil 124, 2026-12-23).
 * Outil 103 (2026-11-30) : une case texte tapée en a aussi, sans « Jamais en QCM »
 * (elle n'est jamais posée en QCM).
 */

import { page, userEvent } from 'vitest/browser';
import { describe, it, expect } from 'vitest';
import { render } from 'vitest-browser-svelte';
import type { ExpectedError, TemplateBlank } from '#lib/questions/types.ts';
import AnswerEditorChoiceHarness from './AnswerEditorChoiceHarness.svelte';

// Erreurs prévues de chaque case, telles que le banc les expose
function readErrors(): (ExpectedError[] | null)[] {
	const text = page.getByTestId('erreurs').element().textContent ?? '[]';
	return JSON.parse(text) as (ExpectedError[] | null)[];
}

// Tests
describe('AnswerEditor — erreurs prévues', () => {
	it('ajouter une erreur prévue : réponse et message écrits, pas de nom court', async () => {
		await render(AnswerEditorChoiceHarness, {
			props: { initialStatement: 'Calcule $a+b$.', initialAnswers: ['{{eval:a+b}}'] }
		});
		await page.getByRole('button', { name: 'Ajouter une erreur prévue' }).click();
		await userEvent.fill(page.getByLabelText("Si l'élève répond"), '{{eval:a-b}}');
		await userEvent.fill(
			page.getByLabelText('Lui écrire'),
			"Tu as soustrait au lieu d'additionner."
		);

		expect(readErrors()).toEqual([
			[{ answer: '{{eval:a-b}}', message: "Tu as soustrait au lieu d'additionner." }]
		]);
	});

	it('nom court écrit puis effacé : la clé disparaît', async () => {
		await render(AnswerEditorChoiceHarness, {
			props: {
				initialStatement: 'Calcule $a+b$.',
				initialBlanks: [
					{
						expectedAnswer: '{{eval:a+b}}',
						expectedErrors: [{ answer: '{{eval:a-b}}', message: 'M' }]
					}
				]
			}
		});
		const name = page.getByLabelText('Nom court (pour vous, facultatif)');
		await userEvent.fill(name, 'Soustraction');
		expect(readErrors()[0]).toEqual([
			{ answer: '{{eval:a-b}}', message: 'M', label: 'Soustraction' }
		]);
		await userEvent.fill(name, '');
		expect(readErrors()[0]).toEqual([{ answer: '{{eval:a-b}}', message: 'M' }]);
	});

	it('modèle ouvert : champs remplis ; retirer la dernière erreur → plus d’erreurs prévues', async () => {
		await render(AnswerEditorChoiceHarness, {
			props: {
				initialStatement: 'Calcule $a+b$.',
				initialBlanks: [
					{
						expectedAnswer: '{{eval:a+b}}',
						expectedErrors: [{ answer: '{{eval:a-b}}', message: 'Signe.', label: 'Signe' }]
					}
				]
			}
		});
		await expect.element(page.getByLabelText("Si l'élève répond")).toHaveValue('{{eval:a-b}}');
		await expect.element(page.getByLabelText('Lui écrire')).toHaveValue('Signe.');
		await expect
			.element(page.getByLabelText('Nom court (pour vous, facultatif)'))
			.toHaveValue('Signe');

		await page.getByRole('button', { name: "Retirer l'erreur prévue 1" }).click();
		expect(readErrors()).toEqual([null]);
		await expect.element(page.getByTestId('erreur-prevue')).not.toBeInTheDocument();
	});

	it('deux cases : chaque erreur reste sur sa case', async () => {
		await render(AnswerEditorChoiceHarness, {
			props: { initialStatement: '', initialAnswers: ['1', '2'] }
		});
		await page.getByTestId('erreurs-prevues-2').getByRole('button').click();
		await userEvent.fill(page.getByLabelText("Si l'élève répond"), '3');
		expect(readErrors()).toEqual([null, [{ answer: '3', message: '' }]]);
	});

	describe('case choix (outil 124) : un message par mauvaise option', () => {
		const TROIS = 'Lequel ?\n\n```choix\n- un\n- deux\n- trois\n```';
		const open = async (blank: TemplateBlank, statement = TROIS, statementShared = false) =>
			await render(AnswerEditorChoiceHarness, {
				props: { initialStatement: statement, initialBlanks: [blank], statementShared }
			});
		const messageOf = (letter: string) =>
			page.getByLabelText(`Message si l'élève coche ${letter}`, { exact: true });

		it('champ sous chaque mauvaise option seulement ; écrit, nommé, effacé', async () => {
			await open({ expectedAnswer: '0' });
			await expect.element(messageOf('B')).toBeVisible();
			expect(messageOf('A').elements()).toHaveLength(0);

			await userEvent.fill(messageOf('C'), 'Piège.');
			expect(readErrors()).toEqual([[{ answer: '2', message: 'Piège.' }]]);
			await userEvent.fill(page.getByLabelText('Nom court pour C (facultatif)'), 'P');
			expect(readErrors()).toEqual([[{ answer: '2', message: 'Piège.', label: 'P' }]]);
			await userEvent.fill(messageOf('C'), '');
			expect(readErrors()).toEqual([null]);
			// Récrit : le nom court revient
			await userEvent.fill(messageOf('C'), 'Autre.');
			expect(readErrors()).toEqual([[{ answer: '2', message: 'Autre.', label: 'P' }]]);
		});

		it('modèle ouvert : messages à leur place, modèle inchangé', async () => {
			const expectedErrors = [
				{ answer: '2', message: 'Trois.', label: 'T' },
				{ answer: '1', message: 'Deux.' }
			];
			await open({ expectedAnswer: '0', expectedErrors });
			await expect.element(messageOf('B')).toHaveValue('Deux.');
			await expect.element(messageOf('C')).toHaveValue('Trois.');
			expect(readErrors()).toEqual([expectedErrors]);
			expect(page.getByTestId('erreurs-prevues-orphelines').elements()).toHaveLength(0);
		});

		it('supprimer un choix : son message part, les suivants gardent le leur', async () => {
			await open({
				expectedAnswer: '0',
				expectedErrors: [
					{ answer: '1', message: 'Deux.' },
					{ answer: '2', message: 'Trois.' }
				]
			});
			await page.getByRole('button', { name: 'Supprimer le choix B' }).click();
			expect(readErrors()).toEqual([[{ answer: '1', message: 'Trois.' }]]);
			await expect.element(messageOf('B')).toHaveValue('Trois.');
		});

		it('option cochée bonne alors qu’elle a un message : gardé et signalé', async () => {
			await open({ expectedAnswer: '0', expectedErrors: [{ answer: '1', message: 'Deux.' }] });
			await page.getByRole('radio', { name: 'Choix B : bonne réponse' }).click();
			await expect.element(messageOf('B')).toHaveValue('Deux.');
			await expect
				.element(page.getByText('Ce choix est une bonne réponse : efface son message'))
				.toBeVisible();
			await userEvent.fill(messageOf('B'), '');
			expect(readErrors()).toEqual([null]);
		});

		it('bonne réponse calculée : un champ sous chaque option', async () => {
			await open({ expectedAnswer: '{{eval:a}}' });
			for (const letter of ['A', 'B', 'C']) await expect.element(messageOf(letter)).toBeVisible();
		});

		it('énoncé partagé : les messages s’écrivent quand même', async () => {
			await open({ expectedAnswer: '0' }, TROIS, true);
			await userEvent.fill(messageOf('B'), 'Deux.');
			expect(readErrors()).toEqual([[{ answer: '1', message: 'Deux.' }]]);
		});

		it('erreur prévue d’aucun choix (case devenue choix) : dite, se retire seule', async () => {
			await open({
				expectedAnswer: '0',
				expectedErrors: [
					{ answer: '1', message: 'Deux.' },
					{ answer: '12', message: 'Ancienne.' }
				]
			});
			const stray = page.getByTestId('erreurs-prevues-orphelines');
			await expect.element(stray).toHaveTextContent('12');
			await stray.getByRole('button', { name: 'Retirer' }).click();
			expect(readErrors()).toEqual([[{ answer: '1', message: 'Deux.' }]]);
			await expect.element(stray).not.toBeInTheDocument();
		});

		it('deux messages pour un choix : le second est signalé et se retire', async () => {
			await open({
				expectedAnswer: '0',
				expectedErrors: [
					{ answer: '1', message: 'Premier.' },
					{ answer: '1', message: 'Second.' }
				]
			});
			await expect.element(messageOf('B')).toHaveValue('Premier.');
			await page
				.getByTestId('erreurs-prevues-orphelines')
				.getByRole('button', { name: 'Retirer' })
				.click();
			expect(readErrors()).toEqual([[{ answer: '1', message: 'Premier.' }]]);
		});

		it('numéro calculé : montré, jamais dit fautif', async () => {
			await open({
				expectedAnswer: '{{k}}',
				expectedErrors: [{ answer: '{{eval:2-k}}', message: 'Calculé.' }]
			});
			await expect
				.element(page.getByTestId('messages-calcules'))
				.toHaveTextContent('{{eval:2-k}} : Calculé.');
			expect(page.getByTestId('erreurs-prevues-orphelines').elements()).toHaveLength(0);
		});
	});

	it('ligne incomplète : signalée sur la ligne, plus une fois remplie', async () => {
		await render(AnswerEditorChoiceHarness, {
			props: { initialStatement: '', initialAnswers: ['1'] }
		});
		await page.getByRole('button', { name: 'Ajouter une erreur prévue' }).click();
		const hint = page.getByText('Réponse et message à remplir');
		await expect.element(hint).toBeVisible();
		await userEvent.fill(page.getByLabelText("Si l'élève répond"), '2');
		await userEvent.fill(page.getByLabelText('Lui écrire'), 'M');
		await expect.element(hint).not.toBeInTheDocument();
	});

	it('case texte (outil 103) : erreur prévue écrite, sans « Jamais en QCM »', async () => {
		await render(AnswerEditorChoiceHarness, {
			props: { initialStatement: 'Nom du solide plein : [_]', initialAnswers: ['boule'] }
		});
		await page.getByRole('button', { name: 'Ajouter une erreur prévue' }).click();
		const reponse = page.getByLabelText("Si l'élève répond");
		await expect.element(reponse).toHaveAttribute('placeholder', 'sphère');
		await userEvent.fill(reponse, 'sphère');
		await userEvent.fill(page.getByLabelText('Lui écrire'), 'Une sphère est creuse.');

		expect(readErrors()).toEqual([[{ answer: 'sphère', message: 'Une sphère est creuse.' }]]);
		expect(page.getByLabelText('Jamais en QCM').elements()).toHaveLength(0);
	});

	it('case de calcul : « Jamais en QCM » proposé', async () => {
		await render(AnswerEditorChoiceHarness, {
			props: { initialStatement: 'Calcule $2+3=?$', initialAnswers: ['5'] }
		});
		await page.getByRole('button', { name: 'Ajouter une erreur prévue' }).click();
		await expect.element(page.getByLabelText('Jamais en QCM')).toBeInTheDocument();
	});
});
