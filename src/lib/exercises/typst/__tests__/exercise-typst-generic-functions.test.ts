/**
 * PDF d'un exercice seul : les fonctions déclarées par l'exercice
 * (`generic_functions`) sont lues comme à l'écran (2026-09-24).
 * Sans elles, `C'(x)` s'imprimait « Unexpected token: ' » dans le PDF de la page
 * d'exercice (enseignant) et de la page publique `exercice/[slug]`.
 */

import { describe, it, expect } from 'vitest';
import { generateExerciseTypst } from '../exercise-typst-generator';
import type { Exercise } from '#lib/exercises/types.ts';

function exerciseWith(genericFunctions: string[] | undefined): Exercise {
	return {
		id: 'exercice-test',
		title: 'Dérivée de C',
		category: 'application',
		tags: [],
		variations: [
			{ label: 'default', statement_md: "Calculer ~C'(x)~.", solution_md: "~C'(x)=2x~" }
		],
		generic_functions: genericFunctions,
		created_at: '',
		updated_at: '',
		created_by: 'test'
	} as unknown as Exercise;
}

describe('generateExerciseTypst — fonctions déclarées', () => {
	it('C déclarée : énoncé et solution sans erreur', async () => {
		const result = await generateExerciseTypst({
			exercise: exerciseWith(['C']),
			includeSolution: true,
			includeMetadata: false
		});
		expect(result.success).toBe(true);
		expect(result.typstContent).not.toContain('Unexpected token');
		expect(result.typstContent).toContain('C');
	});

	it('témoin : sans déclaration, C′(x) reste une erreur', async () => {
		const result = await generateExerciseTypst({
			exercise: exerciseWith(undefined),
			includeSolution: true,
			includeMetadata: false
		});
		expect(result.typstContent).toContain('Unexpected token');
	});
});

// Sens de deux majuscules collées (lot 6 des longueurs, Q-J) : le thème de l'exercice décide
describe('generateExerciseTypst — sens de AB selon le thème', () => {
	const exerciseOn = (themes: Exercise['themes']): Exercise =>
		({
			...exerciseWith(undefined),
			themes,
			variations: [{ label: 'default', statement_md: "Calculer ~A'B'~.", solution_md: "~A'B'=5~" }]
		}) as unknown as Exercise;
	const MATRICES = { name: 'Calcul matriciel', group_key: 'matrices' };
	const REPERE = { name: 'Dans un repère du plan', group_key: 'geometrie-ou' };
	const typstOf = async (themes: Exercise['themes'], includeMetadata = false) =>
		(
			await generateExerciseTypst({
				exercise: exerciseOn(themes),
				includeSolution: true,
				includeMetadata
			})
		).typstContent;

	it.each([[[REPERE]], [[]], [undefined]])(
		'thèmes %j : longueur, A′B′ sans erreur',
		async (themes) => {
			expect(await typstOf(themes)).not.toContain('Unexpected token');
		}
	);

	it('un thème de matrices : produit, l’écriture d’avant (A′B′ en erreur)', async () => {
		expect(await typstOf([REPERE, MATRICES])).toContain('Unexpected token');
	});

	it('l’en-tête nomme les thèmes choisis ; rien sans thème', async () => {
		expect(await typstOf([REPERE, MATRICES], true)).toContain(
			'[Thèmes : Dans un repère du plan, Calcul matriciel]'
		);
		expect(await typstOf([REPERE], true)).toContain('[Thème : Dans un repère du plan]');
		expect(await typstOf([], true)).not.toContain('Thème');
	});
});
