/**
 * Courbe à tracer point par point à l'écran (outil 60,
 * `docs/archive/wip/outil-courbe-gestes-progress.md`)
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

const BODY = ['x: -3 ; 3', 'y: -2 ; 8', 'grille: 1', 'tracer: courbe y = x^2 - 1'];
const ALL = '-3;8/-2;3/-1;0/0;-1/1;0/2;3/3;8';

function node() {
	const parsed = parseCourbeContent(BODY.join('\n'));
	if (!parsed.spec) throw new Error(parsed.errors.map((e) => e.message).join(' ; '));
	return parsed;
}

const zone = (root: Element) => root.querySelector<HTMLElement>('.tracee-zone')!;

/** Coordonnées écran du point (x ; y) du repère (fenêtre -3..3 / -2..8, taille moyenne) */
function screenAt(root: Element, x: number, y: number) {
	const svg = zone(root).querySelector('svg')!;
	const rect = svg.getBoundingClientRect();
	const scale = rect.width / svg.viewBox.baseVal.width;
	const { width, height } = courbeFrame({
		size: 'moyenne',
		window: { xMin: 0, xMax: 1, yMin: 0, yMax: 1 }
	});
	return {
		clientX: rect.left + (COURBE_PAD + ((x + 3) / 6) * width) * scale,
		clientY: rect.top + (COURBE_PAD + ((8 - y) / 10) * height) * scale
	};
}

function tapAt(root: Element, x: number, y: number) {
	const init = { bubbles: true, ...screenAt(root, x, y), pointerId: 1 };
	zone(root).dispatchEvent(new PointerEvent('pointerdown', init));
	zone(root).dispatchEvent(new PointerEvent('pointerup', init));
}

const posed = (root: Element) => zone(root).querySelectorAll('circle.courbe-pose').length;
const segments = (root: Element) => zone(root).querySelectorAll('line.courbe-trace').length;

function answerProbe(initial = '') {
	const probe = { value: initial };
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

describe('Courbe à tracer — le geste', () => {
	it('points posés, reliés de gauche à droite ; même verticale : remplacé ; toucher : retiré', async () => {
		const { probe, answer } = answerProbe();
		const screen = await render(Courbe, {
			target: mainElement(),
			props: { node: node(), answers: [answer()] }
		});
		const root = screen.container;
		tapAt(root, 1, 0);
		tapAt(root, -1, 0);
		await expect.poll(() => probe.value).toBe('-1;0/1;0');
		tapAt(root, 0, -1);
		await expect.poll(() => posed(root)).toBe(3);
		expect(segments(root)).toBe(2);
		expect(probe.value).toBe('-1;0/0;-1/1;0');
		tapAt(root, 1, 3);
		await expect.poll(() => probe.value).toBe('-1;0/0;-1/1;3');
		tapAt(root, 0, -1);
		await expect.poll(() => probe.value).toBe('-1;0/1;3');
	});

	it('glisser un point par-dessus ses voisins ne les efface pas', async () => {
		const { probe, answer } = answerProbe('-1;0/0;-1/1;0');
		const screen = await render(Courbe, {
			target: mainElement(),
			props: { node: node(), answers: [answer()] }
		});
		const root = screen.container;
		const at = (x: number, y: number) => ({ bubbles: true, ...screenAt(root, x, y), pointerId: 1 });
		zone(root).dispatchEvent(new PointerEvent('pointerdown', at(-1, 0)));
		zone(root).dispatchEvent(new PointerEvent('pointermove', at(0, 0)));
		zone(root).dispatchEvent(new PointerEvent('pointermove', at(1, 1)));
		zone(root).dispatchEvent(new PointerEvent('pointermove', at(2, 3)));
		zone(root).dispatchEvent(new PointerEvent('pointerup', at(2, 3)));
		await expect.poll(() => probe.value).toBe('0;-1/1;0/2;3');
		expect(posed(root)).toBe(3);
	});

	it('la courbe attendue n’est pas dans le DOM avant la correction', async () => {
		const screen = await render(Courbe, { target: mainElement(), props: { node: node() } });
		expect(screen.container.querySelectorAll('.courbe-courbe, polyline').length).toBe(0);
	});

	it('faux : la phrase et la correction avec la courbe juste', async () => {
		const wrong = ALL.replace('-2;3', '-2;-1');
		const screen = await render(Courbe, {
			target: mainElement(),
			props: {
				node: node(),
				answers: [{ value: wrong, isCorrect: false, disabled: true, onChange: () => {} }]
			}
		});
		const text = screen.container.textContent ?? '';
		expect(text).toContain('Le point (-2 ; -1) n’est pas sur la courbe : pour x = -2, y = 3.');
		expect(text).toContain('Correction');
		const correction = screen.container.querySelector('.tracee-correction')!;
		expect(correction.querySelectorAll('polyline').length).toBeGreaterThan(0);
	});
});

describe('Courbe à tracer — bonne réponse seule', () => {
	it('la courbe dessinée et ses 7 nœuds entiers, en vert', async () => {
		const screen = await render(BuildAnswer, {
			target: mainElement(),
			props: { kind: 'courbe', source: BODY.join('\n'), answer: null, status: 'solution' }
		});
		const root = screen.container;
		expect(root.querySelectorAll('circle.courbe-pose').length).toBe(7);
		expect(root.querySelectorAll('line.courbe-trace').length).toBeGreaterThan(50);
	});
});
