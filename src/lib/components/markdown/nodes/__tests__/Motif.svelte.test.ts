/**
 * Motif à continuer à l'écran (chantier `outil-motif-suivant`, outil n° 72)
 *
 * Phase 0 : les étapes données dessinées avec « Étape 1 »…, puis « Étape N » : une grille
 * vide (l'étape attendue + 1 carreau de chaque côté). Jetons : toucher un carreau pose ou
 * retire un jeton ; allumettes : toucher le trait entre deux points pose ou retire une
 * allumette. Clavier : Entrée, Espace. Faux : le message, puis l'étape attendue dessinée.
 * Cubes : les étapes en perspective ; l'élève écrit les hauteurs sur une vue de dessus vide,
 * son empilement se dessine en perspective à côté.
 *
 * Rendu dans <main> : décor réel de l'application (`app.css` y impose des règles).
 */
import { describe, it, expect, afterEach } from 'vitest';
import { userEvent } from 'vitest/browser';
import { render } from 'vitest-browser-svelte';
import Motif from '../Motif.svelte';
import FillBlanksInput from '#lib/components/question-inputs/FillBlanksInput.svelte';
import BuildAnswer from '#lib/components/questions/BuildAnswer.svelte';
import { generateInstance } from '#lib/questions/generator/instance-generator.ts';
import { templateMarkdown } from '#lib/ubumark/index.ts';
import type { InstanceBlank, QuestionTemplate } from '#lib/questions/types.ts';
import type { ResolvedMarkdown } from '#lib/ubumark/index.ts';
import { parseMotifContent } from '#lib/ubumark/parser/motif-parser.ts';
import { expectedMotifAnswer } from '#lib/ubumark/utils/motif-answer.ts';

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

/** Rangée de jetons : 2, 3, puis 4 (grille de l'élève : 3 × 6) */
const JETONS = [
	'pieces: jetons',
	'etape:',
	'  o o',
	'etape:',
	'  o o o',
	'etape:',
	'  o o o o'
].join('\n');
/** Rangée de carrés d'allumettes : 1, 2, puis 3 */
const ALLUMETTES = [
	'pieces: allumettes',
	'etape:',
	'  +-+',
	'  | |',
	'  +-+',
	'etape:',
	'  +-+-+',
	'  | | |',
	'  +-+-+'
].join('\n');

const jetons = parseMotifContent(`${JETONS}\ncase: 0`);
const allumettes = parseMotifContent(`${ALLUMETTES}\ncase: 0`);

function caseOuverte(onChange: (value: string) => void = () => {}) {
	return { value: '', isCorrect: null, disabled: false, onChange };
}

const boutons = (container: HTMLElement) => [
	...container.querySelectorAll<SVGElement>('.motif-grille [role="button"]')
];

describe('motif : l’écran', () => {
	it('jetons : les étapes données étiquetées, puis une grille vide de 3 × 6', async () => {
		const screen = await render(Motif, {
			target: mainElement(),
			props: { node: jetons, answer: caseOuverte() }
		});
		const legendes = [...screen.container.querySelectorAll('figcaption')].map((f) => f.textContent);
		expect(legendes).toEqual(['Étape 1', 'Étape 2', 'Étape 3']);
		// Les jetons des étapes données (2 + 3), aucun dans la grille
		expect(screen.container.querySelectorAll('[data-motif-jeton]')).toHaveLength(5);
		expect(boutons(screen.container)).toHaveLength(18);
	});

	it('même échelle : étapes données, grille et correction ont le même carreau', async () => {
		const screen = await render(Motif, {
			target: mainElement(),
			props: {
				node: jetons,
				expected: expectedMotifAnswer(jetons.spec!),
				answer: {
					value: '000000/011100/000000',
					isCorrect: false,
					disabled: true,
					onChange: () => {}
				}
			}
		});
		// Carreau en pixels : largeur du dessin / largeur en carreaux (2, 3, 6 et 4, + 0,1 de bord)
		const parCarreau = [...screen.container.querySelectorAll<SVGElement>('svg')].map(
			(svg) => parseFloat(svg.style.width) / Number(svg.getAttribute('viewBox')!.split(' ')[2])
		);
		expect(parCarreau).toHaveLength(4);
		expect(new Set(parCarreau.map((u) => u.toFixed(3))).size).toBe(1);
		expect(parCarreau[0]).toBeCloseTo(34);
	});

	it('bloc étroit : tout le bloc réduit du même facteur', async () => {
		const etroit = mainElement();
		etroit.style.width = '150px';
		const screen = await render(Motif, {
			target: etroit,
			props: { node: jetons, answer: caseOuverte() }
		});
		await new Promise((resolve) => requestAnimationFrame(resolve));
		const parCarreau = [...screen.container.querySelectorAll<SVGElement>('svg')].map(
			(svg) => parseFloat(svg.style.width) / Number(svg.getAttribute('viewBox')!.split(' ')[2])
		);
		expect(parCarreau[0]).toBeLessThan(34);
		expect(new Set(parCarreau.map((u) => u.toFixed(3))).size).toBe(1);
	});

	it('toucher un carreau pose un jeton, le retoucher le retire ; rien posé = case vide', async () => {
		const reponses: string[] = [];
		const screen = await render(Motif, {
			target: mainElement(),
			props: { node: jetons, answer: caseOuverte((v) => reponses.push(v)) }
		});
		const cases = boutons(screen.container);
		cases[7].dispatchEvent(new MouseEvent('click', { bubbles: true }));
		await Promise.resolve();
		expect(reponses.at(-1)).toBe('000000/010000/000000');
		expect(cases[7].getAttribute('aria-pressed')).toBe('true');
		cases[7].dispatchEvent(new MouseEvent('click', { bubbles: true }));
		expect(reponses.at(-1)).toBe('');
	});

	it('au clavier : Entrée et Espace posent un jeton', async () => {
		const reponses: string[] = [];
		const screen = await render(Motif, {
			target: mainElement(),
			props: { node: jetons, answer: caseOuverte((v) => reponses.push(v)) }
		});
		const [premier, second] = boutons(screen.container);
		expect(premier.getAttribute('tabindex')).toBe('0');
		expect(premier.getAttribute('aria-label')).toBe('Carreau rangée 1, colonne 1');
		premier.dispatchEvent(new KeyboardEvent('keydown', { key: 'Enter', bubbles: true }));
		second.dispatchEvent(new KeyboardEvent('keydown', { key: ' ', bubbles: true }));
		expect(reponses.at(-1)).toBe('110000/000000/000000');
	});

	it('allumettes : une grille de 4 × 5 points, 31 allumettes possibles', async () => {
		const reponses: string[] = [];
		const screen = await render(Motif, {
			target: mainElement(),
			props: { node: allumettes, answer: caseOuverte((v) => reponses.push(v)) }
		});
		expect(screen.container.querySelectorAll('.motif-grille [data-motif-point]')).toHaveLength(20);
		const traits = boutons(screen.container);
		expect(traits).toHaveLength(31);
		expect(traits[0].getAttribute('aria-label')).toBe(
			'Allumette horizontale, ligne 1, entre les colonnes 1 et 2'
		);
		traits[0].dispatchEvent(new MouseEvent('click', { bubbles: true }));
		expect(reponses.at(-1)?.split('/')[0]).toBe('010000000');
	});

	it('faux : le message, et l’étape attendue dessinée dessous', async () => {
		const screen = await render(Motif, {
			target: mainElement(),
			props: {
				node: jetons,
				expected: expectedMotifAnswer(jetons.spec!),
				answer: {
					value: '000000/011100/000000',
					isCorrect: false,
					disabled: true,
					onChange: () => {}
				}
			}
		});
		const bloc = screen.container.querySelector('[data-motif]')!;
		expect(bloc.getAttribute('data-etat')).toBe('faux');
		expect(screen.container.textContent).toContain('Il manque 1 jeton.');
		expect(screen.container.querySelectorAll('.motif-correction [data-motif-jeton]')).toHaveLength(
			4
		);
	});

	it('juste : rien de plus, la grille verrouillée', async () => {
		const screen = await render(Motif, {
			target: mainElement(),
			props: {
				node: jetons,
				answer: {
					value: '000000/011110/000000',
					isCorrect: true,
					disabled: true,
					onChange: () => {}
				}
			}
		});
		expect(screen.container.querySelector('[data-motif]')?.getAttribute('data-etat')).toBe('juste');
		expect(screen.container.querySelector('.motif-correction')).toBeNull();
		expect(boutons(screen.container).every((b) => b.getAttribute('aria-disabled') === 'true')).toBe(
			true
		);
	});

	it('énoncé masqué (évaluation notée) : la grille de même taille, sans l’étape cachée', async () => {
		const masque = parseMotifContent(
			['pieces: jetons', 'case: 0', 'etape:', '  o o', 'etape:', '  o o o', 'etape: ? 1x4'].join(
				'\n'
			)
		);
		const screen = await render(Motif, {
			target: mainElement(),
			props: { node: masque, answer: caseOuverte() }
		});
		expect(boutons(screen.container)).toHaveLength(18);
	});

	it('hors question, `solution: oui` : l’étape attendue dessinée, aucun bouton', async () => {
		const screen = await render(Motif, {
			target: mainElement(),
			props: { node: parseMotifContent(`${JETONS}\nsolution: oui`) }
		});
		expect(boutons(screen.container)).toHaveLength(0);
		expect(screen.container.querySelectorAll('[data-motif-jeton]')).toHaveLength(9);
	});

	it('bloc en erreur : « Motif indisponible »', async () => {
		const screen = await render(Motif, {
			target: mainElement(),
			props: { node: parseMotifContent('pieces: jetons'), showErrors: false }
		});
		expect(screen.container.textContent).toContain('Motif indisponible');
	});
});

describe('motif : dans la question (FillBlanksInput)', () => {
	it('les jetons posés deviennent la réponse de la case', async () => {
		const generated = generateInstance(
			{
				id: 'test-motif',
				title: 'Motif',
				status: 'draft',
				variations: [
					{ statement: templateMarkdown(`Continue.\n\n\`\`\`motif\n${JETONS}\n\`\`\``) }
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
		const cases = boutons(screen.container);
		expect(cases).toHaveLength(18);
		cases[0].dispatchEvent(new MouseEvent('click', { bubbles: true }));
		expect(props.values[0]).toBe('100000/000000/000000');
	});
	it('cubes : Entrée dans une case remplie met le curseur dans la vue de dessus vide', async () => {
		const blanks: InstanceBlank[] = [
			{ type: 'text', expectedAnswer: 'un' },
			{ type: 'text', construire: 'motif', expectedAnswer: 'cubes : 1 2 3' }
		];
		const screen = await render(FillBlanksInput, {
			target: mainElement(),
			props: {
				statement:
					`Écris un : {{blank:0}}\n\n\`\`\`motif\ncase: 1\n${CUBES}\n\`\`\`` as ResolvedMarkdown,
				blanks,
				values: [] as string[],
				validationResults: []
			}
		});
		const texte = screen.container.querySelector<HTMLInputElement>('input[type="text"]')!;
		await userEvent.type(texte, 'un');
		await userEvent.keyboard('{Enter}');
		await expect.poll(() => document.activeElement).toBe(piles(screen.container)[0]);
	});
});

describe('motif : le corrigé (BuildAnswer)', () => {
	const expected = expectedMotifAnswer(jetons.spec!);

	it('sans réponse : l’étape attendue dessinée', async () => {
		const screen = await render(BuildAnswer, {
			target: mainElement(),
			props: {
				kind: 'motif',
				source: JETONS,
				answer: null,
				status: 'solution',
				expected: [expected]
			}
		});
		expect(boutons(screen.container)).toHaveLength(0);
		// Étapes données (2 + 3) et l'étape attendue (4)
		expect(screen.container.querySelectorAll('[data-motif-jeton]')).toHaveLength(9);
	});

	it('avec la réponse de l’élève, fausse : sa grille, le message, la correction', async () => {
		const screen = await render(BuildAnswer, {
			target: mainElement(),
			props: {
				kind: 'motif',
				source: JETONS,
				answer: '010000/010000/010000',
				status: 'incorrect',
				expected: [expected]
			}
		});
		expect(screen.container.textContent).toContain('Il manque 1 jeton.');
		expect(screen.container.querySelector('.motif-correction')).not.toBeNull();
	});
});

/** Escalier de cubes : 1, 1 2, puis 1 2 3 (vue de dessus de l'élève : 3 × 5) */
const CUBES = ['pieces: cubes', 'etape:', '  1', 'etape:', '  1 2', 'etape:', '  1 2 3'].join('\n');
const cubes = parseMotifContent(`${CUBES}\ncase: 0`);

const piles = (container: HTMLElement) => [
	...container.querySelectorAll<HTMLInputElement>('input.motif-pile')
];

function ecrire(input: HTMLInputElement, text: string) {
	input.value = text;
	input.dispatchEvent(new Event('input', { bubbles: true }));
}

describe('motif de cubes : l’écran', () => {
	it('les étapes données en perspective, puis une vue de dessus vide de 3 × 5, « devant »', async () => {
		const screen = await render(Motif, {
			target: mainElement(),
			props: { node: cubes, answer: caseOuverte() }
		});
		const legendes = [...screen.container.querySelectorAll('figcaption')].map((f) => f.textContent);
		expect(legendes).toEqual(['Étape 1', 'Étape 2', 'Étape 3']);
		expect(screen.container.querySelectorAll('[data-motif-cubes] svg')).toHaveLength(2);
		expect(piles(screen.container)).toHaveLength(15);
		expect(screen.container.textContent).toContain('devant');
		// Rien écrit : pas encore d'empilement dessiné
		expect(screen.container.querySelector('[data-motif-empilement] svg')).toBeNull();
	});

	it('écrire une hauteur : la réponse de la case, l’empilement dessiné à côté', async () => {
		const reponses: string[] = [];
		const screen = await render(Motif, {
			target: mainElement(),
			props: { node: cubes, answer: caseOuverte((v) => reponses.push(v)) }
		});
		const cases = piles(screen.container);
		ecrire(cases[6], '2');
		expect(reponses.at(-1)).toBe('0 0 0 0 0 / 0 2 0 0 0 / 0 0 0 0 0');
		await expect
			.poll(() => screen.container.querySelector('[data-motif-empilement] svg'))
			.not.toBeNull();
		// Un caractère refusé : la case garde sa hauteur
		ecrire(cases[6], '7');
		expect(cases[6].value).toBe('2');
		expect(reponses.at(-1)).toBe('0 0 0 0 0 / 0 2 0 0 0 / 0 0 0 0 0');
		// Effacée (ou 0) : pas de pile ; tout vide = case non répondue
		ecrire(cases[6], '');
		expect(reponses.at(-1)).toBe('');
	});

	it('faux : le message en cubes, la correction en perspective', async () => {
		const screen = await render(Motif, {
			target: mainElement(),
			props: {
				node: cubes,
				expected: expectedMotifAnswer(cubes.spec!),
				answer: {
					value: '0 0 0 0 0 / 0 1 2 2 0 / 0 0 0 0 0',
					isCorrect: false,
					disabled: true,
					onChange: () => {}
				}
			}
		});
		expect(screen.container.textContent).toContain('Il manque 1 cube.');
		expect(screen.container.querySelector('[data-motif-correction] svg')).not.toBeNull();
		expect(piles(screen.container).every((p) => p.disabled)).toBe(true);
		expect(piles(screen.container).map((p) => p.value)[7]).toBe('2');
	});

	it('hors question, `solution: oui` : les hauteurs écrites, aucune case à remplir', async () => {
		const screen = await render(Motif, {
			target: mainElement(),
			props: { node: parseMotifContent(`${CUBES}\nsolution: oui`) }
		});
		expect(piles(screen.container)).toHaveLength(0);
		const ecrites = [...screen.container.querySelectorAll('[data-motif-pile]')].map((p) =>
			p.getAttribute('data-motif-pile')
		);
		expect(ecrites).toEqual(['1', '2', '3']);
		expect(screen.container.querySelector('[data-motif-empilement] svg')).not.toBeNull();
	});
});

describe('motif de cubes : le corrigé (BuildAnswer)', () => {
	it('sans réponse : les hauteurs de l’étape attendue', async () => {
		const screen = await render(BuildAnswer, {
			target: mainElement(),
			props: {
				kind: 'motif',
				source: CUBES,
				answer: null,
				status: 'solution',
				expected: [expectedMotifAnswer(cubes.spec!)]
			}
		});
		expect(piles(screen.container)).toHaveLength(0);
		expect(screen.container.querySelectorAll('[data-motif-pile]')).toHaveLength(3);
	});
});
