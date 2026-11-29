/**
 * Garde : jamais `\dots` dans un modèle publié
 *
 * MathLive ne connaît pas `\dots` (`convertLatexToMarkup` → `ML__error`) : l'élève verrait la
 * commande brute. 20 modèles publiés en portaient, corrigés le 2026-11-29 (chantier
 * `dots-ldots`, #3411). La garde refuse la publication d'un modèle qui en porte encore un ;
 * un brouillon peut le garder (`checkTemplate` ne tourne qu'à la publication et dans les scripts).
 */

import { describe, it, expect } from 'vitest';
import { checkTemplate } from '../check-template';
import { templatePublicationErrors } from '#lib/server/template-publication.ts';
import type { QuestionTemplate } from '#lib/questions/types.ts';
import { templateMarkdown } from '#lib/ubumark/index.ts';

// ============================================================================
// FIXTURES
// ============================================================================

/** Somme de deux entiers ; `ecriture` est glissée dans l'énoncé de la 1re variation. */
function sumTemplate(ecriture = ''): QuestionTemplate {
	return {
		id: 'tmp',
		title: 'Somme',
		status: 'draft',
		variations: [
			{
				statement: templateMarkdown('Calculer $${{a}} + {{b}}$$ ' + ecriture + ' : $?$'),
				variables: [
					{ name: 'a', expression: '1..5' },
					{ name: 'b', expression: '1..5' }
				],
				blanks: [{ expectedAnswer: '{{eval:a+b}}' }],
				correction: { steps: [] }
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

const RAISON = /\\dots/;

function dotsReasons(template: QuestionTemplate): string[] {
	return checkTemplate(template).reasons.filter((r) => RAISON.test(r));
}

// ============================================================================
// TESTS
// ============================================================================

describe('checkTemplate : `\\dots` refusé', () => {
	it('refuse `\\dots` dans un énoncé', () => {
		const rapport = checkTemplate(sumTemplate('(comme $1+2+\\dots+n$)'));
		expect(rapport.passed).toBe(false);
		expect(rapport.reasons.some((r) => RAISON.test(r))).toBe(true);
	});

	it('la raison dit où et quoi écrire à la place', () => {
		const [raison] = dotsReasons(sumTemplate('$\\{1, \\dots, n\\}$'));
		expect(raison).toMatch(/variation 1/);
		expect(raison).toMatch(/\\cdots/);
		expect(raison).toMatch(/\\ldots/);
	});

	it('refuse `\\dots` en fin de texte (rien après)', () => {
		const modele = sumTemplate();
		modele.description = 'Suite 1, 2, \\dots';
		const [raison] = dotsReasons(modele);
		expect(raison).toMatch(/description/);
	});

	it('refuse `\\dots` dans la consigne (affichée avant l’énoncé)', () => {
		const modele = sumTemplate();
		modele.exerciseInstruction = 'Compléter $1+\\dots$';
		const [raison] = dotsReasons(modele);
		expect(raison).toMatch(/consigne/);
	});

	it('ne vise pas le mot « dots » sans barre', () => {
		expect(dotsReasons(sumTemplate('(dots)'))).toEqual([]);
	});

	it('refuse `\\dots` dans les valeurs communes (corrigé partagé)', () => {
		const modele = sumTemplate();
		modele.shared = { correction: { steps: [templateMarkdown('On ajoute $1+\\dots$')] } };
		const [raison] = dotsReasons(modele);
		expect(raison).toMatch(/valeurs communes/);
	});

	it('refuse `\\dots` dans une réponse attendue (affichée au corrigé)', () => {
		const modele = sumTemplate();
		modele.variations[0].blanks = [{ expectedAnswer: '1, 2, \\dots' }];
		expect(dotsReasons(modele)).toHaveLength(1);
	});

	it('nomme chaque variation touchée, une seule raison', () => {
		const modele = sumTemplate('$x = \\dots$');
		modele.variations.push({ ...modele.variations[0] });
		const raisons = dotsReasons(modele);
		expect(raisons).toHaveLength(1);
		expect(raisons[0]).toMatch(/variation 1/);
		expect(raisons[0]).toMatch(/variation 2/);
	});

	it('laisse passer `\\ldots`, `\\cdots`, `\\vdots`, `\\ddots`', () => {
		const modele = sumTemplate('$1+\\cdots+n$, $\\{1,\\ldots,n\\}$, $\\vdots$, $\\ddots$');
		expect(dotsReasons(modele)).toEqual([]);
		expect(checkTemplate(modele).passed).toBe(true);
	});

	it('ne vise pas une commande plus longue (`\\dotsc`, `\\dotsb`)', () => {
		expect(dotsReasons(sumTemplate('$a_1,\\dotsc,a_n$ et $a_1+\\dotsb+a_n$'))).toEqual([]);
	});

	it('la publication (modèle seul ou par lot) rend la raison à l’éditeur', () => {
		const erreurs = templatePublicationErrors(sumTemplate('$1+\\dots+n$'));
		expect(erreurs.some((e) => RAISON.test(e) && /variation 1/.test(e))).toBe(true);
	});

	it('ignore les specs de test (jamais affichées à l’élève)', () => {
		const modele = sumTemplate();
		modele.testSpecs!.push({
			description: 'réponse avec des points',
			variables: { a: '2', b: '3' },
			answers: ['\\dots'],
			expected: { status: 'incorrect' }
		});
		expect(dotsReasons(modele)).toEqual([]);
	});
});
