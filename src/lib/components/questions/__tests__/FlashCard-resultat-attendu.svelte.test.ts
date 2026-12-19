/**
 * FlashCard — la carte unique (chantier `corrections-modeles`, 3c)
 * =====================================================================
 *
 * - Sans réponse d'élève (flash-cards, révision, En classe, aperçus) : le
 *   résultat attendu seul (3b) ; ni consigne, ni énoncé.
 * - Avec réponse (`interactive` après « Valider », ou `answer` enregistrée) :
 *   la correction simple (3a), calcul en comparaison alignée `≠` / `=`, statut
 *   global du barème de l'entraînement (Q105).
 * - Bouton « Correction » / « Réponse » : la correction écrite (ou générée)
 *   remplace la réponse sans retourner la carte ; absent sans correction.
 * - Carte de cours : inchangée (Q96).
 *
 * Sécurité (audits #643) : la réponse de l'élève n'est rendue qu'en formule.
 */
import { describe, it, expect, beforeAll, afterEach } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { userEvent } from 'vitest/browser';
import { flushSync, tick } from 'svelte';
import FlashCard from '../FlashCard.svelte';
import { TILE_CARD_HEIGHT } from '../tile-card';
import type { QuestionInstance } from '#lib/questions/types.ts';
import { generateInstance } from '#lib/questions/generator/instance-generator.ts';
import { REAL_TEMPLATES } from '#lib/server/validation/__tests__/fixtures/real-templates.ts';
import { resolvedMarkdown } from '#lib/ubumark/index.ts';
import type { MathfieldElement } from 'mathlive';

// Fixtures
function instance(overrides: Partial<QuestionInstance>): QuestionInstance {
	return {
		templateId: 't',
		statement: resolvedMarkdown('Calcule $3 + 5 = \\placeholder[0]{}$'),
		blanks: [{ expectedAnswer: '8', expectedAnswerLatex: '8', type: 'math' }],
		correction: {
			steps: [resolvedMarkdown('On ajoute les unités [3 + 5 donne 8]{.calcul}.')]
		},
		grades: ['6'],
		level: 1,
		generatedAt: new Date().toISOString(),
		...overrides
	} as QuestionInstance;
}

const calc = instance({});
const twoBlanks = instance({
	statement: resolvedMarkdown(
		'$7 + \\placeholder[0]{} = 10$ et $\\placeholder[1]{} \\times 2 = 8$'
	),
	blanks: [
		{ expectedAnswer: '3', expectedAnswerLatex: '3', type: 'math' },
		{ expectedAnswer: '4', expectedAnswerLatex: '4', type: 'math' }
	]
});
// Case choix mélangée : « 9 » (origine 2) affiché en A, « 12 » (origine 1, le bon) en B
const choiceCase = instance({
	statement: resolvedMarkdown('Quel nombre est pair ?\n\n```choix\ncase: 0\n- 7\n- 12\n- 9\n```'),
	blanks: [
		{
			expectedAnswer: '1',
			type: 'choice',
			choice: { choices: ['7', '12', '9'], order: [2, 1, 0], multiple: false }
		}
	]
});
const textBlank = instance({
	statement: resolvedMarkdown('Un triangle à trois côtés égaux est {{blank:0}}.'),
	blanks: [{ expectedAnswer: 'équilatéral', type: 'text' }]
});

let mains: HTMLElement[] = [];
function mainElement(): HTMLElement {
	const main = document.body.appendChild(document.createElement('main'));
	mains.push(main);
	return main;
}
afterEach(() => {
	for (const m of mains) m.remove();
	mains = [];
	try {
		localStorage.removeItem('chiphre:correction-detail');
	} catch {
		// stockage indisponible
	}
});

beforeAll(async () => {
	await import('mathlive');
	await customElements.whenDefined('math-field');
});

async function show(props: Record<string, unknown>) {
	return await render(FlashCard, { target: mainElement(), props: props as never });
}

const back = (c: HTMLElement) => c.querySelector('.flip-card-back') as HTMLElement;
const front = (c: HTMLElement) => c.querySelector('.flip-card-front') as HTMLElement;
/** Source LaTeX des formules rendues */
const formulas = (root: HTMLElement) =>
	[...root.querySelectorAll('math-span')].map((m) => m.textContent ?? '').join('\n');
const SOLUTION_8 = '\\class{cadre-mesure}{\\hspace{6px}8\\hspace{6px}}';

async function submit(container: HTMLElement) {
	const button = [...front(container).querySelectorAll('button')].find(
		(b) => b.textContent?.trim() === 'Valider'
	);
	expect(button).toBeDefined();
	button!.click();
	flushSync();
	await tick();
}

/** Tape `keys` dans la case du champ MathLive (vrai clavier) */
async function typeInPrompt(container: HTMLElement, keys: string) {
	await expect.poll(() => front(container).querySelector('math-field')).toBeTruthy();
	const field = front(container).querySelector('math-field') as MathfieldElement;
	await expect
		.poll(() => {
			field.focus();
			return document.activeElement === field;
		})
		.toBe(true);
	await userEvent.keyboard(keys);
	await expect.poll(() => field.getPromptValue('0')).toBe(keys);
}

// Tests
/** Bouton « Correction » / « Réponse » du verso (3c) */
const toggle = (c: HTMLElement) =>
	back(c).querySelector<HTMLButtonElement>('[data-testid="verso-toggle"]');
async function clickToggle(c: HTMLElement) {
	toggle(c)!.click();
	flushSync();
	await tick();
}

describe('FlashCard — verso sans réponse : le résultat attendu seul (3c)', () => {
	it('calcul : « 8 » en grand, ni consigne, ni énoncé, ni correction', async () => {
		const { container } = await show({ instance: calc });
		const verso = back(container);
		const expected = verso.querySelector<HTMLElement>('[data-testid="expected-result"]');
		expect(expected).not.toBeNull();
		expect(expected!.querySelector('[data-kind="value"]')).not.toBeNull();
		expect(verso.querySelector('[data-testid="simple-correction"]')).toBeNull();
		expect(verso.querySelector('[data-testid="instruction"]')).toBeNull();
		expect(verso.textContent).not.toContain('Calcule');
		// La correction n'est pas affichée tant qu'on ne la demande pas
		expect(verso.textContent).not.toContain('On ajoute les unités');
		expect(verso.querySelector('[data-verso-title]')?.textContent?.trim()).toBe('Réponse');
	});

	it('trou à deux cases : les lignes à case complétées', async () => {
		const { container } = await show({ instance: twoBlanks });
		const expected = back(container).querySelector<HTMLElement>('[data-testid="expected-result"]');
		const filled = expected!.querySelector<HTMLElement>('[data-kind="filled-statement"]');
		expect(filled).not.toBeNull();
		expect(formulas(filled!)).toContain('7 + \\textcolor{var(--expected-correct)}{3} = 10');
		expect(back(container).querySelector('[data-testid="instruction"]')).toBeNull(); // Centrées sur la carte, comme la correction simple (David, 2026-12-15)
		expect(getComputedStyle(filled!).textAlign).toBe('center');
	});

	it('case choix : le bon choix seul, avec sa lettre affichée', async () => {
		const { container } = await show({ instance: choiceCase });
		const expected = back(container).querySelector<HTMLElement>('[data-testid="expected-result"]');
		const items = [...expected!.querySelectorAll<HTMLElement>('[data-kind="choices"] li')];
		expect(items).toHaveLength(1);
		expect(items[0].textContent).toContain('B');
		expect(items[0].textContent).toContain('12');
	});

	it('unité (modèle réel) : la réponse attendue en formule, avec son unité', async () => {
		const generated = generateInstance(REAL_TEMPLATES.unit, 2);
		if (!generated.success) throw new Error('génération');
		const inst = generated.instance;
		const { container } = await show({ instance: inst });
		const expected = back(container).querySelector<HTMLElement>('[data-testid="expected-result"]');
		expect(expected).not.toBeNull();
		// `40~\\unit{km.h^{-1}}` affiché en unités lisibles, en vert
		expect(inst.blanks![0].expectedAnswerLatex).toBe('40~\\unit{km.h^{-1}}');
		expect(formulas(expected!)).toContain(
			'\\textcolor{var(--expected-correct)}{40~\\mathrm{km}\\cdot\\mathrm{h}^{-1}}'
		);
		expect(formulas(expected!)).not.toContain('\\unit');
	});

	it('case graphique : la réponse attendue sur sa ligne, sans erreur', async () => {
		const { container } = await show({
			instance: instance({
				statement: resolvedMarkdown('Place le point A d’abscisse 2,5 sur la droite.'),
				blanks: [{ expectedAnswer: '2.5', expectedAnswerLatex: '2{,}5', type: 'graphical' }]
			})
		});
		const expected = back(container).querySelector<HTMLElement>('[data-testid="expected-result"]');
		expect(expected).not.toBeNull();
		expect(formulas(expected!)).toContain('2{,}5');
	});

	it('carte de cours : verso inchangé, aucun résultat attendu', async () => {
		const generated = generateInstance(REAL_TEMPLATES.courseCard, 1);
		if (!generated.success) throw new Error('génération');
		const { container } = await show({ instance: generated.instance });
		expect(back(container).querySelector('[data-testid="simple-correction"]')).toBeNull();
		expect(back(container).querySelector('[data-testid="expected-result"]')).toBeNull();
		expect(toggle(container)).toBeNull();
		expect(back(container).querySelector('[data-verso-title]')?.textContent?.trim()).toBe('Verso');
	});

	it('tuile sm (hauteur imposée, En classe) : rien ne déborde, le verso défile', async () => {
		const { container } = await show({
			instance: instance({
				...twoBlanks,
				correction: {
					steps: Array.from({ length: 8 }, (_, i) =>
						resolvedMarkdown(`Étape ${i + 1} : une explication assez longue pour remplir.`)
					)
				}
			}),
			size: 'sm',
			height: TILE_CARD_HEIGHT,
			startFlipped: true,
			flippable: false
		});
		const verso = back(container);
		expect(verso.inert).toBe(false);
		const scroller = verso.querySelector<HTMLElement>('[data-slot="card"]')!;
		expect(getComputedStyle(scroller).overflowY).toBe('auto');
		expect(scroller.scrollWidth).toBeLessThanOrEqual(scroller.clientWidth + 1);
		const card = verso.getBoundingClientRect();
		const expected = verso.querySelector<HTMLElement>('[data-testid="expected-result"]')!;
		expect(expected.getBoundingClientRect().right).toBeLessThanOrEqual(card.right + 1);
	});
});

describe('FlashCard — recto : formule seule sur sa ligne centrée', () => {
	const lines = instance({
		statement: resolvedMarkdown(
			'Complète.\n\n$7 + \\placeholder[0]{} = 10$\n\nPuis $\\placeholder[1]{} \\times 2 = 8$'
		),
		blanks: [
			{ expectedAnswer: '3', expectedAnswerLatex: '3', type: 'math' },
			{ expectedAnswer: '4', expectedAnswerLatex: '4', type: 'math' }
		]
	});

	it('la ligne « formule seule » au centre, le texte et la ligne mixte à gauche', async () => {
		const { container } = await show({ instance: lines });
		const paragraphs = [...front(container).querySelectorAll<HTMLElement>('.statement-content p')];
		const align = (text: string) => {
			const p = paragraphs.find((el) => (el.textContent ?? '').includes(text));
			expect(p, text).toBeDefined();
			return getComputedStyle(p!).textAlign;
		};
		expect(align('Complète')).not.toBe('center');
		expect(align('= 10')).toBe('center');
		expect(align('Puis')).not.toBe('center');
	});
});

describe('FlashCard interactive — verso avec la réponse de l’élève (R1-R7)', () => {
	it('R1 faux : `3 + 5 ≠ 9`, puis `= 8` encadré, statut global « Faux »', async () => {
		const { container } = await show({ instance: calc, interactive: true });
		await typeInPrompt(container, '9');
		await submit(container);

		const verso = back(container);
		const comparison = verso.querySelector<HTMLElement>('[data-kind="comparison"]');
		expect(comparison?.getAttribute('data-status')).toBe('incorrect');
		expect(formulas(comparison!)).toContain('\\neq');
		expect(formulas(comparison!)).toContain('9');
		// Comparaison et solution dans UN bloc aligné : `= 8` sous le `≠`
		expect(formulas(comparison!)).toMatch(
			/\\begin\{aligned\}.*&\\mathrel.*\\\\\[6px\] &= .*\\end\{aligned\}/
		);
		expect(formulas(comparison!)).toContain(SOLUTION_8);
		expect(verso.querySelector('[data-testid="global-verdict"]')?.textContent).toContain('Faux');
	});

	it('avant de répondre : le verso montre le résultat attendu seul', async () => {
		const { container } = await show({ instance: calc, interactive: true });
		expect(back(container).querySelector('[data-kind="comparison"]')).toBeNull();
		expect(back(container).querySelector('[data-testid="expected-result"]')).not.toBeNull();
		expect(back(container).querySelector('[data-testid="global-verdict"]')).toBeNull();
	});

	it('case choix cochée à tort : choix rouge, bon choix encadré, « Faux »', async () => {
		const { container } = await show({ instance: choiceCase, interactive: true });
		// Position affichée 0 = « 9 » (faux)
		front(container).querySelectorAll<HTMLButtonElement>('.choice-button')[0].click();
		flushSync();
		await submit(container);
		const statuses = [
			...back(container).querySelectorAll<HTMLElement>('[data-kind="choices"] li')
		].map((li) => li.getAttribute('data-status'));
		expect(statuses).toEqual(['incorrect', 'solution', 'neutral']);
		expect(back(container).querySelector('[data-testid="global-verdict"]')?.textContent).toContain(
			'Faux'
		);
	});

	it('sécurité : un lien tapé dans une case n’est jamais rendu en lien', async () => {
		const { container } = await show({ instance: textBlank, interactive: true });
		const input = front(container).querySelector<HTMLInputElement>('input')!;
		await userEvent.fill(input, '[clic](https://exemple.org)');
		await submit(container);
		const verso = back(container);
		expect(verso.querySelector('[data-kind="your-answer"]')).not.toBeNull();
		expect(verso.querySelector('a[href]')).toBeNull();
	});
});

/**
 * Bouton « Correction » / « Réponse » (3c, Q3c-1 à Q3c-3) : la correction écrite
 * remplace la réponse sans retourner la carte ; le titre suit la vue ; le verso
 * se souvient de la vue en revenant du recto.
 */
describe('FlashCard — bouton « Correction » / « Réponse » (3c)', () => {
	it('« Correction » remplace la réponse par la correction concise, titre compris', async () => {
		const { container } = await show({ instance: twoBlanks, startFlipped: true });
		const verso = back(container);
		expect(toggle(container)?.textContent?.trim()).toBe('Correction');
		await clickToggle(container);
		expect(verso.querySelector('[data-testid="expected-result"]')).toBeNull();
		expect(verso.textContent).toContain('On ajoute les unités');
		expect(verso.textContent).not.toContain('3 + 5 donne 8');
		expect(verso.querySelector('[data-verso-title]')?.textContent?.trim()).toBe('Correction');
		expect(toggle(container)?.textContent?.trim()).toBe('Réponse');
		// La carte ne s'est pas retournée
		expect(back(container).inert).toBe(false);
		await clickToggle(container);
		expect(verso.querySelector('[data-testid="expected-result"]')).not.toBeNull();
		expect(verso.querySelector('[data-verso-title]')?.textContent?.trim()).toBe('Réponse');
	});

	it('sans correction écrite : aucun bouton, aucun « Aucune correction »', async () => {
		const { container } = await show({ instance: { ...twoBlanks, correction: undefined } });
		expect(toggle(container)).toBeNull();
		expect(back(container).textContent).not.toContain('Aucune correction');
	});

	it('correction générée seule : « Correction » la montre', async () => {
		const { container } = await show({
			instance: {
				...twoBlanks,
				correction: {
					_renderedSteps: [{ id: 1, rule: 'r', title: 'On regroupe les termes' }]
				}
			}
		});
		await clickToggle(container);
		expect(back(container).textContent).toContain('On regroupe les termes');
	});

	it('retour au recto puis au verso : la vue regardée en dernier (Q3c-1)', async () => {
		const { container } = await show({ instance: twoBlanks, startFlipped: true });
		await clickToggle(container);
		back(container).querySelector<HTMLButtonElement>('.flip-button')!.click();
		flushSync();
		await tick();
		front(container).querySelector<HTMLButtonElement>('.flip-button')!.click();
		flushSync();
		await tick();
		expect(back(container).querySelector('[data-verso-title]')?.textContent?.trim()).toBe(
			'Correction'
		);
	});

	it('nouvelle question : le verso repart sur la réponse', async () => {
		const { container, rerender } = await show({ instance: twoBlanks, startFlipped: true });
		await clickToggle(container);
		await rerender({ instance: instance({ ...twoBlanks }) });
		await tick();
		expect(back(container).querySelector('[data-verso-title]')?.textContent?.trim()).toBe(
			'Réponse'
		);
	});
});

/**
 * Carte donnée avec une réponse déjà enregistrée (3c, point 8 ; branchée en 3d) :
 * recto = l'énoncé avec la réponse dans ses cases, sans « Valider » ; verso = la
 * correction simple, statut compris.
 */
describe('FlashCard — réponse déjà enregistrée (3c)', () => {
	it('calcul faux : `≠ 13` puis `= 8` aligné, statut « Faux », gardé avec la correction', async () => {
		const { container } = await show({
			instance: calc,
			answer: { values: ['13'], latex: ['13'] }
		});
		const verso = back(container);
		const comparison = verso.querySelector<HTMLElement>('[data-kind="comparison"]');
		expect(comparison?.getAttribute('data-status')).toBe('incorrect');
		expect(formulas(comparison!)).toMatch(/\\begin\{aligned\}/);
		expect(verso.querySelector('[data-testid="global-verdict"]')?.textContent).toContain('Faux');
		await clickToggle(container);
		// Q3c-2 : le statut reste en haut quand la correction est affichée
		expect(verso.querySelector('[data-testid="global-verdict"]')?.textContent).toContain('Faux');
	});

	it('recto : la réponse dans sa case, sans « Valider »', async () => {
		const { container } = await show({
			instance: textBlank,
			answer: { values: ['isocèle'] }
		});
		const input = front(container).querySelector<HTMLInputElement>('input');
		expect(input?.value).toBe('isocèle');
		expect(input?.disabled).toBe(true);
		const buttons = [...front(container).querySelectorAll('button')].map((b) =>
			b.textContent?.trim()
		);
		expect(buttons).not.toContain('Valider');
	});
});

/**
 * Statut après « Valider » : la pastille du verso seule, au barème de
 * l'évaluation (Q105) ; plus de bandeau au recto (David, 2026-12-15).
 */
describe('FlashCard interactive — le statut est sur le verso seulement', () => {
	const twoTextBlanks = instance({
		statement: resolvedMarkdown('Le triangle est {{blank:0}} et {{blank:1}}.'),
		blanks: [
			{ expectedAnswer: 'isocèle', type: 'text' },
			{ expectedAnswer: 'rectangle', type: 'text' }
		]
	});

	it('une case vide sur deux : « ½ point » au verso, rien au recto', async () => {
		const { container } = await show({ instance: twoTextBlanks, interactive: true });
		const inputs = front(container).querySelectorAll<HTMLInputElement>('input');
		await userEvent.fill(inputs[0], 'isocèle');
		await submit(container);
		await expect
			.poll(() =>
				back(container).querySelector('[data-testid="global-verdict"]')?.getAttribute('data-kind')
			)
			.toBe('half');
		const badge = back(container).querySelector('[data-testid="global-verdict"]');
		expect(badge?.textContent).toContain('½ point');
		expect(front(container).querySelector('[data-testid="front-verdict"]')).toBeNull();
	});

	it('réponse fausse : « Faux » au verso, rien au recto', async () => {
		const { container } = await show({ instance: calc, interactive: true });
		await typeInPrompt(container, '9');
		await submit(container);
		await expect
			.poll(() => back(container).querySelector('[data-testid="global-verdict"]')?.textContent)
			.toContain('Faux');
		expect(front(container).querySelector('[data-testid="front-verdict"]')).toBeNull();
		expect(front(container).textContent).not.toContain('Tentative');
	});

	// Recto après « Valider » : figé mais lisible, jamais grisé (David, 2026-12-15)
	it('recto après « Valider » : une case texte n’est pas estompée', async () => {
		const { container } = await show({ instance: twoTextBlanks, interactive: true });
		const inputs = front(container).querySelectorAll<HTMLInputElement>('input');
		await userEvent.fill(inputs[0], 'isocèle');
		await userEvent.fill(inputs[1], 'carré');
		await submit(container);
		await expect.poll(() => inputs[0].disabled).toBe(true);
		for (const input of inputs) expect(getComputedStyle(input).opacity).toBe('1');
	});
});
