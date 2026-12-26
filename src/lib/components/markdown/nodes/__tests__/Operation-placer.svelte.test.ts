/**
 * Bloc ```operation à l'écran, `placer: oui` (outil 119) : l'élève décale chaque ligne
 * avec ◀ ▶, puis remplit le résultat (phase 0 : `docs/wip/outil-operation-placer-progress.md`).
 *
 * Rendu dans <main> : décor réel de l'application.
 */
import { describe, it, expect, afterEach } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { userEvent } from 'vitest/browser';
import Operation from '../Operation.svelte';
import { parseOperationContent } from '#lib/ubumark/parser/operation-parser.ts';
import { OPERATION_MISPLACED } from '#lib/ubumark/types/operation.ts';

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

const node = (...lines: string[]) => parseOperationContent(lines.join('\n'));

type Answer = {
	value: string;
	isCorrect: boolean | null;
	disabled: boolean;
	onChange: (value: string) => void;
};

async function renderPlacer(lines: string[], answer: Partial<Answer> = {}) {
	const changes: string[] = [];
	const screen = await render(Operation, {
		target: mainElement(),
		props: {
			node: node('case: 0', 'placer: oui', ...lines),
			answer: {
				value: '',
				isCorrect: null,
				disabled: false,
				onChange: (value: string) => changes.push(value),
				...answer
			}
		}
	});
	const container = screen.container;
	const button = (r: number, side: 'gauche' | 'droite') =>
		container.querySelector<HTMLButtonElement>(
			`button[data-operation-decaler="${side}"][data-ligne="${r}"]`
		)!;
	const cells = () => [
		...container.querySelectorAll<HTMLInputElement>('input[data-operation-cell="résultat"]')
	];
	/** Les lignes de termes lues dans la grille : `_` carreau vide */
	const rows = () => {
		const grid = container.querySelector('[role="group"]')!;
		const carreaux = [...grid.querySelectorAll<HTMLElement>('.operation-carreau')];
		const width = cells().length + 1;
		// Rangée des retenues d'abord (addition), puis une rangée par terme
		const skip = grid.querySelector('.operation-dessus') ? width : 0;
		const count = container.querySelectorAll('button[data-operation-decaler="gauche"]').length;
		return Array.from({ length: count }, (_, r) =>
			carreaux
				.slice(skip + r * width + 1, skip + (r + 1) * width)
				.map((c) => (c.textContent ?? '').replace(/\s+/g, '') || '_')
				.join('')
		);
	};
	return { container, button, cells, rows, changes };
}

describe('placer: oui — le geste', () => {
	it('ligne 119 : 87 collé à gauche sous 1 245, deux ▶, puis 1 332 : juste', async () => {
		const { button, cells, rows, changes } = await renderPlacer(['calcul: 1245 + 87']);
		expect(rows()).toEqual(['_1245', '_87__']);
		await userEvent.click(button(1, 'droite'));
		await userEvent.click(button(1, 'droite'));
		expect(rows()).toEqual(['_1245', '___87']);
		await userEvent.click(cells()[4]);
		await userEvent.keyboard('2331');
		expect(changes.at(-1)).toBe('1332');
	});

	it('résultat juste, 87 laissé sous 12 : la valeur porte le décalage', async () => {
		const { cells, changes } = await renderPlacer(['calcul: 1245 + 87']);
		await userEvent.click(cells()[4]);
		await userEvent.keyboard('2331');
		expect(changes.at(-1)).toBe('1332@0;-2');
	});

	it('bornes : ◀ grisé contre le bord gauche, ▶ contre le bord droit (comportement 6)', async () => {
		const { button, rows } = await renderPlacer(['calcul: 1245 + 87']);
		await userEvent.click(button(1, 'gauche'));
		expect(button(1, 'gauche').getAttribute('aria-disabled')).toBe('true');
		// Grisé (aria-disabled) : Playwright ne le clique pas, le DOM si — sans effet
		button(1, 'gauche').click();
		await new Promise((r) => setTimeout(r, 0));
		expect(rows()[1]).toBe('87___');
		for (let k = 0; k < 4; k++) {
			button(1, 'droite').click();
			await new Promise((r) => setTimeout(r, 0));
		}
		expect(button(1, 'droite').getAttribute('aria-disabled')).toBe('true');
		expect(rows()[1]).toBe('___87');
	});

	it('au clavier : flèches ← → sur un bouton de la ligne', async () => {
		const { button, rows } = await renderPlacer(['calcul: 1245 + 87']);
		button(1, 'droite').focus();
		await userEvent.keyboard('{ArrowRight}{ArrowRight}{ArrowRight}');
		expect(rows()[1]).toBe('___87');
		expect(document.activeElement).toBe(button(1, 'droite'));
		await userEvent.keyboard('{ArrowLeft}');
		expect(rows()[1]).toBe('__87_');
	});

	it('noms accessibles : le nombre et le sens, jamais « unités » dans les cases', async () => {
		const { button, cells } = await renderPlacer(['calcul: 1245 + 87']);
		expect(button(1, 'droite').getAttribute('aria-label')).toBe(
			'Décaler 87 d’une colonne vers la droite'
		);
		expect(cells().some((c) => /unités|dizaines/.test(c.getAttribute('aria-label') ?? ''))).toBe(
			false
		);
	});

	it('décimaux : pas de virgule dans le résultat, l’élève la pose (Q2)', async () => {
		const { container, button, cells, changes } = await renderPlacer(['calcul: 12,5 + 3,75']);
		// Les deux virgules des nombres, aucune au résultat
		expect(container.querySelectorAll('.operation-virgule')).toHaveLength(2);
		await userEvent.click(button(1, 'droite'));
		await userEvent.click(cells()[4]);
		await userEvent.keyboard('52,61');
		expect(changes.at(-1)).toBe('16{,}25');
	});

	it('soustraction aussi (Q6)', async () => {
		const { button, rows, cells, changes } = await renderPlacer(['calcul: 52 - 7']);
		expect(rows()).toEqual(['52', '7_']);
		await userEvent.click(button(1, 'droite'));
		await userEvent.click(cells()[1]);
		await userEvent.keyboard('54');
		expect(changes.at(-1)).toBe('45');
	});
});

describe('placer: oui — retour sur la question et correction', () => {
	it('retour : sans décalage écrit, les nombres bien placés', async () => {
		const { rows, cells } = await renderPlacer(['calcul: 1245 + 87'], { value: '1\\,332' });
		expect(rows()).toEqual(['_1245', '___87']);
		expect(cells().map((c) => c.value)).toEqual(['', '1', '3', '3', '2']);
	});

	it('retour : avec décalages, les nombres là où l’élève les avait laissés', async () => {
		const { rows } = await renderPlacer(['calcul: 1245 + 87'], { value: '@0;-1' });
		expect(rows()).toEqual(['_1245', '__87_']);
	});

	it('retour : décalage illisible, les nombres à leur place de départ (revue)', async () => {
		const { rows } = await renderPlacer(['calcul: 1245 + 87'], { value: '1332@x' });
		expect(rows()).toEqual(['_1245', '_87__']);
	});

	it('lecteur d’écran : la place de la ligne annoncée après un décalage, sans la bonne place', async () => {
		const { container, button } = await renderPlacer(['calcul: 1245 + 87']);
		await userEvent.click(button(1, 'droite'));
		expect(container.querySelector('[role="status"]')?.textContent).toBe(
			'87 : dernier chiffre en case 2 en partant de la droite'
		);
	});

	it('faux, 87 mal placé : sa ligne surlignée, le message, l’opération bien posée à côté (Q4)', async () => {
		const { container } = await renderPlacer(['calcul: 1245 + 87'], {
			value: '1\\,332@0;-2',
			isCorrect: false
		});
		expect(container.querySelectorAll('.operation-ligne-faux')).toHaveLength(5);
		expect(container.textContent).toContain(OPERATION_MISPLACED);
		expect(container.querySelector('.operation-correction')).not.toBeNull();
	});

	it('juste : aucun message', async () => {
		const { container } = await renderPlacer(['calcul: 1245 + 87'], {
			value: '1\\,332',
			isCorrect: true
		});
		expect(container.querySelectorAll('.operation-ligne-faux')).toHaveLength(0);
		expect(container.textContent).not.toContain(OPERATION_MISPLACED);
	});

	it('sans case (aperçu, flash) : les nombres à leur place de départ, sans boutons', async () => {
		const screen = await render(Operation, {
			target: mainElement(),
			props: { node: node('calcul: 1245 + 87', 'placer: oui') }
		});
		expect(screen.container.querySelectorAll('button')).toHaveLength(0);
		expect((screen.container.textContent ?? '').replace(/\s+/g, '')).toBe('1245+87');
	});
});
