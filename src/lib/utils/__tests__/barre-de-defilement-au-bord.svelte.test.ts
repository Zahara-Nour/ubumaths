/**
 * Barre de défilement qui apparaît au bord droit : l'attache pose et retire
 * `data-barre-visible` selon la position du curseur et le défilement.
 */

import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import { barreAuBord, estAuBord } from '../barre-de-defilement-au-bord.ts';

// Constantes
const LARGEUR = 400;

// Variables
let zone: HTMLDivElement;
let detacher: (() => void) | void;

// Functions
function bouger(clientX: number, pointerType = 'mouse') {
	zone.dispatchEvent(new PointerEvent('pointermove', { clientX, clientY: 50, pointerType }));
}

function visible(): boolean {
	return 'barreVisible' in zone.dataset;
}

describe('estAuBord', () => {
	it('vrai dans les 24 px du bord droit, faux ailleurs', () => {
		expect(estAuBord(390, 400)).toBe(true);
		expect(estAuBord(376, 400)).toBe(true);
		expect(estAuBord(370, 400)).toBe(false);
		expect(estAuBord(401, 400)).toBe(false);
	});
});

describe('barreAuBord', () => {
	beforeEach(() => {
		vi.useFakeTimers();
		zone = document.createElement('div');
		Object.assign(zone.style, {
			position: 'fixed',
			left: '0px',
			top: '0px',
			width: `${LARGEUR}px`,
			height: '200px',
			overflowY: 'auto'
		});
		zone.innerHTML = '<div style="height: 1000px"></div>';
		document.body.append(zone);
		detacher = barreAuBord(zone);
	});

	afterEach(() => {
		detacher?.();
		zone.remove();
		vi.useRealTimers();
	});

	it('cachée au départ et quand le curseur est loin du bord', () => {
		expect(visible()).toBe(false);
		bouger(200);
		expect(visible()).toBe(false);
	});

	it('montrée quand le curseur arrive au bord droit, cachée après son départ', () => {
		bouger(LARGEUR - 5);
		expect(visible()).toBe(true);
		bouger(200);
		expect(visible()).toBe(true);
		vi.advanceTimersByTime(1000);
		expect(visible()).toBe(false);
	});

	it('reste montrée tant que le bouton est enfoncé sur le bord (barre tirée)', () => {
		bouger(LARGEUR - 5);
		zone.dispatchEvent(
			new PointerEvent('pointerdown', { clientX: LARGEUR - 5, clientY: 50, pointerType: 'mouse' })
		);
		bouger(100);
		vi.advanceTimersByTime(5000);
		expect(visible()).toBe(true);
		window.dispatchEvent(new PointerEvent('pointerup', { pointerType: 'mouse' }));
		vi.advanceTimersByTime(1000);
		expect(visible()).toBe(false);
	});

	it('montrée pendant un défilement, cachée ensuite', () => {
		zone.dispatchEvent(new Event('scroll'));
		expect(visible()).toBe(true);
		vi.advanceTimersByTime(1000);
		expect(visible()).toBe(false);
	});

	it('ignore le doigt sur un écran tactile (le défilement au doigt suffit)', () => {
		bouger(LARGEUR - 5, 'touch');
		expect(visible()).toBe(false);
	});
});
