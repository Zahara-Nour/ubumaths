/**
 * « Convertir » sur la carte d'une grandeur (V295, décision de David du
 * 2026-12-19) : le clic prépare la conversion dans la console, l'élève n'a plus
 * qu'à taper l'unité. Le bouton restait grisé (« prochain lot ») alors que
 * `.convertir km` marchait.
 *
 * ⚠️ `.convertir` agit sur le DERNIER résultat : la carte écrit d'abord sa
 * valeur dans la console, sinon on convertirait le résultat d'avant.
 */
import { describe, it, expect } from 'vitest';
import { Atelier } from '../atelier.svelte';
import { CalcDesk } from '../desk.svelte';
import { actionsFor } from '../actions';

function deskWithDistance(): { atelier: Atelier; desk: CalcDesk } {
	const atelier = new Atelier();
	atelier.create({ kind: 'value', name: 'd', definition: '1200[m]' });
	return { atelier, desk: new CalcDesk(atelier) };
}

describe('« Convertir » sur une grandeur', () => {
	it('le bouton est actif', () => {
		const { atelier } = deskWithDistance();
		const d = atelier.get('d');
		if (d === undefined) throw new Error('d absente');
		const convert = actionsFor(d, atelier).find((a) => a.id === 'convert');
		expect(convert).toBeDefined();
		expect(convert?.disabledReason).toBeUndefined();
	});

	it('le clic prépare « .convertir » dans la console', () => {
		const { desk } = deskWithDistance();
		expect(desk.runFromPanel('convert', 'd')).toBe('needs-argument');
		expect(desk.draft).toBe('.convertir ');
	});

	it('convertit la valeur de la carte, même après un autre calcul', () => {
		const { desk } = deskWithDistance();
		desk.submit('3[kg]');
		desk.runFromPanel('convert', 'd');
		desk.draft += 'km';
		desk.submit(desk.draft);
		const last = desk.entries.at(-1);
		expect(last?.failed).toBe(false);
		expect(last?.latex).toContain('1{,}2');
		expect(last?.latex).toContain('\\mathrm{km}');
	});

	it('le brouillon de l’élève n’est pas perdu', () => {
		const { desk } = deskWithDistance();
		desk.draft = 'g(2)+';
		desk.runFromPanel('convert', 'd');
		expect(desk.draft).toBe('g(2)+ .convertir ');
	});
});
