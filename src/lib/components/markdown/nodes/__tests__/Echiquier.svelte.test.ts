/**
 * Échiquier à l'écran (chantier `outil-echiquier`, outil n° 67)
 *
 * Phase 0 : l'élève part d'une ligne et d'une colonne, choisit les en-têtes et les données
 * dans des listes, ajoute et retire des lignes et des colonnes ; la réponse = le tableau en
 * JSON ; après la validation, en-têtes et cases fausses en rouge ; corrigé = le tableau de
 * l'auteur et « L'ordre des lignes et des colonnes ne compte pas. »
 *
 * Rendu dans <main> : décor réel de l'application (`app.css` y impose des règles).
 */
import { describe, it, expect, afterEach } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page } from 'vitest/browser';
import Echiquier from '../Echiquier.svelte';
import FillBlanksInput from '#lib/components/question-inputs/FillBlanksInput.svelte';
import BuildAnswer from '#lib/components/questions/BuildAnswer.svelte';
import { generateInstance } from '#lib/questions/generator/instance-generator.ts';
import { templateMarkdown } from '#lib/ubumark/index.ts';
import type { QuestionTemplate } from '#lib/questions/types.ts';
import { parseEchiquierContent } from '#lib/ubumark/parser/echiquier-parser.ts';
import {
	ecrireTableau,
	expectedEchiquierAnswer,
	lireReponseEchiquier
} from '#lib/ubumark/utils/echiquier-answer.ts';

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

const CORPS = [
	'lignes: prix unitaire ; masse totale ; prix total',
	'colonnes: pommes',
	'cases: 3 €/kg ; 5 kg ; ?',
	'autres lignes: durée',
	'autres colonnes: total',
	'construire: oui'
];
const QUESTION = [...CORPS, 'case: 0'].join('\n');
const node = parseEchiquierContent(QUESTION);
const expected = expectedEchiquierAnswer(node.spec!);

/** Une case de question qui garde sa réponse (comme FillBlanksInput) */
function caseQuestion() {
	const reponses: string[] = [];
	const answer = $state({
		value: '',
		isCorrect: null as boolean | null,
		disabled: false,
		onChange: (v: string) => {
			reponses.push(v);
			answer.value = v;
		}
	});
	return { answer, reponses };
}

describe('échiquier : l’écran', () => {
	it('départ : une ligne, une colonne, des listes, les boutons d’ajout', async () => {
		const screen = await render(Echiquier, {
			target: mainElement(),
			props: { node, answer: caseQuestion().answer }
		});
		expect(screen.container.querySelectorAll('[data-echiquier-ligne]')).toHaveLength(1);
		expect(screen.container.querySelectorAll('[data-echiquier-colonne]')).toHaveLength(1);
		await expect.element(page.getByRole('button', { name: '+ Ligne' })).toBeVisible();
		await expect.element(page.getByRole('button', { name: '+ Colonne' })).toBeVisible();
	});

	it('choisir un en-tête et ajouter une ligne : la réponse est le tableau', async () => {
		const { answer, reponses } = caseQuestion();
		await render(Echiquier, { target: mainElement(), props: { node, answer } });
		await page.getByRole('combobox', { name: 'Colonne 1 : à choisir' }).click();
		await page.getByRole('option', { name: 'pommes' }).click();
		await page.getByRole('button', { name: '+ Ligne' }).click();
		expect(lireReponseEchiquier(reponses[reponses.length - 1])).toEqual({
			lignes: ['', ''],
			colonnes: ['pommes'],
			cases: [[''], ['']]
		});
	});

	it('« + Ligne » sur le tableau neuf, rien de choisi : la ligne est ajoutée', async () => {
		const { answer, reponses } = caseQuestion();
		const screen = await render(Echiquier, { target: mainElement(), props: { node, answer } });
		await page.getByRole('button', { name: '+ Ligne' }).click();
		expect(lireReponseEchiquier(reponses[reponses.length - 1])).toEqual({
			lignes: ['', ''],
			colonnes: [''],
			cases: [[''], ['']]
		});
		await expect
			.poll(() => screen.container.querySelectorAll('[data-echiquier-ligne]').length)
			.toBe(2);
	});

	it('un en-tête déjà pris n’est plus proposé ailleurs', async () => {
		const { answer } = caseQuestion();
		answer.value = ecrireTableau({
			lignes: ['durée', ''],
			colonnes: ['pommes'],
			cases: [[''], ['']]
		});
		await render(Echiquier, { target: mainElement(), props: { node, answer } });
		await page.getByRole('combobox', { name: 'Ligne 2 : à choisir' }).click();
		await expect.element(page.getByRole('option', { name: 'masse totale' })).toBeVisible();
		expect(page.getByRole('option', { name: 'durée' }).elements()).toHaveLength(0);
	});

	it('retirer une ligne', async () => {
		const { answer, reponses } = caseQuestion();
		answer.value = ecrireTableau({
			lignes: ['durée', 'prix total'],
			colonnes: ['pommes'],
			cases: [[''], ['?']]
		});
		await render(Echiquier, { target: mainElement(), props: { node, answer } });
		await page.getByRole('button', { name: 'Retirer la ligne durée' }).click();
		expect(lireReponseEchiquier(reponses[reponses.length - 1])).toEqual({
			lignes: ['prix total'],
			colonnes: ['pommes'],
			cases: [['?']]
		});
	});

	it('validé faux : la ligne en trop barrée en rouge, la raison dessous, plus de boutons', async () => {
		const { answer } = caseQuestion();
		answer.value = ecrireTableau({
			lignes: ['prix unitaire', 'masse totale', 'prix total', 'durée'],
			colonnes: ['pommes'],
			cases: [['3 €/kg'], ['5 kg'], ['?'], ['']]
		});
		answer.isCorrect = false;
		const screen = await render(Echiquier, {
			target: mainElement(),
			props: { node, answer, expected }
		});
		const faux = screen.container.querySelectorAll('.echiquier-faux');
		expect([...faux].map((e) => e.getAttribute('data-echiquier-ligne'))).toEqual(['3']);
		expect(screen.container.textContent).toContain('La ligne « durée » ne sert pas.');
		expect(page.getByRole('button', { name: '+ Ligne' }).elements()).toHaveLength(0);
	});

	it('hors question : tableau vide 4 × 2 et les listes en texte', async () => {
		const screen = await render(Echiquier, {
			target: mainElement(),
			props: { node: parseEchiquierContent(CORPS.join('\n')) }
		});
		expect(screen.container.querySelectorAll('[data-echiquier-ligne]')).toHaveLength(4);
		expect(screen.container.querySelectorAll('[data-echiquier-colonne]')).toHaveLength(2);
		expect(screen.container.textContent).toContain(
			'durée ; masse totale ; prix total ; prix unitaire'
		);
	});

	it('sans construire : le tableau de l’auteur', async () => {
		const screen = await render(Echiquier, {
			target: mainElement(),
			props: { node: parseEchiquierContent(CORPS.slice(0, 3).join('\n')) }
		});
		expect(screen.container.querySelector('[data-echiquier-case="0,0"]')?.textContent?.trim()).toBe(
			'3 €/kg'
		);
	});
});

describe('échiquier : dans la question (FillBlanksInput)', () => {
	it('le tableau construit devient la réponse de la case', async () => {
		const generated = generateInstance(
			{
				id: 'test-echiquier',
				title: 'Échiquier',
				status: 'draft',
				variations: [
					{
						statement: templateMarkdown(
							['Construis l’échiquier.', '', '```echiquier', ...CORPS, '```'].join('\n')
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
		await render(FillBlanksInput, { target: mainElement(), props });
		await page.getByRole('combobox', { name: 'Ligne 1 : à choisir' }).click();
		await page.getByRole('option', { name: 'prix total' }).click();
		expect(lireReponseEchiquier(props.values[0])?.lignes).toEqual(['prix total']);
	});
});

describe('échiquier : le corrigé (BuildAnswer)', () => {
	it('sans réponse : le tableau de l’auteur et « l’ordre ne compte pas »', async () => {
		const screen = await render(BuildAnswer, {
			target: mainElement(),
			props: {
				kind: 'echiquier',
				source: QUESTION,
				answer: null,
				status: 'solution',
				expected: [expected]
			}
		});
		expect(screen.container.querySelectorAll('[data-echiquier-ligne]')).toHaveLength(3);
		expect(screen.container.textContent).toContain(
			"L'ordre des lignes et des colonnes ne compte pas."
		);
	});

	it('avec la réponse de l’élève, fausse : la case fausse en rouge', async () => {
		const screen = await render(BuildAnswer, {
			target: mainElement(),
			props: {
				kind: 'echiquier',
				source: QUESTION,
				answer: ecrireTableau({
					lignes: ['prix total', 'masse totale', 'prix unitaire'],
					colonnes: ['pommes'],
					cases: [['5 kg'], ['5 kg'], ['3 €/kg']]
				}),
				status: 'incorrect',
				expected: [expected]
			}
		});
		const faux = [...screen.container.querySelectorAll('.echiquier-faux')].map((e) =>
			e.getAttribute('data-echiquier-case')
		);
		expect(faux).toEqual(['0,0']);
		expect(screen.container.textContent).toContain("n'est pas la bonne");
	});
});

describe('échiquier : griser (PR 2)', () => {
	const GRISER = [
		'lignes: prix unitaire ; masse ; prix total',
		'colonnes: pommes ; poires',
		'cases: 3 €/kg | 4 €/kg ; 5 kg | 2 kg ; ? | ',
		'construire: oui',
		'griser: poires'
	];
	const nodeGriser = parseEchiquierContent([...GRISER, 'case: 0'].join('\n'));
	const expectedGriser = expectedEchiquierAnswer(nodeGriser.spec!);
	const JUSTE = {
		lignes: ['prix unitaire', 'masse', 'prix total'],
		colonnes: ['pommes', 'poires'],
		cases: [
			['3 €/kg', '4 €/kg'],
			['5 kg', '2 kg'],
			['?', '']
		]
	};
	const grisees = (container: HTMLElement) =>
		[...container.querySelectorAll('[data-grise]')].map(
			(e) =>
				e.getAttribute('data-echiquier-ligne') ??
				e.getAttribute('data-echiquier-colonne') ??
				e.getAttribute('data-echiquier-case')
		);

	it('sans griser: aucun bouton « Griser »', async () => {
		await render(Echiquier, {
			target: mainElement(),
			props: { node, answer: caseQuestion().answer }
		});
		expect(page.getByRole('button', { name: /^Griser/ }).elements()).toHaveLength(0);
	});

	it('« Griser » sous l’en-tête : la colonne grisée, le bouton devient « Réactiver »', async () => {
		const { answer, reponses } = caseQuestion();
		answer.value = ecrireTableau(JUSTE);
		const screen = await render(Echiquier, {
			target: mainElement(),
			props: { node: nodeGriser, answer }
		});
		await page.getByRole('button', { name: 'Griser la colonne poires' }).click();
		expect(lireReponseEchiquier(reponses[reponses.length - 1])?.colonnesGrises).toEqual([1]);
		await expect
			.element(page.getByRole('button', { name: 'Réactiver la colonne poires' }))
			.toBeVisible();
		await expect.poll(() => grisees(screen.container)).toEqual(['1', '0,1', '1,1', '2,1']);
		await page.getByRole('button', { name: 'Réactiver la colonne poires' }).click();
		expect(lireReponseEchiquier(reponses[reponses.length - 1])?.colonnesGrises).toEqual([]);
	});

	it('retirer une ligne : les rangs grisés suivent, la ligne retirée perd son grisage', async () => {
		const { answer, reponses } = caseQuestion();
		answer.value = ecrireTableau({ ...JUSTE, lignesGrises: [0, 2] });
		await render(Echiquier, { target: mainElement(), props: { node: nodeGriser, answer } });
		await page.getByRole('button', { name: 'Retirer la ligne prix unitaire' }).click();
		expect(lireReponseEchiquier(reponses[reponses.length - 1])?.lignesGrises).toEqual([1]);
	});

	it('validé faux, grisage oublié : la colonne marquée, la raison dessous', async () => {
		const { answer } = caseQuestion();
		answer.value = ecrireTableau(JUSTE);
		answer.isCorrect = false;
		const screen = await render(Echiquier, {
			target: mainElement(),
			props: { node: nodeGriser, answer, expected: expectedGriser }
		});
		const marques = [...screen.container.querySelectorAll('.echiquier-gris-faux')].map((e) =>
			e.getAttribute('data-echiquier-colonne')
		);
		expect(marques).toEqual(['1']);
		expect(screen.container.textContent).toContain(
			'Ton tableau est juste, mais la colonne « poires » ne sert pas : grise-la.'
		);
		expect(page.getByRole('button', { name: /Griser/ }).elements()).toHaveLength(0);
	});

	it('sans construire : le tableau de l’auteur, la colonne à griser grisée', async () => {
		const screen = await render(Echiquier, {
			target: mainElement(),
			props: {
				node: parseEchiquierContent(GRISER.filter((l) => l !== 'construire: oui').join('\n'))
			}
		});
		expect(grisees(screen.container)).toEqual(['1', '0,1', '1,1', '2,1']);
	});

	it('corrigé sans réponse : la colonne à griser grisée', async () => {
		const screen = await render(BuildAnswer, {
			target: mainElement(),
			props: {
				kind: 'echiquier',
				source: [...GRISER, 'case: 0'].join('\n'),
				answer: null,
				status: 'solution',
				expected: [expectedGriser]
			}
		});
		expect(grisees(screen.container)).toEqual(['1', '0,1', '1,1', '2,1']);
	});
});
