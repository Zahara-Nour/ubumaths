/**
 * AnswerEditor — mots proposés d'une case texte (`pool`, chantier `mots-proposes`) :
 * champ « Mots proposés » sous « Autres réponses justes », mots séparés par « ; ».
 */

import { page, userEvent } from 'vitest/browser';
import { describe, it, expect } from 'vitest';
import { render } from 'vitest-browser-svelte';
import AnswerEditorChoiceHarness from './AnswerEditorChoiceHarness.svelte';

function readPools(): (string[] | null)[] {
	return JSON.parse(page.getByTestId('mots').element().textContent ?? '[]') as (string[] | null)[];
}

const LABEL = /Mots proposés/;

describe('AnswerEditor — mots proposés', () => {
	it('« cône ; cube » donne deux mots, vidé retire la clé', async () => {
		await render(AnswerEditorChoiceHarness, {
			props: { initialStatement: 'Nom du solide : [_]', initialAnswers: ['boule'] }
		});
		const field = page.getByLabelText(LABEL);
		await userEvent.fill(field, 'cône ;  cube ; ');
		await userEvent.tab();
		expect(readPools()).toEqual([['cône', 'cube']]);
		await userEvent.fill(field, '');
		await userEvent.tab();
		expect(readPools()).toEqual([null]);
	});

	it('« ; » dans un {{…}} ne coupe pas le mot', async () => {
		await render(AnswerEditorChoiceHarness, {
			props: { initialStatement: 'Nom du solide : [_]', initialAnswers: ['boule'] }
		});
		await userEvent.fill(page.getByLabelText(LABEL), '{{if:s==1|{{random:a;b}}|c}} ; cube');
		await userEvent.tab();
		expect(readPools()).toEqual([['{{if:s==1|{{random:a;b}}|c}}', 'cube']]);
	});

	it('modèle ouvert : les mots déjà écrits sont montrés, avec l’aide', async () => {
		await render(AnswerEditorChoiceHarness, {
			props: {
				initialStatement: 'Nom du solide : [_]',
				initialBlanks: [{ expectedAnswer: 'boule', pool: ['cône', 'cube'] }]
			}
		});
		await expect.element(page.getByLabelText(LABEL)).toHaveValue('cône ; cube');
		await expect.element(page.getByText(/La bonne réponse est toujours ajoutée/)).toBeVisible();
	});

	it('réponse tirée : demande d’écrire toutes les réponses possibles', async () => {
		await render(AnswerEditorChoiceHarness, {
			props: {
				initialStatement: 'Nom du solide : [_]',
				initialBlanks: [{ expectedAnswer: '{{if:s==1|boule|cube}}', pool: ['cône', 'cylindre'] }]
			}
		});
		await expect.element(page.getByText(/écris toutes les\s+réponses possibles/)).toBeVisible();
	});

	it('trop peu de mots : dit sous le champ', async () => {
		await render(AnswerEditorChoiceHarness, {
			props: {
				initialStatement: 'Nom du solide : [_]',
				initialBlanks: [{ expectedAnswer: 'boule', pool: ['cône'] }]
			}
		});
		await expect.element(page.getByText(/au moins 3 mots différents/)).toBeVisible();
	});

	it('case de calcul : pas de champ ; mots restés là, bandeau « Retirer »', async () => {
		await render(AnswerEditorChoiceHarness, {
			props: {
				initialStatement: 'Calcule $2+3=?$',
				initialBlanks: [{ expectedAnswer: '5', pool: ['un', 'deux', 'trois'] }]
			}
		});
		expect(page.getByLabelText(LABEL).elements()).toHaveLength(0);
		const banner = page.getByTestId('mots-proposes-orphelins');
		await banner.getByRole('button', { name: 'Retirer' }).click();
		expect(readPools()).toEqual([null]);
	});
});
