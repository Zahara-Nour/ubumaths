/**
 * QuestionTemplateForm — l'aperçu suit la bonne réponse (écart E101)
 * ==================================================================
 *
 * Phase 0 validée par David le 2026-12-06 : changer seulement la bonne réponse d'une case
 * régénère l'aperçu aussitôt, et l'aperçu corrige avec la nouvelle réponse.
 *
 * Avant le correctif, `buildTemplate` recopiait les cases sans lire leur bonne réponse :
 * l'aperçu restait sur l'ancienne tant que l'énoncé ne changeait pas.
 */
import { describe, it, expect, vi, afterEach } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page } from 'vitest/browser';
import QuestionTemplateForm from '../QuestionTemplateForm.svelte';
import { templateMarkdown } from '#lib/ubumark/index.ts';
import type { QuestionTemplate } from '#lib/questions/types.ts';

// Une case choix : A « Deux » (paire), B « Trois » ; bonne réponse de départ B (fausse)
function choiceTemplate(): QuestionTemplate {
	return {
		id: '77777777-7777-4777-8777-777777777777',
		type: 'fill_in_blanks',
		title: 'Aperçu bonne réponse',
		level: 1,
		grades: ['6'],
		status: 'draft',
		variations: [
			{
				statement: templateMarkdown('Quel nombre est pair ?\n\n```choix\n- Deux\n- Trois\n```'),
				blanks: [{ expectedAnswer: '1' }]
			}
		]
	} as unknown as QuestionTemplate;
}

afterEach(() => {
	vi.restoreAllMocks();
	document.body.innerHTML = '';
});

describe('QuestionTemplateForm — aperçu', () => {
	it('E101 : cocher une autre bonne réponse, l’aperçu corrige avec elle', async () => {
		const main = document.body.appendChild(document.createElement('main'));
		await render(QuestionTemplateForm, {
			target: main,
			props: {
				template: choiceTemplate(),
				onSave: vi.fn(),
				onCancel: () => {},
				isSubmitting: false
			}
		});

		// L'aperçu (chargé en différé) affiche la question avec la réponse de départ
		await page.getByRole('button', { name: 'Interactive', exact: true }).click();
		await expect.element(page.getByRole('radio').filter({ hasText: 'Deux' }).last()).toBeVisible();

		// La bonne réponse passe de B à A, sans toucher à l'énoncé
		await page.getByRole('radio', { name: 'Choix A : bonne réponse' }).click();

		// L'élève choisit « Deux » (A) et valide
		await page.getByRole('radio').filter({ hasText: 'Deux' }).last().click();
		await page.getByRole('button', { name: 'Valider', exact: true }).click();

		await expect
			.element(page.getByText(/^(Juste|Faux|½ point)$/).first())
			.toHaveTextContent('Juste');
	});
});
