/**
 * Clavier de MathLive dans le calque plein écran des séries (écart E102) : au
 * téléphone, la case et « Valider » remontent au-dessus du clavier. Le calque défile,
 * pas la fenêtre ; `scrollAboveKeyboard` le fait défiler juste ce qu'il faut.
 */
import { afterEach, describe, expect, it } from 'vitest';
import { scrollAboveKeyboard } from '../series-keyboard.ts';

/** Hauteur d'un iPhone 15 en plein écran, haut du clavier comme dans E102 */
const SCREEN = 659;
const KEYBOARD_TOP = 442;

let calque: HTMLElement;

/**
 * Calque comme `.series-fullscreen` : `before` px d'énoncé, puis une carte (case de
 * `fieldHeight` px, `gap` px, « Valider »), puis la place du clavier en bas
 */
function build(before: number, fieldHeight = 40, gap = 60) {
	calque = document.body.appendChild(document.createElement('div'));
	calque.style.cssText = `position:fixed;top:0;left:0;width:393px;height:${SCREEN}px;overflow-y:auto;padding-bottom:${SCREEN - KEYBOARD_TOP}px`;
	calque.innerHTML = `
		<div style="height:${before}px"></div>
		<div data-keyboard-zone>
			<div data-testid="case" tabindex="0" style="height:${fieldHeight}px"></div>
			<div style="height:${gap}px"></div>
			<div data-keyboard-keep><button style="height:40px">Valider</button></div>
		</div>
		<div data-keyboard-zone>
			<div style="height:300px"></div>
			<div data-keyboard-keep><button style="height:40px">Valider</button></div>
		</div>`;
	return calque.querySelector<HTMLElement>('[data-testid="case"]')!;
}

const valider = () => calque.querySelector('[data-keyboard-keep]')!.getBoundingClientRect();

afterEach(() => calque.remove());

describe('scrollAboveKeyboard', () => {
	it('case et « Valider » sous le clavier : le calque remonte, les deux au-dessus', () => {
		const field = build(420);
		scrollAboveKeyboard(calque, field, KEYBOARD_TOP);
		expect(calque.scrollTop).toBeGreaterThan(0);
		expect(valider().bottom).toBeLessThanOrEqual(KEYBOARD_TOP);
		expect(field.getBoundingClientRect().top).toBeGreaterThanOrEqual(0);
	});

	it('déjà au-dessus du clavier : rien ne bouge', () => {
		const field = build(100);
		scrollAboveKeyboard(calque, field, KEYBOARD_TOP);
		expect(calque.scrollTop).toBe(0);
	});

	it('carte plus haute que la place libre : la case reste visible en haut', () => {
		const field = build(420, 40, 500);
		scrollAboveKeyboard(calque, field, KEYBOARD_TOP);
		const top = field.getBoundingClientRect().top;
		expect(top).toBeGreaterThanOrEqual(0);
		expect(top).toBeLessThan(KEYBOARD_TOP);
	});

	it('« Valider » d’une autre carte : ignoré, seule la carte de la case compte', () => {
		calque = document.body.appendChild(document.createElement('div'));
		calque.style.cssText = `position:fixed;top:0;left:0;width:393px;height:${SCREEN}px;overflow-y:auto`;
		calque.innerHTML = `
			<div style="height:100px"></div>
			<div data-keyboard-zone><div data-testid="case" style="height:40px"></div></div>
			<div style="height:900px"></div>
			<div data-keyboard-zone><div data-keyboard-keep><button>Valider</button></div></div>`;
		const field = calque.querySelector<HTMLElement>('[data-testid="case"]')!;
		scrollAboveKeyboard(calque, field, KEYBOARD_TOP);
		expect(calque.scrollTop).toBe(0);
	});
});
