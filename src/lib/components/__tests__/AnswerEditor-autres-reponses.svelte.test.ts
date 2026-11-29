/**
 * AnswerEditor — autres réponses justes d'une case texte (outil 101, lot `case-texte`)
 * ====================================================================================
 *
 * Phase 0 validée par David (2026-11-30, `docs/wip/outil-case-texte-progress.md`) :
 * `alsoAccepted` ; dans l'Atelier, un champ sous la réponse d'une case texte, réponses
 * séparées par « ; ». Champ vidé → clé retirée. Pas de champ sur une case de calcul.
 */

import { page, userEvent } from 'vitest/browser';
import { describe, it, expect } from 'vitest';
import { render } from 'vitest-browser-svelte';
import AnswerEditorChoiceHarness from './AnswerEditorChoiceHarness.svelte';

// Autres réponses justes de chaque case, telles que le banc les expose
function readAlso(): (string[] | null)[] {
	const text = page.getByTestId('autres').element().textContent ?? '[]';
	return JSON.parse(text) as (string[] | null)[];
}

const LABEL = /Autres réponses justes/;

describe('AnswerEditor — autres réponses justes', () => {
	it('case texte : « pavé ; parallélépipède » donne deux réponses, vidé retire la clé', async () => {
		await render(AnswerEditorChoiceHarness, {
			props: { initialStatement: 'Nom du solide : [_]', initialAnswers: ['pavé droit'] }
		});
		const field = page.getByLabelText(LABEL);
		await userEvent.fill(field, 'pavé ;  parallélépipède ; ');
		await userEvent.tab();
		expect(readAlso()).toEqual([['pavé', 'parallélépipède']]);

		await userEvent.fill(field, '');
		await userEvent.tab();
		expect(readAlso()).toEqual([null]);
	});

	it('modèle ouvert : les réponses déjà écrites sont montrées', async () => {
		await render(AnswerEditorChoiceHarness, {
			props: {
				initialStatement: 'Nom du solide : [_]',
				initialBlanks: [{ expectedAnswer: 'prisme droit', alsoAccepted: ['prisme'] }]
			}
		});
		await expect.element(page.getByLabelText(LABEL)).toHaveValue('prisme');
	});

	it('case de calcul : pas de champ', async () => {
		await render(AnswerEditorChoiceHarness, {
			props: { initialStatement: 'Calcule $2+3=?$', initialAnswers: ['5'] }
		});
		expect(page.getByLabelText(LABEL).elements()).toHaveLength(0);
	});

	it('case d’un bloc à ranger : pas de champ', async () => {
		await render(AnswerEditorChoiceHarness, {
			props: { initialStatement: '```ranger\n- 1\n- 2\n```', initialAnswers: ['', ''] }
		});
		expect(page.getByLabelText(LABEL).elements()).toHaveLength(0);
	});

	it('case devenue calcul : bandeau, « Retirer » efface les réponses', async () => {
		await render(AnswerEditorChoiceHarness, {
			props: {
				initialStatement: 'Calcule $2+3=?$',
				initialBlanks: [{ expectedAnswer: '5', alsoAccepted: ['cinq'] }]
			}
		});
		const banner = page.getByTestId('autres-reponses-orphelines');
		await expect.element(banner).toBeVisible();
		await banner.getByRole('button', { name: 'Retirer' }).click();
		expect(readAlso()).toEqual([null]);
		expect(banner.elements()).toHaveLength(0);
	});
});
