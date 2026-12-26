/**
 * CorrectionCard — carte de correction des résultats (Entraînement, Course,
 * Évaluation). Lot 2 du résultat attendu (R13) : recto = résultat attendu +
 * statut global ; verso = correction concise ↔ détaillée (`CorrectionView`).
 *
 * Défauts déjà payés : « undefined » pour une question à trous (2026-09-30), lettre
 * d'un QCM mélangé (2026-10-01, aujourd'hui case choix), LaTeX brut dans un `<code>`.
 */
import { describe, it, expect } from 'vitest';
import { render } from 'vitest-browser-svelte';
import CorrectionCard from '../CorrectionCard.svelte';
import type { QuestionInstance } from '#lib/questions/types.ts';
import type { TestAnswerResult } from '#lib/types/test.ts';
import type { AnswerData } from '#lib/types/question-display.ts';
import type { DetailedVerdict } from '#lib/utils/answer-validator.ts';
import { resolvedMarkdown, templateMarkdown } from '#lib/ubumark/index.ts';
import { generateInstance } from '#lib/questions/generator/instance-generator.ts';
import type { QuestionTemplate } from '#lib/questions/types.ts';

function result(
	instance: Partial<QuestionInstance>,
	value: AnswerData['value'] = ['150']
): TestAnswerResult {
	return {
		index: 0,
		instance: {
			templateId: 't',
			statement: resolvedMarkdown('Calcule $16 \\times 10 = \\placeholder[0]{}$'),
			grades: ['6'],
			level: 1,
			generatedAt: new Date().toISOString(),
			...instance
		} as QuestionInstance,
		userAnswer: { value, isCorrect: false, timeSpent: 3, attempts: 1, submittedAt: '' },
		isCorrect: false
	};
}

const oneBlank = {
	blanks: [{ expectedAnswer: '160', expectedAnswerLatex: '160', type: 'math' }]
} as Partial<QuestionInstance>;

async function show(props: { answerResult: TestAnswerResult; verdict?: DetailedVerdict }) {
	const main = document.body.appendChild(document.createElement('main'));
	return await render(CorrectionCard, { target: main, props });
}

const front = (c: HTMLElement) => c.querySelector('.flip-front') as HTMLElement;
const back = (c: HTMLElement) => c.querySelector('.flip-back') as HTMLElement;
const formulas = (root: HTMLElement) =>
	[...root.querySelectorAll('math-span')].map((m) => m.textContent ?? '').join('\n');

describe('CorrectionCard — recto : résultat attendu et statut global', () => {
	it('faux : `≠ 150`, `= 160` encadré, « Faux », plus de « Votre réponse » ni `<code>`', async () => {
		const { container } = await show({ answerResult: result(oneBlank) });
		const recto = front(container);
		expect(recto.querySelector('[data-testid="simple-correction"]')).not.toBeNull();
		expect(formulas(recto)).toContain('\\neq');
		expect(formulas(recto)).toContain('\\class{cadre-mesure}{\\hspace{6px}160\\hspace{6px}}');
		expect(recto.querySelector('[data-testid="global-verdict"]')?.textContent).toContain('Faux');
		expect(recto.querySelector('code')).toBeNull();
		expect(recto.textContent).not.toContain('Votre réponse');
		expect(recto.textContent).not.toContain('Réponse correcte');
		expect(recto.textContent).not.toContain('undefined');
	});

	it('juste : statut « Juste »', async () => {
		const { container } = await show({ answerResult: result(oneBlank, ['160']) });
		expect(
			front(container).querySelector('[data-testid="global-verdict"]')?.getAttribute('data-kind')
		).toBe('correct');
	});

	it('plusieurs trous : toutes les solutions dans l’énoncé rempli', async () => {
		const { container } = await show({
			answerResult: result(
				{
					statement: resolvedMarkdown('$\\placeholder[0]{}$ centaines et {{blank:1}}'),
					blanks: [
						{ expectedAnswer: '2', expectedAnswerLatex: '2', type: 'math' },
						{ expectedAnswer: 'dizaines', type: 'text' }
					]
				} as Partial<QuestionInstance>,
				['3', 'unités']
			)
		});
		const recto = formulas(front(container));
		expect(recto).toContain('{2}');
		expect(recto).toContain('dizaines');
	});

	it('évaluation : le verdict SERVEUR est affiché tel quel (½, case ambre)', async () => {
		const verdict: DetailedVerdict = {
			status: 'unoptimal_form',
			blanks: [{ index: 0, status: 'unoptimal_form', remarks: ['Simplifie.'], answer: '160' }]
		};
		const { container } = await show({ answerResult: result(oneBlank, ['160']), verdict });
		const recto = front(container);
		const badge = recto.querySelector('[data-testid="global-verdict"]');
		expect(badge?.getAttribute('data-kind')).toBe('half');
		expect(badge?.textContent).toContain('½');
		expect(recto.querySelector('[data-kind="comparison"]')?.getAttribute('data-status')).toBe(
			'unoptimal'
		);
		expect(recto.textContent).toContain('Simplifie.');
	});
});

describe('CorrectionCard — case choix', () => {
	const choices = {
		blanks: [
			{
				expectedAnswer: '0',
				type: 'choice',
				// Lyon (origine 2) affiché en A
				choice: { choices: ['Paris', 'Marseille', 'Lyon'], order: [2, 0, 1], multiple: false }
			}
		],
		statement: resolvedMarkdown(
			'Capitale de la France ?\n\n```choix\ncase: 0\n- Paris\n- Marseille\n- Lyon\n```'
		)
	} as Partial<QuestionInstance>;

	it('ordre affiché, lettre vue par l’élève, coché à tort et bonne réponse', async () => {
		// Lyon coché : la réponse porte son indice d'origine
		const { container } = await show({ answerResult: result(choices, ['2']) });
		const items = [...front(container).querySelectorAll('[data-kind="choices"] li')];
		expect(items[0].textContent?.trim().startsWith('A')).toBe(true);
		expect(items[0].textContent).toContain('Lyon');
		expect(items[0].getAttribute('data-status')).toBe('incorrect');
		expect(items[1].textContent).toContain('Paris');
		expect(items[1].getAttribute('data-status')).toBe('solution');
		// L'énoncé d'une case choix reste lisible au recto
		expect(front(container).textContent).toContain('Capitale de la France');
	});
});

describe('CorrectionCard — verso : correction concise ↔ détaillée (ADR 0017)', () => {
	it('s’ouvre concise, sans marqueur brut, avec l’interrupteur', async () => {
		const { container } = await show({
			answerResult: result({
				...oneBlank,
				correction: {
					steps: [resolvedMarkdown('On multiplie \\detail{deux par huit dizaines} vite.')]
				}
			} as Partial<QuestionInstance>)
		});
		const verso = back(container);
		expect(verso.querySelector('[data-testid="correction-view"]')).not.toBeNull();
		expect(verso.textContent).not.toContain('\\detail');
		expect(verso.textContent).not.toContain('deux par huit dizaines');
		expect(verso.textContent).toContain('Voir le détail');
	});
});

describe('Q104 — comparaison R1 : la consigne seule, sans formule à case vide', () => {
	it('« Calcule » au-dessus de la comparaison, aucune case de saisie au recto', async () => {
		const { container } = await show({ answerResult: result(oneBlank) });
		const recto = front(container);
		expect(recto.querySelector('[data-testid="statement"]')).toBeNull();
		expect(recto.querySelector('math-field')).toBeNull();
		expect(recto.querySelector('[data-testid="instruction"]')?.textContent).toContain('Calcule');
	});

	it('énoncé sans texte hors formule : rien au-dessus de la comparaison', async () => {
		const { container } = await show({
			answerResult: result({
				...oneBlank,
				statement: resolvedMarkdown('$16 \\times 10 = \\placeholder[0]{}$')
			} as Partial<QuestionInstance>)
		});
		const recto = front(container);
		expect(recto.querySelector('[data-testid="instruction"]')).toBeNull();
		expect(recto.querySelector('[data-testid="statement"]')).toBeNull();
		expect(recto.querySelector('[data-kind="comparison"]')).not.toBeNull();
	});
});

describe('Q105 — entraînement noté comme l’évaluation', () => {
	it('deux cases, une juste et une vide : « ½ point » (partiel du barème)', async () => {
		const { container } = await show({
			answerResult: result(
				{
					statement: resolvedMarkdown('$\\placeholder[0]{}+1=8$ et $\\placeholder[1]{}+1=9$'),
					blanks: [
						{ expectedAnswer: '7', expectedAnswerLatex: '7', type: 'math' },
						{ expectedAnswer: '8', expectedAnswerLatex: '8', type: 'math' }
					]
				} as Partial<QuestionInstance>,
				['7', '']
			)
		});
		const badge = front(container).querySelector('[data-testid="global-verdict"]');
		expect(badge?.getAttribute('data-kind')).toBe('half');
		expect(badge?.textContent).toContain('½ point');
	});

	it('case choix multiple incomplète (bons cochés, un oublié) : « ½ point », comme en évaluation', async () => {
		const { container } = await show({
			answerResult: result(
				{
					blanks: [
						{
							expectedAnswer: '0;2',
							type: 'choice',
							choice: { choices: ['12', '15', '28'], order: [0, 1, 2], multiple: true }
						}
					],
					statement: resolvedMarkdown(
						'Nombres pairs ?\n\n```choix\ncase: 0\nplusieurs: oui\n- 12\n- 15\n- 28\n```'
					)
				} as Partial<QuestionInstance>,
				['0']
			)
		});
		expect(
			front(container).querySelector('[data-testid="global-verdict"]')?.getAttribute('data-kind')
		).toBe('half');
	});
});

// iPhone (David, 2026-10-27) : la carte plafonnée à 80 % de l'écran se mesurait
// elle-même ; à la 2e mesure elle ne se voyait plus trop haute et coupait sa fin
describe('CorrectionCard — carte plus haute que l’écran', () => {
	it('le recto défile au lieu de couper la fin', async () => {
		const long = Array.from({ length: 80 }, (_, i) => `Ligne ${i + 1}.`).join('\n\n');
		const { container } = await show({
			answerResult: result({
				...oneBlank,
				statement: resolvedMarkdown(`${long}\n\n$\\placeholder[0]{}$`)
			})
		});
		const recto = front(container);
		await expect.poll(() => recto.scrollHeight > recto.clientHeight + 1).toBe(true);
		await new Promise((r) => setTimeout(r, 300));
		expect(getComputedStyle(recto).overflowY).toBe('auto');
		expect(recto.classList.contains('scrollable')).toBe(true);
		// la fiche garde toute sa hauteur (pas écrasée à celle de la face) : sa fin est atteignable
		const fiche = recto.firstElementChild as HTMLElement;
		expect(fiche.scrollHeight).toBeLessThanOrEqual(fiche.clientHeight + 1);
	});
});

describe('CorrectionCard — lignes à case (décision « une seule carte », 2026-12-15)', () => {
	function generated(statement: string, blanks?: { expectedAnswer: string }[]): QuestionInstance {
		const r = generateInstance(
			{
				id: 't',
				title: 't',
				type: 'fill_in_blanks',
				variations: [{ statement: templateMarkdown(statement), ...(blanks && { blanks }) }],
				grades: ['6'],
				level: 1
			} as unknown as QuestionTemplate,
			1
		);
		if (!r.success) throw new Error(r.errors.join(' ; '));
		return r.instance;
	}
	const count = (text: string, needle: string) => text.split(needle).length - 1;

	it('contexte retiré des lignes à case : l’énoncé au-dessus, une seule fois', async () => {
		const instance = generated("Léa achète 3 pizzas à 12 € l'une.\n\nElle paie $?$ €.", [
			{ expectedAnswer: '36' }
		]);
		const { container } = await show({ answerResult: result(instance, ['30']) });
		const recto = front(container);
		await expect.poll(() => recto.querySelector('[data-testid="statement"]')).not.toBeNull();
		expect(count(recto.textContent ?? '', 'Léa achète')).toBe(1);
		const filled = recto.querySelector('[data-kind="filled-statement"]') as HTMLElement;
		expect(filled.textContent).not.toContain('Léa achète');
		expect(recto.querySelector('[data-kind="your-answer"]')?.textContent).toContain('Ta réponse');
	});

	it('case « figure » et case texte : la consigne au-dessus, la figure une seule fois', async () => {
		const statement = [
			'Trace la droite qui passe par les points A et B.',
			'',
			'```figure-a-completer',
			'fenetre: 0 ; 10 ; 0 ; 6',
			'outils: droite',
			'verifier: droite_par A ; B',
			'---',
			'A = point(1, 2)',
			'B = point(7, 2)',
			'C = point(4, 5)',
			'```',
			'',
			'Le point C est-il sur la droite ? [_]'
		].join('\n');
		const instance = generated(statement, [{ expectedAnswer: 'non' }]);
		const { container } = await show({
			answerResult: result(instance, ['droite(1;2;7;2)', 'oui'])
		});
		const recto = front(container);
		// L'énoncé attend le calcul des positions, chargé à la demande (`loadConstructionPositions`) :
		// plus d'une seconde (délai par défaut) en CI quand ce test est le premier à le demander
		await expect
			.poll(() => recto.querySelector('[data-testid="statement"]'), { timeout: 15_000 })
			.not.toBeNull();
		const shown = recto.querySelector('[data-testid="statement"]') as HTMLElement;
		expect(shown.textContent).toContain('Trace la droite');
		// La figure n'est que dans sa ligne de correction, pas dans l'énoncé montré
		// (attendre qu'elle soit dessinée : son rendu est différé)
		await expect
			.poll(() => recto.querySelector('[data-kind="figure"] svg'), { timeout: 15_000 })
			.not.toBeNull();
		expect(shown.querySelector('svg, .figure-chargement')).toBeNull();
		expect(recto.querySelectorAll('[data-kind="figure"]')).toHaveLength(1);
	});
});
