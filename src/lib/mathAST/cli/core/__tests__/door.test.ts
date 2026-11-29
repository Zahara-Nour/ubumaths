/**
 * La porte lit aussi un MORCEAU de ligne (ADR 0046, chantier
 * `registre-reference`, 2026-11-29) : l'Atelier lui passe l'argument d'une
 * commande ou une ligne de calcul, après ses propres substitutions, et reçoit
 * soit la langue interne, soit le refus qui cite la ligne entière.
 */

import { describe, expect, it } from 'vitest';
import { readTyped, readTypedPart } from '../door';

describe('readTypedPart : un morceau de ligne, le refus cite la ligne entière', () => {
	it('virgule décimale → point', () => {
		expect(readTypedPart('2x = 0,6', '.résoudre 2x = 0,6')).toEqual({ ok: true, text: '2x = 0.6' });
	});

	it('max(1,5 ; 2) : « ; » sépare, la virgule est décimale', () => {
		expect(readTypedPart('max(1,5 ; 2)', 'max(1,5 ; 2)')).toEqual({
			ok: true,
			text: 'max(1.5 , 2)'
		});
	});

	it('max(1,5) : refus, la ligne entière corrigée', () => {
		expect(readTypedPart('max(1,5)+x', '.développer max(1,5)+x')).toEqual({
			ok: false,
			message: 'Sépare les valeurs avec « ; » : .développer max(1 ; 5)+x'
		});
	});

	it('1,2,3 : forme corrigée pour une commande de séries seulement', () => {
		expect(readTypedPart('1,2,3', '.stats 1,2,3', { series: true })).toEqual({
			ok: false,
			message: 'Pour séparer des valeurs, utilise « ; » : .stats 1 ; 2 ; 3'
		});
		const plain = readTypedPart('1,2,3', '1,2,3');
		expect(plain.ok).toBe(false);
		expect(plain.ok ? '' : plain.message).toContain('Une virgule sert à écrire un nombre décimal');
	});

	it('(1 ; 2) : refusé avec `couples`, lu sans', () => {
		const refused = readTypedPart('(1 ; 2)+3', '(1 ; 2)+3', { couples: true });
		expect(refused.ok).toBe(false);
		expect(readTypedPart('f(1 ; 2)', '.évaluer f(1 ; 2)').ok).toBe(true);
	});
});

describe('readTyped : la ligne entière', () => {
	it('virgule décimale → point, commande comprise', () => {
		expect(readTyped('.solve 2x = 0,6')).toEqual({ ok: true, text: '.solve 2x = 0.6' });
	});

	it('.stats 1,2,3 : commande de séries, forme corrigée', () => {
		expect(readTyped('.stats 1,2,3')).toEqual({
			ok: false,
			message: 'Pour séparer des valeurs, utilise « ; » : .stats 1 ; 2 ; 3'
		});
	});

	it('max(1,5) : refus avec la forme corrigée', () => {
		expect(readTyped('max(1,5)')).toEqual({
			ok: false,
			message: 'Sépare les valeurs avec « ; » : max(1 ; 5)'
		});
	});

	it('ligne vide : lue, vide', () => {
		expect(readTypedPart('', '.aide')).toEqual({ ok: true, text: '' });
	});
});
