/**
 * Grille à rayer à l'écran (chantier `docs/archive/wip/comptes-mere-ubu-progress.md`, PR 1)
 *
 * Phase 0 : l'élève touche une case, elle est barrée ; la retoucher la remet ; rien ne change
 * dans les totaux pendant qu'il cherche (Q3) ; réponse = les cases rayées en texte ; après la
 * validation, le cadre vert ou rouge, les totaux des lignes et colonnes fausses en rouge ;
 * corrigé = la grille rayée et le calcul de chaque ligne.
 *
 * Rendu dans <main> : décor réel de l'application (`app.css` y impose des règles).
 */
import { describe, it, expect, afterEach } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page } from 'vitest/browser';
import Rayer from '../Rayer.svelte';
import FillBlanksInput from '#lib/components/question-inputs/FillBlanksInput.svelte';
import BuildAnswer from '#lib/components/questions/BuildAnswer.svelte';
import { generateInstance } from '#lib/questions/generator/instance-generator.ts';
import { templateMarkdown } from '#lib/ubumark/index.ts';
import type { QuestionTemplate } from '#lib/questions/types.ts';
import { parseRayerContent } from '#lib/ubumark/parser/rayer-parser.ts';
import {
	calculDeLigne,
	casesRayees,
	ecrireRayees,
	expectedRayerAnswer,
	readExpectedRayerAnswer
} from '#lib/ubumark/utils/rayer-answer.ts';
import type { Case } from '#lib/ubumark/types/rayer.ts';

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

const QUESTION = [
	'grille: 4 x 3',
	'nombres: relatifs de -9 à 9',
	'rayer: oui',
	'graine: 11',
	'case: 0'
].join('\n');
const node = parseRayerContent(QUESTION);
const spec = node.spec!;
const solution = casesRayees(spec.rayees);

/** Le bouton d'une case */
const caseDe = (c: Case) =>
	page.getByRole('button', { name: new RegExp(`^ligne ${c.ligne}, colonne ${c.col} :`) });

describe('grille à rayer : le geste', () => {
	it('toucher une case la raye, la retoucher la remet ; « Tout remettre »', async () => {
		const screen = await render(Rayer, { target: mainElement(), props: { node } });
		const c = { ligne: 1, col: 1 };
		await expect.element(caseDe(c)).toHaveAttribute('aria-pressed', 'false');
		await caseDe(c).click();
		await expect.element(caseDe(c)).toHaveAttribute('aria-pressed', 'true');
		await expect.element(page.getByText('1 case rayée.')).toBeVisible();
		await caseDe({ ligne: 2, col: 3 }).click();
		await expect.element(page.getByText('2 cases rayées.')).toBeVisible();
		// Q3 : aucun total ne s'allume pendant qu'il cherche
		expect(screen.container.querySelectorAll('.rayer-total-faux')).toHaveLength(0);
		await caseDe(c).click();
		await expect.element(caseDe(c)).toHaveAttribute('aria-pressed', 'false');
		await page.getByRole('button', { name: 'Tout remettre' }).click();
		await expect.element(caseDe({ ligne: 2, col: 3 })).toHaveAttribute('aria-pressed', 'false');
	});

	it('les totaux : un par ligne, un par colonne', async () => {
		const screen = await render(Rayer, { target: mainElement(), props: { node } });
		expect(screen.container.querySelectorAll('.rayer-total')).toHaveLength(
			spec.lignes + spec.colonnes
		);
		expect(screen.container.querySelectorAll('.rayer-case')).toHaveLength(12);
	});

	it('sans rayer: la grille seule, aucun bouton ; solution: oui raye les bonnes cases', async () => {
		const affichage = parseRayerContent('grille: 4 x 3\nnombres: relatifs\ngraine: 11');
		const screen = await render(Rayer, { target: mainElement(), props: { node: affichage } });
		expect(screen.container.querySelectorAll('button')).toHaveLength(0);
		expect(screen.container.querySelectorAll('.rayer-case')).toHaveLength(12);
		expect(screen.container.querySelectorAll('.rayer-rayee')).toHaveLength(0);
		const avec = parseRayerContent('grille: 4 x 3\nnombres: relatifs\ngraine: 11\nsolution: oui');
		const autre = await render(Rayer, { target: mainElement(), props: { node: avec } });
		expect(autre.container.querySelectorAll('.rayer-rayee')).toHaveLength(
			casesRayees(avec.spec!.rayees).length
		);
	});

	it('grille dessinée : son nom accessible dit les cases rayées', async () => {
		const avec = parseRayerContent('grille: 4 x 3\nnombres: relatifs\ngraine: 11\nsolution: oui');
		const screen = await render(Rayer, { target: mainElement(), props: { node: avec } });
		const [premiere] = casesRayees(avec.spec!.rayees);
		const nom = screen.container.querySelector('[role="img"]')?.getAttribute('aria-label') ?? '';
		expect(nom).toContain(`cases rayées : ligne ${premiere.ligne} colonne ${premiere.col}`);
	});

	it('bloc en erreur, erreurs montrées : la liste pour l’auteur', async () => {
		await render(Rayer, {
			target: mainElement(),
			props: { node: parseRayerContent('grille: 9 x 4'), showErrors: true }
		});
		await expect.element(page.getByText('Bloc rayer : question non affichée')).toBeVisible();
	});
});

describe('grille à rayer : dans la question (FillBlanksInput)', () => {
	it('les bonnes cases touchées deviennent la réponse', async () => {
		const generated = generateInstance(
			{
				id: 'test-rayer',
				title: 'Grille à rayer',
				status: 'draft',
				variations: [
					{
						statement: templateMarkdown(
							['Raye des nombres.', '', '```rayer', 'grille: 4 x 4', 'rayer: oui', '```'].join('\n')
						)
					}
				],
				grades: ['6'],
				level: 1
			} as QuestionTemplate,
			42
		);
		if (!generated.success) throw new Error(generated.errors.join(' ; '));
		const corps = generated.instance.statement.split('```rayer\n')[1].split('\n```')[0];
		const bonnes = casesRayees(parseRayerContent(corps).spec!.rayees);
		const props = $state({
			statement: generated.instance.statement,
			blanks: generated.instance.blanks ?? [],
			values: [] as string[],
			validationResults: []
		});
		await render(FillBlanksInput, { target: mainElement(), props });
		for (const c of [...bonnes].reverse()) await caseDe(c).click();
		expect(props.values[0]).toBe(ecrireRayees(bonnes));
	});
});

describe('grille à rayer : après la validation', () => {
	const expected = expectedRayerAnswer(spec);

	it('faux : verrouillée, les totaux faux en rouge, et pourquoi', async () => {
		// La solution moins sa première case : sa ligne et sa colonne ne tombent plus juste
		const [premiere, ...reste] = solution;
		const answer = {
			value: ecrireRayees(reste),
			isCorrect: false,
			disabled: false,
			onChange: () => {}
		};
		const screen = await render(Rayer, {
			target: mainElement(),
			props: { node, answer, expected }
		});
		const faux = [...screen.container.querySelectorAll('.rayer-total-faux')].map((e) =>
			e.getAttribute('data-rayer-total')
		);
		expect(faux.sort()).toEqual([`c${premiere.col}`, `l${premiere.ligne}`]);
		expect(screen.container.querySelector('.rayer-cadre-faux')).not.toBeNull();
		expect(screen.container.querySelectorAll('button[aria-disabled="false"]')).toHaveLength(0);
		expect(page.getByRole('button', { name: 'Tout remettre' }).elements()).toHaveLength(0);
	});

	it('juste : le cadre vert, aucun total en rouge', async () => {
		const answer = {
			value: ecrireRayees(solution),
			isCorrect: true,
			disabled: false,
			onChange: () => {}
		};
		const screen = await render(Rayer, {
			target: mainElement(),
			props: { node, answer, expected }
		});
		expect(screen.container.querySelector('.rayer-cadre-juste')).not.toBeNull();
		expect(screen.container.querySelectorAll('.rayer-total-faux')).toHaveLength(0);
	});

	it('bonne réponse affichée (BuildAnswer, sans réponse) : la grille rayée et les calculs', async () => {
		const screen = await render(BuildAnswer, {
			target: mainElement(),
			props: {
				kind: 'rayer',
				source: QUESTION,
				answer: null,
				status: 'solution',
				expected: [expected]
			}
		});
		expect(screen.container.querySelectorAll('.rayer-rayee')).toHaveLength(solution.length);
		const attendu = readExpectedRayerAnswer(expected)!;
		for (let l = 0; l < spec.lignes; l++) {
			expect(screen.container.textContent).toContain(calculDeLigne(attendu, l));
		}
	});

	it('copie corrigée (BuildAnswer, réponse fausse) : sa grille, le message, puis la grille juste', async () => {
		const screen = await render(BuildAnswer, {
			target: mainElement(),
			props: {
				kind: 'rayer',
				source: QUESTION,
				answer: '',
				status: 'incorrect',
				expected: [expected]
			}
		});
		// Rien de rayé : sa grille sans case rayée, puis la grille juste
		expect(screen.container.querySelectorAll('.rayer-rayee')).toHaveLength(solution.length);
		expect(screen.container.textContent).toContain('La grille juste');
	});
});
