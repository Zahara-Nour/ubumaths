/**
 * Grille à traverser à l'écran (chantier `peages`, comportements validés le 2026-12-26)
 *
 * L'élève touche la première case, puis une voisine de la dernière ; toucher la dernière
 * l'efface ; rien ne lui dit son nombre ni la réaction d'un contrôle avant la validation ;
 * corrigé = le bon chemin et le nombre après chaque case.
 *
 * Rendu dans <main> : décor réel de l'application (`app.css` y impose des règles).
 */
import { describe, it, expect, afterEach, vi } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { page, userEvent } from 'vitest/browser';
import Traverser from '../Traverser.svelte';
import BuildAnswer from '#lib/components/questions/BuildAnswer.svelte';
import FillBlanksInput from '#lib/components/question-inputs/FillBlanksInput.svelte';
import { generateInstance } from '#lib/questions/generator/instance-generator.ts';
import type { QuestionTemplate } from '#lib/questions/types.ts';
import { templateMarkdown } from '#lib/ubumark/index.ts';
import { parseTraverserContent } from '#lib/ubumark/parser/traverser-parser.ts';
import { ecrireChemin } from '#lib/ubumark/utils/labyrinthe-answer.ts';
import {
	cheminDit,
	expectedTraverserAnswer,
	traverserAnswerVerdict
} from '#lib/ubumark/utils/traverser-answer.ts';
import type { Case } from '#lib/ubumark/types/traverser.ts';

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

const CORPS = ['grille: 3 x 3', 'contrôles: comparaison, multiple'];
const SOURCE = [...CORPS, 'traverser: oui', 'graine: 11', 'case: 0'].join('\n');
const node = parseTraverserContent(SOURCE);
const spec = node.spec!;
const expected = expectedTraverserAnswer(spec);

const caseDe = (c: Case) =>
	page.getByRole('button', { name: new RegExp(`^ligne ${c.ligne}, colonne ${c.col} :`) });
const pris = (c: Case, oui: boolean) =>
	expect.element(caseDe(c)).toHaveAttribute('aria-pressed', String(oui));
const [A1, B1, A2] = [
	{ ligne: 1, col: 1 },
	{ ligne: 1, col: 2 },
	{ ligne: 2, col: 1 }
];

/** Chemin direct vers la sortie, faux : la grille n'a qu'une solution */
const FAUX = [
	[A1, B1, { ligne: 1, col: 3 }, { ligne: 2, col: 3 }, { ligne: 3, col: 3 }],
	[A1, A2, { ligne: 3, col: 1 }, { ligne: 3, col: 2 }, { ligne: 3, col: 3 }]
]
	.map(ecrireChemin)
	.find((c) => !traverserAnswerVerdict(c, expected).juste)!;

describe('grille à traverser : le geste', () => {
	it('la première case d’abord, puis une voisine ; une case lointaine ne répond pas', async () => {
		await render(Traverser, { target: mainElement(), props: { node } });
		await caseDe({ ligne: 3, col: 3 }).click({ force: true });
		await pris({ ligne: 3, col: 3 }, false);
		await caseDe(A1).click();
		await caseDe({ ligne: 2, col: 2 }).click({ force: true });
		await pris({ ligne: 2, col: 2 }, false);
		await caseDe(B1).click();
		await pris(B1, true);
		await expect.element(page.getByText('2 cases dans ton chemin.')).toBeVisible();
	});

	it('toucher la dernière l’efface, pas une autre case prise ; « Tout effacer »', async () => {
		await render(Traverser, { target: mainElement(), props: { node } });
		await caseDe(A1).click();
		await caseDe(B1).click();
		await caseDe(A1).click({ force: true });
		await pris(A1, true);
		await caseDe(B1).click();
		await pris(B1, false);
		await page.getByRole('button', { name: 'Tout effacer' }).click();
		await pris(A1, false);
	});

	it('au clavier : les flèches vont d’une case à l’autre, Entrée la prend', async () => {
		await render(Traverser, { target: mainElement(), props: { node } });
		(caseDe(A1).element() as HTMLElement).focus();
		await userEvent.keyboard('{Enter}{ArrowRight}{Enter}');
		await pris(A1, true);
		await pris(B1, true);
	});

	it('pendant la recherche : ni nombre en cours, ni case bloquée', async () => {
		const screen = await render(Traverser, {
			target: mainElement(),
			props: {
				node,
				expected,
				answer: { value: FAUX, isCorrect: null, disabled: false, onChange: vi.fn() }
			}
		});
		// Les rangs 1 à 5, rien d'autre
		const rangs = [...screen.container.querySelectorAll('.traverser-rang')].map((e) =>
			e.textContent?.trim()
		);
		expect(rangs.sort()).toEqual(['1', '2', '3', '4', '5']);
		expect(screen.container.querySelector('.traverser-fautive')).toBeNull();
		expect(screen.container.querySelector('.traverser-attendu')).toBeNull();
	});

	it('après une erreur : la case où ça casse, le bon chemin cerclé, plus rien à toucher', async () => {
		const onChange = vi.fn();
		const screen = await render(Traverser, {
			target: mainElement(),
			props: {
				node,
				expected,
				answer: { value: FAUX, isCorrect: false, disabled: true, onChange }
			}
		});
		expect(screen.container.querySelectorAll('.traverser-fautive')).toHaveLength(1);
		expect(screen.container.querySelectorAll('.traverser-attendu')).toHaveLength(
			spec.chemin.length
		);
		await caseDe(A1).click({ force: true });
		expect(onChange).not.toHaveBeenCalled();
	});
});

describe('grille à traverser : affichage et corrigé', () => {
	it('sans traverser: aucun bouton ; solution: oui montre le nombre après chaque case', async () => {
		const affichage = parseTraverserContent([...CORPS, 'graine: 11'].join('\n'));
		const a = await render(Traverser, { target: mainElement(), props: { node: affichage } });
		expect(a.container.querySelectorAll('button')).toHaveLength(0);
		expect(a.container.querySelectorAll('.traverser-pris')).toHaveLength(0);
		const solution = parseTraverserContent([...CORPS, 'graine: 11', 'solution: oui'].join('\n'));
		const b = await render(Traverser, { target: mainElement(), props: { node: solution } });
		expect(b.container.querySelectorAll('.traverser-pris')).toHaveLength(spec.chemin.length);
	});

	it('copie corrigée fausse : pourquoi, puis le bon chemin et son calcul', async () => {
		await render(BuildAnswer, {
			target: mainElement(),
			props: {
				kind: 'traverser',
				source: SOURCE,
				answer: FAUX,
				status: 'incorrect',
				expected: [expected]
			}
		});
		await expect
			.element(page.getByText(traverserAnswerVerdict(FAUX, expected).message!))
			.toBeVisible();
		await expect.element(page.getByText(cheminDit(spec), { exact: true })).toBeVisible();
		// Lecteur d'écran : le chemin de l'élève, où il casse, puis le bon chemin
		await expect
			.element(page.getByRole('img', { name: /^Ton chemin\. Grille.*Chemin : ligne 1, colonne 1/ }))
			.toHaveAccessibleName(/le chemin casse ici/);
		await expect.element(page.getByRole('img', { name: /^Le bon chemin\. / })).toBeVisible();
	});

	it('bloc en erreur, erreurs montrées : la liste pour l’auteur', async () => {
		await render(Traverser, {
			target: mainElement(),
			props: { node: parseTraverserContent('grille: 9 x 4'), showErrors: true }
		});
		await expect.element(page.getByText('Bloc traverser : question non affichée')).toBeVisible();
	});
});

describe('grille à traverser : dans la question (FillBlanksInput)', () => {
	it('le bon chemin touché case par case devient la réponse', async () => {
		const generated = generateInstance(
			{
				id: 'test',
				title: 'Test',
				status: 'draft',
				variations: [
					{
						statement: templateMarkdown(
							['```traverser', ...CORPS, 'traverser: oui', '```'].join('\n')
						)
					}
				],
				grades: ['4'],
				level: 1
			} as QuestionTemplate,
			3
		);
		if (!generated.success) throw new Error(generated.errors.join(' ; '));
		const { statement, blanks } = generated.instance;
		const bon = parseTraverserContent(statement.split('```traverser\n')[1].split('\n```')[0]).spec!
			.chemin;
		const props = $state({
			statement,
			blanks: blanks!,
			values: [] as string[],
			validationResults: []
		});
		await render(FillBlanksInput, { target: mainElement(), props });
		for (const c of bon) await caseDe(c).click();
		await expect.element(page.getByText('Tu es à la sortie. Avec quel nombre ?')).toBeVisible();
		expect(props.values[0]).toBe(ecrireChemin(bon));
	});
});

describe('grille à traverser : la largeur (écart E127)', () => {
	const DESSIN = parseTraverserContent(['grille: 4 x 3', 'solution: oui'].join('\n'));
	const LARGEUR_VOULUE = 4 * 6.5 * 16;

	/** Un cadre flex réglé sur son contenu, comme sur la fiche d'aide du bloc */
	async function largeurDans(cadre: number, minWidth: string) {
		const main = mainElement();
		main.style.cssText = `display: flex; justify-content: center; width: ${cadre}px`;
		const contenu = main.appendChild(document.createElement('div'));
		contenu.style.minWidth = minWidth;
		await render(Traverser, { target: contenu, props: { node: DESSIN } });
		return contenu.querySelector('.traverser-grille')!.getBoundingClientRect().width;
	}

	it('cadre réglé sur son contenu : la grille prend sa largeur, pas zéro', async () => {
		expect(await largeurDans(800, '0')).toBeCloseTo(LARGEUR_VOULUE, 0);
	});

	it('cadre plus étroit que la grille : elle rétrécit, sans déborder', async () => {
		expect(await largeurDans(300, 'auto')).toBeCloseTo(300, 0);
	});
});
