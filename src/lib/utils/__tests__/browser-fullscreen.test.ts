/**
 * Plein écran du navigateur des séries : demandé seulement s'il est possible
 * et pas déjà là ; quitté seulement s'il est celui de la page.
 */
import { describe, it, expect, vi, beforeEach, afterEach } from 'vitest';
import { enterBrowserFullscreen, exitBrowserFullscreen } from '../browser-fullscreen.ts';

const requestFullscreen = vi.fn(async () => {});
const exitFullscreen = vi.fn(async () => {});
const root = { requestFullscreen } as unknown as HTMLElement;
let state: { fullscreenEnabled: boolean; fullscreenElement: Element | null };

beforeEach(() => {
	requestFullscreen.mockClear();
	exitFullscreen.mockClear();
	state = { fullscreenEnabled: true, fullscreenElement: null };
	vi.stubGlobal('document', {
		documentElement: root,
		get fullscreenEnabled() {
			return state.fullscreenEnabled;
		},
		get fullscreenElement() {
			return state.fullscreenElement;
		},
		exitFullscreen
	});
});

afterEach(() => {
	vi.unstubAllGlobals();
});

describe('enterBrowserFullscreen', () => {
	it('demande le plein écran de la page', () => {
		enterBrowserFullscreen();
		expect(requestFullscreen).toHaveBeenCalledTimes(1);
	});

	it('déjà en plein écran (ou diaporama en plein écran) : ne redemande rien', () => {
		state.fullscreenElement = {} as Element;
		enterBrowserFullscreen();
		expect(requestFullscreen).not.toHaveBeenCalled();
	});

	it('navigateur sans plein écran de page (iPhone) : rien', () => {
		state.fullscreenEnabled = false;
		enterBrowserFullscreen();
		expect(requestFullscreen).not.toHaveBeenCalled();
	});

	it('refus du navigateur : aucune erreur levée', async () => {
		requestFullscreen.mockRejectedValueOnce(new Error('refus'));
		expect(() => enterBrowserFullscreen()).not.toThrow();
		await Promise.resolve();
	});
});

describe('exitBrowserFullscreen', () => {
	it('sort du plein écran de la page', () => {
		state.fullscreenElement = root;
		exitBrowserFullscreen();
		expect(exitFullscreen).toHaveBeenCalledTimes(1);
	});

	it('un autre élément en plein écran (diaporama) : rien', () => {
		state.fullscreenElement = {} as Element;
		exitBrowserFullscreen();
		expect(exitFullscreen).not.toHaveBeenCalled();
	});

	it('pas en plein écran : rien', () => {
		exitBrowserFullscreen();
		expect(exitFullscreen).not.toHaveBeenCalled();
	});
});
