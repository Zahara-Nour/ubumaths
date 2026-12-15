import * as Blockly from 'blockly';
import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import { page, userEvent } from 'vitest/browser';
import { render } from 'vitest-browser-svelte';

import BlocsBacASable from '../BlocsBacASable.svelte';

// « Demander un nombre » sur la page « Blocs » (journal `blockly-suites`, Q4 A) : champ sous la
// console, rejeu avec les réponses déjà données et le même hasard, « Écris un nombre », « Arrêter ».

const t = (TEXT: string) => ({ shadow: { type: 'text', fields: { TEXT } } });
const n = (NUM: number) => ({ shadow: { type: 'math_number', fields: { NUM } } });
const lire = (id: string) => ({ block: { type: 'variables_get', fields: { VAR: { id } } } });

/** h ← hasard(1, 10⁹) ; afficher h ; a ← demander « a ? » ; afficher h ; afficher a × 2. */
const PROGRAMME = {
	blocks: {
		languageVersion: 0,
		blocks: [
			{
				type: 'variables_set',
				x: 10,
				y: 10,
				fields: { VAR: { id: 'vh' } },
				inputs: {
					VALUE: {
						block: { type: 'math_random_int', inputs: { FROM: n(1), TO: n(1_000_000_000) } }
					}
				},
				next: {
					block: {
						type: 'text_print',
						inputs: { TEXT: lire('vh') },
						next: {
							block: {
								type: 'variables_set',
								fields: { VAR: { id: 'va' } },
								inputs: {
									VALUE: { block: { type: 'demander_nombre', inputs: { QUESTION: t('a ?') } } }
								},
								next: {
									block: {
										type: 'text_print',
										inputs: { TEXT: lire('vh') },
										next: {
											block: {
												type: 'text_print',
												inputs: {
													TEXT: {
														block: {
															type: 'math_arithmetic',
															fields: { OP: 'MULTIPLY' },
															inputs: { A: lire('va'), B: n(2) }
														}
													}
												}
											}
										}
									}
								}
							}
						}
					}
				}
			}
		]
	},
	variables: [
		{ name: 'h', id: 'vh' },
		{ name: 'a', id: 'va' }
	]
};

function lignes(): string[] {
	const log = document.querySelector('[role="log"]');
	return [...(log?.querySelectorAll('li') ?? [])].map((li) => li.textContent ?? '');
}

async function poserProgramme(): Promise<void> {
	await expect
		.element(page.getByRole('application', { name: 'Espace de travail Blockly' }))
		.toBeVisible();
	Blockly.serialization.workspaces.load(PROGRAMME, Blockly.getMainWorkspace());
}

beforeEach(() => localStorage.clear());
afterEach(() => localStorage.clear());

describe('« demander un nombre » sur la page « Blocs »', () => {
	it('question, réponse refusée, réponse ; le hasard d’avant la question ne change pas', async () => {
		await page.viewport(1280, 900);
		await render(BlocsBacASable, { demander: true, cleSauvegarde: null });
		await poserProgramme();
		await page.getByRole('button', { name: 'Lancer' }).click();

		const champ = page.getByRole('textbox', { name: 'a ?' });
		await expect.element(champ).toHaveFocus();
		const [tirage] = lignes();
		expect(tirage).toMatch(/^\d+$/);

		await userEvent.fill(champ, 'abc');
		await page.getByRole('button', { name: 'Valider' }).click();
		await expect.element(page.getByRole('alert')).toHaveTextContent('Écris un nombre.');
		await expect.element(champ).toBeVisible();

		await userEvent.fill(champ, '3,5');
		await userEvent.keyboard('{Enter}');
		await expect.element(page.getByText('Programme terminé.')).toBeVisible();
		expect(lignes()).toEqual([tirage, 'a ? 3,5', tirage, '7']);
		await expect.element(champ).not.toBeInTheDocument();
	});

	it('« Arrêter » pendant la question', async () => {
		await render(BlocsBacASable, { demander: true, cleSauvegarde: null });
		await poserProgramme();
		await page.getByRole('button', { name: 'Lancer' }).click();
		await page.getByRole('button', { name: 'Arrêter' }).click();
		await expect.element(page.getByText('Programme arrêté.')).toBeVisible();
		await expect.element(page.getByRole('textbox', { name: 'a ?' })).not.toBeInTheDocument();
	});

	it('sans `demander` (exercices) : le bloc est refusé', async () => {
		await render(BlocsBacASable, { cleSauvegarde: null });
		await poserProgramme();
		await page.getByRole('button', { name: 'Lancer' }).click();
		await expect.element(page.getByText('Ce bloc n’est pas permis ici.')).toBeVisible();
	});
});
