/**
 * Vecteur à tracer d'extrémité imposée à l'écran (`tracer: vecteur u = (3 ; -2) vers B`,
 * outil 93, chantier `docs/archive/wip/outil-courbe-gestes-progress.md`)
 *
 * Rendu dans <main> : décor réel de l'application (`app.css` y impose des règles).
 */
import { describe, it, expect, afterEach } from 'vitest';
import { render } from 'vitest-browser-svelte';
import Courbe from '../Courbe.svelte';
import BuildAnswer from '#lib/components/questions/BuildAnswer.svelte';
import { parseCourbeContent } from '#lib/ubumark/parser/courbe-parser.ts';
import { COURBE_PAD, courbeFrame } from '#lib/ubumark/utils/courbe-scene.ts';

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

const WINDOW = ['x: -5 ; 5', 'y: -4 ; 4', 'grille: 1'];
const IMPOSED_END = ['points: B(2;0)', 'tracer: vecteur u = (3 ; -2) vers B'];

function node(...lines: string[]) {
	const parsed = parseCourbeContent(lines.join('\n'));
	if (!parsed.spec) throw new Error(parsed.errors.map((e) => e.message).join(' ; '));
	return parsed;
}

const zone = (root: Element) => root.querySelector<HTMLElement>('[role="slider"]')!;
const buttonLabelled = (root: Element, name: string) =>
	[...root.querySelectorAll<HTMLButtonElement>('button')].find(
		(b) => b.getAttribute('aria-label') === name
	);

/** Coordonnées écran du point (x ; y) du repère (fenêtre -5..5 / -4..4, taille moyenne) */
function screenAt(root: Element, x: number, y: number) {
	const svg = zone(root).querySelector('svg')!;
	const rect = svg.getBoundingClientRect();
	const scale = rect.width / svg.viewBox.baseVal.width;
	const { width, height } = courbeFrame({
		size: 'moyenne',
		window: { xMin: 0, xMax: 1, yMin: 0, yMax: 1 }
	});
	return {
		clientX: rect.left + (COURBE_PAD + ((x + 5) / 10) * width) * scale,
		clientY: rect.top + (COURBE_PAD + ((4 - y) / 8) * height) * scale
	};
}

function tapAt(root: Element, x: number, y: number) {
	const init = { bubbles: true, ...screenAt(root, x, y), pointerId: 1 };
	zone(root).dispatchEvent(new PointerEvent('pointerdown', init));
	zone(root).dispatchEvent(new PointerEvent('pointerup', init));
}

const posed = (root: Element) => zone(root).querySelectorAll('circle.courbe-pose').length;
const arrows = (root: Element) => zone(root).querySelectorAll('.courbe-fleche').length;

function answerProbe() {
	const probe = { value: '' };
	return {
		probe,
		answer: () => ({
			value: probe.value,
			isCorrect: null,
			disabled: false,
			onChange: (value: string) => {
				probe.value = value;
			}
		})
	};
}

const locked = (value: string, isCorrect: boolean) => ({
	value,
	isCorrect,
	disabled: true,
	onChange: () => {}
});

describe('Vecteur vers B — le geste', () => {
	it('B ne bouge pas, aucune étiquette, l’élève pose l’origine, la case finit par B', async () => {
		const { probe, answer } = answerProbe();
		const screen = await render(Courbe, {
			target: mainElement(),
			props: { node: node(...WINDOW, ...IMPOSED_END), answers: [answer()] }
		});
		const root = screen.container;
		expect(buttonLabelled(root, 'Origine')).toBeUndefined();
		expect(buttonLabelled(root, 'Extrémité')).toBeUndefined();
		expect(zone(root).getAttribute('aria-label')).toBe('Repère : l’origine de ta flèche');
		// Toucher B ne le reprend pas : c'est l'origine qui s'y pose
		tapAt(root, 2, 0);
		await expect.poll(() => probe.value).toBe('2;0/2;0');
		expect(arrows(root)).toBe(0);
		tapAt(root, -1, 2);
		await expect.poll(() => probe.value).toBe('-1;2/2;0');
		await expect.poll(() => arrows(root)).toBe(1);
		// B est dessiné par points: ; seul le disque de l'origine de l'élève
		expect(posed(root)).toBe(1);
		expect(zone(root).getAttribute('aria-valuetext')).toBe('origine en (-1 ; 2)');
	});
});

describe('Vecteur vers B — correction', () => {
	it('u compté depuis B : « mauvais sens », la flèche juste arrive en B', async () => {
		const screen = await render(Courbe, {
			target: mainElement(),
			props: { node: node(...WINDOW, ...IMPOSED_END), answers: [locked('5;-2/2;0', false)] }
		});
		const root = screen.container;
		expect(root.textContent).toContain('Ta flèche va dans le mauvais sens');
		const solution = root.querySelectorAll('.placer-correction .courbe-fleche');
		expect(solution).toHaveLength(1);
	});

	it('origine manquante : la phrase dédiée', async () => {
		const screen = await render(Courbe, {
			target: mainElement(),
			props: { node: node(...WINDOW, ...IMPOSED_END), answers: [locked('/2;0', false)] }
		});
		expect(screen.container.textContent).toContain('Il faut placer l’origine.');
	});

	it('bonne réponse seule (BuildAnswer) : la flèche juste', async () => {
		const screen = await render(BuildAnswer, {
			target: mainElement(),
			props: {
				kind: 'courbe',
				source: [...WINDOW, ...IMPOSED_END].join('\n'),
				answer: null,
				status: 'solution'
			}
		});
		expect(screen.container.querySelectorAll('.courbe-fleche')).toHaveLength(1);
	});
});
