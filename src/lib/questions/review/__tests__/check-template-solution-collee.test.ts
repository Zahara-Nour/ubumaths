/**
 * Garde : `{{solution:html}}` collé à l'explication en tête d'une étape du corrigé (V340)
 *
 * `{{solution:html}}Une probabilité…` se lisait « FauxUne probabilité… ». David (2026-12-22) :
 * des modèles propres plutôt qu'un patch du rendu ; on écrit `{{solution:html}}. Une probabilité…`
 * (« Faux. Une probabilité… »). La garde refuse le modèle qui colle encore la réponse à la phrase.
 */

import { describe, it, expect } from 'vitest';
import { checkTemplate } from '../check-template';
import { templatePublicationErrors } from '#lib/server/template-publication.ts';
import type { QuestionTemplate } from '#lib/questions/types.ts';
import { templateMarkdown } from '#lib/ubumark/index.ts';

// ============================================================================
// FIXTURES
// ============================================================================

/** Somme de deux entiers ; `etape` est la 1re étape du corrigé de la 1re variation. */
function sumTemplate(etape?: string): QuestionTemplate {
	return {
		id: 'tmp',
		title: 'Somme',
		status: 'draft',
		variations: [
			{
				statement: templateMarkdown('Calculer $${{a}} + {{b}}$$ : $?$'),
				variables: [
					{ name: 'a', expression: '1..5' },
					{ name: 'b', expression: '1..5' }
				],
				blanks: [{ expectedAnswer: '{{eval:a+b}}' }],
				correction: { steps: etape === undefined ? [] : [templateMarkdown(etape)] }
			}
		],
		grades: ['CP'],
		level: 1,
		testSpecs: [
			{
				description: 'bonne réponse',
				variables: { a: '2', b: '3' },
				answers: ['5'],
				expected: { status: 'correct' }
			}
		]
	};
}

const RAISON = /\{\{solution:html\}\}/;

function raisons(template: QuestionTemplate): string[] {
	return checkTemplate(template).reasons.filter((r) => RAISON.test(r));
}

// ============================================================================
// TESTS
// ============================================================================

describe('checkTemplate : `{{solution:html}}` collé à l’explication refusé', () => {
	it('refuse une étape qui commence par `{{solution:html}}` collé à un mot', () => {
		const rapport = checkTemplate(sumTemplate('{{solution:html}}On ajoute.'));
		expect(rapport.passed).toBe(false);
		const [raison] = raisons(sumTemplate('{{solution:html}}On ajoute.'));
		expect(raison).toMatch(/variation 1/);
		expect(raison).toMatch(/\{\{solution:html\}\}\. /);
	});

	it('refuse une phrase neuve après une espace (« Vrai Elle… »), une formule ou un guillemet collés', () => {
		expect(raisons(sumTemplate('{{solution:html}} On ajoute.'))).toHaveLength(1);
		expect(raisons(sumTemplate('{{solution:html}} « Somme » veut dire…'))).toHaveLength(1);
		expect(raisons(sumTemplate('{{solution:html}}${{a}}+{{b}}$'))).toHaveLength(1);
		expect(raisons(sumTemplate('{{solution:html}}« Somme » veut dire…'))).toHaveLength(1);
	});

	it('refuse une formule qui ouvre une phrase neuve après une espace (« Faux $a^0=1$ : … »)', () => {
		expect(raisons(sumTemplate('{{solution:html}} $a^0=1$ : on ajoute.'))).toHaveLength(1);
		expect(raisons(sumTemplate('{{solution:html}} $\\dfrac{1}{2}$ est un nombre.'))).toHaveLength(
			1
		);
	});

	it('laisse une formule qui prolonge la réponse (égalité, unité, pourcentage)', () => {
		for (const etape of [
			'{{solution:html}} $< {{a}}$ car on ajoute.',
			'{{solution:html}} $~\\unit{cm}$ : on ajoute.',
			'{{solution:html}} $\\,\\%$ des élèves.',
			'{{solution:html}} $\\approx {{a}}$.'
		]) {
			expect(raisons(sumTemplate(etape))).toEqual([]);
		}
	});

	it('laisse la réponse sujet de la phrase (« 3 est un diviseur de 21 »)', () => {
		expect(raisons(sumTemplate('{{solution:html}} est la somme.'))).toEqual([]);
		expect(raisons(sumTemplate('{{solution:html}} $= {{a}}+{{b}}$'))).toEqual([]);
	});

	it('laisse passer la réponse séparée par une ponctuation, ou seule', () => {
		for (const etape of [
			'{{solution:html}}. On ajoute.',
			'{{solution:html}} : on ajoute.',
			'{{solution:html}}, car on ajoute.',
			'{{solution:html}}'
		]) {
			expect(raisons(sumTemplate(etape))).toEqual([]);
		}
		expect(checkTemplate(sumTemplate('{{solution:html}}. On ajoute.')).passed).toBe(true);
	});

	it('ne vise pas `{{solution:html}}` au milieu d’une phrase', () => {
		expect(raisons(sumTemplate('La somme est {{solution:html}} car on ajoute.'))).toEqual([]);
	});

	it('lit aussi le corrigé partagé (valeurs communes)', () => {
		const modele = sumTemplate();
		modele.shared = { correction: { steps: [templateMarkdown('{{solution:html}}On ajoute.')] } };
		const [raison] = raisons(modele);
		expect(raison).toMatch(/valeurs communes/);
	});

	it('nomme chaque variation touchée, une seule raison', () => {
		const modele = sumTemplate('{{solution:html}}On ajoute.');
		modele.variations.push({ ...modele.variations[0] });
		const liste = raisons(modele);
		expect(liste).toHaveLength(1);
		expect(liste[0]).toMatch(/variation 1, variation 2/);
	});

	it('la publication rend la raison à l’éditeur', () => {
		const erreurs = templatePublicationErrors(sumTemplate('{{solution:html}}On ajoute.'));
		expect(erreurs.some((e) => RAISON.test(e) && /variation 1/.test(e))).toBe(true);
	});
});
