/**
 * Droite à placer avec zoom (outil n° 58, `docs/wip/outil-line-zoom-progress.md`)
 *
 * L'élève pose son point sur la DERNIÈRE droite (le zoom le plus fin) ; les droites du dessus
 * restent sans point. Au corrigé, le point juste se dessine sur toutes les droites où il tombe.
 *
 * Rendu dans <main> : décor réel de l'application (`app.css` y impose des règles).
 */
import { describe, it, expect, afterEach } from 'vitest';
import { render } from 'vitest-browser-svelte';
import { userEvent } from 'vitest/browser';
import NumberLine from '../NumberLine.svelte';
import { parseNumberLineContent } from '#lib/ubumark/parser/number-line-parser.ts';
import { NL_LAYOUT } from '#lib/ubumark/utils/number-line-render.ts';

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

const LINES = [
	'start: 12',
	'end: 13',
	'step: 0.1',
	'labels: 12, 13',
	'zoom: 12.4 ; 12.5 ; step 0.01',
	'zoom: 12.47 ; 12.48 ; step 0.001'
];
/** Bouts du dernier zoom : là où l'élève pose son point */
const LAST_START = 12.47;
const LAST_END = 12.48;

function node(...lines: string[]) {
	const { node, errors } = parseNumberLineContent(lines);
	if (!node) throw new Error(errors.map((e) => e.message).join(' ; '));
	return node;
}

const zone = (root: Element) => root.querySelector<HTMLElement>('[role="slider"]')!;
const FORWARD = 'Avancer le point d’une graduation';

const button = (root: Element, name: string) => {
	const found = [...root.querySelectorAll<HTMLButtonElement>('button')].find(
		(b) => b.getAttribute('aria-label') === name
	);
	if (!found) throw new Error(`bouton « ${name} » introuvable`);
	return found;
};

/** Toucher le dernier zoom à la graduation de valeur v */
function tapAt(root: Element, v: number) {
	const svg = zone(root).querySelector('svg')!;
	const rect = svg.getBoundingClientRect();
	const { MARGIN_LEFT, MARGIN_RIGHT } = NL_LAYOUT;
	const lineWidth = rect.width - MARGIN_LEFT - MARGIN_RIGHT;
	const clientX =
		rect.left + MARGIN_LEFT + ((v - LAST_START) / (LAST_END - LAST_START)) * lineWidth;
	const init = { bubbles: true, clientX, clientY: rect.bottom - 10, pointerId: 1 };
	zone(root).dispatchEvent(new PointerEvent('pointerdown', init));
	zone(root).dispatchEvent(new PointerEvent('pointerup', init));
}

function answerProbe(initial = '', isCorrect: boolean | null = null) {
	const probe = { value: initial };
	return {
		probe,
		answer: () => ({
			value: probe.value,
			isCorrect,
			disabled: isCorrect !== null,
			onChange: (value: string) => {
				probe.value = value;
			}
		})
	};
}

describe('Droite à placer avec zoom — le geste', () => {
	it('toucher pose le point sur la graduation la plus proche du DERNIER zoom', async () => {
		const { probe, answer } = answerProbe();
		const screen = await render(NumberLine, {
			target: mainElement(),
			props: { node: node(...LINES, 'placer: 12.473'), answers: [answer()] }
		});
		const root = screen.container;
		tapAt(root, 12.4731);
		await expect.poll(() => probe.value).toBe('12.473');
		await expect.poll(() => zone(root).getAttribute('aria-valuetext')).toBe('point sur 12,473');
	});

	it('le point de l’élève ne se dessine que sur le dernier zoom', async () => {
		const { answer } = answerProbe('12.473');
		const screen = await render(NumberLine, {
			target: mainElement(),
			props: { node: node(...LINES, 'placer: 12.473'), answers: [answer()] }
		});
		const root = screen.container;
		await expect.poll(() => zone(root).querySelectorAll('circle.nl-point').length).toBe(1);
		const circle = zone(root).querySelector<SVGCircleElement>('circle.nl-point')!;
		const axes = [...zone(root).querySelectorAll<SVGLineElement>('line.nl-axis')];
		expect(axes).toHaveLength(3);
		expect(circle.getAttribute('cy')).toBe(axes[2].getAttribute('y1'));
	});

	it('▶ sans point : pose sur la première graduation du dernier zoom', async () => {
		const { probe, answer } = answerProbe();
		const screen = await render(NumberLine, {
			target: mainElement(),
			props: { node: node(...LINES, 'placer: 12.473'), answers: [answer()] }
		});
		await userEvent.click(button(screen.container, FORWARD));
		await expect.poll(() => probe.value).toBe('12.47');
	});
});

describe('Droite à placer avec zoom — la correction', () => {
	it('faux : la phrase, puis le point juste sur toutes les droites où il tombe', async () => {
		const { answer } = answerProbe('12.474', false);
		const screen = await render(NumberLine, {
			target: mainElement(),
			props: { node: node(...LINES, 'placer: 12.473'), answers: [answer()] }
		});
		const root = screen.container;
		await expect.poll(() => root.textContent).toContain('Tu as placé le point sur 12,474.');
		const correction = root.querySelector('.placer-correction')!;
		expect(correction.querySelectorAll('circle.nl-point')).toHaveLength(3);
	});
});
