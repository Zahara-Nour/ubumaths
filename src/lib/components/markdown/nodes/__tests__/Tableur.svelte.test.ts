/**
 * Formule de tableur à l'écran (chantier `outil-formule-tableur`, outil n° 105)
 *
 * Phase 0 : la feuille (lettres des colonnes, numéros des lignes), la cellule `?` encadrée où
 * l'élève tape sa formule dans un champ texte, une rangée de touches `= + − × ÷ ( ) :` ; après
 * la validation, cellule verte ou rouge et la raison dessous ; corrigé = la formule de
 * l'élève, une formule juste, « D'autres formules sont justes. » et le tableau des essais.
 *
 * Rendu dans <main> : décor réel de l'application (`app.css` y impose des règles).
 */
import { describe, it, expect, afterEach } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page } from 'vitest/browser';
import Tableur from '../Tableur.svelte';
import FillBlanksInput from '#lib/components/question-inputs/FillBlanksInput.svelte';
import BuildAnswer from '#lib/components/questions/BuildAnswer.svelte';
import { generateInstance } from '#lib/questions/generator/instance-generator.ts';
import { templateMarkdown } from '#lib/ubumark/index.ts';
import type { QuestionTemplate } from '#lib/questions/types.ts';
import { parseTableurContent } from '#lib/ubumark/parser/tableur-parser.ts';
import { expectedTableurAnswer } from '#lib/ubumark/utils/tableur-answer.ts';

let mains: HTMLElement[] = [];
function mainElement(): HTMLElement {
	const main = document.body.appendChild(document.createElement('main'));
	mains.push(main);
	return main;
}
afterEach(() => {
	for (const m of mains) m.remove();
	mains = [];
});

const CORPS = ['  | A      | B', '1 | Nombre | Double', '2 | 7      | ?', 'attendu B2: =A2*2'];
const QUESTION = [...CORPS, 'case: 0'].join('\n');
const node = parseTableurContent(QUESTION);
const expected = expectedTableurAnswer(node.spec!, 'B2');

/** Tape dans un champ texte, comme une saisie */
function taper(champ: HTMLInputElement, valeur: string) {
	champ.value = valeur;
	champ.dispatchEvent(new Event('input', { bubbles: true }));
}

function caseVide(onChange: (v: string) => void = () => {}) {
	return { value: '', isCorrect: null as boolean | null, disabled: false, onChange };
}

describe('formule de tableur : l’écran', () => {
	it('la feuille : lettres, numéros, cellules, un champ dans la cellule ?, les touches', async () => {
		const screen = await render(Tableur, {
			target: mainElement(),
			props: { node, answers: [caseVide()] }
		});
		const entetes = [...screen.container.querySelectorAll('.tableur-entete')].map(
			(e) => e.textContent
		);
		expect(entetes).toEqual(['A', 'B', '1', '2']);
		expect(screen.container.querySelector('[data-tableur-cellule="A2"]')?.textContent?.trim()).toBe(
			'7'
		);
		expect(screen.container.querySelectorAll('input.tableur-champ')).toHaveLength(1);
		expect(screen.container.querySelector('input.tableur-champ')?.getAttribute('maxlength')).toBe(
			'200'
		);
		expect(screen.container.querySelectorAll('math-field')).toHaveLength(0);
		const touches = [...screen.container.querySelectorAll('.tableur-touche')].map(
			(b) => b.textContent
		);
		expect(touches).toEqual(['=', '+', '−', '×', '÷', '(', ')', ':']);
		await expect.element(page.getByLabelText('Formule de la cellule B2')).toBeVisible();
	});

	it('saisie et touches : la réponse est la formule tapée', async () => {
		const reponses: string[] = [];
		const answer = $state(
			caseVide((v: string) => {
				reponses.push(v);
				answer.value = v;
			})
		);
		const screen = await render(Tableur, {
			target: mainElement(),
			props: { node, answers: [answer] }
		});
		const champ = screen.container.querySelector<HTMLInputElement>('input.tableur-champ')!;
		taper(champ, 'A2');
		expect(reponses.at(-1)).toBe('A2');
		champ.focus();
		champ.setSelectionRange(0, 0);
		await page.getByRole('button', { name: 'Écrire =' }).click();
		expect(reponses.at(-1)).toBe('=A2');
		champ.setSelectionRange(3, 3);
		await page.getByRole('button', { name: 'Écrire ×' }).click();
		expect(reponses.at(-1)).toBe('=A2×');
	});

	it('hors question : aucun champ, cellule vide ; solution: oui y écrit la formule', async () => {
		const cours = parseTableurContent(CORPS.join('\n'));
		const vide = await render(Tableur, { target: mainElement(), props: { node: cours } });
		expect(vide.container.querySelectorAll('input')).toHaveLength(0);
		expect(vide.container.querySelector('[data-tableur-case="B2"]')?.textContent?.trim()).toBe('');
		expect(vide.container.querySelectorAll('.tableur-touche')).toHaveLength(0);
		const solution = parseTableurContent([...CORPS, 'solution: oui'].join('\n'));
		const plein = await render(Tableur, { target: mainElement(), props: { node: solution } });
		expect(plein.container.querySelector('[data-tableur-case="B2"]')?.textContent?.trim()).toBe(
			'=A2*2'
		);
	});

	it('faux : cellule rouge, la raison dessous, plus de touches', async () => {
		const screen = await render(Tableur, {
			target: mainElement(),
			props: {
				node,
				answers: [{ ...caseVide(), value: '=A2*3', isCorrect: false }],
				expected: [expected]
			}
		});
		expect(
			screen.container.querySelector('[data-tableur-case="B2"]')?.getAttribute('data-etat')
		).toBe('faux');
		expect(screen.container.querySelectorAll('.tableur-touche')).toHaveLength(0);
		await expect.element(page.getByText('Ta formule donne 21 au lieu de 14.')).toBeVisible();
	});

	it('juste : cellule verte', async () => {
		const screen = await render(Tableur, {
			target: mainElement(),
			props: {
				node,
				answers: [{ ...caseVide(), value: '=A2+A2', isCorrect: true }],
				expected: [expected]
			}
		});
		expect(screen.container.querySelector('[data-tableur]')?.getAttribute('data-etat')).toBe(
			'juste'
		);
	});

	it('bloc en erreur, erreurs montrées : la liste pour l’auteur', async () => {
		await render(Tableur, {
			target: mainElement(),
			props: { node: parseTableurContent('  | A | B\n1 | 7 | 14'), showErrors: true }
		});
		await expect.element(page.getByText('Bloc tableur : question non affichée')).toBeVisible();
	});
});

describe('formule de tableur : dans la question (FillBlanksInput)', () => {
	it('deux cellules ?, deux champs : chaque formule tapée est la réponse de sa case', async () => {
		const generated = generateInstance(
			{
				id: 'test-tableur',
				title: 'Tableur',
				status: 'draft',
				variations: [
					{
						statement: templateMarkdown(
							[
								'Complète la feuille.',
								'',
								'```tableur',
								'  | A | B | C',
								'1 | 5 | ? | ?',
								'attendu B1: =A1+4',
								'attendu C1: =B1*3',
								'```'
							].join('\n')
						)
					}
				],
				grades: ['6'],
				level: 1
			} as QuestionTemplate,
			42
		);
		if (!generated.success) throw new Error(generated.errors.join(' ; '));
		const props = $state({
			statement: generated.instance.statement,
			blanks: generated.instance.blanks ?? [],
			values: [] as string[],
			validationResults: []
		});
		const screen = await render(FillBlanksInput, { target: mainElement(), props });
		const champs = screen.container.querySelectorAll<HTMLInputElement>('input.tableur-champ');
		expect(champs).toHaveLength(2);
		taper(champs[0], '=A1+4');
		taper(champs[1], '=b1*3');
		expect(props.values.slice(0, 2)).toEqual(['=A1+4', '=b1*3']);
	});
});

describe('formule de tableur : le corrigé (BuildAnswer)', () => {
	it('sans réponse : la formule de l’auteur et « D’autres formules sont justes. »', async () => {
		const screen = await render(BuildAnswer, {
			target: mainElement(),
			props: {
				kind: 'tableur',
				source: CORPS.join('\n'),
				answer: null,
				status: 'solution',
				expected: [expected]
			}
		});
		expect(screen.container.querySelector('[data-tableur-case="B2"]')?.textContent?.trim()).toBe(
			'=A2*2'
		);
		expect(screen.container.textContent).toContain('Une formule juste :');
		expect(screen.container.textContent).toContain('D’autres formules sont justes.');
		expect(screen.container.querySelectorAll('.tableur-essais')).toHaveLength(0);
	});

	it('avec =14 : sa formule en rouge, le message, le tableau des essais', async () => {
		const screen = await render(BuildAnswer, {
			target: mainElement(),
			props: {
				kind: 'tableur',
				source: CORPS.join('\n'),
				answer: '=14',
				status: 'incorrect',
				expected: [expected]
			}
		});
		expect(screen.container.querySelector('.tableur-code[data-etat="faux"]')?.textContent).toBe(
			'=14'
		);
		expect(screen.container.textContent).toMatch(/Une formule doit utiliser les cellules\./);
		const lignes = screen.container.querySelectorAll('.tableur-essais tbody tr');
		// Ici, 3 grilles au seuil (A2 = 1, 2, 3 : constante 2 de =A2*2), 5 grilles tirées
		expect(lignes).toHaveLength(9);
		expect(lignes[0].textContent).toContain('Ici');
		expect(lignes[1].textContent).toMatch(/A2 = \d+/);
		expect(screen.container.querySelectorAll('.tableur-essai-faux').length).toBeGreaterThan(0);
	});
});
