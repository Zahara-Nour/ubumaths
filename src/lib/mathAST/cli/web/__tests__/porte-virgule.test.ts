/**
 * La frontière de la virgule décimale (ADR 0046) : le registre parle la langue
 * interne (point), une porte unique traduit la langue de saisie (virgule).
 *
 * - `execute` : derrière la porte, langue interne en entrée et en sortie ;
 * - `executeTyped` : la porte, ce que tape et lit un humain.
 */

import { describe, it, expect } from 'vitest';
import { WebReplEngine } from '../web-repl-engine';

// =============================================================================
// Fonctions
// =============================================================================

const internal = (line: string) => new WebReplEngine().execute(line);
const typed = (line: string) => new WebReplEngine().executeTyped(line);

// =============================================================================
// Tests
// =============================================================================

describe('derrière la porte : le registre en langue interne', () => {
	it('.solve répond au point, dans la réponse et dans le texte', () => {
		const result = internal('.solve 2x = 0.6');
		expect(result.answer).toBe('S = \\left\\{ 0.3 \\right\\}');
		expect(result.latex).toBe('S = \\left\\{ 0.3 \\right\\}');
		expect(result.output).not.toMatch(/\d,\d/);
	});

	it.each([
		'.solve 2x = 0,6',
		'.simplify 0,5x + 0,5x',
		'.diff 0,5x^2',
		'.integrate 0,5x',
		'.eval 2a en a=1,5',
		'.integrate x de 0,5 à 1',
		'.taylor exp(x) en 0,5 ordre 2',
		'.stats 1,5 ; 2,5',
		'.linreg 1;2;3 : 2,1;3,9;6',
		'0,5 + 1'
	])('aucune commande ne lit une virgule décimale : %s', (line) => {
		expect(internal(line).success).toBe(false);
	});

	it('un intervalle à borne décimale se lit au point', () => {
		expect(internal('.solve x^2=0.25 dans [0;1]').answer).toBe('S = \\left\\{ 0.5 \\right\\}');
		expect(internal('.solve x^2=0.04 dans [0.1;1]').answer).toBe('S = \\left\\{ 0.2 \\right\\}');
	});

	it('les mots-clés lisent le point', () => {
		expect(internal('.eval 2a en a=1.5').answer).toBe('3');
		expect(internal('.integrate x de 0.5 à 1').answer).toBe('\\dfrac{3}{8}');
		expect(internal('.stats 1.5 ; 2.5').success).toBe(true);
	});

	it('le « ; » des commandes reste (Q-F1)', () => {
		expect(internal('.eval a+b en a=1 ; b=2').answer).toBe('3');
		expect(internal('.diff t^2 ; t').success).toBe(true);
	});
});

describe('la porte : la langue de saisie', () => {
	it('.solve 2x = 0,6 → S = {0,3}', () => {
		const result = typed('.solve 2x = 0,6');
		expect(result.answer).toBe('S = \\left\\{ 0{,}3 \\right\\}');
		expect(result.latex).toBe('S = \\left\\{ 0{,}3 \\right\\}');
		expect(result.output).not.toMatch(/\d\.\d/);
	});

	it.each([
		['.simplify 0,5x + 0,5x', 'x'],
		['.integrate 0,5x', '\\dfrac{1}{4} x^2 + C'],
		['.eval 2a en a=1,5', '3'],
		['.integrate x de 0,5 à 1', '\\dfrac{3}{8}'],
		['.solve x^2=0,25 dans [0;1]', 'S = \\left\\{ 0{,}5 \\right\\}'],
		['.solve x^2=0,04 dans [0,1;1]', 'S = \\left\\{ 0{,}2 \\right\\}']
	])('%s → %s', (line, answer) => {
		expect(typed(line).answer).toBe(answer);
	});

	it.each([
		'.diff 0,5x^2',
		'.variations 0,5x^2',
		'.domain 1/(x-0,5)',
		'.taylor exp(x) en 0,5 ordre 2'
	])('%s est lue', (line) => {
		expect(typed(line).success).toBe(true);
	});

	it('une ligne de calcul : 0,5 + 1 → 1,5', () => {
		const result = typed('0,5 + 1');
		expect(result.output).toBe('1,5');
		expect(result.answer).toBe('1{,}5');
		expect(result.decimal).toBe('1{,}5');
	});

	it('max(1,5 ; 2) → 2', () => {
		expect(typed('max(1,5 ; 2)').output).toBe('2');
	});

	it('.linreg répond à la virgule', () => {
		expect(typed('.linreg 1;2;3 : 2,1;3,9;6').latex).toBe('y = 1{,}95x + 0{,}1');
	});

	it('.stats 1,5 ; 2,5 : deux valeurs', () => {
		expect(typed('.stats 1,5 ; 2,5').output).toMatch(/^Effectif : 2/);
	});

	it('un point tapé reste lu, la réponse revient à la virgule', () => {
		expect(typed('.solve 2x = 0.6').answer).toBe('S = \\left\\{ 0{,}3 \\right\\}');
	});

	it('.stats 1,2,3 : refus avec la forme corrigée', () => {
		const result = typed('.stats 1,2,3');
		expect(result.success).toBe(false);
		expect(result.output).toBe('Pour séparer des valeurs, utilise « ; » : .stats 1 ; 2 ; 3');
	});

	it('max(1,5) : refus avec la forme corrigée', () => {
		const result = typed('max(1,5)');
		expect(result.success).toBe(false);
		expect(result.output).toBe('Sépare les valeurs avec « ; » : max(1 ; 5)');
	});

	it('dans [0,1] : refus qui cite la ligne tapée', () => {
		const result = typed('.solve x^2=0,25 dans [0,1]');
		expect(result.success).toBe(false);
		expect(result.error?.message).toContain('pas « [0,1] »');
	});
});
