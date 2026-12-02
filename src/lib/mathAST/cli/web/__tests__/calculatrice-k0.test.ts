/**
 * K0 du chantier calculatrice (`docs/wip/calculatrice-progress.md`, phase 0
 * validée le 2026-12-02) : ce que le registre rend de plus pour la calculatrice,
 * sans rien changer pour l'Atelier, `pnpm math` ni le corpus.
 *
 * - K0-N1 : la valeur approchée à pleine précision (`fullDecimal`), 15 chiffres
 *   significatifs, à côté de `decimal` (4 décimales, inchangé) ;
 * - K0-N2, N3 : le contexte de calcul en degrés (`angleUnit: 'deg'`) ;
 * - K0-L1 à L3, E1 : sans unité, en radians, et pour les commandes, rien ne change.
 */

import { describe, it, expect } from 'vitest';
import { WebReplEngine } from '../web-repl-engine';
import type { CalculationContext } from '../../core/calculation-context';
import { parse } from '../../core/pipeline';
import type { MathNode } from '../../../types';

function ast(text: string): MathNode {
	const read = parse(text).ast;
	if (read === undefined) throw new Error(`illisible : ${text}`);
	return read;
}

function context(angleUnit?: 'deg' | 'rad'): CalculationContext {
	return {
		values: new Map([['a', ast('60')]]),
		functions: {},
		...(angleUnit !== undefined && { angleUnit })
	};
}

function typed(line: string, angleUnit?: 'deg' | 'rad') {
	return new WebReplEngine().executeTyped(line, context(angleUnit));
}

describe('K0-N1 — la valeur approchée à pleine précision', () => {
	it('√34 : 15 chiffres significatifs, arrondie', () => {
		const result = typed('√34');
		expect(result.fullDecimal).toBe('5{,}83095189484530');
		expect(result.fullDecimalExact).toBe(false);
		// `decimal` ne bouge pas
		expect(result.decimal).toBe('5{,}8310');
		expect(result.decimalExact).toBe(false);
	});

	it('1/4 : exacte, sans zéros inutiles', () => {
		const result = typed('1/4');
		expect(result.fullDecimal).toBe('0{,}25');
		expect(result.fullDecimalExact).toBe(true);
	});

	it('1/3 : 15 chiffres, arrondie', () => {
		const result = typed('1/3');
		expect(result.fullDecimal).toBe('0{,}333333333333333');
		expect(result.fullDecimalExact).toBe(false);
	});

	it('2/3 : arrondie au plus proche', () => {
		expect(typed('-2/3').fullDecimal).toBe('-0{,}666666666666667');
	});

	it('2^40 : un entier exact, écrit en entier', () => {
		const result = typed('2^40');
		expect(result.fullDecimal).toBe('1099511627776');
		expect(result.fullDecimalExact).toBe(true);
	});

	it('2^64 : notation scientifique, mantisse de 15 chiffres lue sur l’entier exact', () => {
		const result = typed('2^64');
		expect(result.fullDecimal).toBe('1{,}84467440737096 \\times 10^{19}');
		expect(result.fullDecimalExact).toBe(false);
	});

	it('0,3^1000 : mantisse de 15 chiffres × 10⁻⁵²³, sur la fraction exacte', () => {
		const result = typed('0,3^1000');
		expect(result.fullDecimal).toMatch(/^1\{,\}32207\d{9} \\times 10\^\{-523\}$/);
		expect(result.fullDecimalExact).toBe(false);
		expect(result.decimal).toBe('1{,}3221 \\times 10^{-523}');
	});

	it('1/7000000 : très petit, notation scientifique', () => {
		expect(typed('1/7000000').fullDecimal).toBe('1{,}42857142857143 \\times 10^{-7}');
	});

	it('une fonction transcendante passe par son flottant : e^1', () => {
		expect(typed('e^1').fullDecimal).toBe('2{,}71828182845905');
	});

	it('une grandeur porte aussi sa pleine précision', () => {
		const result = typed('2*5[km]/3');
		expect(result.decimal).toBe('3{,}3333~\\unit{km}');
		expect(result.fullDecimal).toBe('3{,}33333333333333~\\unit{km}');
		expect(result.fullDecimalExact).toBe(false);
	});

	it('par `execute`, au point', () => {
		const result = new WebReplEngine().execute('1/8');
		expect(result.fullDecimal).toBe('0.125');
		expect(result.fullDecimalExact).toBe(true);
	});

	it('pas de valeur approchée pour une expression littérale', () => {
		expect(typed('x+1').fullDecimal).toBeUndefined();
	});
});

describe('K0-N2 — sin, cos, tan en degrés', () => {
	it('cos(60) → 1/2', () => {
		const result = typed('cos(60)', 'deg');
		expect(result.answer).toBe('\\dfrac{1}{2}');
		expect(result.decimal).toBe('0{,}5');
	});

	it('sin(30) + 1 → 3/2', () => {
		expect(typed('sin(30) + 1', 'deg').answer).toBe('\\dfrac{3}{2}');
	});

	it('tan(45) → 1', () => {
		expect(typed('tan(45)', 'deg').answer).toBe('1');
	});

	it('cos(1) → cos 1°, valeur approchée', () => {
		const result = typed('cos(1)', 'deg');
		expect(result.fullDecimal).toBe('0{,}999847695156391');
		expect(result.fullDecimalExact).toBe(false);
	});

	it('une valeur du contexte se lit en degrés : cos(a), a = 60', () => {
		expect(typed('cos(a)', 'deg').answer).toBe('\\dfrac{1}{2}');
	});

	it('en LaTeX : \\cos\\left(60\\right)', () => {
		expect(typed('\\cos\\left(60\\right)', 'deg').answer).toBe('\\dfrac{1}{2}');
	});

	it('cos(60°) inchangé', () => {
		expect(typed('cos(60°)', 'deg')).toEqual(typed('cos(60°)'));
	});

	it('K0-E1 : tan(90) répond comme tan(90°) aujourd’hui', () => {
		const deg = typed('tan(90)', 'deg');
		const today = typed('tan(90°)');
		expect(deg.answer).toBe(today.answer);
		expect(deg.decimal).toBe(today.decimal);
		expect(deg.success).toBe(today.success);
	});
});

describe('K0-N3 — les réciproques répondent en degrés, sans °', () => {
	it('arccos(1/2) → 60', () => {
		const result = typed('arccos(1/2)', 'deg');
		expect(result.answer).toBe('60');
		expect(result.fullDecimal).toBe('60');
	});

	it('arctan(1) → 45', () => {
		expect(typed('arctan(1)', 'deg').answer).toBe('45');
	});

	it('arcsin(1) → 90, aussi écrit sin^{-1}', () => {
		expect(typed('arcsin(1)', 'deg').answer).toBe('90');
		expect(typed('\\sin^{-1}\\left(1\\right)', 'deg').answer).toBe('90');
	});

	it('arccos(0,6) ≈ 53,13010…', () => {
		const result = typed('arccos(0,6)', 'deg');
		expect(result.decimal).toBe('53{,}1301');
		expect(result.fullDecimal).toBe('53{,}1301023541560');
		expect(result.fullDecimalExact).toBe(false);
		expect(result.answer).not.toContain('°');
	});
});

describe('K0-L1, L2 — sans unité ou en radians, rien ne change', () => {
	it('cos(60) reste en radians sans angleUnit', () => {
		const result = typed('cos(60)');
		expect(result.answer).toBe('\\cos\\left( 60 \\right)');
		expect(result.decimal).toBe('-0{,}9524');
	});

	it('cos(60) reste en radians en rad', () => {
		expect(typed('cos(60)', 'rad').answer).toBe('\\cos\\left( 60 \\right)');
		expect(typed('arccos(1/2)', 'rad').answer).toBe('\\dfrac{\\pi}{3}');
	});

	it('en radians, cos(60°) reste en degrés', () => {
		expect(typed('cos(60°)', 'rad').answer).toBe('\\dfrac{1}{2}');
	});

	it('decimal reste à 4 décimales', () => {
		expect(typed('1/3', 'rad').decimal).toBe('0{,}3333');
		expect(typed('1/3').decimal).toBe('0{,}3333');
	});

	it('une lettre libre n’est pas un angle : cos(x) reste cos(x)', () => {
		expect(typed('cos(x)', 'deg').answer).toBe(typed('cos(x)').answer);
	});
});

describe('K0-L3 — les commandes ne lisent pas encore l’unité', () => {
	it('.simplify cos(60) reste en radians', () => {
		expect(typed('.simplify cos(60)', 'deg').answer).toBe(typed('.simplify cos(60)').answer);
	});

	it('.solve cos(x) = 1/2 répond comme sans unité', () => {
		expect(typed('.solve cos(x) = 1/2', 'deg').answer).toBe(typed('.solve cos(x) = 1/2').answer);
	});
});
